# Orodha, kamusi na vitanzi.

leta hisabati

bei = {"mkate": 1500, "maziwa": 2000, "sukari": 3200}

jumla_ya_bei = 0
kwa bidhaa, kiasi katika bei.vipengele():
    andika(f"{bidhaa:<8} TZS {kiasi:>6,}")
    jumla_ya_bei += kiasi
andika("Jumla:", jumla_ya_bei)

namba_zote = orodha(masafa(1, 11))
shufwa = [n kwa n katika namba_zote kama n % 2 == 0]
andika("Shufwa:", shufwa)
andika("Kubwa zaidi:", kubwa_zaidi(namba_zote), "Urefu:", urefu(namba_zote))
andika("Kipeuo cha 144:", hisabati.kipeuo(144))

hesabu = 3
wakati hesabu > 0:
    andika("Bado", hesabu)
    hesabu -= 1
andika("Tayari!")
