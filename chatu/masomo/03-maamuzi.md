# Somo la 3: Maamuzi

Programu hufanya uamuzi kwa neno `kama`. Mistari iliyo chini yake, iliyosogezwa ndani kwa nafasi nne, huendeshwa tu sharti likiwa `Kweli`.

```chatu
umri = 17
kama umri >= 18:
    chapa("Unaweza kupiga kura")
vinginevyo:
    chapa("Bado hujafikia umri wa kupiga kura")
```

## Masharti kadhaa

```chatu
alama = 72
kama alama >= 80:
    daraja = "A"
au_kama alama >= 60:
    daraja = "B"
au_kama alama >= 40:
    daraja = "C"
vinginevyo:
    daraja = "F"
chapa(f"Daraja lako ni {daraja}")
```

## Alama za kulinganisha

| Alama | Maana |
| --- | --- |
| `==` | ni sawa na |
| `!=` | si sawa na |
| `<`, `>` | ndogo kuliko, kubwa kuliko |
| `<=`, `>=` | ndogo au sawa, kubwa au sawa |

Kumbuka: `=` moja huweka thamani, `==` mbili hulinganisha.

## Kuunganisha masharti

```chatu
umri = 25
ana_kitambulisho = Kweli
kama umri >= 18 na ana_kitambulisho:
    chapa("Karibu ndani")
kama umri < 13 au umri > 65:
    chapa("Unapata punguzo")
kama si ana_kitambulisho:
    chapa("Lete kitambulisho")
```

## Zoezi

Andika programu inayopokea namba na kusema kama ni shufwa au witiri. Dokezo: namba shufwa ikigawanywa kwa 2 baki yake ni 0.
