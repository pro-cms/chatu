# Somo la 4: Vitanzi

Kitanzi hurudia maagizo mara nyingi.

## Kitanzi cha `kwa`

```chatu
kwa namba_ya_sasa katika masafa(5):
    andika("Mzunguko wa", namba_ya_sasa)
```

`masafa(5)` hutoa namba 0 hadi 4. `masafa(1, 6)` hutoa 1 hadi 5.

```chatu
jumla_yote = 0
kwa i katika masafa(1, 11):
    jumla_yote = jumla_yote + i
andika("Jumla ya 1 hadi 10 ni", jumla_yote)
```

Kitanzi hiki hupitia pia herufi za maandishi na vitu vya orodha:

```chatu
kwa tunda katika ["embe", "chungwa", "ndizi"]:
    andika("Napenda", tunda)
```

## Kitanzi cha `wakati`

Hurudia muda wote sharti likiwa `Kweli`:

```chatu
salio = 1000
wakati salio > 0:
    andika("Salio:", salio)
    salio = salio - 400
andika("Salio limeisha")
```

## `vunja` na `endelea`

`vunja` husimamisha kitanzi. `endelea` huruka kwenda mzunguko unaofuata.

```chatu
kwa i katika masafa(1, 10):
    kama i == 3:
        endelea
    kama i == 6:
        vunja
    andika(i)
```

## Zoezi

Andika jedwali la kuzidisha la 7, kuanzia 7 x 1 hadi 7 x 12.
