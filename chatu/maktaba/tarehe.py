"""Nyongeza za Chatu kwa moduli ya `tarehe`: majina ya siku na miezi kwa Kiswahili."""

SIKU_ZA_WIKI = ["Jumatatu", "Jumanne", "Jumatano", "Alhamisi", "Ijumaa",
                "Jumamosi", "Jumapili"]
MIEZI = ["Januari", "Februari", "Machi", "Aprili", "Mei", "Juni", "Julai",
         "Agosti", "Septemba", "Oktoba", "Novemba", "Desemba"]


def jina_la_siku(tarehe):
    """Rudisha jina la siku ya wiki ya `tarehe`, kwa mfano "Jumatatu"."""
    return SIKU_ZA_WIKI[tarehe.weekday()]


def jina_la_mwezi(tarehe):
    """Rudisha jina la mwezi wa `tarehe` (au wa namba 1 hadi 12)."""
    namba = tarehe if isinstance(tarehe, int) else tarehe.month
    return MIEZI[namba - 1]
