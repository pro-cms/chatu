"""Hujenga tovuti ya maelezo ya Chatu ndani ya saraka `docs/`.

Endesha: python3.13 zana/jenga_hati.py
"""

import html
import os
import re
import shutil
import sys
import zipfile

MZIZI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MZIZI)

from chatu import __version__ as TOLEO  # noqa: E402
from chatu import kamusi  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marejeo  # noqa: E402

HATI = os.path.join(MZIZI, "docs")
MASOMO = os.path.join(MZIZI, "chatu", "masomo")
HAZINA = "https://github.com/pro-cms/chatu"

UKURASA = """<!doctype html>
<html lang="sw">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{kichwa}</title>
<meta name="description" content="Chatu ni lugha ya programu kwa Kiswahili: jifunze kuandika programu na kutengeneza tovuti bila Kiingereza.">
<link rel="stylesheet" href="mtindo.css">
</head>
<body>
<header class="juu"><div>
<a class="nembo" href="index.html">Chatu</a>
<nav><a href="index.html#masomo">Masomo</a><a href="marejeo.html">Marejeo</a><a href="jaribu.html">Jaribu</a><a href="sakinisha.html">Sakinisha</a><a href="{hazina}">GitHub</a></nav>
</div></header>
<main{darasa}>
{mwili}
</main>
<footer><div>Chatu {toleo} · Lugha ya programu kwa Kiswahili · <a href="{hazina}">Msimbo wa chanzo</a></div></footer>
{hati}
</body>
</html>
"""


def ndani_ya_mstari(maandishi):
    vipande = re.split(r"(`[^`]+`)", maandishi)
    matokeo = []
    for kipande in vipande:
        if kipande.startswith("`") and kipande.endswith("`") and len(kipande) > 1:
            matokeo.append(f"<code>{html.escape(kipande[1:-1])}</code>")
        else:
            matokeo.append(html.escape(kipande, quote=False))
    return "".join(matokeo)


def markdown(chanzo):
    """Kigeuzi kidogo cha Markdown: vichwa, aya, msimbo, majedwali na orodha."""
    mistari = chanzo.splitlines()
    matokeo, i = [], 0
    while i < len(mistari):
        mstari = mistari[i]
        if mstari.startswith("```"):
            lugha = mstari[3:].strip()
            msimbo = []
            i += 1
            while not mistari[i].startswith("```"):
                msimbo.append(mistari[i])
                i += 1
            maandishi = "\n".join(msimbo)
            kitufe = ""
            if lugha == "chatu":
                kitufe = ('<button class="jaribu" type="button" data-msimbo="'
                          + html.escape(maandishi) + '">Jaribu</button>')
            ndani = marejeo.rangi(maandishi) if lugha == "chatu" else html.escape(maandishi)
            matokeo.append(f'<div class="msimbo">{kitufe}<pre><code>{ndani}</code></pre></div>')
        elif mstari.startswith("#"):
            ngazi = len(mstari) - len(mstari.lstrip("#"))
            matokeo.append(f"<h{ngazi}>{ndani_ya_mstari(mstari[ngazi:].strip())}</h{ngazi}>")
        elif mstari.startswith("|"):
            safu = []
            while i < len(mistari) and mistari[i].startswith("|"):
                safu.append([s.strip() for s in mistari[i].strip("|").split("|")])
                i += 1
            i -= 1
            vichwa = "".join(f"<th>{ndani_ya_mstari(s)}</th>" for s in safu[0])
            mwili = "".join(
                "<tr>" + "".join(f"<td>{ndani_ya_mstari(s)}</td>" for s in mstari_wa) + "</tr>"
                for mstari_wa in safu[2:])
            matokeo.append(f'<div class="jedwali"><table><thead><tr>{vichwa}</tr></thead>'
                           f"<tbody>{mwili}</tbody></table></div>")
        elif mstari.startswith("- "):
            vitu = []
            while i < len(mistari) and mistari[i].startswith("- "):
                vitu.append(f"<li>{ndani_ya_mstari(mistari[i][2:])}</li>")
                i += 1
            i -= 1
            matokeo.append("<ul>" + "".join(vitu) + "</ul>")
        elif mstari.strip():
            aya = [mstari]
            while i + 1 < len(mistari) and mistari[i + 1].strip() and not re.match(
                    r"```|#|\||- ", mistari[i + 1]):
                i += 1
                aya.append(mistari[i])
            matokeo.append(f"<p>{ndani_ya_mstari(' '.join(aya))}</p>")
        i += 1
    return "\n".join(matokeo)


HATI_YA_JARIBU = """<script>
document.querySelectorAll("button.jaribu").forEach(function (kitufe) {
  kitufe.addEventListener("click", function () {
    location.href = "jaribu.html#" + encodeURIComponent(kitufe.dataset.msimbo);
  });
});
</script>"""


def andika(jina, kichwa, mwili, hati="", darasa=""):
    with open(os.path.join(HATI, jina), "w", encoding="utf-8") as faili:
        faili.write(UKURASA.format(kichwa=html.escape(kichwa), mwili=mwili, hati=hati,
                                   toleo=TOLEO, hazina=HAZINA,
                                   darasa=f' class="{darasa}"' if darasa else ""))


def masomo():
    orodha = []
    faili_zote = sorted(f for f in os.listdir(MASOMO) if f.endswith(".md"))
    for nafasi, jina in enumerate(faili_zote):
        with open(os.path.join(MASOMO, jina), encoding="utf-8") as faili:
            chanzo = faili.read()
        kichwa = chanzo.splitlines()[0].lstrip("# ")
        lengo = f"somo-{jina[:2]}.html"
        orodha.append((lengo, kichwa))
        viungo = []
        if nafasi:
            viungo.append(f'<a href="somo-{faili_zote[nafasi - 1][:2]}.html">← Somo lililotangulia</a>')
        if nafasi + 1 < len(faili_zote):
            viungo.append(f'<a class="mbele" href="somo-{faili_zote[nafasi + 1][:2]}.html">Somo linalofuata →</a>')
        mwili = markdown(chanzo) + f'<nav class="masomo-nav">{"".join(viungo)}</nav>'
        andika(lengo, f"{kichwa} · Chatu", mwili, HATI_YA_JARIBU, "somo")
    return orodha


MIFANO_RAHISI = [
    ("Salamu", "Onyesha maandishi kwenye skrini.",
     'andika("Habari, dunia!")'),
    ("Hesabu", "Kompyuta ni kikokotoo chenye nguvu.",
     'bei = 1500\nidadi = 4\nandika("Jumla:", bei * idadi)'),
    ("Uamuzi", "Fanya jambo tofauti kulingana na sharti.",
     'umri = 20\nkama umri >= 18:\n    andika("Ni mtu mzima")\nsivyo:\n    andika("Ni mtoto")'),
    ("Kitanzi", "Rudia kazi mara nyingi.",
     'kwa i katika masafa(1, 6):\n    andika(i, "x 7 =", i * 7)'),
    ("Orodha", "Hifadhi vitu vingi pamoja.",
     'matunda = ["embe", "ndizi", "papai"]\nmatunda.ongeza("nanasi")\nkwa tunda katika matunda:\n    andika("Napenda", tunda)'),
    ("Kazi", "Ipe kazi jina, kisha itumie tena na tena.",
     'fafanua salimia(jina):\n    andika("Habari,", jina + "!")\n\nsalimia("Asha")\nsalimia("Juma")'),
]

MFANO = '''fafanua salamu(jina):
    kama jina == "":
        rudisha "Habari, mgeni!"
    sivyo:
        rudisha f"Habari, {jina}!"

kwa jina katika ["Asha", "Juma", ""]:
    andika(salamu(jina))'''

SAKINISHA_MAC = "curl -fsSL https://pro-cms.github.io/chatu/sakinisha.sh | sh"
SAKINISHA_WIN = "irm https://pro-cms.github.io/chatu/sakinisha.ps1 | iex"


def nyumbani(orodha_ya_masomo):
    masomo_html = "".join(
        f'<li><a href="{lengo}">{html.escape(kichwa)}</a></li>'
        for lengo, kichwa in orodha_ya_masomo)
    mifano = "".join(
        f'<div class="kadi mfano"><h3>{html.escape(kichwa)}</h3><p>{html.escape(elezo)}</p>'
        f"{marejeo.kizuizi(msimbo)}</div>"
        for kichwa, elezo, msimbo in MIFANO_RAHISI)
    mwili = f"""
<section class="shujaa">
<div>
<h1>Andika programu kwa Kiswahili</h1>
<p class="utangulizi">Chatu ni lugha kamili ya programu ambayo maneno yake yote ni ya Kiswahili: maagizo, makosa, moduli na hata zana za kutengeneza tovuti. Huhitaji kujua Kiingereza ili kuanza.</p>
<p><a class="kitufe" href="jaribu.html">Jaribu sasa kwenye kivinjari</a> <a class="kitufe pili" href="somo-01.html">Anza somo la kwanza</a></p>
</div>
{marejeo.kizuizi(MFANO)}
</section>

<h2 id="mifano">Mifano rahisi</h2>
<p>Programu sita ndogo. Bonyeza <strong>Jaribu</strong> kwenye yoyote uiendeshe na kuibadilisha, bila kusakinisha chochote.</p>
<section class="safu mifano">{mifano}</section>

<h2 id="kusakinisha">Kusakinisha</h2>
<p>Fungua dirisha la amri, bandika mstari mmoja, bonyeza Enter. Python ikikosekana, huletwa yenyewe.</p>
<div class="safu">
<div class="kadi"><h3>macOS na Linux</h3><div class="msimbo"><pre><code>{html.escape(SAKINISHA_MAC)}</code></pre></div></div>
<div class="kadi"><h3>Windows (PowerShell)</h3><div class="msimbo"><pre><code>{html.escape(SAKINISHA_WIN)}</code></pre></div></div>
</div>
<p>Kisha andika <code>chatu</code>. <a href="sakinisha.html">Mwongozo kamili wa kusakinisha</a>, pamoja na <a href="kihariri.html">rangi za msimbo kwenye VS Code</a>. Hutaki kusakinisha? <a href="jaribu.html">Jaribu ndani ya kivinjari</a>, hata kwenye simu.</p>

<h2>Kwa nini Chatu</h2>
<section class="safu">
<div class="kadi"><h3>Lugha nzima kwa Kiswahili</h3><p>Maneno yote ya lugha, vijengwa, makosa na njia za maandishi, orodha, kamusi na faili yana majina ya Kiswahili.</p></div>
<div class="kadi"><h3>Kila neno limeelezwa</h3><p>Andika <code>msaada(kwa)</code> au <code>chatu eleza kwa</code> upate maana na mfano. <a href="marejeo.html">Marejeo</a> yana kila neno.</p></div>
<div class="kadi"><h3>Makosa yanayoeleweka</h3><p>Kosa likitokea, Chatu hukuambia kwa Kiswahili nini kimeharibika, kwenye mstari upi, na hupendekeza jina sahihi. <a href="makosa.html">Soma kuhusu makosa</a>.</p></div>
<div class="kadi"><h3>Tovuti bila HTML</h3><p>Tengeneza kurasa, fomu, hifadhidata na ukurasa wa usimamizi kwa amri chache: <code>chatu anzisha tovuti duka</code>.</p></div>
<div class="kadi"><h3>Kihariri chenye rangi</h3><p>Kiendelezi cha VS Code hupaka msimbo rangi, hueleza neno ukiligusa na huendesha programu kwa F5.</p></div>
<div class="kadi"><h3>Nguvu ya Python chini yake</h3><p>Chatu huendeshwa na injini ya Python, kwa hiyo maktaba zake zote zinapatikana kwa <code>leta</code>.</p></div>
</section>

<h2 id="masomo">Masomo</h2>
<p>Masomo {len(orodha_ya_masomo)}, kuanzia programu ya kwanza hadi tovuti yenye hifadhidata. Kila mfano una kitufe cha <strong>Jaribu</strong>.</p>
<ol class="masomo">{masomo_html}</ol>

<h2>Chatu inavyofanya kazi</h2>
<p>Majina unayoyatunga wewe hayabadilishwi kamwe; Chatu hutafsiri tu majina ya lugha na ya maktaba, kwa kuangalia aina halisi ya kila kitu wakati programu inaendeshwa. Maneno yote yako kwenye <a href="marejeo.html">marejeo</a>, na unaweza kupendekeza neno bora kupitia <a href="{HAZINA}/issues">GitHub</a>.</p>
"""
    andika("index.html", "Chatu · Lugha ya programu kwa Kiswahili", mwili, HATI_YA_JARIBU)


SAKINISHA = f"""
<h1>Kusakinisha Chatu</h1>
<p>Kusakinisha huchukua dakika moja au mbili. Unahitaji mtandao mara hii moja tu.</p>

<h2 id="mac">macOS na Linux</h2>
<ol class="hatua">
<li>Fungua programu ya <strong>Terminal</strong> (kwenye macOS: bonyeza Command na Nafasi, andika Terminal, bonyeza Enter).</li>
<li>Nakili mstari huu, ubandike kwenye Terminal, kisha bonyeza Enter:
<div class="msimbo"><pre><code>{html.escape(SAKINISHA_MAC)}</code></pre></div></li>
<li>Subiri hadi uone neno <strong>Tayari!</strong></li>
<li>Funga Terminal, ifungue upya, kisha andika <code>chatu</code> na ubonyeze Enter.</li>
</ol>

<h2 id="windows">Windows</h2>
<ol class="hatua">
<li>Bonyeza kitufe cha Windows, andika <strong>PowerShell</strong>, bonyeza Enter.</li>
<li>Nakili mstari huu, ubandike kwenye PowerShell, kisha bonyeza Enter:
<div class="msimbo"><pre><code>{html.escape(SAKINISHA_WIN)}</code></pre></div></li>
<li>Subiri hadi uone neno <strong>Tayari!</strong></li>
<li>Funga PowerShell, ifungue upya, kisha andika <code>chatu</code> na ubonyeze Enter.</li>
</ol>

<h2 id="simu">Simu au kompyuta ya mtu mwingine</h2>
<p>Huhitaji kusakinisha chochote: fungua <a href="jaribu.html">ukurasa wa Jaribu</a> kwenye kivinjari na uandike programu hapo hapo.</p>

<h2 id="kagua">Kagua kama imefanikiwa</h2>
<p>Ukiandika <code>chatu</code> utaona dirisha la maingiliano. Andika mstari huu na ubonyeze Enter:</p>
{marejeo.kizuizi('andika("Habari, dunia!")', jaribu=False)}
<p>Ukiona <code>Habari, dunia!</code>, kila kitu kiko sawa. Andika <code>toka()</code> kutoka.</p>

<h2 id="kwanza">Programu yako ya kwanza kwenye faili</h2>
<ol class="hatua">
<li>Fungua kihariri chochote cha maandishi (au <a href="kihariri.html">VS Code</a>) na uandike:
{marejeo.kizuizi('jina = ingiza("Jina lako ni nani? ")' + chr(10) + 'andika("Karibu,", jina)', jaribu=False)}</li>
<li>Hifadhi faili kwa jina la <code>salamu.sw</code>.</li>
<li>Kwenye dirisha la amri, nenda kwenye saraka ya faili hilo kisha andika:
<div class="msimbo"><pre><code>chatu endesha salamu.sw</code></pre></div></li>
</ol>

<h2 id="kinachotokea">Kisakinishi kinafanya nini</h2>
<ul>
<li>Huweka Chatu ndani ya saraka ya <code>.chatu</code> kwenye saraka yako ya nyumbani. Hakigusi programu nyingine.</li>
<li>Huweka amri ya <code>chatu</code> mahali ambapo dirisha la amri huiona.</li>
<li>Chatu huhitaji Python 3.12 au mpya zaidi. Isipokuwepo, kisakinishi huileta chenyewe.</li>
<li>VS Code ikiwepo, huweka kiendelezi cha Chatu.</li>
</ul>

<h2 id="njia-nyingine">Njia nyingine</h2>
<p>Kama tayari unatumia Python 3.12 au mpya zaidi na <code>pip</code>:</p>
<div class="msimbo"><pre><code>pip install "chatu[tovuti] @ https://github.com/pro-cms/chatu/archive/refs/heads/main.zip"</code></pre></div>

<h2 id="sasisha">Kusasisha na kuondoa</h2>
<p><strong>Kusasisha:</strong> endesha amri ya kusakinisha tena; toleo jipya huchukua nafasi ya la zamani.</p>
<p><strong>Kuondoa</strong> kwenye macOS na Linux:</p>
<div class="msimbo"><pre><code>rm -rf ~/.chatu ~/.local/bin/chatu</code></pre></div>
<p>Kwenye Windows, futa saraka ya <code>.chatu</code> iliyo ndani ya saraka yako ya mtumiaji.</p>

<h2 id="matatizo">Matatizo ya kawaida</h2>
<div class="jedwali"><table><thead><tr><th>Unachoona</th><th>Cha kufanya</th></tr></thead><tbody>
<tr><td><code>chatu: command not found</code>, au kwenye Windows ujumbe kwamba <code>chatu</code> haitambuliki</td><td>Funga dirisha la amri na ufungue jipya. Ikiendelea, endesha amri ya kusakinisha tena.</td></tr>
<tr><td>Kusakinisha kunasimama katikati</td><td>Kagua mtandao wako, kisha endesha amri tena. Ni salama kuirudia.</td></tr>
<tr><td>PowerShell inakataa kuendesha hati</td><td>Endesha kwanza <code>Set-ExecutionPolicy -Scope Process Bypass</code>, kisha bandika amri ya kusakinisha tena.</td></tr>
</tbody></table></div>
"""

KIHARIRI = f"""
<h1>Chatu kwenye VS Code</h1>
<p>VS Code ni kihariri cha msimbo cha bure. Kiendelezi cha Chatu hukifanya kielewe faili za <code>.sw</code>.</p>

<h2 id="sakinisha">Kusakinisha</h2>
<ol class="hatua">
<li>Sakinisha <a href="https://code.visualstudio.com">VS Code</a>, kama bado huna.</li>
<li><a href="sakinisha.html">Sakinisha Chatu</a>.</li>
<li>Kwenye dirisha la amri, andika:
<div class="msimbo"><pre><code>chatu sakinisha kihariri</code></pre></div></li>
<li>Fungua faili lolote linaloishia na <code>.sw</code>.</li>
</ol>
<p>Amri hiyo huweka kiendelezi pia kwenye Cursor na VSCodium, kama vipo kwenye kompyuta yako.</p>
<p>Njia mbadala: pakua <a href="chatu.vsix">chatu.vsix</a>, kisha ndani ya VS Code fungua Extensions, bonyeza nukta tatu juu, na uchague <strong>Install from VSIX</strong>.</p>

<h2 id="kinachofanya">Kinachofanya</h2>
<div class="jedwali"><table><thead><tr><th>Kipengele</th><th>Maelezo</th></tr></thead><tbody>
<tr><td>Rangi za msimbo</td><td>Maneno ya lugha, vijengwa, makosa, majina ya kazi na madarasa, hoja, namba, maandishi, maoni na thamani zilizo ndani ya <code>f"..."</code> hupata rangi tofauti.</td></tr>
<tr><td>Maelezo ya neno</td><td>Weka kishale juu ya neno lolote upate maana yake na mfano, kwa Kiswahili.</td></tr>
<tr><td>Ukamilishaji</td><td>Unapoandika, hupendekezwa maneno ya lugha, vijengwa, makosa, moduli baada ya <code>leta</code>, na njia baada ya nukta.</td></tr>
<tr><td>Vifupisho</td><td>Andika <code>kama</code>, <code>kwa</code>, <code>fafanua</code>, <code>darasa</code>, <code>jaribu</code> au <code>tumia</code>, kisha bonyeza Tab kupata umbo zima.</td></tr>
<tr><td>Kuendesha</td><td>Bonyeza kitufe cha kuendesha kilicho juu kulia, au F5.</td></tr>
<tr><td>Makosa</td><td>Kila unapohifadhi, kosa la sintaksia hupigiwa mstari mwekundu na kuelezwa kwa Kiswahili.</td></tr>
<tr><td>Kusogeza ndani</td><td>Ukibonyeza Enter baada ya mstari unaoishia na nukta-pacha, mstari mpya husogezwa ndani wenyewe.</td></tr>
<tr><td>Muhtasari</td><td>Kazi na madarasa ya faili huonekana kwenye sehemu ya Outline.</td></tr>
<tr><td>Violezo</td><td>Vitambulisho kama <code>{{% kwa kitabu katika vitabu %}}</code> hupata rangi ndani ya faili za HTML.</td></tr>
</tbody></table></div>

<h2 id="mfano">Rangi zinavyoonekana</h2>
{marejeo.kizuizi(chr(10).join([
    '# Hesabu wastani wa alama',
    'kutoka takwimu leta wastani',
    '',
    'darasa Mwanafunzi:',
    '    fafanua __anzisha__(binafsi, jina, alama):',
    '        binafsi.jina = jina',
    '        binafsi.alama = alama',
    '',
    '    fafanua daraja(binafsi):',
    '        kama wastani(binafsi.alama) >= 50:',
    '            rudisha "amefaulu"',
    '        rudisha "hajafaulu"',
    '',
    'neema = Mwanafunzi("Neema", [72, 65, 88])',
    'andika(f"{neema.jina}: {neema.daraja()}")',
]))}
"""


def kamusi_html():
    def jedwali(kichwa, maneno, kitambulisho=""):
        safu = "".join(f"<tr><td><code>{html.escape(chatu)}</code></td>"
                       f"<td><code>{html.escape(python)}</code></td></tr>"
                       for chatu, python in maneno.items())
        return (f"<h3{kitambulisho}>{html.escape(kichwa)}</h3>"
                f'<div class="jedwali"><table><thead><tr><th>Chatu</th><th>Python</th>'
                f"</tr></thead><tbody>{safu}</tbody></table></div>")

    kinyume = {python: chatu for chatu, python in kamusi.MODULI.items()}
    sehemu = [
        "<h1>Kamusi ya Chatu</h1>",
        "<p>Kila neno la Chatu na jina la Python linalolingana nalo. Orodha hii "
        "hutengenezwa kutoka kwenye msimbo wenyewe.</p>",
        "<h2>Lugha ya msingi</h2>",
        jedwali("Maneno ya lugha", {**kamusi.MANENO_MSINGI, **kamusi.MANENO_YA_MUKTADHA}),
        jedwali("Vijengwa na makosa", kamusi.MAJINA["builtins"]),
        jedwali("Majina maalum", kamusi.MAJINA_MAALUM),
        "<h2>Moduli</h2>",
    ]
    for moduli, maneno in kamusi.MAJINA.items():
        if moduli != "builtins" and moduli in kinyume:
            sehemu.append(jedwali(f"Moduli {kinyume[moduli]}", maneno))
    sehemu.append("<h2>Sifa na njia za aina</h2>")
    for darasa, maneno in kamusi.MADARASA.items():
        if "<locals>" not in darasa:
            sehemu.append(jedwali(darasa.rpartition(".")[2], maneno))
    andika("kamusi.html", "Kamusi · Chatu", "\n".join(sehemu), darasa="somo")


JARIBU = """
<h1>Jaribu Chatu</h1>
<p>Andika programu hapa chini kisha bonyeza <strong>Endesha</strong>. Kila kitu hufanyika ndani ya kivinjari chako; hakuna cha kusakinisha.</p>
<div class="uwanja">
<label for="msimbo">Programu</label>
<textarea id="msimbo" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea>
<p><button class="kitufe" id="endesha" type="button" disabled>Inapakia Chatu…</button>
<button class="kitufe pili" id="safisha" type="button">Futa matokeo</button></p>
<label for="matokeo">Matokeo</label>
<pre id="matokeo" aria-live="polite"></pre>
</div>
"""

HATI_YA_UWANJA = """<script src="https://cdn.jsdelivr.net/pyodide/v0.28.3/full/pyodide.js"></script>
<script>
const MFANO = `jina = "dunia"
andika(f"Habari, {jina}!")

kwa i katika masafa(1, 6):
    andika(i, "x 7 =", i * 7)
`;
const msimbo = document.getElementById("msimbo");
const matokeo = document.getElementById("matokeo");
const kitufe = document.getElementById("endesha");
msimbo.value = location.hash.length > 1 ? decodeURIComponent(location.hash.slice(1)) : MFANO;
msimbo.addEventListener("keydown", function (tukio) {
  if (tukio.key === "Tab") {
    tukio.preventDefault();
    const a = msimbo.selectionStart;
    msimbo.setRangeText("    ", a, msimbo.selectionEnd, "end");
  }
});
document.getElementById("safisha").addEventListener("click", function () { matokeo.textContent = ""; });
function andika(maandishi) { matokeo.textContent += maandishi + "\\n"; }
async function anza() {
  try {
    const pyodide = await loadPyodide({ stdout: andika, stderr: andika });
    const jibu = await fetch("chatu.zip");
    pyodide.unpackArchive(await jibu.arrayBuffer(), "zip");
    pyodide.runPython(`
import sys
from chatu.amri import endesha_msimbo
def _endesha(chanzo):
    try:
        endesha_msimbo(chanzo, "programu.sw")
    except SystemExit:
        pass
    sys.stdout.flush(); sys.stderr.flush()
`);
    const endesha = pyodide.globals.get("_endesha");
    kitufe.textContent = "Endesha";
    kitufe.disabled = false;
    kitufe.addEventListener("click", function () {
      matokeo.textContent = "";
      endesha(msimbo.value);
    });
  } catch (kosa) {
    kitufe.textContent = "Imeshindikana kupakia";
    andika("Chatu haikuweza kupakiwa. Kagua mtandao wako, kisha fungua ukurasa upya.");
  }
}
anza();
</script>"""

MTINDO = """
:root{--rangi:#0f7b4f;--maandishi:#1c2024;--hafifu:#5b6570;--mpaka:#dde2e7;--usuli:#f7f8fa;
--kadi:#fff;--msimbo:#f1f4f6}
@media (prefers-color-scheme:dark){:root{--rangi:#4cc38a;--maandishi:#e6e9ec;--hafifu:#9aa4ae;
--mpaka:#2c333a;--usuli:#14181c;--kadi:#1b2126;--msimbo:#10151a}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
color:var(--maandishi);background:var(--usuli)}
a{color:var(--rangi)}
.juu{background:var(--kadi);border-bottom:1px solid var(--mpaka);position:sticky;top:0;z-index:2}
.juu>div,footer>div{max-width:1040px;margin:auto;padding:12px 20px;display:flex;
flex-wrap:wrap;gap:6px 22px;align-items:center}
.nembo{font-weight:700;font-size:21px;color:var(--rangi);text-decoration:none;margin-right:auto}
.juu nav{display:flex;flex-wrap:wrap;gap:4px 20px}
.juu nav a{color:var(--maandishi);text-decoration:none;font-size:15px}
.juu nav a:hover{color:var(--rangi)}
main{max-width:1040px;margin:auto;padding:36px 20px 64px}
main.somo{max-width:780px}
h1{font-size:clamp(30px,5vw,44px);line-height:1.15;margin:0 0 16px;letter-spacing:-.02em}
h2{font-size:26px;margin:44px 0 12px;letter-spacing:-.01em}
h3{font-size:19px;margin:26px 0 8px}
p{margin:0 0 16px}
code{font:.9em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--msimbo);
border-radius:5px;padding:2px 5px}
.msimbo{position:relative;margin:0 0 20px}
pre{margin:0;background:var(--msimbo);border:1px solid var(--mpaka);border-radius:10px;
padding:16px 18px;overflow-x:auto;font:15px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
pre code{background:none;padding:0;font:inherit}
.jaribu{position:absolute;top:8px;right:8px;font:600 13px system-ui,sans-serif;
color:var(--rangi);background:var(--kadi);border:1px solid var(--mpaka);border-radius:6px;
padding:4px 10px;cursor:pointer}
.jaribu:hover{border-color:var(--rangi)}
.shujaa{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:32px;
align-items:center;margin-bottom:40px}
.shujaa .msimbo{margin:0}
.utangulizi{font-size:19px;color:var(--hafifu)}
.kitufe{display:inline-block;background:var(--rangi);color:#fff;border:1px solid var(--rangi);
border-radius:8px;padding:10px 18px;font:600 16px system-ui,sans-serif;text-decoration:none;
cursor:pointer;margin:0 8px 8px 0}
@media (prefers-color-scheme:dark){.kitufe{color:#08130d}}
.kitufe.pili{background:transparent;color:var(--rangi)}
.kitufe:disabled{opacity:.6;cursor:default}
.safu{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.kadi{background:var(--kadi);border:1px solid var(--mpaka);border-radius:12px;padding:18px 20px}
.kadi h3{margin:0 0 6px} .kadi p{margin:0;color:var(--hafifu);font-size:16px}
.jedwali{overflow-x:auto;margin:0 0 20px;border:1px solid var(--mpaka);border-radius:10px;
background:var(--kadi)}
table{border-collapse:collapse;width:100%;font-size:16px}
th,td{text-align:left;padding:9px 14px;border-bottom:1px solid var(--mpaka);vertical-align:top}
th{font-size:14px;color:var(--hafifu)} tr:last-child td{border-bottom:0}
.masomo{columns:2 300px;padding-left:22px} .masomo li{margin:0 0 8px;break-inside:avoid}
.masomo-nav{display:flex;justify-content:space-between;gap:16px;margin-top:40px;
padding-top:18px;border-top:1px solid var(--mpaka)} .masomo-nav .mbele{margin-left:auto}
.uwanja label{display:block;font-weight:600;font-size:15px;margin:0 0 6px}
textarea{width:100%;min-height:260px;font:15px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
padding:14px;border:1px solid var(--mpaka);border-radius:10px;background:var(--kadi);
color:var(--maandishi);resize:vertical;tab-size:4;margin-bottom:12px}
textarea:focus{outline:2px solid var(--rangi);outline-offset:1px}
#matokeo{min-height:120px;white-space:pre-wrap;word-break:break-word}
footer{border-top:1px solid var(--mpaka);color:var(--hafifu);font-size:14px}
:root{--r-k:#a626a4;--r-b:#0b6fb8;--r-e:#b3400b;--r-s:#3a7a22;--r-n:#986801;--r-c:#7a828b;
--r-f:#1f5fd0;--r-t:#b3400b;--r-w:#1f5fd0;--r-v:#a626a4}
@media (prefers-color-scheme:dark){:root{--r-k:#d291e4;--r-b:#6cb6ff;--r-e:#f69d50;--r-s:#8ddb8c;
--r-n:#e5c07b;--r-c:#768390;--r-f:#82aaff;--r-t:#f69d50;--r-w:#82aaff;--r-v:#d291e4}}
.r-k{color:var(--r-k)}.r-b{color:var(--r-b)}.r-e{color:var(--r-e)}.r-s{color:var(--r-s)}
.r-n{color:var(--r-n)}.r-c{color:var(--r-c);font-style:italic}.r-f{color:var(--r-f);font-weight:600}
.r-t{color:var(--r-t)}.r-w{color:var(--r-w)}.r-v{color:var(--r-v);font-style:italic}
.mifano{grid-template-columns:repeat(auto-fit,minmax(290px,1fr))}
.mfano p{margin:0 0 10px}.mfano .msimbo pre,.neno .msimbo pre{padding-top:40px}.mfano .msimbo{margin:0}.kadi .msimbo{margin:8px 0 0}
a.kadi.kiungo{text-decoration:none;color:inherit;display:block}
a.kadi.kiungo:hover{border-color:var(--rangi)}a.kadi.kiungo h3{color:var(--rangi)}
.neno{margin:0 0 28px;padding-top:8px;scroll-margin-top:70px}
.neno h3{margin:0 0 6px;font-size:20px}.neno h3 code{font-size:1em;padding:3px 8px}
.nanga{margin-left:8px;color:var(--hafifu);text-decoration:none;font-weight:400;opacity:0}
.neno:hover .nanga,.nanga:focus{opacity:1}
tr[id],h2[id],h3[id]{scroll-margin-top:70px}
tr:target,.neno:target{background:color-mix(in srgb,var(--rangi) 10%,transparent)}
.chipu{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 20px}
.chipu a{text-decoration:none}.chipu code{display:block;padding:3px 9px;border:1px solid var(--mpaka);
background:var(--kadi);color:var(--rangi)}.chipu a:hover code{border-color:var(--rangi)}
.njia-ya-ukurasa{font-size:14px;color:var(--hafifu);margin:0 0 10px}
.hatua{padding-left:24px}.hatua li{margin:0 0 12px}.hatua .msimbo{margin:8px 0 0}
.ukoo,.ukoo ul{list-style:none;margin:0;padding-left:20px;border-left:1px solid var(--mpaka)}
.ukoo{padding-left:0;border-left:0;margin:0 0 20px;font-size:15px}.ukoo li{margin:3px 0}
.ukoo a{text-decoration:none}
.muhtasari{margin:0 0 16px;border:1px solid var(--mpaka);border-radius:10px;background:var(--kadi);
border-collapse:separate;border-spacing:0}.muhtasari td:first-child{white-space:nowrap}
.tafuta{margin:0 0 28px}.tafuta label{display:block;font-weight:600;font-size:15px;margin:0 0 6px}
.tafuta input{width:100%;font:17px system-ui,sans-serif;padding:12px 14px;border:1px solid var(--mpaka);
border-radius:10px;background:var(--kadi);color:var(--maandishi)}
.tafuta input:focus{outline:2px solid var(--rangi);outline-offset:1px}
#majibu{list-style:none;margin:8px 0 0;padding:0}
#majibu li a{display:grid;grid-template-columns:minmax(0,auto) auto;gap:2px 10px;align-items:baseline;
justify-content:start;justify-items:start;padding:8px 12px;border-bottom:1px solid var(--mpaka);text-decoration:none;color:inherit}
#majibu li a:hover{background:var(--kadi)}#majibu .kundi{font-size:13px;color:var(--hafifu)}
#majibu .elezo{grid-column:1/-1;font-size:15px;color:var(--hafifu)}#majibu .tupu{padding:8px 12px;color:var(--hafifu)}
"""


def kifurushi():
    """Funga msimbo wa Chatu kwenye zipu, kwa ajili ya ukurasa wa Jaribu."""
    with zipfile.ZipFile(os.path.join(HATI, "chatu.zip"), "w", zipfile.ZIP_DEFLATED) as zipu:
        for saraka, _, faili_zote in sorted(os.walk(os.path.join(MZIZI, "chatu"))):
            if "__pycache__" in saraka or os.sep + "tovuti" in saraka[len(MZIZI):]:
                continue
            for jina in sorted(faili_zote):
                if jina.endswith((".py", ".md")):
                    njia = os.path.join(saraka, jina)
                    zipu.write(njia, os.path.relpath(njia, MZIZI))


def kuu():
    os.makedirs(HATI, exist_ok=True)
    with open(os.path.join(HATI, "mtindo.css"), "w", encoding="utf-8") as faili:
        faili.write(MTINDO.lstrip())
    open(os.path.join(HATI, ".nojekyll"), "w").close()
    nyumbani(masomo())
    kamusi_html()
    andika("jaribu.html", "Jaribu · Chatu", JARIBU, HATI_YA_UWANJA, "somo")
    andika("sakinisha.html", "Kusakinisha · Chatu", SAKINISHA, darasa="somo")
    andika("kihariri.html", "Chatu kwenye VS Code · Chatu", KIHARIRI, HATI_YA_JARIBU, "somo")
    for jina, kichwa, mwili in (
            ("maneno.html", "Maneno ya lugha", marejeo.maneno_html()),
            ("vijengwa.html", "Vijengwa", marejeo.vijengwa_html()),
            ("makosa.html", "Makosa", marejeo.makosa_html()),
            ("aina.html", "Aina na njia zake", marejeo.aina_html()),
            ("moduli.html", "Moduli", marejeo.moduli_html(andika)),
            ("tovuti-marejeo.html", "Marejeo ya tovuti", marejeo.tovuti_html()),
            ("amri.html", "Amri", marejeo.amri_html())):
        njia = '<p class="njia-ya-ukurasa"><a href="marejeo.html">Marejeo</a></p>'
        andika(jina, f"{kichwa} · Chatu", njia + mwili, HATI_YA_JARIBU, "somo")
    andika("marejeo.html", "Marejeo · Chatu", marejeo.marejeo_html(), marejeo.HATI_YA_TAFUTA)
    with open(os.path.join(HATI, "faharasa.json"), "w", encoding="utf-8") as faili:
        faili.write(marejeo.faharasa_json())
    for jina in ("sakinisha.sh", "sakinisha.ps1"):
        shutil.copyfile(os.path.join(MZIZI, jina), os.path.join(HATI, jina))
    kifurushi()
    print(f"Tovuti ya maelezo imejengwa: {HATI}")


if __name__ == "__main__":
    kuu()
