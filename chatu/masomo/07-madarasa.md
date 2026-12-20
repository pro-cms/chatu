# Somo la 7: Madarasa

Darasa ni kielelezo cha kutengeneza vitu vinavyofanana. Kila kitu kina data yake (sifa) na matendo yake (njia).

```chatu
darasa Akaunti:
    fafanua __anzisha__(binafsi, mmiliki, salio=0):
        binafsi.mmiliki = mmiliki
        binafsi.salio = salio

    fafanua weka(binafsi, kiasi):
        binafsi.salio = binafsi.salio + kiasi

    fafanua chukua(binafsi, kiasi):
        kama kiasi > binafsi.salio:
            andika("Salio halitoshi")
            rudisha
        binafsi.salio = binafsi.salio - kiasi

    fafanua __maandishi__(binafsi):
        rudisha f"Akaunti ya {binafsi.mmiliki}: shilingi {binafsi.salio}"

akaunti = Akaunti("Asha", 5000)
akaunti.weka(2500)
akaunti.chukua(10000)
andika(akaunti)
```

- `__anzisha__` huitwa kitu kinapoundwa.
- `binafsi` ni kitu chenyewe.
- `__maandishi__` huamua kitu kinavyoonekana kikiandikwa.

## Kurithi

Darasa linaweza kurithi kutoka darasa jingine na kuongeza yake:

```chatu
darasa Mnyama:
    fafanua __anzisha__(binafsi, jina):
        binafsi.jina = jina

    fafanua sauti(binafsi):
        rudisha "..."

    fafanua jitambulishe(binafsi):
        andika(f"{binafsi.jina} husema {binafsi.sauti()}")

darasa Mbwa(Mnyama):
    fafanua sauti(binafsi):
        rudisha "Hau hau"

darasa Paka(Mnyama):
    fafanua sauti(binafsi):
        rudisha "Nyau"

kwa mnyama katika [Mbwa("Simba"), Paka("Mimi")]:
    mnyama.jitambulishe()
```

## Zoezi

Tengeneza darasa `Mwanafunzi` lenye jina na orodha ya alama, na njia `wastani()`.
