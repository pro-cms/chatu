# Somo la 2: Vigeu na aina za data

Kigeu ni jina unalolipa thamani ili uitumie baadaye.

```chatu
jina = "Asha"
umri = 20
chapa(jina, "ana miaka", umri)
umri = umri + 1
chapa("Mwakani atakuwa na", umri)
```

## Aina za data

| Aina | Mfano | Maana |
| --- | --- | --- |
| `maandishi` | `"Habari"` | herufi na maneno |
| `namba` | `25` | namba kamili |
| `desimali` | `2.5` | namba yenye sehemu |
| `buli` | `Kweli`, `Uongo` | ndiyo au hapana |
| `Hakuna` | `Hakuna` | hakuna thamani |

```chatu
chapa(aina("Habari"))
chapa(aina(25))
chapa(aina(2.5))
chapa(aina(Kweli))
```

## Kubadilisha aina

```chatu
bei = "1500"
jumla = namba(bei) * 2
chapa(jumla)
chapa("Jumla ni " + maandishi(jumla))
```

## Maandishi ya f

Herufi `f` kabla ya nukuu hukuruhusu kuweka vigeu ndani ya maandishi kwa mabano `{}`:

```chatu
jina = "Juma"
bei = 2500
chapa(f"{jina} amelipa shilingi {bei}")
chapa(f"Nusu yake ni {bei / 2}")
```

## Kupokea jibu kutoka kwa mtumiaji

`ingiza` husubiri mtumiaji aandike, kisha hurudisha alichoandika kama maandishi:

```
jina = ingiza("Jina lako nani? ")
mwaka = namba(ingiza("Ulizaliwa mwaka gani? "))
chapa(f"Habari {jina}, una miaka {2026 - mwaka}")
```

## Zoezi

Andika programu inayouliza urefu na upana wa shamba, kisha ichape eneo lake.
