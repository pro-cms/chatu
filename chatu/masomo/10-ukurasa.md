# Somo la 10: Ukurasa wako wa kwanza

Moduli ya `vipengele` hutengeneza ukurasa wa tovuti wenye mwonekano wa kisasa. Wewe unataja vipengele unavyotaka; mpangilio na rangi vimekwisha andaliwa.

```
kutoka vipengele leta Ukurasa, Kichwa, Aya, Orodha, Jedwali, Kadi, Safu

ukurasa = Ukurasa("Mgahawa wa Mama Asha", rangi="machungwa")
ukurasa.ongeza(
    Kichwa("Karibu Mgahawa wa Mama Asha"),
    Aya("Tunapika chakula cha nyumbani kila siku."),
    Kichwa("Vyakula vya leo", ngazi=2),
    Jedwali(
        ["Chakula", "Bei"],
        [["Wali na maharage", 3000], ["Ugali na samaki", 5000], ["Chipsi mayai", 3500]],
    ),
    Safu(
        Kadi("Saa za kazi", Aya("Jumatatu hadi Jumamosi, saa 1 asubuhi hadi saa 3 usiku.")),
        Kadi("Mahali", Aya("Mtaa wa Uhuru, karibu na soko.")),
    ),
)
ukurasa.fungua()
```

`ukurasa.fungua()` hufungua ukurasa kwenye kivinjari chako. `ukurasa.hifadhi("mgahawa.html")` huuhifadhi kwenye faili.

## Vipengele vilivyopo

| Kipengele | Kazi yake |
| --- | --- |
| `Kichwa(maandishi, ngazi=1)` | kichwa cha habari |
| `Aya(maandishi)` | aya ya maandishi |
| `Kiungo(maandishi, anwani)` | kiungo cha kwenda ukurasa mwingine |
| `Picha(anwani, maelezo)` | picha |
| `Orodha(vitu, namba=Uongo)` | orodha ya vitu |
| `Jedwali(vichwa, safu)` | jedwali |
| `Kadi(kichwa, ...)` | kisanduku chenye kichwa |
| `Safu(...)` | vipengele kando kwa kando |
| `Tahadhari(maandishi, aina="taarifa")` | ujumbe wenye rangi |
| `Kitufe(maandishi, anwani)` | kitufe |
| `Fomu(...)`, `Ingizo`, `EneoLaMaandishi`, `Chaguo`, `Tiki` | fomu ya kujaza |

Rangi zilizopo: `"kijani"`, `"buluu"`, `"nyekundu"`, `"zambarau"`, `"machungwa"`, `"nyeusi"`.

## Menyu

```
ukurasa = Ukurasa("Duka", menyu=[("Nyumbani", "/"), ("Bidhaa", "/bidhaa/")])
```

## Zoezi

Tengeneza ukurasa unaokutambulisha: jina lako, unachopenda (orodha), na jedwali la ratiba yako ya wiki.
