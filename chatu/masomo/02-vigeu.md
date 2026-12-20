# Somo la 2: Vigeu na aina za data

Kigeu ni jina unalolipa thamani ili uitumie baadaye.

```chatu
jina = "Asha"
umri = 20
andika(jina, "ana miaka", umri)
umri = umri + 1
andika("Mwakani atakuwa na", umri)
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
andika(aina("Habari"))
andika(aina(25))
andika(aina(2.5))
andika(aina(Kweli))
```

## Kubadilisha aina

```chatu
bei = "1500"
jumla = namba(bei) * 2
andika(jumla)
andika("Jumla ni " + maandishi(jumla))
```

## Maandishi ya f

Herufi `f` kabla ya nukuu hukuruhusu kuweka vigeu ndani ya maandishi kwa mabano `{}`:

```chatu
jina = "Juma"
bei = 2500
andika(f"{jina} amelipa shilingi {bei}")
andika(f"Nusu yake ni {bei / 2}")
```

## Kupokea jibu kutoka kwa mtumiaji

`ingiza` husubiri mtumiaji aandike, kisha hurudisha alichoandika kama maandishi:

```
jina = ingiza("Jina lako nani? ")
mwaka = namba(ingiza("Ulizaliwa mwaka gani? "))
andika(f"Habari {jina}, una miaka {2026 - mwaka}")
```

## Zoezi

Andika programu inayouliza urefu na upana wa shamba, kisha iandike eneo lake.
