"""Kurasa za marejeo: maelezo ya kila neno, kijengwa, kosa, aina, moduli na amri."""

import builtins
import html
import json
import re

from chatu import kamusi, maelezo
from chatu.kamusi import msingi, tovuti
from chatu.maelezo import zana

E = html.escape

# ------------------------------------------------------------ rangi za msimbo
_MANENO = set(kamusi.MANENO_MSINGI) | set(kamusi.MANENO_YA_MUKTADHA)
_THAMANI = {"Kweli", "Uongo", "Hakuna", "Kadhalika", "Haijatekelezwa"}
_VIJENGWA = set(msingi.VIJENGWA)
_MAKOSA = set(msingi.MAKOSA)
_KIPANDE = re.compile(
    r'''(?P<c>\#[^\n]*)'''
    r'''|(?P<s>[rRbBfFuU]{0,2}(?:"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))'''
    r'''|(?P<n>\b\d[\d_]*(?:\.\d+)?\b)'''
    r'''|(?P<j>[^\W\d]\w*)''')


def rangi(msimbo):
    """Rudisha HTML ya msimbo wa Chatu wenye rangi."""
    matokeo, mwisho, lililopita = [], 0, ""
    for m in _KIPANDE.finditer(msimbo):
        matokeo.append(E(msimbo[mwisho:m.start()], quote=False))
        maandishi = m.group()
        aina = m.lastgroup
        if aina == "j":
            baada = msimbo[m.end():m.end() + 1]
            kabla = msimbo[m.start() - 1:m.start()]
            if kabla == ".":
                aina = "w" if baada == "(" else ""
            elif lililopita in ("fafanua", "darasa"):
                aina = "f"
            elif maandishi in _THAMANI:
                aina = "t"
            elif maandishi in _MANENO and not (maandishi in kamusi.MANENO_YA_MUKTADHA
                                               and not _mwanzo_wa_mstari(msimbo, m.start())):
                aina = "k"
            elif maandishi in _MAKOSA:
                aina = "e"
            elif maandishi in _VIJENGWA:
                aina = "b"
            elif maandishi == "binafsi":
                aina = "v"
            elif baada == "(":
                aina = "w"
            else:
                aina = ""
            lililopita = maandishi
        matokeo.append(f'<span class="r-{aina}">{E(maandishi, quote=False)}</span>' if aina
                       else E(maandishi, quote=False))
        mwisho = m.end()
    matokeo.append(E(msimbo[mwisho:], quote=False))
    return "".join(matokeo)


def _mwanzo_wa_mstari(msimbo, nafasi):
    return not msimbo[msimbo.rfind("\n", 0, nafasi) + 1:nafasi].strip()


def kizuizi(msimbo, jaribu=True):
    kitufe = (f'<button class="jaribu" type="button" data-msimbo="{E(msimbo)}">Jaribu</button>'
              if jaribu and "# haiendeshwi" not in msimbo else "")
    return f'<div class="msimbo">{kitufe}<pre><code>{rangi(msimbo)}</code></pre></div>'


def _maandishi(maelezo_yake):
    """Maelezo yenye `msimbo` ndani yake kuwa HTML."""
    vipande = re.split(r"(`[^`]+`)", maelezo_yake)
    return "".join(f"<code>{E(k[1:-1])}</code>" if k.startswith("`") and len(k) > 1 else E(k, quote=False)
                   for k in vipande)


def _kitambulisho(jina):
    return re.sub(r"[^\w-]", "-", jina)


FAHARASA = []   # (jina, kundi, kiungo, maelezo mafupi)


_YALIYOSAJILIWA = set()


def _sajili(jina, kundi, kiungo, elezo):
    if (jina, elezo) in _YALIYOSAJILIWA:
        return
    _YALIYOSAJILIWA.add((jina, elezo))
    FAHARASA.append({"j": jina, "k": kundi, "u": kiungo, "m": elezo[:150]})


def _vifungu(vitu, ukurasa, kundi):
    """Kila neno: kichwa, maelezo na mfano."""
    sehemu = []
    for jina, elezo in vitu:
        _sajili(jina, kundi, f"{ukurasa}#{_kitambulisho(jina)}", elezo.maelezo)
        sehemu.append(f'<section class="neno" id="{_kitambulisho(jina)}"><h3><code>{E(jina)}</code>'
                      f'<a class="nanga" href="#{_kitambulisho(jina)}" aria-label="Kiungo cha {E(jina)}">#</a></h3>'
                      f"<p>{_maandishi(elezo.maelezo)}</p>")
        if elezo.mfano:
            sehemu.append(kizuizi(elezo.mfano))
        sehemu.append("</section>")
    return "\n".join(sehemu)


def _chipu(majina):
    return ('<p class="chipu">' + "".join(
        f'<a href="#{_kitambulisho(j)}"><code>{E(j)}</code></a>' for j in majina) + "</p>")


def _jedwali(maneno, ukurasa, kundi, kiambishi=""):
    safu = []
    for jina, elezo in maneno.items():
        kitambulisho = _kitambulisho(f"{kiambishi}{jina}")
        _sajili(f"{kiambishi}{jina}", kundi, f"{ukurasa}#{kitambulisho}", elezo)
        safu.append(f'<tr id="{kitambulisho}"><td><code>{E(jina)}</code></td>'
                    f"<td>{_maandishi(elezo)}</td></tr>")
    return ('<div class="jedwali"><table><thead><tr><th>Jina</th><th>Maelezo</th></tr></thead>'
            f'<tbody>{"".join(safu)}</tbody></table></div>')


# ------------------------------------------------------------ maneno ya lugha
MAKUNDI_YA_MANENO = [
    ("Thamani za msingi", "True False None"),
    ("Mantiki", "and or not in is"),
    ("Maamuzi", "if elif else match case"),
    ("Vitanzi", "for while break continue"),
    ("Kazi", "def return lambda yield pass"),
    ("Madarasa", "class"),
    ("Moduli", "import from as"),
    ("Makosa", "try except finally raise assert"),
    ("Rasilimali na vigeu", "with del global nonlocal"),
    ("Kazi za sambamba", "async await"),
]


def maneno_html():
    kinyume = kamusi.MANENO_MSINGI_KINYUME
    sehemu = ["<h1>Maneno ya lugha</h1>",
              "<p>Haya ni maneno 37 ambayo lugha yenyewe inayaelewa. Hayawezi kutumika kama majina ya "
              "vigeu, isipokuwa <code>linganisha</code> na <code>ikiwa</code>, ambayo ni maneno ya lugha "
              "mwanzoni mwa kauli tu. Kila neno lina maelezo na mfano unaoweza kuujaribu.</p>"]
    for kichwa, python in MAKUNDI_YA_MANENO:
        majina = [kinyume[p] for p in python.split()]
        sehemu.append(f"<h2>{E(kichwa)}</h2>" + _chipu(majina))
        sehemu.append(_vifungu([(j, maelezo.MANENO[j]) for j in majina], "maneno.html", "neno la lugha"))
    return "\n".join(sehemu)


MAKUNDI_YA_VIJENGWA = [
    ("Kuonyesha na kuingiza", "print input open help"),
    ("Aina za data", "int float str bool list dict tuple set frozenset complex bytes bytearray "
                     "memoryview range slice object type"),
    ("Hesabu", "sum max min abs round pow divmod bin oct hex"),
    ("Mikusanyiko", "len sorted reversed enumerate zip map filter all any iter next"),
    ("Maandishi na herufi", "format repr ascii chr ord"),
    ("Vitu, sifa na madarasa", "isinstance issubclass callable getattr setattr hasattr delattr "
                               "dir vars id hash super property staticmethod classmethod"),
    ("Msimbo na mazingira", "eval exec compile globals locals breakpoint exit quit"),
    ("Thamani maalum", "Ellipsis NotImplemented"),
    ("Sambamba", "aiter anext"),
    ("Taarifa za lugha", "copyright credits license"),
]


def vijengwa_html():
    kinyume = kamusi.VIJENGWA_KINYUME
    sehemu = ["<h1>Vijengwa</h1>",
              "<p>Vijengwa ni kazi na aina zilizo tayari ndani ya lugha: huhitaji kuleta chochote "
              "ili kuvitumia. Kwenye dirisha la maingiliano, <code>msaada(jina)</code> hutoa maelezo haya haya.</p>"]
    vilivyotumika = set()
    for kichwa, python in MAKUNDI_YA_VIJENGWA:
        majina = [kinyume[p] for p in python.split()]
        vilivyotumika.update(majina)
        sehemu.append(f"<h2>{E(kichwa)}</h2>" + _chipu(majina))
        sehemu.append(_vifungu([(j, maelezo.VIJENGWA[j]) for j in majina], "vijengwa.html", "kijengwa"))
    assert not set(maelezo.VIJENGWA) - vilivyotumika, set(maelezo.VIJENGWA) - vilivyotumika
    return "\n".join(sehemu)


# -------------------------------------------------------------------- makosa
MWONGOZO_WA_MAKOSA = '''
<h1>Makosa</h1>
<p>Programu ikikutana na jambo isiloweza kulifanya, husimama na kukuonyesha <strong>kosa</strong>.
Kosa si jambo baya: ni ujumbe unaokuambia nini kimeharibika na wapi. Ukurasa huu unaeleza jinsi ya
kusoma kosa, jinsi ya kulishika, na maana ya kila kosa la Chatu.</p>

<h2 id="kusoma">Jinsi ya kusoma kosa</h2>
<p>Tuseme programu hii iko kwenye faili la <code>bei.sw</code>:</p>
{mfano_wa_kosa}
<p>Ukiliendesha, Chatu huonyesha:</p>
<div class="msimbo"><pre><code>Ufuatiliaji wa kosa (hatua ya mwisho iko chini):
  Faili "bei.sw", mstari 2, katika &lt;moduli&gt;
    andika(be * 2)
KosaLaJina: jina 'be' halijafafanuliwa. Je, ulimaanisha 'bei'?</code></pre></div>
<ul>
<li><strong>Mstari wa mwisho</strong> ndio muhimu zaidi: una aina ya kosa (<code>KosaLaJina</code>) na ujumbe wake.</li>
<li><strong>Faili na mstari</strong> hukuonyesha mahali kosa lilipotokea, pamoja na mstari wenyewe wa msimbo.</li>
<li>Kazi moja ikiita nyingine, utaona hatua kadhaa. Soma kuanzia chini kwenda juu.</li>
<li>Pale inapowezekana, Chatu hupendekeza jina sahihi.</li>
</ul>

<h2 id="kushika">Kushika kosa: jaribu na shika</h2>
<p>Weka msimbo unaoweza kuleta kosa ndani ya <code>jaribu</code>. Kosa likitokea, mistari ya
<code>shika</code> huendeshwa badala ya programu kusimama.</p>
{shika}
<table class="muhtasari"><tbody>
<tr><td><code>jaribu:</code></td><td>Msimbo unaoweza kuleta kosa.</td></tr>
<tr><td><code>shika AinaYaKosa iwe kosa:</code></td><td>Huendeshwa kosa la aina hiyo likitokea. <code>kosa</code> ni kosa lenyewe.</td></tr>
<tr><td><code>sivyo:</code></td><td>Huendeshwa pale ambapo hakuna kosa lililotokea.</td></tr>
<tr><td><code>hatimaye:</code></td><td>Huendeshwa kila mara mwishoni, kosa liwepo au lisiwepo.</td></tr>
</tbody></table>
<p>Shika kosa mahususi unalolitarajia. Ukishika <code>Kosa</code> kila mahali, utaficha makosa ya
kweli ya programu yako.</p>

<h2 id="kurusha">Kurusha kosa: rusha</h2>
<p>Kazi yako ikipewa thamani isiyofaa, rusha kosa ili anayeiita ajue mara moja.</p>
{rusha}

<h2 id="yako">Makosa yako mwenyewe</h2>
<p>Tengeneza aina yako ya kosa kwa darasa linalorithi <code>Kosa</code>. Hivyo wanaotumia msimbo wako
wanaweza kulishika kwa jina lake.</p>
{lako}

<h2 id="chanzo">Kosa lililosababishwa na kosa jingine</h2>
<p><code>rusha ... kutoka kosa</code> huunganisha kosa jipya na lile lililolisababisha, ili yote mawili yaonekane.</p>
{chanzo}

<h2 id="ukoo">Ukoo wa makosa</h2>
<p>Makosa yamepangwa kama ukoo. Ukishika kosa la juu, unashika pia makosa yote yaliyo chini yake:
kwa mfano <code>shika KosaLaUtafutaji</code> hushika <code>KosaLaFaharasa</code> na <code>KosaLaUfunguo</code>.</p>
{ukoo}

<h2 id="orodha">Kila kosa na maana yake</h2>
'''

_MIFANO_YA_MAKOSA = {
    "mfano_wa_kosa": 'bei = 500\nandika(be * 2)',
    "shika": '''fafanua soma_umri(maandishi_ya_umri):
    jaribu:
        umri = namba(maandishi_ya_umri)
    shika KosaLaThamani:
        andika("Hiyo si namba:", maandishi_ya_umri)
        rudisha Hakuna
    sivyo:
        andika("Umri umesomwa")
        rudisha umri
    hatimaye:
        andika("Nimemaliza kusoma")

soma_umri("25")
soma_umri("ishirini")''',
    "rusha": '''fafanua toa_fedha(salio, kiasi):
    kama kiasi <= 0:
        rusha KosaLaThamani("kiasi lazima kiwe zaidi ya sifuri")
    kama kiasi > salio:
        rusha KosaLaThamani("salio halitoshi")
    rudisha salio - kiasi

jaribu:
    toa_fedha(1000, 5000)
shika KosaLaThamani iwe kosa:
    andika("Imeshindikana:", kosa)''',
    "lako": '''darasa KosaLaSalio(Kosa):
    """Hurushwa salio lisipotosha."""

    fafanua __anzisha__(binafsi, salio, kiasi):
        mzazi().__anzisha__(f"unahitaji {kiasi}, una {salio}")
        binafsi.pungufu = kiasi - salio

jaribu:
    rusha KosaLaSalio(1000, 5000)
shika KosaLaSalio iwe kosa:
    andika(kosa)
    andika("Pungufu:", kosa.pungufu)''',
    "chanzo": '''fafanua soma_bei(maandishi_ya_bei):
    jaribu:
        rudisha namba(maandishi_ya_bei)
    shika KosaLaThamani iwe kosa:
        rusha KosaLaUtekelezaji("bei si sahihi") kutoka kosa

jaribu:
    soma_bei("mia")
shika KosaLaUtekelezaji iwe kosa:
    andika(kosa, "- chanzo:", kosa.__chanzo__)''',
}


def _ukoo(darasa, kinyume):
    watoto = sorted((d for d in darasa.__subclasses__()
                     if d.__module__ == "builtins" and d.__name__ in kinyume),
                    key=lambda d: kinyume[d.__name__])
    jina = kinyume[darasa.__name__]
    ndani = "".join(_ukoo(d, kinyume) for d in watoto)
    return (f'<li><a href="#{_kitambulisho(jina)}"><code>{E(jina)}</code></a>'
            + (f"<ul>{ndani}</ul>" if ndani else "") + "</li>")


def makosa_html():
    kinyume = {python: chatu for chatu, python in msingi.MAKOSA.items()}
    mifano = {jina: kizuizi(msimbo, jaribu=jina != "mfano_wa_kosa")
              for jina, msimbo in _MIFANO_YA_MAKOSA.items()}
    ukoo = f'<ul class="ukoo">{_ukoo(BaseException, kinyume)}</ul>'
    sehemu = [MWONGOZO_WA_MAKOSA.format(ukoo=ukoo, **mifano)]
    ya_kawaida = ["KosaLaJina", "KosaLaAina", "KosaLaThamani", "KosaLaFaharasa", "KosaLaUfunguo",
                  "KosaLaSifa", "KosaLaKugawaKwaSifuri", "KosaLaSintaksia", "KosaLaNafasi",
                  "KosaLaFailiHalipo", "KosaLaModuliHaipo", "KosaLaKuleta"]
    sehemu.append("<h3>Makosa utakayokutana nayo mara nyingi</h3>" + _chipu(ya_kawaida))
    sehemu.append(_vifungu([(j, maelezo.MAKOSA[j]) for j in ya_kawaida], "makosa.html", "kosa"))
    mengine = [j for j in maelezo.MAKOSA if j not in ya_kawaida and not j.startswith("Onyo")]
    sehemu.append("<h3>Makosa mengine</h3>" + _chipu(mengine))
    sehemu.append(_vifungu([(j, maelezo.MAKOSA[j]) for j in mengine], "makosa.html", "kosa"))
    maonyo = [j for j in maelezo.MAKOSA if j.startswith("Onyo")]
    sehemu.append('<h3 id="maonyo">Maonyo</h3>' + _chipu(maonyo))
    sehemu.append(_vifungu([(j, maelezo.MAKOSA[j]) for j in maonyo], "makosa.html", "onyo"))
    return "\n".join(sehemu)


# ------------------------------------------------------------- aina za msingi
def aina_html():
    sehemu = ["<h1>Aina za msingi na njia zake</h1>",
              "<p>Kila thamani ina aina, na kila aina ina njia: kazi unazoziita kwa nukta baada ya kitu, "
              "kama <code>jina.herufi_kubwa()</code>. Kwenye dirisha la maingiliano, "
              "<code>msaada(orodha)</code> huonyesha orodha hii.</p>"]
    funguo = [k for k in maelezo.AINA if k in maelezo.NJIA]
    sehemu.append(_chipu([maelezo.AINA[k][0] for k in funguo]))
    for ufunguo in funguo:
        jina, elezo = maelezo.AINA[ufunguo]
        sehemu.append(f'<h2 id="{_kitambulisho(jina)}"><code>{E(jina)}</code></h2><p>{_maandishi(elezo)}</p>')
        sehemu.append(_jedwali(dict(sorted(maelezo.NJIA[ufunguo].items())), "aina.html",
                               f"njia ya {jina}", kiambishi=f"{jina}."))
    sehemu.append('<h2 id="majina-maalum">Majina maalum</h2>'
                  "<p>Majina yanayoanza na kuishia kwa mistari miwili ya chini yana maana maalum kwa lugha. "
                  "Ukiyaandika ndani ya darasa lako, unaamua jinsi vitu vyake vinavyofanya kazi na alama "
                  "na vijengwa vya lugha.</p>")
    sehemu.append(_jedwali(maelezo.MAJINA_MAALUM, "aina.html", "jina maalum"))
    return "\n".join(sehemu)


# --------------------------------------------------------------------- moduli
def _madarasa_ya(python_ya_moduli):
    """Majedwali ya madarasa yanayohusu moduli, bila marudio."""
    kifurushi = python_ya_moduli.partition(".")[0]
    yaliyoonekana, matokeo = set(), []
    for ufunguo, maneno in maelezo.MADARASA.items():
        asili = ufunguo.lstrip("_").partition(".")[0]
        asili = {"posix": "os", "nt": "os", "posixpath": "os", "ntpath": "os", "http": "urllib",
                 "email": "urllib", "hashlib": "hashlib"}.get(asili, asili)
        if asili != kifurushi:
            continue
        jina = zana.jina_la_darasa(ufunguo)
        alama = (jina, tuple(sorted(maneno)))
        if alama in yaliyoonekana:
            continue
        yaliyoonekana.add(alama)
        matokeo.append((jina, maneno))
    return matokeo


def moduli_html(andika):
    """Ukurasa wa orodha ya moduli, na ukurasa mmoja kwa kila moduli ya maktaba."""
    from chatu.kamusi import maktaba

    safu = []
    for chatu, python in maktaba.MODULI.items():
        lengo = f"moduli-{_kitambulisho(chatu)}.html"
        _sajili(chatu, "moduli", lengo, maelezo.MODULI[chatu])
        safu.append(f'<tr><td><a href="{lengo}"><code>{E(chatu)}</code></a></td>'
                    f"<td>{_maandishi(maelezo.MODULI[chatu])}</td></tr>")
        majina = maelezo.MAJINA.get(python, {})
        mwili = [f'<p class="njia-ya-ukurasa"><a href="marejeo.html">Marejeo</a> › <a href="moduli.html">Moduli</a></p>',
                 f"<h1>Moduli ya <code>{E(chatu)}</code></h1>",
                 f"<p>{_maandishi(maelezo.MODULI[chatu])}</p>",
                 kizuizi(f"leta {chatu}", jaribu=False)]
        if majina:
            mwili.append("<h2>Yaliyomo</h2>")
            mwili.append(_jedwali(dict(sorted(majina.items(), key=lambda j: j[0].lower())), lengo,
                                  f"moduli ya {chatu}", kiambishi=f"{chatu}."))
        if "." not in chatu:
            for jina, maneno in _madarasa_ya(python):
                mwili.append(f'<h2 id="{_kitambulisho(jina)}">Sifa na njia za <code>{E(jina)}</code></h2>')
                mwili.append(_jedwali(dict(sorted(maneno.items())), lengo, f"njia ya {jina}",
                                      kiambishi=f"{jina}."))
        andika(lengo, f"Moduli ya {chatu} · Chatu", "\n".join(mwili), darasa="somo")
    return ("<h1>Moduli</h1>"
            "<p>Moduli ni mkusanyiko wa kazi zilizo tayari. Unaileta kwa <code>leta</code>, kisha "
            "unatumia yaliyomo kwa <code>moduli.jina</code>. Bonyeza moduli kuona kila kilichomo.</p>"
            + kizuizi('leta hisabati\nandika(hisabati.kipeuo(144))\n\nkutoka nasibu leta chagua\n'
                      'andika(chagua(["embe", "ndizi", "papai"]))')
            + '<div class="jedwali"><table><thead><tr><th>Moduli</th><th>Inafanya nini</th></tr></thead>'
            f'<tbody>{"".join(safu)}</tbody></table></div>')


def tovuti_html():
    sehemu = ["<h1>Marejeo ya tovuti</h1>",
              "<p>Majina yote ya kutengeneza tovuti: miundo ya hifadhidata, maswali, mitazamo, fomu, "
              "usimamizi, watumiaji na violezo. Kwa mwongozo wa hatua kwa hatua, soma "
              '<a href="somo-11.html">somo la tovuti</a>.</p>', "<h2>Moduli</h2>"]
    for chatu, python in tovuti.MODULI.items():
        majina = maelezo.MAJINA.get(python, {})
        sehemu.append(f'<h3 id="{_kitambulisho(chatu)}"><code>{E(chatu)}</code></h3>'
                      f"<p>{_maandishi(maelezo.MODULI[chatu])}</p>")
        _sajili(chatu, "moduli ya tovuti", f"tovuti-marejeo.html#{_kitambulisho(chatu)}", maelezo.MODULI[chatu])
        if majina:
            sehemu.append(_jedwali(majina, "tovuti-marejeo.html", f"moduli ya {chatu}",
                                   kiambishi=f"{chatu}."))
    sehemu.append("<h2>Sifa na njia</h2>")
    for jina, maneno in _madarasa_ya("django"):
        sehemu.append(f'<h3 id="{_kitambulisho(jina)}">{E(jina[0].upper() + jina[1:])}</h3>')
        sehemu.append(_jedwali(maneno, "tovuti-marejeo.html", f"njia ya {jina}", kiambishi=f"{jina}."))
    from chatu.maelezo import tovuti as maelezo_ya_tovuti

    sehemu.append('<h2 id="viambishi">Viambishi vya maswali</h2>'
                  "<p>Huongezwa baada ya jina la uga kwa mistari miwili ya chini, kama "
                  "<code>jina__ina=\"chatu\"</code>.</p>")
    sehemu.append(_jedwali(maelezo_ya_tovuti.VIAMBISHI, "tovuti-marejeo.html", "kiambishi cha swali", "__"))
    sehemu.append('<h2 id="vitambulisho">Vitambulisho vya violezo</h2>'
                  "<p>Huandikwa ndani ya <code>{% %}</code> kwenye faili la kiolezo.</p>")
    sehemu.append(_jedwali(maelezo_ya_tovuti.VITAMBULISHO, "tovuti-marejeo.html", "kitambulisho cha kiolezo", "%"))
    sehemu.append('<h2 id="vichujio">Vichujio vya violezo</h2>'
                  "<p>Hufuata thamani baada ya alama <code>|</code>, kama <code>{{ jina|herufi_kubwa }}</code>.</p>")
    sehemu.append(_jedwali(maelezo_ya_tovuti.VICHUJIO, "tovuti-marejeo.html", "kichujio cha kiolezo", "|"))
    return "\n".join(sehemu)


# ----------------------------------------------------------------------- amri
AMRI = [
    ("Kuandika na kuendesha", [
        ("chatu", "Hufungua dirisha la maingiliano: unaandika mstari, unaona jibu papo hapo. Andika toka() kutoka."),
        ("chatu endesha programu.sw", "Huendesha programu iliyo kwenye faili. Njia fupi: chatu programu.sw."),
        ('chatu tekeleza "andika(2 + 2)"', "Huendesha msimbo ulioandikwa hapo hapo, bila faili."),
        ("chatu kagua programu.sw", "Hukagua sintaksia ya programu bila kuiendesha."),
    ]),
    ("Msaada", [
        ("chatu eleza kwa", "Hueleza neno lolote: neno la lugha, kijengwa, kosa, moduli au njia. "
                            "Mfano mwingine: chatu eleza orodha.ongeza."),
        ("chatu onyesha masomo", "Huorodhesha masomo yote."),
        ("chatu onyesha somo 1", "Huonyesha somo la kwanza."),
        ("chatu onyesha maneno", "Huonyesha maneno ya lugha na vijengwa."),
        ("chatu onyesha maneno yote", "Huonyesha kamusi nzima."),
        ("chatu onyesha msaada", "Huonyesha amri zote."),
        ("chatu onyesha toleo", "Huonyesha toleo la Chatu lililosakinishwa."),
        ("chatu sakinisha kihariri", "Huweka rangi na msaada wa Chatu kwenye VS Code."),
    ]),
    ("Tovuti", [
        ("chatu anzisha tovuti duka", "Huanzisha tovuti mpya ndani ya saraka ya duka."),
        ("chatu anzisha programu vitabu", "Huongeza programu (sehemu ya tovuti) ndani ya tovuti."),
        ("chatu andaa hifadhidata", "Huhifadhi mabadiliko ya miundo kwenye hifadhidata."),
        ("chatu unda msimamizi", "Huunda mtumiaji wa ukurasa wa usimamizi."),
        ("chatu endesha tovuti", "Huendesha tovuti kwenye kompyuta yako, kwenye anwani 127.0.0.1:8000."),
        ("chatu kagua tovuti", "Hukagua kama tovuti ina tatizo."),
    ]),
]


def amri_html():
    sehemu = ["<h1>Amri za Chatu</h1>",
              "<p>Amri hizi huandikwa kwenye dirisha la amri la kompyuta (Terminal kwenye macOS na "
              "Linux, PowerShell kwenye Windows). Kila amri huanza na kitenzi: endesha, eleza, onyesha, anzisha.</p>"]
    for kichwa, amri in AMRI:
        safu = "".join(f"<tr><td><code>{E(a)}</code></td><td>{E(m)}</td></tr>" for a, m in amri)
        for a, m in amri:
            _sajili(a, "amri", "amri.html", m)
        sehemu.append(f"<h2>{E(kichwa)}</h2>"
                      '<div class="jedwali"><table><thead><tr><th>Amri</th><th>Inafanya nini</th></tr></thead>'
                      f"<tbody>{safu}</tbody></table></div>")
    return "\n".join(sehemu)


# -------------------------------------------------------------------- marejeo
def marejeo_html():
    kadi = [
        ("maneno.html", "Maneno ya lugha", f"Maneno {len(maelezo.MANENO)} ya lugha: kama, kwa, fafanua, darasa na mengine."),
        ("vijengwa.html", "Vijengwa", f"Kazi na aina {len(maelezo.VIJENGWA)} zilizo tayari: andika, urefu, orodha, masafa."),
        ("makosa.html", "Makosa", f"Jinsi ya kusoma, kushika na kurusha makosa, na maana ya makosa yote {len(maelezo.MAKOSA)}."),
        ("aina.html", "Aina na njia zake", "Njia za maandishi, orodha, kamusi, seti, namba na faili."),
        ("moduli.html", "Moduli", "Hisabati, tarehe, nasibu, faili, JSON, ruwaza na nyinginezo."),
        ("tovuti-marejeo.html", "Tovuti", "Miundo, maswali, mitazamo, fomu, usimamizi na violezo."),
        ("amri.html", "Amri", "Amri za dirisha la amri: endesha, eleza, onyesha, anzisha."),
        ("kamusi.html", "Kamusi ya Chatu na Python", "Kila neno la Chatu na jina la Python linalolingana nalo."),
    ]
    return ("<h1>Marejeo</h1>"
            "<p>Maelezo ya kila neno la Chatu. Tafuta neno, au chagua kundi.</p>"
            '<div class="tafuta"><label for="tafuta">Tafuta neno</label>'
            '<input id="tafuta" type="search" placeholder="Mfano: kwa, ongeza, KosaLaJina, kipeuo" '
            'autocomplete="off" autocapitalize="off" spellcheck="false">'
            '<ul id="majibu" aria-live="polite"></ul></div>'
            '<div class="safu">' + "".join(
                f'<a class="kadi kiungo" href="{lengo}"><h3>{E(kichwa)}</h3><p>{E(elezo)}</p></a>'
                for lengo, kichwa, elezo in kadi) + "</div>")


HATI_YA_TAFUTA = """<script>
(function () {
  var ingizo = document.getElementById("tafuta"), majibu = document.getElementById("majibu"), faharasa = null;
  function onyesha() {
    var swali = ingizo.value.trim().toLowerCase();
    majibu.textContent = "";
    if (!swali || !faharasa) return;
    var yanayolingana = faharasa.filter(function (k) { return k.j.toLowerCase().indexOf(swali) !== -1; });
    yanayolingana.sort(function (a, b) {
      function alama(k) { var j = k.j.toLowerCase(), mwisho = j.split(".").pop();
        return (j === swali || mwisho === swali ? 0 : j.indexOf(swali) === 0 || mwisho.indexOf(swali) === 0 ? 1 : 2); }
      return alama(a) - alama(b) || a.j.length - b.j.length;
    });
    if (!yanayolingana.length) {
      var li = document.createElement("li"); li.className = "tupu";
      li.textContent = "Hakuna neno linalolingana na \\"" + ingizo.value.trim() + "\\".";
      majibu.appendChild(li); return;
    }
    yanayolingana.slice(0, 30).forEach(function (k) {
      var li = document.createElement("li"), a = document.createElement("a"), jina = document.createElement("code"),
          kundi = document.createElement("span"), elezo = document.createElement("span");
      a.href = k.u; jina.textContent = k.j; kundi.className = "kundi"; kundi.textContent = k.k;
      elezo.className = "elezo"; elezo.textContent = k.m;
      a.appendChild(jina); a.appendChild(kundi); a.appendChild(elezo); li.appendChild(a); majibu.appendChild(li);
    });
  }
  fetch("faharasa.json").then(function (j) { return j.json(); }).then(function (d) {
    faharasa = d;
    if (location.hash.length > 1) { ingizo.value = decodeURIComponent(location.hash.slice(1)); }
    onyesha();
  });
  ingizo.addEventListener("input", onyesha);
})();
</script>"""


def faharasa_json():
    return json.dumps(FAHARASA, ensure_ascii=False, separators=(",", ":"))
