# Somo la 9: Moduli

Moduli ni mkusanyiko wa kazi zilizokwisha andikwa. Unaileta kwa neno `leta`.

```chatu
leta hisabati

andika(hisabati.kipeuo(144))
andika(hisabati.pai)
andika(hisabati.dari(4.2), hisabati.sakafu(4.8))
```

## Bahati nasibu

```
leta nasibu

andika(nasibu.namba_nasibu(1, 6))
andika(nasibu.chagua(["mwamba", "karatasi", "mkasi"]))
```

## Tarehe

```chatu
kutoka tarehe leta Tarehe, Kipindi, jina_la_siku, jina_la_mwezi

uhuru = Tarehe(1961, 12, 9)
andika(jina_la_siku(uhuru), uhuru.siku, jina_la_mwezi(uhuru), uhuru.mwaka)
andika(uhuru + Kipindi(siku=100))
```

`Tarehe.leo()` hutoa tarehe ya leo.

## Moduli nyingine

| Moduli | Kazi yake |
| --- | --- |
| `hisabati` | hesabu za juu |
| `nasibu` | namba na chaguo za bahati |
| `tarehe`, `muda` | tarehe, saa na kusubiri |
| `takwimu` | wastani, kati, mkengeuko |
| `json`, `csv` | kusoma na kuandika data |
| `njia`, `mfumo`, `mafaili` | faili na saraka |
| `ruwaza` | kutafuta ndani ya maandishi |
| `mikusanyiko`, `marudio` | zana za orodha na kamusi |
| `vipengele` | kurasa za tovuti |

Kuona yaliyomo kwenye moduli:

```
leta takwimu
msaada(takwimu)
```

## Moduli zako mwenyewe

Faili lolote la `.sw` ni moduli. Ukiwa na `zana.sw` yenye kazi `salimu`, faili jingine kwenye saraka hiyo hiyo linaweza kuandika:

```
leta zana
zana.salimu("Asha")
```

## Zoezi

Tengeneza mchezo: kompyuta ichague namba kati ya 1 na 20, mtumiaji abashiri hadi apate, akiambiwa kila mara kama namba yake ni kubwa au ndogo.
