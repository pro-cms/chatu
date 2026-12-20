"""Msaada wa Kiswahili: maelezo ya maneno, vijengwa, makosa, moduli na aina."""

import difflib
import textwrap
import types

from . import injini, maelezo
from .kamusi import MADARASA, MAJINA, MODULI_KINYUME

_UPANA = 78


def _aya(maandishi, kianzio="  "):
    return textwrap.fill(maandishi, _UPANA, initial_indent=kianzio,
                         subsequent_indent=kianzio)


def _kifungu(kundi, jina, elezo, mfano):
    mistari = [f"{jina}  ({kundi})", _aya(elezo)]
    if mfano:
        mistari.append("  Mfano:")
        mistari.extend("      " + mstari if mstari else "" for mstari in mfano.splitlines())
    return "\n".join(mistari)


def eleza_neno(neno):
    """Rudisha maelezo ya neno lililoandikwa kama maandishi, au pendekezo."""
    kamili, _, la_mwisho = neno.rpartition(".")
    matokeo = maelezo.tafuta(la_mwisho)
    if kamili:
        yanayolingana = [m for m in matokeo if m[1] == neno]
        matokeo = yanayolingana or matokeo
    if matokeo:
        return "\n\n".join(_kifungu(*m) for m in matokeo)
    karibu = difflib.get_close_matches(la_mwisho, maelezo.maneno_yote(), n=3, cutoff=0.7)
    ujumbe = f"Sina maelezo ya '{neno}'."
    if karibu:
        ujumbe += " Je, ulimaanisha: " + ", ".join(karibu) + "?"
    return ujumbe


def _jina_la_kijengwa(kitu):
    from .vijengwa import vijengwa_vya_chatu

    for jina, thamani in vijengwa_vya_chatu().items():
        if thamani is kitu and (jina in maelezo.VIJENGWA or jina in maelezo.MAKOSA):
            return jina
    return None


def _maelezo_ya_sifa(kitu, jina):
    for darasa in injini._mpangilio(kitu):
        ufunguo = injini._ufunguo(darasa)
        for jedwali in (maelezo.NJIA, maelezo.MADARASA):
            if jina in jedwali.get(ufunguo, {}):
                return jedwali[ufunguo][jina]
    return maelezo.MAJINA_MAALUM.get(jina, "")


def _orodha_ya_majina(majina, pata_maelezo):
    mistari = []
    bila_maelezo = []
    for jina in majina:
        elezo = pata_maelezo(jina)
        if elezo:
            mistari.append(textwrap.fill(f"{jina}: {elezo}", _UPANA, initial_indent="  ",
                                         subsequent_indent="      "))
        else:
            bila_maelezo.append(jina)
    if bila_maelezo:
        mistari.append(_aya(", ".join(bila_maelezo)))
    return mistari


def _maelezo_ya_jina_la_maktaba(kitu):
    """Maelezo ya kazi au darasa la maktaba, kwa moduli na jina lake la Python."""
    moduli = getattr(kitu, "__module__", None) or ""
    python = getattr(kitu, "__name__", None)
    if not python:
        return None
    kifurushi = moduli.lstrip("_").partition(".")[0]
    for jina_la_moduli, majina in MAJINA.items():
        if jina_la_moduli == "builtins" or jina_la_moduli not in MODULI_KINYUME:
            continue
        if jina_la_moduli != moduli and jina_la_moduli.partition(".")[0] != kifurushi:
            continue
        for chatu, la_python in majina.items():
            if la_python == python:
                elezo = maelezo.MAJINA.get(jina_la_moduli, {}).get(chatu)
                if elezo:
                    return f"{MODULI_KINYUME[jina_la_moduli]}.{chatu}", elezo
    return None


def eleza(kitu):
    """Rudisha maelezo ya kitu chochote kama maandishi."""
    if isinstance(kitu, str):
        return eleza_neno(kitu)
    sehemu = []
    if isinstance(kitu, types.ModuleType):
        jina = MODULI_KINYUME.get(kitu.__name__, kitu.__name__)
        sehemu.append(f"{jina}  (moduli)")
        if jina in maelezo.MODULI:
            sehemu.append(_aya(maelezo.MODULI[jina]))
        majina = [j for j in injini.majina_ya_kiswahili(kitu) if not j.startswith("_")]
        if majina:
            sehemu.append("  Yaliyomo:")
            yake = maelezo.MAJINA.get(kitu.__name__, {})
            sehemu.extend(_orodha_ya_majina(majina, lambda j: yake.get(j, "")))
        return "\n".join(sehemu)

    jina = _jina_la_kijengwa(kitu)
    if jina:
        elezo = maelezo.VIJENGWA.get(jina) or maelezo.MAKOSA[jina]
        kundi = "kosa" if jina in maelezo.MAKOSA else "kijengwa"
        sehemu.append(_kifungu(kundi, jina, elezo.maelezo, elezo.mfano))
        if not isinstance(kitu, type):
            return sehemu[0]
    else:
        ya_maktaba = _maelezo_ya_jina_la_maktaba(kitu)
        if ya_maktaba:
            kundi = "darasa" if isinstance(kitu, type) else "kazi"
            sehemu.append(_kifungu(kundi, *ya_maktaba, ""))
            if not isinstance(kitu, type):
                return sehemu[0]

    lengo = kitu
    darasa = kitu if isinstance(kitu, type) else type(kitu)
    if not sehemu:
        from .vijengwa import onyesha

        sehemu.append(f"Kitu cha aina {onyesha(darasa)}")
        ufunguo = injini._ufunguo(darasa)
        if ufunguo in maelezo.AINA:
            sehemu.append(_aya(maelezo.AINA[ufunguo][1]))
    majina = [j for j in injini.majina_ya_kiswahili(lengo) if not j.startswith("_")]
    if majina:
        sehemu.append("  Sifa na njia zake:")
        sehemu.extend(_orodha_ya_majina(majina, lambda j: _maelezo_ya_sifa(lengo, j)))
    return "\n".join(sehemu)
