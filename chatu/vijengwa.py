"""Vijengwa vya Chatu: majina ya Kiswahili ya vijengwa vya Python, na vile
ambavyo Chatu inaviandika upya ili vizungumze Kiswahili."""

import builtins
import sys
import types

from . import injini
from .kamusi import AINA, MODULI_KINYUME, VIJENGWA
from .mtafsiri import andaa as _andaa
from .ujumbe import tafsiri_ujumbe

_VYOMBO = (list, tuple, dict, set, frozenset)
_KAZI = (types.FunctionType, types.BuiltinFunctionType)


def _jina_la_darasa(darasa):
    if darasa.__module__ == "builtins":
        return AINA.get(darasa.__name__, darasa.__name__)
    return injini.jina_la_darasa(darasa)


def onyesha(kitu, _vilivyoonekana=frozenset()):
    """Kama `repr` ya Python, kwa Kiswahili."""
    if kitu is True:
        return "Kweli"
    if kitu is False:
        return "Uongo"
    if kitu is None:
        return "Hakuna"
    aina = type(kitu)
    if aina in _VYOMBO:
        if id(kitu) in _vilivyoonekana:
            return repr(kitu)
        vilivyoonekana = _vilivyoonekana | {id(kitu)}

        def ndani(kipengele):
            return onyesha(kipengele, vilivyoonekana)

        if aina is list:
            return "[" + ", ".join(map(ndani, kitu)) + "]"
        if aina is tuple:
            return "(" + ", ".join(map(ndani, kitu)) + ("," if len(kitu) == 1 else "") + ")"
        if aina is dict:
            return "{" + ", ".join(f"{ndani(k)}: {ndani(v)}" for k, v in kitu.items()) + "}"
        if not kitu:
            return "seti()" if aina is set else "seti_ganda()"
        yaliyomo = "{" + ", ".join(map(ndani, kitu)) + "}"
        return yaliyomo if aina is set else f"seti_ganda({yaliyomo})"
    if isinstance(kitu, type):
        return f"<darasa '{_jina_la_darasa(kitu)}'>"
    mwenyewe = getattr(kitu, "__self__", None)
    if (isinstance(kitu, (types.BuiltinFunctionType, types.MethodType))
            and mwenyewe is not None and not isinstance(mwenyewe, types.ModuleType)):
        darasa = mwenyewe if isinstance(mwenyewe, type) else type(mwenyewe)
        jina = injini.jina_la_kiswahili(mwenyewe, kitu.__name__)
        return f"<njia {jina} ya {_jina_la_darasa(darasa)}>"
    if isinstance(kitu, _KAZI):
        jina = kitu.__name__
        if getattr(kitu, "__module__", None) == "builtins":
            jina = AINA.get(jina, jina)
        return f"<kazi {jina}>"
    if aina is types.ModuleType:
        return f"<moduli '{MODULI_KINYUME.get(kitu.__name__, kitu.__name__)}'>"
    if isinstance(kitu, BaseException) and aina.__repr__ is BaseException.__repr__:
        hoja = (tafsiri_ujumbe(h) if isinstance(h, str) else h for h in kitu.args)
        return f"{_jina_la_darasa(aina)}({', '.join(map(onyesha, hoja))})"
    if aina.__repr__ is object.__repr__:
        return f"<kitu cha {_jina_la_darasa(aina)}>"
    return repr(kitu)


def _maalum(kitu):
    """Maandishi ya Kiswahili ya `kitu`, au Hakuna kama `str` ya kawaida inatosha."""
    aina = type(kitu)
    if aina is str:
        return None
    if kitu is None or aina is bool or aina in _VYOMBO:
        return onyesha(kitu)
    if isinstance(kitu, BaseException):
        if aina.__str__ is BaseException.__str__ or aina.__module__ == "builtins":
            return tafsiri_ujumbe(str(kitu))
        return None
    if isinstance(kitu, (type, types.MethodType, *_KAZI)) or aina is types.ModuleType:
        return onyesha(kitu)
    if aina.__str__ is object.__str__ and aina.__repr__ is object.__repr__:
        return onyesha(kitu)
    return None


def kwa_maandishi(kitu):
    """Kama `str(kitu)`, kwa Kiswahili."""
    maalum = _maalum(kitu)
    return str(kitu) if maalum is None else maalum


def umbo(kitu):
    """Kitu cha kuwekwa ndani ya maandishi ya f."""
    maalum = _maalum(kitu)
    return kitu if maalum is None else maalum


def andika(*vitu, kitenganishi=" ", mwisho="\n", faili=None, safisha=False):
    """Andika vitu kwenye skrini (au kwenye `faili`)."""
    builtins.print(*map(kwa_maandishi, vitu), sep=kitenganishi, end=mwisho,
                   file=faili, flush=safisha)


def ingiza(swali=""):
    """Soma mstari mmoja ulioandikwa na mtumiaji."""
    return builtins.input(kwa_maandishi(swali))


_HALI_ZA_FAILI = {
    "soma": "r",
    "andika": "w",
    "ongeza": "a",
    "unda": "x",
    "soma_na_andika": "r+",
    "soma_baiti": "rb",
    "andika_baiti": "wb",
    "ongeza_baiti": "ab",
}


def fungua(faili, hali="soma", hifadhi=-1, usimbaji=None, makosa=None, mstari_mpya=None):
    """Fungua faili. Hali: "soma", "andika", "ongeza", "unda", "soma_baiti", ..."""
    hali = _HALI_ZA_FAILI.get(hali, hali)
    if usimbaji is None and "b" not in hali:
        usimbaji = "utf-8"
    return builtins.open(faili, hali, hifadhi, usimbaji, makosa, mstari_mpya)


def pata_sifa(kitu, jina, *chaguo_msingi):
    return getattr(kitu, injini.jina_halisi(kitu, jina), *chaguo_msingi)


def ina_sifa(kitu, jina):
    return hasattr(kitu, injini.jina_halisi(kitu, jina))


def weka_sifa(kitu, jina, thamani):
    setattr(kitu, injini.jina_halisi(kitu, jina), thamani)


def futa_sifa(kitu, jina):
    delattr(kitu, injini.jina_halisi(kitu, jina))


def orodhesha(*kitu):
    """Orodhesha majina ya sifa za kitu, au majina ya hapa kama hakuna kitu."""
    if not kitu:
        return sorted(sys._getframe(1).f_locals)
    return injini.majina_ya_kiswahili(kitu[0])


_HALI_ZA_KUANDAA = {"tekeleza": "exec", "tathmini": "eval", "moja": "single"}


def andaa(chanzo, jina_la_faili="<maandishi>", hali="tekeleza"):
    """Andaa msimbo wa Chatu ulio kwenye maandishi, ili uendeshwe baadaye."""
    return _andaa(chanzo, jina_la_faili, _HALI_ZA_KUANDAA.get(hali, hali))


def _maeneo(za_kiulimwengu, za_ndani):
    if za_kiulimwengu is None:
        fremu = sys._getframe(2)
        return fremu.f_globals, fremu.f_locals if za_ndani is None else za_ndani
    return za_kiulimwengu, za_kiulimwengu if za_ndani is None else za_ndani


def tathmini(chanzo, za_kiulimwengu=None, za_ndani=None):
    """Hesabu thamani ya usemi wa Chatu ulio kwenye maandishi."""
    if isinstance(chanzo, str):
        chanzo = _andaa(chanzo.strip(), "<tathmini>", "eval")
    return eval(chanzo, *_maeneo(za_kiulimwengu, za_ndani))


def tekeleza(chanzo, za_kiulimwengu=None, za_ndani=None):
    """Endesha msimbo wa Chatu ulio kwenye maandishi."""
    if isinstance(chanzo, str):
        chanzo = _andaa(chanzo, "<tekeleza>", "exec")
    exec(chanzo, *_maeneo(za_kiulimwengu, za_ndani))


def toka(namba=0):
    """Maliza programu."""
    raise SystemExit(namba)


def msaada(*kitu):
    """Onyesha maelezo ya kitu: neno la lugha, kijengwa, kosa, moduli au aina."""
    from .msaada import eleza

    if not kitu:
        builtins.print(
            "Andika msaada(kitu) kupata maelezo yake. Mifano:\n"
            "  msaada(andika)      kijengwa\n"
            '  msaada("kwa")       neno la lugha, ndani ya alama za nukuu\n'
            "  msaada(orodha)      aina na njia zake zote\n"
            "  msaada(KosaLaJina)  kosa: maana yake na jinsi ya kulirekebisha")
        return
    builtins.print(eleza(kitu[0]))


def onyesha_jibu(thamani):
    """Huonyesha jibu la mstari ulioandikwa kwenye dirisha la maingiliano."""
    if thamani is None:
        return
    builtins._ = None
    builtins.print(onyesha(thamani))
    builtins._ = thamani


def vijengwa_vya_chatu():
    """Rudisha vijengwa ambavyo programu za Chatu huendeshwa navyo."""
    vijengwa = dict(vars(builtins))
    for chatu, python in VIJENGWA.items():
        if hasattr(builtins, python):
            vijengwa[chatu] = getattr(builtins, python)
    vijengwa.update(
        andika=andika, ingiza=ingiza, fungua=fungua, wakilisha=onyesha,
        pata_sifa=pata_sifa, ina_sifa=ina_sifa, weka_sifa=weka_sifa, futa_sifa=futa_sifa,
        orodhesha=orodhesha, andaa=andaa, tathmini=tathmini, tekeleza=tekeleza,
        toka=toka, ondoka=toka, msaada=msaada,
        __build_class__=injini.jenga_darasa,
        _chatu_sifa=injini.sifa, _chatu_sifa_za=injini._Sifa, _chatu_ita=injini.ita,
        _chatu_leta_zote=injini.leta_zote, _chatu_maandishi=kwa_maandishi,
        _chatu_umbo=umbo, _chatu_wakilisha=onyesha,
    )
    return vijengwa


VIJENGWA_VYA_CHATU = vijengwa_vya_chatu()
