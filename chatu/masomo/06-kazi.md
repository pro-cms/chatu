# Somo la 6: Kazi

Kazi ni kipande cha programu chenye jina. Unakiandika mara moja na kukiita mara nyingi.

Neno `unda` huunda kazi. Baada yake huja jina la kazi, kisha mabano yenye hoja (taarifa ambazo
kazi inahitaji), kisha nukta-pacha. Maagizo ya kazi husogezwa ndani chini yake.

```chatu
unda salimu(jina):
    andika(f"Habari, {jina}!")

salimu("Asha")
salimu("Juma")
```

Mistari miwili ya kwanza inaunda kazi tu; haiandiki chochote. Maagizo yake huendeshwa pale
unapoiita kwa jina lake na mabano: `salimu("Asha")`. Kila unapoiita, huendeshwa upya.

| Sehemu | Maana yake |
| --- | --- |
| `unda` | neno la lugha linalounda kazi |
| `salimu` | jina la kazi; unalichagua wewe |
| `(jina)` | hoja: taarifa ambayo kazi inapokea kila inapoitwa |
| `:` | mwanzo wa maagizo ya kazi |
| mistari iliyosogezwa ndani | maagizo yanayoendeshwa kazi inapoitwa |

Kazi lazima iundwe kabla ya mstari unaoiita, kwa sababu programu husomwa kutoka juu kwenda chini.

## Kurudisha jibu

`rudisha` hutoa jibu kwa aliyeita kazi:

```chatu
unda eneo_la_mstatili(urefu_wake, upana):
    rudisha urefu_wake * upana

shamba = eneo_la_mstatili(20, 15)
andika("Eneo ni", shamba)
```

## Thamani za kuanzia

```chatu
unda bei_na_kodi(bei, kodi=18):
    rudisha bei + bei * kodi / 100

andika(bei_na_kodi(1000))
andika(bei_na_kodi(1000, kodi=10))
```

## Kazi inayoita kazi nyingine

```chatu
unda ni_shufwa(n):
    rudisha n % 2 == 0

unda hesabu_shufwa(namba_zote):
    idadi = 0
    kwa n katika namba_zote:
        kama ni_shufwa(n):
            idadi = idadi + 1
    rudisha idadi

andika(hesabu_shufwa([3, 8, 12, 7, 20]))
```

## Zoezi

Andika kazi `wastani(alama)` inayopokea orodha ya alama na kurudisha wastani wake.
