"""Huunganisha kamusi zote kuwa majedwali ambayo injini ya Chatu hutumia."""

from . import maktaba, msingi, tovuti
from .msingi import (  # noqa: F401
    AINA_NYINGINE,
    KUU_CHATU,
    KUU_PYTHON,
    MAJINA_MAALUM,
    MANENO_MSINGI,
    MANENO_YA_MUKTADHA,
)

PAKITI = [msingi, maktaba, tovuti]

MODULI = {}      # jina la moduli la Kiswahili -> jina la Python
MAJINA = {}      # moduli ya Python -> {jina la Kiswahili: jina la Python}
MADARASA = {}    # "moduli.Darasa" -> {sifa ya Kiswahili: sifa ya Python}
HOJA = {}        # "moduli.kazi" au "moduli.Darasa.njia" -> {hoja: hoja ya Python}

ZIADA = {}      # moduli ya Python -> (moduli ya Chatu, majina inayoongeza)
SIFA_ZA_ZIADA = {}   # "moduli.Darasa" -> {sifa: "moduli:kazi"}
HIARI = set()   # (ufunguo, jina la Python) ambayo majaribio hayayakagui

for _pakiti in PAKITI:
    MODULI.update(_pakiti.MODULI)
    ZIADA.update(getattr(_pakiti, "ZIADA", {}))
    SIFA_ZA_ZIADA.update(getattr(_pakiti, "SIFA_ZA_ZIADA", {}))
    for _jedwali, _chanzo in ((MAJINA, _pakiti.MAJINA), (MADARASA, _pakiti.MADARASA),
                              (HOJA, _pakiti.HOJA)):
        for _funguo, _maneno in _chanzo.items():
            # Ufunguo mmoja unaweza kutaja majina kadhaa: "pathlib.Path pathlib._local.Path"
            for _ufunguo in _funguo.split():
                _lengo = _jedwali.setdefault(_ufunguo, {})
                for _chatu, _python in _maneno.items():
                    if _python.endswith("?"):
                        _python = _python[:-1]
                        HIARI.add((_ufunguo, _python))
                    _lengo[_chatu] = _python

VIJENGWA = MAJINA["builtins"]

# Maneno ambayo, yakiwa sifa (x.neno), huhitaji kuangaliwa wakati wa kuendesha.
MANENO_YA_SIFA = set()
for _ufunguo, _maneno in MADARASA.items():
    MANENO_YA_SIFA.update(_maneno)
for _ufunguo, _maneno in MAJINA.items():
    if _ufunguo != "builtins":
        MANENO_YA_SIFA.update(_maneno)

for _moduli, _majina in ZIADA.values():
    MANENO_YA_SIFA.update(_majina)

for _maneno in SIFA_ZA_ZIADA.values():
    MANENO_YA_SIFA.update(_maneno)

MANENO_YA_HOJA = set()
for _maneno in HOJA.values():
    MANENO_YA_HOJA.update(_maneno)

# Kinyume: kutoka Python kwenda Kiswahili, kwa ajili ya ujumbe na maonyesho.
MODULI_KINYUME = {python: chatu for chatu, python in MODULI.items()}
VIJENGWA_KINYUME = {python: chatu for chatu, python in VIJENGWA.items()}
MAJINA_MAALUM_KINYUME = {python: chatu for chatu, python in MAJINA_MAALUM.items()}
MANENO_MSINGI_KINYUME = {
    python: chatu
    for chatu, python in {**MANENO_MSINGI, **MANENO_YA_MUKTADHA}.items()
}
AINA = {**VIJENGWA_KINYUME, **{python: chatu for chatu, python in AINA_NYINGINE.items()}}

# Jina la Python la darasa -> la Kiswahili, kwa kila kifurushi cha juu (json, os, ...).
MADARASA_KINYUME = {}
for _moduli, _maneno in MAJINA.items():
    _kifurushi = MADARASA_KINYUME.setdefault(_moduli.lstrip("_").partition(".")[0], {})
    for _chatu, _python in _maneno.items():
        _kifurushi.setdefault(_python, _chatu)

VIGEU_VYA_MODULI = tovuti.VIGEU_VYA_MODULI
FAILI_ZA_PROGRAMU = tovuti.FAILI_ZA_PROGRAMU
VIAMBISHI = tovuti.VIAMBISHI
