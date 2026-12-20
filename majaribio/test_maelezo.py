"""Kila neno la Chatu lazima liwe na maelezo ya Kiswahili."""

import unittest

from chatu import kamusi, maelezo
from chatu.kamusi import maktaba, msingi, tovuti


def _yanayokosekana(pakiti, maelezo_ya_pakiti):
    kasoro = []
    for chatu in pakiti.MODULI:
        if chatu not in maelezo_ya_pakiti.MODULI:
            kasoro.append(f"MODULI {chatu}")
    for jina_la_jedwali in ("MAJINA", "MADARASA"):
        jedwali = getattr(pakiti, jina_la_jedwali)
        maelezo_yake = getattr(maelezo_ya_pakiti, jina_la_jedwali)
        for ufunguo, maneno in jedwali.items():
            yaliyopo = maelezo_yake.get(ufunguo, {})
            for neno in maneno:
                if not yaliyopo.get(neno):
                    kasoro.append(f'{jina_la_jedwali}["{ufunguo}"] {neno}')
            for neno in yaliyopo:
                if neno not in maneno:
                    kasoro.append(f'{jina_la_jedwali}["{ufunguo}"] {neno} (halimo kwenye kamusi)')
    return kasoro


class Maelezo(unittest.TestCase):
    def test_maneno_ya_lugha(self):
        maneno = {**kamusi.MANENO_MSINGI, **kamusi.MANENO_YA_MUKTADHA}
        self.assertEqual(sorted(set(maneno) ^ set(maelezo.MANENO)), [])
        for neno, elezo in maelezo.MANENO.items():
            self.assertTrue(elezo.maelezo and elezo.mfano, neno)

    def test_vijengwa(self):
        self.assertEqual(sorted(set(msingi.VIJENGWA) ^ set(maelezo.VIJENGWA)), [])
        for neno, elezo in maelezo.VIJENGWA.items():
            self.assertTrue(elezo.maelezo, neno)

    def test_makosa(self):
        self.assertEqual(sorted(set(msingi.MAKOSA) ^ set(maelezo.MAKOSA)), [])
        for neno, elezo in maelezo.MAKOSA.items():
            self.assertTrue(elezo.maelezo, neno)

    def test_njia_za_aina_za_msingi(self):
        kasoro = []
        for ufunguo, maneno in msingi.MADARASA.items():
            for neno in maneno:
                if not maelezo.NJIA.get(ufunguo, {}).get(neno):
                    kasoro.append(f"{ufunguo} {neno}")
        self.assertEqual(kasoro, [])
        self.assertEqual(sorted(set(kamusi.MAJINA_MAALUM) - set(maelezo.MAJINA_MAALUM)), [])

    def test_maktaba(self):
        self.assertEqual(_yanayokosekana(maktaba, maelezo.maktaba), [])

    def test_tovuti(self):
        self.assertEqual(_yanayokosekana(tovuti, maelezo.tovuti), [])
        for jedwali in ("VITAMBULISHO", "VICHUJIO", "VIAMBISHI"):
            self.assertEqual(
                sorted(set(getattr(tovuti, jedwali)) ^ set(getattr(maelezo.tovuti, jedwali))), [],
                jedwali)

    def test_mifano_inaendeshwa(self):
        import contextlib
        import io
        import os
        import tempfile

        from chatu.mtafsiri import andaa
        from chatu.vijengwa import vijengwa_vya_chatu

        hapa = os.getcwd()
        for kundi in (maelezo.MANENO, maelezo.VIJENGWA, maelezo.MAKOSA):
            for neno, elezo in kundi.items():
                if not elezo.mfano or "ingiza(" in elezo.mfano or "# haiendeshwi" in elezo.mfano:
                    continue
                with self.subTest(neno=neno), tempfile.TemporaryDirectory() as saraka:
                    os.chdir(saraka)
                    try:
                        eneo = {"__name__": "__main__", "__builtins__": vijengwa_vya_chatu()}
                        with contextlib.redirect_stdout(io.StringIO()):
                            exec(andaa(elezo.mfano + "\n", "<mfano>"), eneo)
                    finally:
                        os.chdir(hapa)


class Msaada(unittest.TestCase):
    def test_eleza_neno(self):
        from chatu.msaada import eleza_neno

        self.assertIn("Kitanzi kinachopitia", eleza_neno("kwa"))
        self.assertIn("orodha.ongeza", eleza_neno("orodha.ongeza"))
        self.assertIn("hisabati.kipeuo", eleza_neno("kipeuo"))
        self.assertIn("Je, ulimaanisha: wakati", eleza_neno("wakatii"))

    def test_msaada_wa_vitu(self):
        import math

        from chatu.msaada import eleza
        from chatu.vijengwa import vijengwa_vya_chatu

        vijengwa = vijengwa_vya_chatu()
        self.assertIn("Huonyesha vitu kwenye skrini", eleza(vijengwa["andika"]))
        self.assertIn("ongeza: Huongeza kitu kimoja", eleza(list))
        self.assertIn("Umetumia jina ambalo halijafafanuliwa", eleza(NameError))
        self.assertIn("kipeuo: Hurudisha kipeuo", eleza(math))
        self.assertIn("funguo: Hurudisha funguo zote", eleza({}))
        self.assertNotIn("append", eleza([]))

    def test_kagua_faili(self):
        import contextlib
        import io
        import json
        import os
        import tempfile

        from chatu.amri import kuu

        with tempfile.TemporaryDirectory() as saraka:
            nzuri = os.path.join(saraka, "nzuri.sw")
            mbaya = os.path.join(saraka, "mbaya.sw")
            with open(nzuri, "w", encoding="utf-8") as faili:
                faili.write('kama Kweli:\n    andika("sawa")\n')
            with open(mbaya, "w", encoding="utf-8") as faili:
                faili.write('kama Kweli\n    andika("sawa")\n')
            matokeo = io.StringIO()
            with contextlib.redirect_stdout(matokeo):
                self.assertEqual(kuu(["kagua", nzuri, "--mashine"]), 0)
                self.assertEqual(kuu(["kagua", mbaya, "--mashine"]), 1)
            mistari = matokeo.getvalue().splitlines()
            self.assertEqual(json.loads(mistari[0]), [])
            kosa = json.loads(mistari[1])[0]
            self.assertEqual(kosa["mstari"], 1)
            self.assertIn("KosaLaSintaksia", kosa["ujumbe"])


class Kihariri(unittest.TestCase):
    def test_sarufi_inalingana_na_kamusi(self):
        import json
        import os
        import sys

        mzizi = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sys.path.insert(0, os.path.join(mzizi, "zana"))
        import jenga_kihariri

        for jina, kazi in (("chatu.tmLanguage.json", jenga_kihariri.sarufi),
                           ("violezo.injection.json", jenga_kihariri.sarufi_ya_violezo)):
            njia = os.path.join(mzizi, "kihariri", "vscode", "syntaxes", jina)
            with open(njia, encoding="utf-8") as faili:
                self.assertEqual(json.load(faili), json.loads(json.dumps(kazi())),
                                 "endesha: python3.13 zana/jenga_kihariri.py")
        njia = os.path.join(mzizi, "kihariri", "vscode", "data", "maelezo.json")
        with open(njia, encoding="utf-8") as faili:
            self.assertEqual(json.load(faili), json.loads(json.dumps(jenga_kihariri.data_ya_maelezo())))


if __name__ == "__main__":
    unittest.main()
