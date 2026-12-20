# Somo la 5: Orodha na kamusi

## Orodha

Orodha hushika vitu vingi kwa mpangilio. Kitu cha kwanza kina faharasa 0.

```chatu
matunda = ["embe", "chungwa", "ndizi"]
andika(matunda[0])
andika(urefu(matunda))

matunda.ongeza("nanasi")
matunda.ondoa("chungwa")
matunda.panga()
andika(matunda)
andika("embe" katika matunda)
```

Njia zinazotumika zaidi:

| Njia | Kazi yake |
| --- | --- |
| `ongeza(kitu)` | huongeza mwishoni |
| `chomeka(nafasi, kitu)` | huingiza mahali fulani |
| `ondoa(kitu)` | huondoa kitu |
| `chomoa()` | huondoa cha mwisho na kukirudisha |
| `panga()` | hupanga |
| `pindua()` | hugeuza mpangilio |

Vijengwa `jumla`, `kubwa_zaidi` na `ndogo_zaidi` hufanya kazi na orodha za namba:

```chatu
alama = [65, 80, 72, 91]
andika(jumla(alama) / urefu(alama))
andika(kubwa_zaidi(alama), ndogo_zaidi(alama))
```

Kipande cha orodha huchukuliwa kwa `[mwanzo:mwisho]`:

```chatu
namba_zote = [10, 20, 30, 40, 50]
andika(namba_zote[1:3])
andika(namba_zote[-1])
```

## Kamusi

Kamusi huunganisha ufunguo na thamani yake.

```chatu
bei = {"mkate": 1500, "maziwa": 2000}
andika(bei["mkate"])
bei["sukari"] = 3200
kwa bidhaa, shilingi katika bei.vipengele():
    andika(f"{bidhaa}: {shilingi}")
andika(bei.pata("chumvi", 0))
```

`pata` hurudisha thamani ya pili kama ufunguo haupo, badala ya kutoa kosa.

## Orodha kwa mstari mmoja

```chatu
mraba = [n * n kwa n katika masafa(1, 6)]
andika(mraba)
shufwa = [n kwa n katika masafa(10) kama n % 2 == 0]
andika(shufwa)
```

## Zoezi

Tengeneza kamusi ya majina ya wanafunzi watatu na alama zao. Andika jina la mwenye alama kubwa zaidi.
