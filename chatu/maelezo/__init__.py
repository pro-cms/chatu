"""Maelezo ya kila neno la Chatu, kwa Kiswahili.

Maelezo haya hutumiwa na `msaada()`, amri ya `chatu eleza` na tovuti ya marejeo.
"""

from . import aina, lugha, maktaba, tovuti
from .zana import Elezo

MANENO = lugha.MANENO          # neno la lugha -> Elezo
VIJENGWA = lugha.VIJENGWA      # kijengwa -> Elezo
MAKOSA = lugha.MAKOSA          # kosa -> Elezo
NJIA = aina.NJIA               # "builtins.str" -> {njia: maelezo}
MAJINA_MAALUM = aina.MAJINA_MAALUM
AINA = aina.AINA               # "builtins.str" -> (jina la Kiswahili, maelezo)
MODULI = {**maktaba.MODULI, **tovuti.MODULI}     # moduli -> maelezo


def _panua(*majedwali):
    """Ufunguo mmoja unaweza kutaja majina kadhaa yaliyotenganishwa kwa nafasi."""
    matokeo = {}
    for jedwali in majedwali:
        for funguo, maneno in jedwali.items():
            for ufunguo in funguo.split():
                matokeo.setdefault(ufunguo, {}).update(maneno)
    return matokeo


MAJINA = _panua(maktaba.MAJINA, tovuti.MAJINA)        # moduli ya Python -> {jina: maelezo}
MADARASA = _panua(maktaba.MADARASA, tovuti.MADARASA)  # "moduli.Darasa" -> {sifa: maelezo}

__all__ = ["Elezo", "MANENO", "VIJENGWA", "MAKOSA", "NJIA", "MAJINA_MAALUM", "AINA",
           "MODULI", "MAJINA", "MADARASA", "tafuta"]


def tafuta(neno):
    """Rudisha orodha ya (kundi, jina, maelezo, mfano) ya kila mahali `neno` lilipo."""
    matokeo = []
    for kundi, jedwali in (("Neno la lugha", MANENO), ("Kijengwa", VIJENGWA),
                           ("Kosa", MAKOSA)):
        if neno in jedwali:
            elezo = jedwali[neno]
            matokeo.append((kundi, neno, elezo.maelezo, elezo.mfano))
    if neno in MAJINA_MAALUM:
        matokeo.append(("Jina maalum", neno, MAJINA_MAALUM[neno], ""))
    if neno in MODULI:
        matokeo.append(("Moduli", neno, MODULI[neno], ""))
    for ufunguo, njia in NJIA.items():
        if neno in njia:
            matokeo.append((f"Njia ya {AINA[ufunguo][0]}", f"{AINA[ufunguo][0]}.{neno}",
                            njia[neno], ""))
    from . import zana

    yaliyoonekana = set()
    for moduli, majina in MAJINA.items():
        if neno in majina and moduli in zana.moduli_zinazojulikana():
            jina_la_moduli = zana.jina_la_moduli(moduli)
            if (jina_la_moduli, majina[neno]) not in yaliyoonekana:
                yaliyoonekana.add((jina_la_moduli, majina[neno]))
                matokeo.append((f"Moduli ya {jina_la_moduli}", f"{jina_la_moduli}.{neno}",
                                majina[neno], ""))
    for darasa, majina in MADARASA.items():
        if neno in majina:
            jina = zana.jina_la_darasa(darasa)
            if (jina, majina[neno]) not in yaliyoonekana:
                yaliyoonekana.add((jina, majina[neno]))
                matokeo.append((f"Njia ya {jina}", f"{jina}.{neno}", majina[neno], ""))
    return matokeo


def maneno_yote():
    """Kila neno lenye maelezo, kwa ajili ya mapendekezo."""
    maneno = set(MANENO) | set(VIJENGWA) | set(MAKOSA) | set(MAJINA_MAALUM) | set(MODULI)
    for jedwali in (NJIA, MAJINA, MADARASA):
        for majina in jedwali.values():
            maneno.update(majina)
    return maneno
