# Somo la 7: Madarasa

Darasa ni kielelezo cha kutengeneza vitu vinavyofanana. Kila kitu kina data yake (sifa) na matendo yake (njia).

```chatu
darasa Akaunti:
    unda __anzisha__(binafsi, mmiliki, salio=0):
        binafsi.mmiliki = mmiliki
        binafsi.salio = salio

    unda weka(binafsi, kiasi):
        binafsi.salio = binafsi.salio + kiasi

    unda chukua(binafsi, kiasi):
        kama kiasi > binafsi.salio:
            andika("Salio halitoshi")
            rudisha
        binafsi.salio = binafsi.salio - kiasi

    unda __maandishi__(binafsi):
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
    unda __anzisha__(binafsi, jina):
        binafsi.jina = jina

    unda sauti(binafsi):
        rudisha "..."

    unda jitambulishe(binafsi):
        andika(f"{binafsi.jina} husema {binafsi.sauti()}")

darasa Mbwa(Mnyama):
    unda sauti(binafsi):
        rudisha "Hau hau"

darasa Paka(Mnyama):
    unda sauti(binafsi):
        rudisha "Nyau"

kwa mnyama katika [Mbwa("Simba"), Paka("Mimi")]:
    mnyama.jitambulishe()
```

## Zoezi

Tengeneza darasa `Mwanafunzi` lenye jina na orodha ya alama, na njia `wastani()`.
