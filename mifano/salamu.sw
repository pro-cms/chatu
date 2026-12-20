# Programu ya kwanza: salamu.

fafanua salamu(jina):
    kama jina == "":
        rudisha "Habari, mgeni!"
    vinginevyo:
        rudisha f"Habari, {jina}!"


kwa jina katika ["Asha", "Juma", ""]:
    andika(salamu(jina))

andika("Je, 5 ni kubwa kuliko 3?", 5 > 3)
