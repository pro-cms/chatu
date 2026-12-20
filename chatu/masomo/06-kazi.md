# Somo la 6: Kazi

Kazi ni kipande cha programu chenye jina. Unakiandika mara moja na kukiita mara nyingi.

```chatu
fafanua salimu(jina):
    andika(f"Habari, {jina}!")

salimu("Asha")
salimu("Juma")
```

## Kurudisha jibu

`rudisha` hutoa jibu kwa aliyeita kazi:

```chatu
fafanua eneo_la_mstatili(urefu_wake, upana):
    rudisha urefu_wake * upana

shamba = eneo_la_mstatili(20, 15)
andika("Eneo ni", shamba)
```

## Thamani za kuanzia

```chatu
fafanua bei_na_kodi(bei, kodi=18):
    rudisha bei + bei * kodi / 100

andika(bei_na_kodi(1000))
andika(bei_na_kodi(1000, kodi=10))
```

## Kazi inayoita kazi nyingine

```chatu
fafanua ni_shufwa(n):
    rudisha n % 2 == 0

fafanua hesabu_shufwa(namba_zote):
    idadi = 0
    kwa n katika namba_zote:
        kama ni_shufwa(n):
            idadi = idadi + 1
    rudisha idadi

andika(hesabu_shufwa([3, 8, 12, 7, 20]))
```

## Zoezi

Andika kazi `wastani(alama)` inayopokea orodha ya alama na kurudisha wastani wake.
