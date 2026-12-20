"""Majaribio ya tovuti. Yanahitaji Django; bila hiyo yanarukwa."""

import os
import subprocess
import sys
import tempfile
import textwrap
import unittest

MZIZI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MZIZI)

try:
    import django  # noqa: F401
except ImportError:
    django = None

MITAZAMO_YA_ZIADA = '''

kutoka tovuti.mkato leta onyesha, pata_au_404
kutoka tovuti.majibu leta Jibu
kutoka tovuti leta miundo

fafanua kwa_kiolezo(ombi):
    rudisha onyesha(ombi, "orodha.html", {"vitu": Kitu.vitu.panga_kwa("jina")})

fafanua kimoja(ombi, kitambulisho):
    rudisha Jibu(pata_au_404(Kitu, ufunguo_mkuu=kitambulisho).jina)

fafanua maswali(ombi):
    a = Kitu.vitu.chuja(jina__ina="CHATU").idadi()
    b = Kitu.vitu.chuja(tarehe__mwaka__kubwa_au_sawa=2020).bila(jina__inaanza_na="z").idadi()
    c = Kitu.vitu.chuja(miundo.Q(jina__ina_hasa="Chatu") | miundo.Q(kitambulisho=999)).wa_kwanza()
    d = orodha(Kitu.vitu.orodha_ya_thamani("jina", bapa=Kweli))
    jaribu:
        Kitu.vitu.pata(jina="hayupo")
    isipokuwa Kitu.KosaLaKutokuwepo iwe kosa:
        e = maandishi(kosa)
    rudisha Jibu(f"{a}|{b}|{c}|{d}|{e}")

fafanua bovu(ombi):
    rudisha 1 / 0
'''

ANWANI_ZA_ZIADA = '''
mifumo_ya_anwani += [
    njia("kiolezo/", mitazamo.kwa_kiolezo),
    njia("<namba:kitambulisho>/", mitazamo.kimoja),
    njia("maswali/", mitazamo.maswali),
    njia("bovu/", mitazamo.bovu),
]
'''

KIOLEZO = '''{% kwa kitu katika vitu %}[{{ kitanzi.namba }} {{ kitu.jina|herufi_kubwa }} \
{{ kitu.ufunguo_mkuu }}{% kama kitanzi.cha_mwisho na si kitu.maelezo %} mwisho{% mwisho_kama %}]\
{% tupu %}hakuna{% mwisho_kwa %} {% kama mtumiaji.ameingia %}ndani{% vinginevyo %}mgeni\
{% mwisho_kama %} {{ vitu|urefu }} {% anwani 'vitabu:orodha' %} {{ ombi.njia }}'''

MTEJA = '''
import sys
from chatu.tovuti import amri
assert amri._washa() is None
from django.test import Client
mteja = Client()
for anwani, data in [("/vitabu/ongeza/", {"jina": "Chatu wa msituni", "maelezo": ""}),
                     ("/vitabu/ongeza/", {"jina": "zebra", "maelezo": "mnyama"})]:
    print(mteja.post(anwani, data).status_code)
for anwani in ("/", "/vitabu/", "/vitabu/kiolezo/", "/vitabu/1/", "/vitabu/77/",
               "/vitabu/maswali/", "/vitabu/bovu/", "/haipo/", "/usimamizi/login/"):
    jibu = mteja.get(anwani)
    print("==", anwani, jibu.status_code)
    print(jibu.content.decode())
'''


@unittest.skipIf(django is None, "Django haijasakinishwa")
class TovutiInafanyaKazi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saraka = tempfile.TemporaryDirectory()
        cls.tovuti = os.path.join(cls.saraka.name, "duka")
        cls.mazingira = {**os.environ, "PYTHONPATH": MZIZI}
        cls.chatu("anzisha", "tovuti", "duka", cwd=cls.saraka.name)
        cls.chatu("anzisha", "programu", "vitabu")
        with open(os.path.join(cls.tovuti, "vitabu", "mitazamo.sw"), "a") as faili:
            faili.write(MITAZAMO_YA_ZIADA)
        with open(os.path.join(cls.tovuti, "vitabu", "anwani.sw"), "a") as faili:
            faili.write(ANWANI_ZA_ZIADA)
        with open(os.path.join(cls.tovuti, "violezo", "orodha.html"), "w") as faili:
            faili.write(KIOLEZO)
        cls.andaa = cls.chatu("andaa", "hifadhidata")
        cls.kagua = cls.chatu("kagua", "tovuti")
        matokeo = subprocess.run(
            [sys.executable, "-c", MTEJA], cwd=cls.tovuti, env=cls.mazingira,
            capture_output=True, text=True)
        cls.makosa = matokeo.stderr
        sehemu = matokeo.stdout.split("== ")
        cls.mwanzo = sehemu[0]
        cls.kurasa = {s.split(" ", 1)[0]: s for s in sehemu[1:]}

    @classmethod
    def tearDownClass(cls):
        cls.saraka.cleanup()

    @classmethod
    def chatu(cls, *hoja, cwd=None, ingizo=None):
        return subprocess.run(
            [sys.executable, "-m", "chatu", *hoja], cwd=cwd or cls.tovuti,
            env=cls.mazingira, input=ingizo, capture_output=True, text=True)

    def test_amri_zinazungumza_kiswahili(self):
        self.assertEqual(self.andaa.stdout,
                         "Mabadiliko 1 ya miundo yamehifadhiwa.\nHifadhidata iko tayari.\n")
        self.assertEqual(self.kagua.stdout, "Tovuti haina tatizo lililoonekana.\n")
        self.assertEqual(self.andaa.stderr + self.kagua.stderr, "", self.kagua.stdout)

    def test_ukurasa_wa_nyumbani_na_fomu(self):
        self.assertEqual(self.mwanzo.split(), ["302", "302"])
        self.assertIn("Karibu kwenye Duka!", self.kurasa["/"])
        self.assertIn("<td>Chatu wa msituni</td>", self.kurasa["/vitabu/"])

    def test_kiolezo_cha_kiswahili(self):
        self.assertIn("[1 CHATU WA MSITUNI 1][2 ZEBRA 2] mgeni 2 /vitabu/ /vitabu/kiolezo/",
                      self.kurasa["/vitabu/kiolezo/"])

    def test_maswali_ya_hifadhidata(self):
        self.assertIn("1|1|Chatu wa msituni|['zebra', 'Chatu wa msituni']|"
                      "hakuna Kitu anayelingana na ulichotafuta",
                      self.kurasa["/vitabu/maswali/"])
        self.assertIn("/vitabu/1/ 200\nChatu wa msituni", self.kurasa["/vitabu/1/"])

    def test_kurasa_za_makosa(self):
        self.assertIn("/vitabu/bovu/ 500", self.kurasa["/vitabu/bovu/"])
        self.assertIn("KosaLaKugawaKwaSifuri: kugawa kwa sifuri", self.kurasa["/vitabu/bovu/"])
        self.assertNotIn("site-packages", self.kurasa["/vitabu/bovu/"])
        self.assertIn("Ukurasa haupo", self.kurasa["/haipo/"])
        self.assertIn("/vitabu/77/ 404", self.kurasa["/vitabu/77/"])

    def test_usimamizi_ni_wa_kiswahili(self):
        self.assertIn("Jina la mtumiaji", self.kurasa["/usimamizi/login/"])

    def test_unda_msimamizi(self):
        matokeo = self.chatu("unda", "msimamizi",
                             ingizo="asha\n\nSiriKubwa#2026\nSiriKubwa#2026\n")
        self.assertIn("Msimamizi 'asha' ameundwa.", matokeo.stdout)
        matokeo = self.chatu("unda", "msimamizi", ingizo="asha\n\nx\nx\n")
        self.assertIn("mtumiaji 'asha' tayari yupo", matokeo.stderr)

    def test_nje_ya_tovuti(self):
        matokeo = self.chatu("endesha", "tovuti", cwd=self.saraka.name)
        self.assertEqual(matokeo.returncode, 2)
        self.assertIn("hapa si ndani ya tovuti", matokeo.stderr)


class Vipengele(unittest.TestCase):
    def test_ukurasa_bila_html(self):
        from test_chatu import tekeleza

        self.assertEqual(tekeleza(textwrap.dedent('''\
            kutoka vipengele leta Ukurasa, Kichwa, Aya, Jedwali, Fomu, Ingizo
            u = Ukurasa("Duka", menyu=[("Nyumbani", "/")])
            u.ongeza(Kichwa("Karibu <b>"), Aya("Ipo:", Kweli), Jedwali(["Jina"], [["Chatu"]]),
                     Fomu(Ingizo("jina", "Jina lako")))
            h = u.html()
            andika("<h1>Karibu &lt;b&gt;</h1>" katika h, "<p>Ipo: Kweli</p>" katika h,
                  "<td>Chatu</td>" katika h, 'name="jina"' katika h)
            ''')), "Kweli Kweli Kweli Kweli\n")


if __name__ == "__main__":
    unittest.main()
