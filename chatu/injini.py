"""Injini ya Chatu: hutafsiri majina ya Python na maktaba wakati programu inaendeshwa.

Kanuni: majina ya mtumiaji hayaguswi. Jina hutafsiriwa tu likiwa la kitu
ambacho aina yake (au moduli yake) ina jedwali kwenye kamusi.
"""

import builtins
import functools
import importlib
import types

from .kamusi import (
    HOJA, MADARASA, MADARASA_KINYUME, MAJINA, SIFA_ZA_ZIADA, VIAMBISHI, ZIADA,
)

_MANENO_YA_ZIADA = {jina for maneno in SIFA_ZA_ZIADA.values() for jina in maneno}
_MADARASA_YA_MASWALI = {
    "django.db.models.query.QuerySet", "django.db.models.manager.BaseManager",
}
_MAJINA_YA_UFUNGUO = {"ufunguo_mkuu": "pk", "kitambulisho": "id"}

_AKIBA = {}
_KINYUME = {}
_jenga_asili = builtins.__build_class__


def _ufunguo(darasa):
    return f"{darasa.__module__}.{darasa.__qualname__}"


def _aina(kitu):
    """Aina ya kitu. Kitu kinachosimama badala ya kingine hutoa aina ya kile halisi."""
    aina = type(kitu)
    if aina.__module__ in ("django.utils.functional", "django.contrib.admin.sites"):
        return getattr(kitu, "__class__", aina)
    return aina


def _mpangilio(kitu):
    """Rudisha madarasa ya kuangalia majedwali yake, kwa mpangilio."""
    aina = _aina(kitu)
    if aina is super:
        return kitu.__self_class__.__mro__
    if isinstance(kitu, type):
        return kitu.__mro__ + aina.__mro__
    return aina.__mro__


def jina_halisi(kitu, jina):
    """Rudisha jina la Python la sifa `jina` ya `kitu`; lisilojulikana hubaki."""
    aina = _aina(kitu)
    if aina is types.ModuleType:
        jedwali = MAJINA.get(kitu.__name__)
        return jedwali.get(jina, jina) if jedwali else jina
    if aina is super:
        ufunguo = (kitu.__self_class__, jina, 1)
    elif isinstance(kitu, type):
        ufunguo = (kitu, jina, 2)
    else:
        ufunguo = (aina, jina)
    try:
        return _AKIBA[ufunguo]
    except KeyError:
        pass
    halisi = jina
    for darasa in _mpangilio(kitu):
        jedwali = MADARASA.get(_ufunguo(darasa))
        if jedwali and jina in jedwali:
            halisi = jedwali[jina]
            break
    _AKIBA[ufunguo] = halisi
    return halisi


def _kinyume(ufunguo, jedwali):
    if ufunguo not in _KINYUME:
        _KINYUME[ufunguo] = {python: chatu for chatu, python in jedwali.items()}
    return _KINYUME[ufunguo]


def _ni_ya_kamusi(darasa):
    """Je, darasa hili ni la Python au la maktaba yenye kamusi (si la mtumiaji)?"""
    return (_ufunguo(darasa) in MADARASA
            or darasa.__module__.lstrip("_").partition(".")[0] in MADARASA_KINYUME)


def majina_ya_kiswahili(kitu):
    """Kama `dir`, kwa Kiswahili.

    Majina ya Python na ya maktaba ambayo kamusi haina tafsiri yake hayaonyeshwi;
    majina ya mtumiaji mwenyewe huonyeshwa kama yalivyo.
    """
    from .kamusi import MAJINA_MAALUM_KINYUME

    majina = set()
    if isinstance(kitu, types.ModuleType):
        jedwali = MAJINA.get(kitu.__name__)
        if jedwali is None:
            return sorted(dir(kitu))
        majina.update(chatu for chatu, python in jedwali.items() if hasattr(kitu, python))
        majina.update(ZIADA.get(kitu.__name__, ("", ()))[1])
        return sorted(majina)

    madarasa = _mpangilio(kitu)
    majedwali = [_kinyume(_ufunguo(d), MADARASA[_ufunguo(d)])
                 for d in madarasa if _ufunguo(d) in MADARASA]
    for jina in dir(kitu):
        tafsiri = next((j[jina] for j in majedwali if jina in j), None)
        if tafsiri is not None:
            majina.add(tafsiri)
        elif jina in MAJINA_MAALUM_KINYUME:
            majina.add(MAJINA_MAALUM_KINYUME[jina])
        else:
            mmiliki = next((d for d in madarasa if jina in vars(d)), None)
            if mmiliki is None or not _ni_ya_kamusi(mmiliki):
                majina.add(jina)
    return sorted(majina)


def jina_la_darasa(darasa):
    """Jina la Kiswahili la darasa, kama kamusi inalo."""
    kifurushi = MADARASA_KINYUME.get(darasa.__module__.lstrip("_").partition(".")[0])
    if kifurushi and darasa.__name__ in kifurushi:
        return kifurushi[darasa.__name__]
    # `Kitabu.DoesNotExist`: darasa la mtumiaji lililorithi kosa la maktaba.
    mmiliki, nukta, jina = darasa.__qualname__.rpartition(".")
    for mzazi in darasa.__mro__[1:]:
        kifurushi = MADARASA_KINYUME.get(mzazi.__module__.lstrip("_").partition(".")[0])
        if nukta and kifurushi and mzazi.__name__ == jina and jina in kifurushi:
            return f"{mmiliki}.{kifurushi[jina]}"
    return darasa.__qualname__


def jina_la_kiswahili(kitu, jina):
    """Rudisha jina la Kiswahili la sifa ya Python `jina` ya `kitu`."""
    for darasa in _mpangilio(kitu):
        ufunguo = _ufunguo(darasa)
        if ufunguo in MADARASA:
            kinyume = _kinyume(ufunguo, MADARASA[ufunguo])
            if jina in kinyume:
                return kinyume[jina]
    return jina


def sifa(kitu, jina):
    if type(kitu) is types.ModuleType and kitu.__name__ in ZIADA:
        nyongeza, majina = ZIADA[kitu.__name__]
        if jina in majina:
            return getattr(importlib.import_module(nyongeza), jina)
    if jina in _MANENO_YA_ZIADA:
        for darasa in _mpangilio(kitu):
            anwani = SIFA_ZA_ZIADA.get(_ufunguo(darasa), {}).get(jina)
            if anwani:
                moduli, _, kazi = anwani.partition(":")
                return getattr(importlib.import_module(moduli), kazi)(kitu)
    return getattr(kitu, jina_halisi(kitu, jina))


class _Sifa:
    """Huwezesha `x.jina = y`, `x.jina += y` na `futa x.jina` kwa jina la Kiswahili."""

    __slots__ = ("kitu",)

    def __init__(self, kitu):
        self.kitu = kitu

    def __getitem__(self, jina):
        return getattr(self.kitu, jina_halisi(self.kitu, jina))

    def __setitem__(self, jina, thamani):
        setattr(self.kitu, jina_halisi(self.kitu, jina), thamani)

    def __delitem__(self, jina):
        delattr(self.kitu, jina_halisi(self.kitu, jina))


def _hoja_za_moduli(moduli):
    """Jedwali la hoja la moduli nzima ("json.*"), au la kifurushi kilicho juu yake."""
    while moduli:
        jedwali = HOJA.get(f"{moduli}.*")
        if jedwali:
            return jedwali
        moduli = moduli.rpartition(".")[0]
    return None


def _hoja_za(kazi):
    """Rudisha majedwali ya hoja zenye majina za `kazi` (la kwanza hutangulia)."""
    majedwali = []
    if isinstance(kazi, functools.partial):
        kazi = kazi.func
    mwenyewe = getattr(kazi, "__self__", None)
    if isinstance(kazi, type):
        majedwali += [HOJA.get(_ufunguo(darasa)) for darasa in kazi.__mro__]
        moduli = kazi.__module__
    else:
        moduli = getattr(kazi, "__module__", None)
        jina = getattr(kazi, "__name__", None)
        majedwali.append(HOJA.get(f"{moduli}.{getattr(kazi, '__qualname__', '')}"))
        if mwenyewe is not None and jina and not isinstance(mwenyewe, types.ModuleType):
            majedwali += [HOJA.get(f"{_ufunguo(d)}.{jina}") for d in _mpangilio(mwenyewe)]
            if not isinstance(moduli, str):
                darasa = mwenyewe if isinstance(mwenyewe, type) else type(mwenyewe)
                moduli = darasa.__module__
    if isinstance(moduli, str):
        majedwali.append(_hoja_za_moduli(moduli))
    return [jedwali for jedwali in majedwali if jedwali]


def _njia_ya_swali(ufunguo, muundo):
    """Tafsiri `jina__ina` kuwa `jina__icontains`. Majina ya nyuga hayaguswi."""
    sehemu = ufunguo.split("__")
    for i, jina in enumerate(sehemu):
        uga = None
        if muundo is not None:
            try:
                uga = muundo._meta.get_field(jina)
            except Exception:
                uga = None
        if uga is not None:
            muundo = getattr(uga, "related_model", None)
        elif i == 0:
            if muundo is not None or jina in _MAJINA_YA_UFUNGUO:
                sehemu[i] = _MAJINA_YA_UFUNGUO.get(jina, jina)
            muundo = None
        else:
            sehemu[i] = VIAMBISHI.get(jina, jina)
            muundo = None
    return "__".join(sehemu)


def _ni_swali(kazi, hoja):
    """Rudisha (Kweli, muundo) kama `kazi` huchuja vitu vya hifadhidata."""
    if isinstance(kazi, type):
        return _ufunguo(kazi) == "django.db.models.query_utils.Q", None
    mwenyewe = getattr(kazi, "__self__", None)
    if getattr(kazi, "__module__", None) == "django.shortcuts" and hoja:
        mwenyewe = hoja[0]          # pata_au_404(Kitabu, ufunguo_mkuu=1)
        if isinstance(mwenyewe, type) and hasattr(mwenyewe, "_meta"):
            return True, mwenyewe
    if mwenyewe is None or isinstance(mwenyewe, (type, types.ModuleType)):
        return False, None
    if any(_ufunguo(d) in _MADARASA_YA_MASWALI for d in _aina(mwenyewe).__mro__):
        return True, getattr(mwenyewe, "model", None)
    return False, None


def _ni_jina_la_swali(jina, muundo):
    """Je, hoja hii ni uga wa muundo au njia ya kuchuja (si hoja ya kazi yenyewe)?"""
    if "__" in jina or jina in _MAJINA_YA_UFUNGUO or muundo is None:
        return True
    try:
        muundo._meta.get_field(jina)
    except Exception:
        return False
    return True


def ita(kazi, /, *hoja, **zenye_majina):
    """Ita `kazi`, baada ya kutafsiri majina ya hoja zake kama yanajulikana."""
    majedwali = _hoja_za(kazi)
    ni_swali, muundo = _ni_swali(kazi, hoja) if VIAMBISHI else (False, None)
    if majedwali or ni_swali:
        mpya = {}
        for jina, thamani in zenye_majina.items():
            if ni_swali and _ni_jina_la_swali(jina, muundo):
                jina = _njia_ya_swali(jina, muundo)
            else:
                jina = next((j[jina] for j in majedwali if jina in j), jina)
            mpya[jina] = thamani
        zenye_majina = mpya
    return kazi(*hoja, **zenye_majina)


def _ni_uga(thamani):
    """Nyuga za miundo na za fomu ni majina ya mtumiaji: hazibadilishwi jina."""
    aina = type(thamani)
    return hasattr(aina, "contribute_to_class") or hasattr(aina, "widget")


def _darasa_la_ndani(darasa, jina, wazazi):
    """`darasa Maelezo:` ndani ya muundo: sifa zake hupewa majina ya Python."""
    for mzazi in wazazi:
        for babu in mzazi.__mro__:
            jedwali = MADARASA.get(f"{_ufunguo(babu)}.{jina}")
            if jedwali:
                sifa_zake = {jedwali.get(j, j): t for j, t in vars(darasa).items()
                             if j not in ("__dict__", "__weakref__")}
                return type(jina, darasa.__bases__, sifa_zake)
    return darasa


def jenga_darasa(kazi, jina, /, *wazazi, **hoja):
    """Hujenga darasa. Njia zinazobadilisha njia za maktaba hupewa majina ya Python."""
    halisi = types.resolve_bases(wazazi)
    yenye_jedwali = [
        mzazi for mzazi in halisi
        if isinstance(mzazi, type)
        and any(_ufunguo(d) in MADARASA for d in mzazi.__mro__)
    ]
    if not yenye_jedwali:
        return _jenga_asili(kazi, jina, *wazazi, **hoja)

    darasa_kuu, eneo, hoja_nyingine = types.prepare_class(jina, halisi, hoja)

    def unda(jina_la_darasa, wazazi_wake, eneo_lake, **zaidi):
        for ufunguo in list(eneo_lake):
            for mzazi in yenye_jedwali:
                python = jina_halisi(mzazi, ufunguo)
                if python != ufunguo and not _ni_uga(eneo_lake[ufunguo]):
                    thamani = eneo_lake.pop(ufunguo)
                    if isinstance(thamani, type):
                        thamani = _darasa_la_ndani(thamani, python, yenye_jedwali)
                    eneo_lake[python] = thamani
                    break
        return darasa_kuu(jina_la_darasa, wazazi_wake, eneo_lake, **zaidi)

    unda.__prepare__ = lambda *a, **k: eneo
    return _jenga_asili(kazi, jina, *wazazi, metaclass=unda, **hoja_nyingine)


def leta_zote(jina_la_moduli, eneo):
    """`kutoka moduli leta *`: majina yanayojulikana huletwa kwa Kiswahili."""
    moduli = importlib.import_module(jina_la_moduli)
    kinyume = _kinyume(jina_la_moduli, MAJINA.get(jina_la_moduli, {}))
    majina = getattr(moduli, "__all__", None)
    if majina is None:
        majina = [j for j in vars(moduli) if not j.startswith("_")]
    for jina in majina:
        eneo[kinyume.get(jina, jina)] = getattr(moduli, jina)
    if jina_la_moduli in ZIADA:
        nyongeza, majina = ZIADA[jina_la_moduli]
        for jina in majina:
            eneo[jina] = getattr(importlib.import_module(nyongeza), jina)
