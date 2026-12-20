# Madarasa na kushughulikia makosa.

darasa Akaunti:
    fafanua __anzisha__(binafsi, mmiliki, salio=0):
        binafsi.mmiliki = mmiliki
        binafsi.salio = salio

    fafanua weka_pesa(binafsi, kiasi):
        kama kiasi <= 0:
            inua KosaLaThamani("kiasi lazima kiwe zaidi ya sifuri")
        binafsi.salio += kiasi

    fafanua toa_pesa(binafsi, kiasi):
        kama kiasi > binafsi.salio:
            inua KosaLaThamani("salio halitoshi")
        binafsi.salio -= kiasi

    fafanua __maandishi__(binafsi):
        rudisha f"Akaunti ya {binafsi.mmiliki}: TZS {binafsi.salio:,}"


akaunti = Akaunti("Neema", 10000)
akaunti.weka_pesa(5000)
andika(akaunti)

jaribu:
    akaunti.toa_pesa(50000)
isipokuwa KosaLaThamani iwe kosa:
    andika("Imeshindikana:", kosa)
hatimaye:
    andika(akaunti)

kama __jina__ == "__kuu__":
    andika("Akaunti ina pesa?", akaunti.salio > 0)
