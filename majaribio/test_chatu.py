"""Majaribio ya Chatu. Endesha: python3.13 -m unittest discover majaribio"""

import builtins
import glob
import io
import keyword
import os
import subprocess
import sys
import unittest

MZIZI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MZIZI)

from chatu import kamusi  # noqa: E402
from chatu.makosa import eleza_kosa  # noqa: E402
from chatu.mtafsiri import andaa  # noqa: E402
from chatu.vijengwa import VIJENGWA_VYA_CHATU, onyesha  # noqa: E402


def endesha(*hoja, ingizo=None):
    return subprocess.run(
        [sys.executable, "-m", "chatu", *hoja],
        cwd=MZIZI, input=ingizo, capture_output=True, text=True,
    )


def tekeleza(msimbo):
    """Endesha msimbo wa Chatu; rudisha kilichoandikwa."""
    matokeo = io.StringIO()
    eneo = {"__builtins__": VIJENGWA_VYA_CHATU, "__name__": "jaribio", "_matokeo": matokeo}
    kichwa = "fafanua andika(*v, **h):\n    __builtins__['andika'](*v, faili=_matokeo, **h)\n"
    exec(andaa(kichwa + msimbo, "<jaribio>"), eneo)
    return matokeo.getvalue()


def kosa_la(msimbo):
    try:
        exec(andaa(msimbo, "<jaribio>"), {"__builtins__": VIJENGWA_VYA_CHATU})
    except BaseException as kosa:
        return eleza_kosa(kosa)
    raise AssertionError("hakuna kosa lililotokea")


def _za_umma(kitu):
    return {jina for jina in dir(kitu) if not jina.startswith("_")}


def _zilizotafsiriwa(darasa):
    majina = set()
    for mzazi in darasa.__mro__:
        jedwali = kamusi.MADARASA.get(f"{mzazi.__module__}.{mzazi.__qualname__}", {})
        majina.update(jedwali.values())
    return majina


class KamusiImekamilika(unittest.TestCase):
    """Kila sehemu ya lugha ya msingi ina jina la Kiswahili."""

    def test_maneno_yote_ya_lugha(self):
        self.assertEqual(set(keyword.kwlist) - set(kamusi.MANENO_MSINGI.values()), set())

    def test_vijengwa_vyote(self):
        vilivyopo = {id(getattr(builtins, p)) for p in kamusi.VIJENGWA.values()
                     if hasattr(builtins, p)}
        vinavyokosekana = [
            jina for jina in _za_umma(builtins)
            if jina not in ("True", "False", "None")
            and id(getattr(builtins, jina)) not in vilivyopo
        ]
        self.assertEqual(vinavyokosekana, [])

    def test_njia_zote_za_aina_za_msingi(self):
        aina = (str, list, dict, set, frozenset, tuple, int, bool, float, complex, bytes,
                bytearray, range, slice, memoryview, property,
                io.TextIOWrapper, io.BufferedReader)
        for darasa in aina:
            zinazokosekana = _za_umma(darasa) - _zilizotafsiriwa(darasa)
            self.assertEqual(zinazokosekana, set(), darasa.__name__)

    def test_sifa_zote_za_makosa(self):
        zinazokosekana = set()
        for jina in _za_umma(builtins):
            kitu = getattr(builtins, jina)
            if isinstance(kitu, type) and issubclass(kitu, BaseException):
                zinazokosekana |= _za_umma(kitu) - _zilizotafsiriwa(kitu)
        self.assertEqual(zinazokosekana - {"print_file_and_line"}, set())

    def test_hakuna_neno_lililorudiwa(self):
        for jina, jedwali in [("maalum", kamusi.MAJINA_MAALUM), ("vijengwa", kamusi.VIJENGWA),
                              *kamusi.MADARASA.items(), *kamusi.MAJINA.items()]:
            self.assertEqual(len(set(jedwali.values())), len(jedwali), jina)
        for neno in {**kamusi.MANENO_MSINGI, **kamusi.VIJENGWA}:
            self.assertTrue(neno.isidentifier() and not keyword.iskeyword(neno), neno)
        self.assertFalse(set(kamusi.MANENO_MSINGI) & set(kamusi.VIJENGWA))


class MajinaYaMtumiaji(unittest.TestCase):
    """Majina ya mtumiaji hayabadilishwi, hata yakifanana na maneno ya kamusi."""

    def test_vigeu_vyenye_majina_ya_vijengwa(self):
        self.assertEqual(tekeleza("jumla = 2\nhali = 'nzuri'\nandika(jumla, hali)\n"),
                         "2 nzuri\n")

    def test_sifa_za_darasa_la_mtumiaji(self):
        msimbo = (
            "darasa Bidhaa:\n"
            "    fafanua __anzisha__(binafsi):\n"
            "        binafsi.gawa = 'yangu'\n"
            "        binafsi.jina = 'mkate'\n"
            "b = Bidhaa()\n"
            "andika(b.gawa, b.jina, vigeu(b))\n"
        )
        self.assertEqual(tekeleza(msimbo), "yangu mkate {'gawa': 'yangu', 'jina': 'mkate'}\n")

    def test_hoja_za_kazi_ya_mtumiaji(self):
        msimbo = "fafanua f(ufunguo, kinyume=1):\n    rudisha ufunguo + kinyume\nandika(f(ufunguo=1, kinyume=2))\n"
        self.assertEqual(tekeleza(msimbo), "3\n")


class Lugha(unittest.TestCase):
    def test_njia_hutafsiriwa_kwa_aina(self):
        msimbo = (
            "x = [3, 1, 2]\nx.ongeza(9)\nx.panga(kinyume=Kweli)\n"
            "andika(x, 'a,b,c'.gawa(',', idadi_ya_juu=1), {'a': 1}.pata('z', 0))\n"
        )
        self.assertEqual(tekeleza(msimbo), "[9, 3, 2, 1] ['a', 'b,c'] 0\n")

    def test_kuweka_na_kufuta_sifa(self):
        msimbo = (
            "darasa KosaLangu(Kosa):\n    pita\n"
            "k = KosaLangu('a')\nk.hoja = ('b',)\nandika(k.args, k.hoja)\n"
        )
        self.assertEqual(tekeleza(msimbo), "('b',) ('b',)\n")

    def test_kubadilisha_njia_ya_mzazi(self):
        msimbo = (
            "darasa Mara2(orodha):\n"
            "    fafanua ongeza(binafsi, kitu):\n"
            "        mzazi().ongeza(kitu * 2)\n"
            "y = Mara2()\ny.ongeza(5)\ny.append(1)\nandika(y)\n"
        )
        self.assertEqual(tekeleza(msimbo), "[10, 2]\n")

    def test_sifa_kwa_jina(self):
        msimbo = "andika(pata_sifa('x', 'herufi_kubwa')(), ina_sifa([], 'ongeza'), ina_sifa([], 'haipo'))\n"
        self.assertEqual(tekeleza(msimbo), "X Kweli Uongo\n")

    def test_moduli(self):
        msimbo = (
            "leta hisabati\nkutoka hisabati leta kipeuo, pai iwe p\n"
            "andika(hisabati.kipeuo(144), kipeuo(9), p == hisabati.pai, hisabati)\n"
        )
        self.assertEqual(tekeleza(msimbo), "12.0 3.0 Kweli <moduli 'hisabati'>\n")

    def test_linganisha(self):
        msimbo = "linganisha 4:\n    hali 4:\n        andika('nne')\n    hali _:\n        andika('la')\n"
        self.assertEqual(tekeleza(msimbo), "nne\n")

    def test_tathmini_na_tekeleza(self):
        self.assertEqual(tekeleza("x = [1, 2]\ntekeleza('y = urefu(x)')\nandika(tathmini('y + 1'))\n"), "3\n")


class Maonyesho(unittest.TestCase):
    def test_thamani_kwa_kiswahili(self):
        self.assertEqual(onyesha([True, None, (False,)]), "[Kweli, Hakuna, (Uongo,)]")
        self.assertEqual(onyesha({"a": True}), "{'a': Kweli}")
        self.assertEqual(onyesha(set()), "seti()")
        self.assertEqual(onyesha(list), "<darasa 'orodha'>")
        self.assertEqual(onyesha([].append), "<njia ongeza ya orodha>")

    def test_maandishi_ya_f_na_maandishi(self):
        msimbo = "andika(f'{Kweli} {Hakuna} {[Uongo]!r} {2.5:.1f}', maandishi(Kweli), maandishi(7))\n"
        self.assertEqual(tekeleza(msimbo), "Kweli Hakuna [Uongo] 2.5 Kweli 7\n")

    def test_ujumbe_wa_kosa_lililokamatwa(self):
        msimbo = "jaribu:\n    1 / 0\nisipokuwa KosaLaKugawaKwaSifuri iwe k:\n    andika(k, wakilisha(k))\n"
        self.assertEqual(tekeleza(msimbo),
                         "kugawa kwa sifuri KosaLaKugawaKwaSifuri('kugawa kwa sifuri')\n")


class Makosa(unittest.TestCase):
    def test_jina_na_pendekezo(self):
        kosa = kosa_la('andikaa("x")\n')
        self.assertIn("KosaLaJina: jina 'andikaa' halijafafanuliwa", kosa)
        self.assertIn("Je, ulimaanisha 'andika'?", kosa)

    def test_kugawa_kwa_sifuri(self):
        kosa = kosa_la("x = 1\ny = x / 0\n")
        self.assertIn("mstari 2", kosa)
        self.assertIn("y = x / 0", kosa)
        self.assertIn("KosaLaKugawaKwaSifuri: kugawa kwa sifuri", kosa)

    def test_sintaksia(self):
        kosa = kosa_la("kama 3 > 2\n    andika(1)\n")
        self.assertIn("kama 3 > 2\n              ^", kosa)
        self.assertIn("KosaLaSintaksia: ilitarajiwa ':'", kosa)
        self.assertNotIn("ast.py", kosa)

    def test_sifa(self):
        kosa = kosa_la("'abc'.herufi_kubwaa()\n")
        self.assertIn("kitu cha aina 'maandishi' hakina sifa 'herufi_kubwaa'", kosa)
        self.assertIn("Je, ulimaanisha 'herufi_kubwa'?", kosa)

    def test_hakuna_fremu_za_ndani_ya_chatu(self):
        kosa = kosa_la("x = []\nx.ongeza(1, 2)\n")
        self.assertNotIn("injini.py", kosa)
        self.assertIn("x.ongeza(1, 2)", kosa)


class Amri(unittest.TestCase):
    def test_mifano_inaendeshwa(self):
        for njia in glob.glob(os.path.join(MZIZI, "mifano", "*.sw")):
            matokeo = endesha("endesha", njia)
            self.assertEqual((matokeo.returncode, matokeo.stderr), (0, ""), njia)

    def test_salamu(self):
        matokeo = endesha("endesha", "mifano/salamu.sw")
        self.assertEqual(
            matokeo.stdout,
            "Habari, Asha!\nHabari, Juma!\nHabari, mgeni!\n"
            "Je, 5 ni kubwa kuliko 3? Kweli\n",
        )

    def test_kuleta_moduli_ya_chatu(self):
        matokeo = endesha("mifano/kuleta.sw")
        self.assertEqual(matokeo.stdout, "Eneo la duara: 78.54\nMzingo: 31.42\n")

    def test_kosa_hurudisha_namba_moja(self):
        matokeo = endesha("tekeleza", "andika(1/0)")
        self.assertEqual(matokeo.returncode, 1)
        self.assertIn("KosaLaKugawaKwaSifuri", matokeo.stderr)

    def test_onyesha(self):
        self.assertIn("Chatu", endesha("onyesha", "toleo").stdout)
        self.assertIn("fafanua", endesha("onyesha", "maneno").stdout)
        self.assertEqual(endesha("haipo").returncode, 2)

    def test_dirisha_la_maingiliano(self):
        matokeo = endesha(ingizo="x = [1]\nx.ongeza(2)\nx\nurefu(x) > 1\ntoka()\n")
        self.assertIn("[1, 2]", matokeo.stdout)
        self.assertIn("Kweli", matokeo.stdout)
        self.assertIn("Kwaheri!", matokeo.stdout)


if __name__ == "__main__":
    unittest.main()
