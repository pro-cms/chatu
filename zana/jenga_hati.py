"""Hujenga tovuti ya maelezo ya Chatu ndani ya saraka `docs/`.

Endesha: python3.13 zana/jenga_hati.py
"""

import html
import os
import re
import sys
import zipfile

MZIZI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MZIZI)

from chatu import __version__ as TOLEO  # noqa: E402
from chatu import kamusi  # noqa: E402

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
<nav><a href="index.html#masomo">Masomo</a><a href="jaribu.html">Jaribu</a><a href="kamusi.html">Kamusi</a><a href="{hazina}">GitHub</a></nav>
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
            matokeo.append(f'<div class="msimbo">{kitufe}<pre><code>'
                           f"{html.escape(maandishi)}</code></pre></div>")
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


MFANO = '''fafanua salamu(jina):
    kama jina == "":
        rudisha "Habari, mgeni!"
    vinginevyo:
        rudisha f"Habari, {jina}!"

kwa jina katika ["Asha", "Juma", ""]:
    andika(salamu(jina))'''


def nyumbani(orodha_ya_masomo):
    masomo_html = "".join(
        f'<li><a href="{lengo}">{html.escape(kichwa)}</a></li>'
        for lengo, kichwa in orodha_ya_masomo)
    mwili = f"""
<section class="shujaa">
<div>
<h1>Andika programu kwa Kiswahili</h1>
<p class="utangulizi">Chatu ni lugha kamili ya programu ambayo maneno yake yote ni ya Kiswahili: maagizo, makosa, moduli na hata zana za kutengeneza tovuti. Huhitaji kujua Kiingereza ili kuanza.</p>
<p><a class="kitufe" href="jaribu.html">Jaribu sasa kwenye kivinjari</a> <a class="kitufe pili" href="somo-01.html">Anza somo la kwanza</a></p>
</div>
<div class="msimbo"><button class="jaribu" type="button" data-msimbo="{html.escape(MFANO)}">Jaribu</button><pre><code>{html.escape(MFANO)}</code></pre></div>
</section>

<section class="safu">
<div class="kadi"><h3>Lugha nzima kwa Kiswahili</h3><p>Maneno yote ya lugha, vijengwa, makosa na njia za maandishi, orodha, kamusi na faili yana majina ya Kiswahili.</p></div>
<div class="kadi"><h3>Makosa yanayoeleweka</h3><p>Kosa likitokea, Chatu hukuambia kwa Kiswahili nini kimeharibika na kwenye mstari upi, na hupendekeza jina sahihi.</p></div>
<div class="kadi"><h3>Tovuti bila HTML</h3><p>Tengeneza kurasa, fomu, hifadhidata na ukurasa wa usimamizi kwa amri chache: <code>chatu anzisha tovuti duka</code>.</p></div>
</section>

<h2 id="kusakinisha">Kusakinisha</h2>
<p>Unahitaji Python 3.12 au mpya zaidi kwenye kompyuta yako. Kisha endesha:</p>
<div class="msimbo"><pre><code>pip install "chatu[tovuti] @ git+{HAZINA}"</code></pre></div>
<p>Baada ya hapo amri ya <code>chatu</code> inapatikana:</p>
<div class="msimbo"><pre><code>chatu                          fungua dirisha la maingiliano
chatu endesha programu.sw      endesha programu
chatu onyesha masomo           orodhesha masomo
chatu anzisha tovuti duka      anzisha tovuti mpya
chatu onyesha msaada           onyesha amri zote</code></pre></div>
<p>Hutaki kusakinisha chochote? <a href="jaribu.html">Jaribu Chatu ndani ya kivinjari</a>, hata kwenye simu.</p>

<h2 id="masomo">Masomo</h2>
<p>Masomo kumi na moja, kuanzia programu ya kwanza hadi tovuti yenye hifadhidata. Kila mfano una kitufe cha <strong>Jaribu</strong>.</p>
<ol class="masomo">{masomo_html}</ol>

<h2>Chatu inavyofanya kazi</h2>
<p>Chatu imejengwa juu ya injini ya Python, kwa hiyo ina kasi na uimara wake. Majina unayoyatunga wewe hayabadilishwi kamwe; Chatu hutafsiri tu majina ya lugha na ya maktaba, kwa kuangalia aina halisi ya kila kitu wakati programu inaendeshwa. Maneno yote yako kwenye <a href="kamusi.html">kamusi</a>, na unaweza kupendekeza neno bora kupitia <a href="{HAZINA}/issues">GitHub</a>.</p>
"""
    andika("index.html", "Chatu · Lugha ya programu kwa Kiswahili", mwili, HATI_YA_JARIBU)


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
    kifurushi()
    print(f"Tovuti ya maelezo imejengwa: {HATI}")


if __name__ == "__main__":
    kuu()
