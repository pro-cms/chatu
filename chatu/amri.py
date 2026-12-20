"""Amri ya `chatu`. Amri hufuata mpangilio wa Kiswahili: kitenzi kwanza."""

import code
import linecache
import os
import sys
import types

from . import __version__ as TOLEO
from .kamusi import MADARASA, MAJINA, MAJINA_MAALUM, MANENO_MSINGI, MANENO_YA_MUKTADHA, MODULI
from .kiletaji import weka_kiletaji
from .injini import jina_la_darasa
from .makosa import chapisha_kosa
from .mtafsiri import andaa, imekamilika
from .vijengwa import VIJENGWA_VYA_CHATU, onyesha_jibu

MSAADA = f"""\
Chatu {TOLEO} - lugha ya programu kwa Kiswahili

Matumizi:
  chatu                             fungua dirisha la maingiliano
  chatu endesha programu.sw [hoja]  endesha programu
  chatu programu.sw [hoja]          njia fupi ya kuendesha programu
  chatu tekeleza "msimbo"           endesha msimbo ulioandikwa hapo hapo
  chatu kagua programu.sw           kagua sintaksia bila kuendesha

Tovuti:
  chatu anzisha tovuti jina         anzisha tovuti mpya kwenye saraka `jina`
  chatu anzisha programu jina       ongeza programu ndani ya tovuti
  chatu andaa hifadhidata           hifadhi mabadiliko ya miundo kwenye hifadhidata
  chatu unda msimamizi              unda mtumiaji wa ukurasa wa usimamizi
  chatu endesha tovuti [anwani]     endesha tovuti (kawaida 127.0.0.1:8000)
  chatu kagua tovuti                kagua kama tovuti ina tatizo

Msaada:
  chatu eleza neno                  eleza neno lolote: chatu eleza kwa
  chatu sakinisha kihariri          weka rangi na msaada wa Chatu kwenye VS Code

Taarifa:
  chatu onyesha maneno              onyesha maneno ya lugha na vijengwa
  chatu onyesha maneno yote         onyesha kamusi nzima
  chatu onyesha masomo              orodhesha masomo
  chatu onyesha somo 1              onyesha somo la kwanza
  chatu onyesha toleo               onyesha toleo la Chatu
  chatu onyesha msaada              onyesha msaada huu
"""


def _moduli_kuu(jina_la_faili=None):
    kuu = types.ModuleType("__main__")
    kuu.__dict__["__builtins__"] = VIJENGWA_VYA_CHATU
    if jina_la_faili:
        kuu.__file__ = jina_la_faili
    sys.modules["__main__"] = kuu
    return kuu


def endesha_msimbo(chanzo, jina_la_faili, hoja=()):
    """Endesha msimbo wa Chatu kama programu kuu. Hurudisha namba ya kutoka."""
    sys.argv = [jina_la_faili, *hoja]
    weka_kiletaji()
    kuu = _moduli_kuu(jina_la_faili if os.path.isfile(jina_la_faili) else None)
    try:
        exec(andaa(chanzo, jina_la_faili), kuu.__dict__)
    except SystemExit:
        raise
    except KeyboardInterrupt:
        sys.stderr.write("\nProgramu imesimamishwa.\n")
        return 130
    except BaseException as kosa:
        chapisha_kosa(kosa)
        return 1
    return 0


def endesha_faili(njia, hoja=()):
    try:
        with open(njia, encoding="utf-8") as faili:
            chanzo = faili.read()
    except OSError:
        sys.stderr.write(f"chatu: faili '{njia}' halikuweza kufunguliwa\n")
        return 2
    sys.path.insert(0, os.path.dirname(os.path.abspath(njia)))
    return endesha_msimbo(chanzo, njia, hoja)


class Dirisha(code.InteractiveConsole):
    """Dirisha la maingiliano la Chatu."""

    def __init__(self, eneo):
        super().__init__(eneo)
        self.namba = 0

    def runsource(self, source, filename="<chatu>", symbol="single"):
        try:
            if not imekamilika(source):
                return True
            jina = f"<chatu-{self.namba + 1}>"
            msimbo = andaa(source, jina, "single")
        except (OverflowError, SyntaxError, ValueError) as kosa:
            chapisha_kosa(kosa)
            return False
        self.namba += 1
        mistari = source.splitlines(keepends=True)
        linecache.cache[jina] = (len(source), None, mistari, jina)
        self.runcode(msimbo)
        return False

    def showtraceback(self):
        chapisha_kosa(sys.exc_info()[1])

    def showsyntaxerror(self, filename=None, **hoja):
        chapisha_kosa(sys.exc_info()[1])


def dirisha():
    try:
        import readline  # noqa: F401  (huwezesha kuhariri mstari na historia)
    except ImportError:
        pass
    weka_kiletaji()
    sys.path.insert(0, "")
    sys.ps1, sys.ps2 = ">>> ", "... "
    sys.displayhook = onyesha_jibu
    kuu = _moduli_kuu()
    namba_ya_kutoka = 0
    try:
        Dirisha(kuu.__dict__).interact(
            banner=f"Chatu {TOLEO}. Andika toka() au bonyeza Ctrl-D kumaliza.",
            exitmsg="",
        )
    except SystemExit as kosa:
        if isinstance(kosa.code, int):
            namba_ya_kutoka = kosa.code
    print("Kwaheri!")
    return namba_ya_kutoka


def _chapa_jedwali(kichwa, jedwali, maelezo=""):
    print(f"\n{kichwa}{maelezo}")
    print("-" * len(kichwa))
    upana = max(map(len, jedwali))
    for chatu, python in jedwali.items():
        print(f"  {chatu:<{upana}}  {python}")


def onyesha_maneno(yote=False):
    _chapa_jedwali("Maneno ya lugha", {**MANENO_MSINGI, **MANENO_YA_MUKTADHA})
    _chapa_jedwali("Vijengwa na makosa", MAJINA["builtins"])
    if not yote:
        print("\nKuona kamusi nzima: chatu onyesha maneno yote")
        return 0
    _chapa_jedwali("Majina maalum", MAJINA_MAALUM)
    kinyume = {python: chatu for chatu, python in MODULI.items()}
    for moduli, jedwali in MAJINA.items():
        if moduli != "builtins":
            _chapa_jedwali(f"Moduli {kinyume.get(moduli, moduli)}", jedwali, f"  ({moduli})")
    for darasa, jedwali in MADARASA.items():
        _chapa_jedwali(f"Sifa na njia za {darasa.rpartition('.')[2]}", jedwali)
    return 0


def onyesha_masomo(namba=None):
    saraka = os.path.join(os.path.dirname(os.path.abspath(__file__)), "masomo")
    masomo = sorted(jina for jina in os.listdir(saraka) if jina.endswith(".md"))
    if namba is None:
        for jina in masomo:
            with open(os.path.join(saraka, jina), encoding="utf-8") as faili:
                print(faili.readline().lstrip("# ").rstrip())
        print("\nKusoma somo: chatu onyesha somo 1")
        return 0
    if not 1 <= namba <= len(masomo):
        return _kosa_la_amri(f"somo la {namba} halipo. Masomo ni 1 hadi {len(masomo)}")
    with open(os.path.join(saraka, masomo[namba - 1]), encoding="utf-8") as faili:
        print(faili.read().replace("```chatu", "```"))
    return 0


def _kosa_la_amri(ujumbe):
    sys.stderr.write(f"chatu: {ujumbe}\nKuona amri zote: chatu onyesha msaada\n")
    return 2


def kagua_faili(jina_la_faili, mashine=False):
    """Kagua sintaksia ya programu bila kuiendesha."""
    import json

    from .ujumbe import tafsiri_ujumbe

    try:
        with open(jina_la_faili, encoding="utf-8") as faili:
            chanzo = faili.read()
    except OSError:
        if mashine:
            print("[]")
            return 1
        return _kosa_la_amri(f"faili '{jina_la_faili}' halisomeki")
    makosa = []
    try:
        andaa(chanzo, jina_la_faili)
    except SyntaxError as kosa:
        makosa.append({
            "mstari": kosa.lineno or 1, "nafasi": kosa.offset or 1,
            "mstari_wa_mwisho": kosa.end_lineno or kosa.lineno or 1,
            "nafasi_ya_mwisho": kosa.end_offset or (kosa.offset or 1) + 1,
            "ujumbe": f"{jina_la_darasa(type(kosa))}: {tafsiri_ujumbe(kosa.msg)}",
        })
    if mashine:
        print(json.dumps(makosa, ensure_ascii=False))
        return 1 if makosa else 0
    if not makosa:
        print(f"{jina_la_faili}: hakuna kosa la sintaksia.")
        return 0
    for kosa in makosa:
        print(f'{jina_la_faili}, mstari {kosa["mstari"]}: {kosa["ujumbe"]}', file=sys.stderr)
    return 1


def _vihariri():
    """Rudisha [(jina, amri)] ya vihariri vinavyokubali viendelezi vya VS Code."""
    import shutil

    wagombea = [("VS Code", shutil.which("code")), ("Cursor", shutil.which("cursor")),
                ("VSCodium", shutil.which("codium"))]
    if sys.platform == "darwin":
        wagombea += [
            ("VS Code", "/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code"),
            ("Cursor", "/Applications/Cursor.app/Contents/Resources/app/bin/cursor"),
            ("VSCodium", "/Applications/VSCodium.app/Contents/Resources/app/bin/codium"),
        ]
    vilivyopatikana, njia_zilizoonekana = [], set()
    for jina, amri in wagombea:
        if not amri or not os.path.exists(amri):
            continue
        halisi = os.path.realpath(amri)
        if halisi in njia_zilizoonekana:
            continue
        njia_zilizoonekana.add(halisi)
        for alama, jina_halisi in (("Cursor", "Cursor"), ("VSCodium", "VSCodium"),
                                   ("Visual Studio Code", "VS Code")):
            if alama in halisi:
                jina = jina_halisi
        vilivyopatikana.append((jina, amri))
    return vilivyopatikana


def sakinisha_kihariri():
    """Sakinisha kiendelezi cha Chatu kwenye VS Code na vihariri vinavyofanana nayo."""
    import subprocess

    kiendelezi = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kihariri", "chatu.vsix")
    vihariri = _vihariri()
    if not vihariri:
        print("VS Code haijapatikana kwenye kompyuta hii.\n"
              "Ipakue kutoka https://code.visualstudio.com kisha jaribu tena, au fungua VS Code,\n"
              "nenda Extensions, bonyeza nukta tatu (...), chagua 'Install from VSIX...' na\n"
              f"uchague faili hili:\n  {kiendelezi}")
        return 1
    vilivyofanikiwa = []
    for jina, amri in vihariri:
        matokeo = subprocess.run([amri, "--install-extension", kiendelezi, "--force"],
                                 capture_output=True, text=True)
        if matokeo.returncode == 0:
            if jina not in vilivyofanikiwa:
                vilivyofanikiwa.append(jina)
        else:
            print(f"Kusakinisha kwenye {jina} kumeshindikana:\n"
                  + (matokeo.stderr or matokeo.stdout).strip())
    if not vilivyofanikiwa:
        return 1
    print(f"Kiendelezi cha Chatu kimesakinishwa kwenye {' na '.join(vilivyofanikiwa)}.\n"
          "Fungua faili lolote la .sw uone rangi; bonyeza F5 kuliendesha.")
    return 0


def kuu(hoja=None):
    hoja = list(sys.argv[1:] if hoja is None else hoja)
    if not hoja:
        return dirisha()
    amri, zaidi = hoja[0], hoja[1:]
    if amri == "anzisha":
        from .tovuti import amri as tovuti

        if len(zaidi) == 2 and zaidi[0] == "tovuti":
            return tovuti.anzisha_tovuti(zaidi[1])
        if len(zaidi) == 2 and zaidi[0] == "programu":
            return tovuti.anzisha_programu(zaidi[1])
        return _kosa_la_amri("taja cha kuanzisha. Mfano: chatu anzisha tovuti duka, "
                             "au chatu anzisha programu vitabu")
    if amri == "andaa" and zaidi == ["hifadhidata"]:
        from .tovuti import amri as tovuti

        return tovuti.andaa_hifadhidata()
    if amri == "unda" and zaidi == ["msimamizi"]:
        from .tovuti import amri as tovuti

        return tovuti.unda_msimamizi()
    if amri == "kagua" and zaidi == ["tovuti"]:
        from .tovuti import amri as tovuti

        return tovuti.kagua_tovuti()
    if amri == "endesha" and zaidi[:1] == ["tovuti"] and not os.path.isfile("tovuti"):
        from .tovuti import amri as tovuti

        return tovuti.endesha_tovuti(*zaidi[1:2])
    if amri == "kagua" and zaidi and zaidi[0] != "tovuti":
        return kagua_faili(zaidi[0], mashine="--mashine" in zaidi)
    if amri == "sakinisha" and zaidi == ["kihariri"]:
        return sakinisha_kihariri()
    if amri == "sakinisha":
        return _kosa_la_amri("taja cha kusakinisha. Mfano: chatu sakinisha kihariri")
    if amri in ("andaa", "unda", "kagua"):
        return _kosa_la_amri(f"amri '{amri}' haijakamilika. Mfano: chatu andaa hifadhidata, "
                             "chatu unda msimamizi, chatu kagua tovuti")
    if amri == "endesha":
        if not zaidi:
            return _kosa_la_amri("taja programu ya kuendesha. Mfano: chatu endesha programu.sw")
        return endesha_faili(zaidi[0], zaidi[1:])
    if amri == "tekeleza":
        if not zaidi:
            return _kosa_la_amri('andika msimbo. Mfano: chatu tekeleza "andika(2 + 2)"')
        sys.path.insert(0, "")
        return endesha_msimbo(zaidi[0], "<amri>", zaidi[1:])
    if amri == "eleza":
        if not zaidi:
            return _kosa_la_amri("taja neno la kueleza. Mfano: chatu eleza kwa, "
                                 "chatu eleza orodha.ongeza, chatu eleza KosaLaJina")
        from .msaada import eleza_neno

        print(eleza_neno(zaidi[0]))
        return 0
    if amri == "onyesha":
        if zaidi == ["maneno"]:
            return onyesha_maneno()
        if zaidi == ["maneno", "yote"]:
            return onyesha_maneno(yote=True)
        if zaidi == ["masomo"]:
            return onyesha_masomo()
        if len(zaidi) == 2 and zaidi[0] == "somo" and zaidi[1].isdigit():
            return onyesha_masomo(int(zaidi[1]))
        if zaidi == ["toleo"]:
            print(f"Chatu {TOLEO}")
            return 0
        if zaidi == ["msaada"]:
            print(MSAADA)
            return 0
        return _kosa_la_amri("sijui cha kuonyesha. Chagua: maneno, masomo, somo 1, toleo au msaada")
    if amri in ("msaada", "--msaada", "-h"):
        print(MSAADA)
        return 0
    if os.path.isfile(amri) or amri.endswith(".sw"):
        return endesha_faili(amri, zaidi)
    return _kosa_la_amri(f"sijui amri '{amri}'")


if __name__ == "__main__":
    sys.exit(kuu())
