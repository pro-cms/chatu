# Somo la 8: Faili na makosa

## Kuandika na kusoma faili

```chatu
pamoja fungua("orodha.txt", "andika") iwe faili:
    faili.andika("mkate\n")
    faili.andika("maziwa\n")

pamoja fungua("orodha.txt") iwe faili:
    kwa mstari katika faili:
        andika(mstari.nyoa())
```

Hali za kufungua faili ni `"soma"` (kawaida), `"andika"` (hufuta yaliyokuwepo) na `"ongeza"` (huandika mwishoni). `pamoja` hufunga faili lenyewe ukimaliza.

## Makosa

Programu ikikutana na tatizo, Chatu hueleza kosa na mstari lilipotokea:

```
Ufuatiliaji wa kosa (hatua ya mwisho iko chini):
  Faili "hesabu.sw", mstari 2, katika <moduli>
    andika(10 / idadi)
KosaLaKugawaKwaSifuri: kugawa kwa sifuri
```

Soma mstari wa mwisho kwanza: unasema nini kimeharibika.

## Kushughulikia makosa

```chatu
fafanua gawa_salama(a, b):
    jaribu:
        rudisha a / b
    isipokuwa KosaLaKugawaKwaSifuri:
        andika("Huwezi kugawa kwa sifuri")
        rudisha Hakuna

andika(gawa_salama(10, 2))
andika(gawa_salama(10, 0))
```

```chatu
jaribu:
    umri = namba("ishirini")
isipokuwa KosaLaThamani iwe kosa:
    andika("Hiyo si namba:", kosa)
hatimaye:
    andika("Tumemaliza")
```

Makosa yanayotokea zaidi:

| Kosa | Chanzo chake |
| --- | --- |
| `KosaLaJina` | umetumia jina ambalo halijafafanuliwa |
| `KosaLaAina` | umechanganya aina, kama maandishi na namba |
| `KosaLaThamani` | thamani haifai, kama `namba("abc")` |
| `KosaLaFaharasa` | faharasa iko nje ya orodha |
| `KosaLaUfunguo` | ufunguo haumo kwenye kamusi |
| `KosaLaFailiHalipo` | faili halipo |

## Zoezi

Andika programu inayouliza namba mbili na kuzigawa. Mtumiaji akiandika kisicho namba, mwombe ajaribu tena.
