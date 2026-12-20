"""Huonyesha makosa ya programu kwa Kiswahili."""

import ast
import code
import codeop
import difflib
import linecache
import os
import re
import sys
import sysconfig
import traceback

from .injini import jina_la_darasa, majina_ya_kiswahili
from .kamusi import AINA, MANENO_MSINGI, VIJENGWA
from .mtafsiri import mstari_wa_asili, safu_ya_asili
from .ujumbe import _j, tafsiri_ujumbe

_SARAKA_YA_CHATU = os.path.dirname(os.path.abspath(__file__))
_SARAKA_ZA_MAKTABA = tuple(
    os.path.realpath(njia) + os.sep
    for njia in {sysconfig.get_path(jina) for jina in ("stdlib", "purelib", "platlib")}
    if njia
)
_FAILI_ZA_NDANI = {os.path.abspath(m.__file__) for m in (ast, code, codeop)}


def onyesha(kitu):
    from .vijengwa import onyesha as _onyesha

    return _onyesha(kitu)


def _pendekezo(kosa, tb):
    """Pendekeza jina linalofanana na lililokosewa, kama lipo."""
    jina = getattr(kosa, "name", None)
    if not isinstance(jina, str):
        return None
    if isinstance(kosa, AttributeError):
        try:
            majina = [j for j in majina_ya_kiswahili(kosa.obj) if not j.startswith("_")]
        except Exception:
            return None
    elif isinstance(kosa, NameError) and not isinstance(kosa, UnboundLocalError):
        majina = list(VIJENGWA) + list(MANENO_MSINGI)
        while tb is not None and tb.tb_next is not None:
            tb = tb.tb_next
        if tb is not None:
            majina += [j for j in (*tb.tb_frame.f_locals, *tb.tb_frame.f_globals)
                       if not j.startswith("_")]
    else:
        return None
    karibu = difflib.get_close_matches(jina, set(majina) - {jina}, n=1, cutoff=0.7)
    return karibu[0] if karibu else None


def _ni_ya_ndani(jina_la_faili):
    """Hatua za ndani ya Chatu, ya Python na ya maktaba hazionyeshwi."""
    if jina_la_faili.startswith("<frozen "):
        return True
    njia = os.path.abspath(jina_la_faili)
    return (njia in _FAILI_ZA_NDANI or njia.startswith(_SARAKA_YA_CHATU + os.sep)
            or os.path.realpath(njia).startswith(_SARAKA_ZA_MAKTABA))


def _mstari(jina_la_faili, namba):
    mstari = mstari_wa_asili(jina_la_faili, namba)
    if mstari is None:
        mstari = linecache.getline(jina_la_faili, namba)
    return mstari.rstrip("\n")


def _mistari_ya_kosa(kosa, tb):
    mistari = []
    hatua = [h for h in traceback.extract_tb(tb) if not _ni_ya_ndani(h.filename)]
    if hatua:
        mistari.append("Ufuatiliaji wa kosa (hatua ya mwisho iko chini):")
    for h in hatua:
        mahali = "<moduli>" if h.name == "<module>" else _j(h.name)
        mistari.append(f'  Faili "{h.filename}", mstari {h.lineno}, katika {mahali}')
        mstari = _mstari(h.filename, h.lineno).strip()
        if mstari:
            mistari.append(f"    {mstari}")

    jina = type(kosa).__name__
    if type(kosa).__module__ == "builtins":
        jina = AINA.get(jina, jina)
    else:
        jina = jina_la_darasa(type(kosa))
    if isinstance(kosa, SyntaxError):
        if kosa.filename and kosa.lineno:
            mistari.append(f'  Faili "{kosa.filename}", mstari {kosa.lineno}')
            mstari = _mstari(kosa.filename, kosa.lineno)
            if not mstari and kosa.text:
                mstari = kosa.text.rstrip("\n")
            if mstari.strip():
                nafasi = len(mstari) - len(mstari.lstrip())
                mistari.append(f"    {mstari.strip()}")
                if kosa.offset:
                    safu = safu_ya_asili(kosa.filename, kosa.lineno, kosa.offset - 1)
                    mistari.append("    " + " " * max(safu - nafasi, 0) + "^")
        ujumbe = tafsiri_ujumbe(kosa.msg or "")
    elif type(kosa) is KeyError and len(kosa.args) == 1:
        hoja = kosa.args[0]
        tafsiri = tafsiri_ujumbe(hoja) if isinstance(hoja, str) else hoja
        ujumbe = tafsiri if tafsiri != hoja else f"ufunguo {onyesha(hoja)} haupo"
    else:
        ujumbe = tafsiri_ujumbe(str(kosa))

    pendekezo = _pendekezo(kosa, tb)
    if pendekezo:
        ujumbe += f". Je, ulimaanisha '{pendekezo}'?"
    mistari.append(f"{jina}: {ujumbe}" if ujumbe else jina)
    return mistari


def eleza_kosa(kosa, tb=None):
    """Rudisha maelezo ya kosa kwa Kiswahili, kama maandishi."""
    if tb is None:
        tb = kosa.__traceback__
    mistari = []
    chanzo = kosa.__cause__
    kiunganishi = "Kosa hilo la juu ndilo lililosababisha kosa hili:"
    if chanzo is None and not kosa.__suppress_context__:
        chanzo = kosa.__context__
        kiunganishi = "Wakati wa kushughulikia kosa hilo la juu, kosa hili lilitokea:"
    if chanzo is not None:
        mistari += [eleza_kosa(chanzo).rstrip("\n"), "", kiunganishi, ""]
    mistari += _mistari_ya_kosa(kosa, tb)
    return "\n".join(mistari) + "\n"


def chapisha_kosa(kosa, tb=None, faili=None):
    """Chapisha maelezo ya kosa kwa Kiswahili."""
    (faili or sys.stderr).write(eleza_kosa(kosa, tb))
