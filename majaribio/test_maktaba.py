"""Majaribio ya kamusi za maktaba: kila neno linaelekeza kwenye jina lililopo."""

import importlib
import os
import sys
import unittest

MZIZI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MZIZI)

from chatu import kamusi  # noqa: E402
from test_chatu import tekeleza  # noqa: E402

MANENO_YA_LUGHA = set(kamusi.MANENO_MSINGI)


def _tafuta(ufunguo):
    """Tafuta moduli au darasa lenye jina `ufunguo`; Hakuna kama halipo hapa."""
    sehemu = ufunguo.split(".")
    for i in range(len(sehemu), 0, -1):
        try:
            kitu = importlib.import_module(".".join(sehemu[:i]))
        except ImportError:
            continue
        try:
            for jina in sehemu[i:]:
                kitu = getattr(kitu, jina)
        except AttributeError:
            return None
        return kitu
    return None


class KamusiZaMaktaba(unittest.TestCase):
    def _kagua(self, majedwali, aina):
        for ufunguo, jedwali in majedwali.items():
            if ufunguo.split(".")[0] in ("builtins", "_io", "django"):
                continue
            kitu = _tafuta(ufunguo)
            for chatu, python in jedwali.items():
                with self.subTest(aina=aina, ufunguo=ufunguo, neno=chatu):
                    self.assertNotIn(chatu, MANENO_YA_LUGHA, "ni neno la lugha")
                    self.assertTrue(chatu.isidentifier())
                    if kitu is not None and (ufunguo, python) not in kamusi.HIARI:
                        self.assertTrue(hasattr(kitu, python), f"{ufunguo} haina {python}")
            with self.subTest(aina=aina, ufunguo=ufunguo):
                self.assertEqual(len(set(jedwali.values())), len(jedwali),
                                 "jina moja la Python lina maneno mawili")

    def test_majina_ya_moduli(self):
        self._kagua(kamusi.MAJINA, "moduli")

    def test_sifa_za_madarasa(self):
        self._kagua(kamusi.MADARASA, "darasa")

    def test_hoja_si_maneno_ya_lugha(self):
        for ufunguo, jedwali in kamusi.HOJA.items():
            for chatu in jedwali:
                self.assertNotIn(chatu, MANENO_YA_LUGHA, f"{ufunguo}: {chatu}")

    def test_moduli_zote_zinapatikana(self):
        for chatu, python in kamusi.MODULI.items():
            if python.split(".")[0] == "django":
                continue
            with self.subTest(moduli=chatu):
                self.assertIsNotNone(_tafuta(python))
                self.assertNotIn(chatu, MANENO_YA_LUGHA)


class MaktabaInafanyaKazi(unittest.TestCase):
    def test_hisabati_na_takwimu(self):
        self.assertEqual(tekeleza(
            "leta hisabati, takwimu\n"
            "andika(hisabati.kipeuo(16), hisabati.dari(2.1), takwimu.wastani([1, 2, 3]))\n"
        ), "4.0 3 2\n")

    def test_tarehe(self):
        self.assertEqual(tekeleza(
            "kutoka tarehe leta Tarehe, Kipindi, jina_la_siku, jina_la_mwezi\n"
            "t = Tarehe(mwaka=2026, mwezi=12, siku=20) + Kipindi(siku=1, saa=24)\n"
            "andika(t.siku, t.umbo_la_iso(), jina_la_siku(t), jina_la_mwezi(t))\n"
            "leta tarehe\n"
            "andika(tarehe.jina_la_mwezi(1), tarehe.TareheNaSaa(2026, 1, 2, 3).saa)\n"
        ), "22 2026-12-22 Jumanne Desemba\nJanuari 3\n")

    def test_json(self):
        self.assertEqual(tekeleza(
            "leta json\n"
            "m = json.kuwa_maandishi({'b': Kweli, 'a': Hakuna}, panga_funguo=Kweli)\n"
            "andika(m)\nandika(json.soma_maandishi(m))\n"
            "jaribu:\n    json.soma_maandishi('{')\n"
            "isipokuwa json.KosaLaJSON iwe kosa:\n    andika(aina(kosa), kosa.mstari)\n"
        ), '{"a": null, "b": true}\n{\'a\': Hakuna, \'b\': Kweli}\n<darasa \'KosaLaJSON\'> 1\n')

    def test_njia_na_mfumo(self):
        self.assertEqual(tekeleza(
            "kutoka njia leta Njia\nleta mfumo, faili_za_muda\n"
            "pamoja faili_za_muda.SarakaYaMuda() iwe saraka:\n"
            "    f = Njia(saraka) / 'a' / 'b.txt'\n"
            "    f.mzazi.unda_saraka(na_wazazi=Kweli, ikiwepo_sawa=Kweli)\n"
            "    f.andika_maandishi('habari')\n"
            "    andika(f.ipo(), f.jina, f.kiendelezi, f.soma_maandishi())\n"
            "    andika(mfumo.njia.ni_faili(mfumo.njia.unga(saraka, 'a', 'b.txt')))\n"
            "    andika(mfumo.orodhesha_saraka(saraka), panga(p.jina kwa p katika Njia(saraka).tafuta_kwa_kina('*')))\n"
        ), "Kweli b.txt .txt habari\nKweli\n['a'] ['a', 'b.txt']\n")

    def test_mikusanyiko_ruwaza_na_marudio(self):
        self.assertEqual(tekeleza(
            "kutoka mikusanyiko leta Kihesabu, Foleni\nleta ruwaza, marudio\n"
            "andika(Kihesabu('ndizi').za_kawaida_zaidi(1))\n"
            "f = Foleni([1, 2], urefu_wa_juu=3)\nf.ongeza_kushoto(0)\nandika(orodha(f))\n"
            "l = ruwaza.tafuta(r'(\\d+)', 'bei 250')\nandika(l.kundi(1), l.mwanzo())\n"
            "andika(ruwaza.badilisha(r'a', 'o', 'baba', idadi=1))\n"
            "andika(orodha(marudio.michanganyiko('abc', 2))[0])\n"
        ), "[('i', 2)]\n[0, 1, 2]\n250 4\nboba\n('a', 'b')\n")

    def test_msaada_hauonyeshi_kiingereza(self):
        matokeo = tekeleza(
            "leta hisabati\nkutoka njia leta Njia\n"
            "andika(orodhesha(hisabati))\nandika(orodhesha(Njia('.')))\n")
        for neno in ("sqrt", "exists", "is_file", "read_text", "floor"):
            self.assertNotIn(f"'{neno}'", matokeo)
        self.assertIn("'kipeuo'", matokeo)
        self.assertIn("'soma_maandishi'", matokeo)


if __name__ == "__main__":
    unittest.main()
