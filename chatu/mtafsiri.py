"""Huandaa msimbo wa Chatu ili Python iuendeshe.

Hatua tatu:
1. Maneno ya lugha (kama, kwa, fafanua, ...) na majina maalum (__anzisha__)
   hubadilishwa kuwa ya Python. Mistari hubaki ile ile.
2. Msimbo husomwa kuwa mti wa sintaksia.
3. Sifa (x.neno), hoja zenye majina na kauli za `leta` zinazotumia maneno ya
   kamusi huelekezwa kwa injini, ambayo huamua tafsiri kwa aina halisi ya kitu.

Majina ya mtumiaji mwenyewe hayabadilishwi kamwe.
"""

import ast
import codeop
import io
import tokenize
import warnings

from .kamusi import (
    KUU_CHATU,
    KUU_PYTHON,
    MAJINA,
    MAJINA_MAALUM,
    MANENO_MSINGI,
    MANENO_YA_HOJA,
    MANENO_YA_MUKTADHA,
    MANENO_YA_SIFA,
    MODULI,
    ZIADA,
)

_MANENO = {**MANENO_MSINGI, **MAJINA_MAALUM}
_KUU = {f'"{KUU_CHATU}"': f'"{KUU_PYTHON}"', f"'{KUU_CHATU}'": f"'{KUU_PYTHON}'",
        '"__zote__"': '"__all__"', "'__zote__'": "'__all__'"}
_ZISIZO_NA_MAANA = {
    tokenize.NL, tokenize.COMMENT, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER,
}

# Jina la faili -> (mistari ya asili, mabadiliko ya kila mstari).
# Hutumika kuonyesha mstari wa Chatu na mahali pa kosa la sintaksia.
_SAJILI = {}


def _nafasi(mstari, safu, neno):
    """Rudisha mwanzo wa `neno` ndani ya `mstari`, au Hakuna kama halipo hapo."""
    if mstari[safu:safu + len(neno)] == neno:
        return safu
    # Baadhi ya matoleo ya Python huhesabu safu kwa baiti, si kwa herufi.
    safu = len(mstari.encode("utf-8")[:safu].decode("utf-8", "ignore"))
    if mstari[safu:safu + len(neno)] == neno:
        return safu
    return None


def _maneno_ya_lugha(chanzo):
    """Hatua ya 1. Hurudisha (msimbo, mistari ya asili, mabadiliko ya kila mstari)."""
    mistari = io.StringIO(chanzo).readlines()
    mabadiliko = {}
    kauli = []     # alama zenye maana za kauli inayosomwa sasa

    def badili(alama, jipya):
        namba, safu = alama.start
        mwanzo = _nafasi(mistari[namba - 1], safu, alama.string)
        if mwanzo is not None:
            mabadiliko.setdefault(namba, []).append(
                (mwanzo, mwanzo + len(alama.string), jipya)
            )

    def maliza_kauli():
        # `linganisha x:` na `hali y:` ni maneno ya lugha mwanzoni mwa kauli
        # inayoishia na nukta mbili. Kwingine ni majina ya kawaida.
        if (len(kauli) > 2 and kauli[0].type == tokenize.NAME
                and kauli[0].string in MANENO_YA_MUKTADHA
                and kauli[-1].string == ":"
                and kauli[1].string not in ("=", ".", ",", ":")):
            badili(kauli[0], MANENO_YA_MUKTADHA[kauli[0].string])
        kauli.clear()

    try:
        for alama in tokenize.generate_tokens(iter(mistari).__next__):
            if alama.type == tokenize.NEWLINE:
                maliza_kauli()
                continue
            if alama.type in _ZISIZO_NA_MAANA:
                continue
            kauli.append(alama)
            if alama.type == tokenize.NAME and alama.string in _MANENO:
                badili(alama, _MANENO[alama.string])
            elif alama.type == tokenize.STRING and alama.string in _KUU:
                badili(alama, _KUU[alama.string])
    except (tokenize.TokenError, SyntaxError, StopIteration):
        # Msimbo haujakamilika au una kosa: Python itaeleza kosa lenyewe.
        pass
    maliza_kauli()

    matokeo = list(mistari)
    for namba, orodha in mabadiliko.items():
        mstari = matokeo[namba - 1]
        for mwanzo, mwisho, jipya in sorted(orodha, reverse=True):
            mstari = mstari[:mwanzo] + jipya + mstari[mwisho:]
        matokeo[namba - 1] = mstari
    return "".join(matokeo), mistari, mabadiliko


def _majina_yaliyofungwa(mti):
    """Majina ambayo programu yenyewe inayapa thamani mahali fulani."""
    majina = set()
    for kifundo in ast.walk(mti):
        if isinstance(kifundo, ast.Name) and not isinstance(kifundo.ctx, ast.Load):
            majina.add(kifundo.id)
        elif isinstance(kifundo, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            majina.add(kifundo.name)
        elif isinstance(kifundo, ast.arg):
            majina.add(kifundo.arg)
        elif isinstance(kifundo, ast.alias):
            majina.add((kifundo.asname or kifundo.name).partition(".")[0])
        elif isinstance(kifundo, (ast.Global, ast.Nonlocal)):
            majina.update(kifundo.names)
        elif isinstance(kifundo, ast.ExceptHandler) and kifundo.name:
            majina.add(kifundo.name)
        elif isinstance(kifundo, (ast.MatchAs, ast.MatchStar)) and kifundo.name:
            majina.add(kifundo.name)
    return majina


def _ita(jina, *hoja, zenye_majina=()):
    return ast.Call(ast.Name(jina, ast.Load()), list(hoja), list(zenye_majina))


class _Mgeuzaji(ast.NodeTransformer):
    """Hatua ya 3."""

    def __init__(self, yaliyofungwa):
        self.yaliyofungwa = yaliyofungwa

    def _huru(self, kifundo, jina):
        return (isinstance(kifundo, ast.Name) and kifundo.id == jina
                and jina not in self.yaliyofungwa)

    def visit_Name(self, kifundo):
        # `mzazi()` bila hoja hufanya kazi tu kama Python inaona neno lake.
        if self._huru(kifundo, "mzazi") and isinstance(kifundo.ctx, ast.Load):
            return ast.copy_location(ast.Name("super", ast.Load()), kifundo)
        return kifundo

    def visit_Attribute(self, kifundo):
        self.generic_visit(kifundo)
        if kifundo.attr not in MANENO_YA_SIFA:
            return kifundo
        jina = ast.Constant(kifundo.attr)
        if isinstance(kifundo.ctx, ast.Load):
            kipya = _ita("_chatu_sifa", kifundo.value, jina)
        else:
            kipya = ast.Subscript(_ita("_chatu_sifa_za", kifundo.value), jina, kifundo.ctx)
        return ast.copy_location(kipya, kifundo)

    def visit_Call(self, kifundo):
        ni_maandishi = (self._huru(kifundo.func, "maandishi")
                        and len(kifundo.args) == 1 and not kifundo.keywords
                        and not isinstance(kifundo.args[0], ast.Starred))
        self.generic_visit(kifundo)
        if ni_maandishi:
            kifundo.func = ast.copy_location(
                ast.Name("_chatu_maandishi", ast.Load()), kifundo.func)
        elif any(h.arg and (h.arg in MANENO_YA_HOJA or "__" in h.arg.strip("_"))
                 for h in kifundo.keywords):
            return ast.copy_location(
                _ita("_chatu_ita", kifundo.func, *kifundo.args,
                     zenye_majina=kifundo.keywords),
                kifundo,
            )
        return kifundo

    def visit_FormattedValue(self, kifundo):
        self.generic_visit(kifundo)
        if kifundo.conversion == ord("r"):
            kifundo.value = _ita("_chatu_wakilisha", kifundo.value)
            kifundo.conversion = -1
        elif kifundo.conversion == ord("s"):
            kifundo.value = _ita("_chatu_maandishi", kifundo.value)
            kifundo.conversion = -1
        elif kifundo.conversion == -1 and kifundo.format_spec is None:
            kifundo.value = _ita("_chatu_umbo", kifundo.value)
        return kifundo

    def visit_Import(self, kifundo):
        kauli, majina = [], []
        for jina in kifundo.names:
            python = MODULI.get(jina.name)
            if python is None:
                majina.append(jina)
            elif jina.asname or "." not in jina.name:
                majina.append(ast.alias(python, jina.asname or jina.name))
            else:
                # `leta a.b` hufunga jina la kwanza tu (a) kwa moduli ya juu.
                kauli.append(ast.Assign(
                    [ast.Name(jina.name.partition(".")[0], ast.Store())],
                    _ita("__import__", ast.Constant(python)),
                ))
        if majina:
            kauli.insert(0, ast.Import(majina))
        return [ast.copy_location(k, kifundo) for k in kauli]

    def visit_ImportFrom(self, kifundo):
        python = MODULI.get(kifundo.module) if kifundo.level == 0 else None
        if python is None:
            return kifundo
        # `kutoka tovuti leta miundo`: jina lenyewe ni moduli ya kamusi.
        moduli_ndogo = [j for j in kifundo.names
                        if f"{kifundo.module}.{j.name}" in MODULI]
        if moduli_ndogo:
            kauli = [ast.Import([ast.alias(MODULI[f"{kifundo.module}.{j.name}"],
                                           j.asname or j.name)]) for j in moduli_ndogo]
            mengine = [j for j in kifundo.names if j not in moduli_ndogo]
            if mengine:
                kauli += self.visit_ImportFrom(ast.copy_location(
                    ast.ImportFrom(kifundo.module, mengine, 0), kifundo))
            return [ast.copy_location(k, kifundo) for k in kauli]
        if any(jina.name == "*" for jina in kifundo.names):
            kipya = ast.Expr(_ita("_chatu_leta_zote", ast.Constant(python), _ita("globals")))
            return ast.copy_location(kipya, kifundo)
        jedwali = MAJINA.get(python, {})
        nyongeza, ya_ziada = ZIADA.get(python, ("", ()))
        vikundi = {}
        for j in kifundo.names:
            chanzo = nyongeza if j.name in ya_ziada else python
            vikundi.setdefault(chanzo, []).append(
                ast.alias(jedwali.get(j.name, j.name), j.asname or j.name))
        return [ast.copy_location(ast.ImportFrom(chanzo, majina, 0), kifundo)
                for chanzo, majina in vikundi.items()]


def andaa(chanzo, jina_la_faili, hali="exec"):
    """Andaa msimbo wa Chatu kuwa msimbo unaoweza kuendeshwa."""
    python, mistari, mabadiliko = _maneno_ya_lugha(chanzo)
    _SAJILI[jina_la_faili] = (mistari, mabadiliko)
    with warnings.catch_warnings():
        # Maonyo ya sintaksia ya Python ni ya Kiingereza; kosa lenyewe litaelezwa.
        warnings.simplefilter("ignore", SyntaxWarning)
        mti = ast.parse(python, jina_la_faili, hali)
        mti = _Mgeuzaji(_majina_yaliyofungwa(mti)).visit(mti)
        ast.fix_missing_locations(mti)
        return compile(mti, jina_la_faili, hali, dont_inherit=True)


def imekamilika(chanzo):
    """Je, msimbo ulioandikwa kwenye dirisha la maingiliano umekamilika?

    Hurudisha Uongo kama mistari zaidi inahitajika. Kosa la sintaksia huinuliwa.
    """
    python, mistari, mabadiliko = _maneno_ya_lugha(chanzo)
    _SAJILI["<chatu>"] = (mistari, mabadiliko)
    return codeop.compile_command(python, "<chatu>", "single") is not None


def mstari_wa_asili(jina_la_faili, namba):
    """Rudisha mstari wa Chatu kama ulivyoandikwa, au Hakuna."""
    kumbukumbu = _SAJILI.get(jina_la_faili)
    if kumbukumbu and namba and 1 <= namba <= len(kumbukumbu[0]):
        return kumbukumbu[0][namba - 1]
    return None


def safu_ya_asili(jina_la_faili, namba, safu):
    """Geuza safu ya mstari wa Python kuwa safu ya mstari wa Chatu."""
    kumbukumbu = _SAJILI.get(jina_la_faili)
    if not kumbukumbu:
        return safu
    hamisho = 0
    for mwanzo, mwisho, jipya in sorted(kumbukumbu[1].get(namba, [])):
        mwanzo_mpya = mwanzo + hamisho
        if safu < mwanzo_mpya:
            break
        if safu < mwanzo_mpya + len(jipya):
            return mwanzo
        hamisho += len(jipya) - (mwisho - mwanzo)
    return safu - hamisho
