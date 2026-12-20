# Somo la 11: Tovuti kamili

Ukurasa mmoja ni faili tu. Tovuti kamili huhifadhi data, hupokea fomu na ina ukurasa wa usimamizi.

## Kuanzisha

```
chatu anzisha tovuti duka
cd duka
chatu anzisha programu bidhaa
chatu andaa hifadhidata
chatu unda msimamizi
chatu endesha tovuti
```

Fungua `http://127.0.0.1:8000/` kwenye kivinjari. Ukurasa wa usimamizi uko `/usimamizi/`.

## Faili za tovuti

| Faili | Kazi yake |
| --- | --- |
| `mipangilio.sw` | mipangilio ya tovuti |
| `anwani.sw` | anwani ipi inaonyesha ukurasa upi |
| `mitazamo.sw` | kazi zinazotengeneza kurasa |
| `bidhaa/miundo.sw` | data inayohifadhiwa |
| `bidhaa/usimamizi.sw` | kinachoonekana kwenye usimamizi |

## Miundo: data yako

Kila darasa la muundo ni jedwali kwenye hifadhidata:

```
kutoka tovuti leta miundo

darasa Bidhaa(miundo.Muundo):
    jina = miundo.UgaWaMaandishi(urefu_wa_juu=100)
    bei = miundo.UgaWaNamba()
    ipo_dukani = miundo.UgaWaBuli(chaguo_msingi=Kweli)

    unda __maandishi__(binafsi):
        rudisha binafsi.jina
```

Kila unapobadilisha miundo, endesha `chatu andaa hifadhidata`.

## Kutafuta na kuhifadhi

```
Bidhaa.vitu.tengeneza(jina="Sukari", bei=3200)

zote = Bidhaa.vitu.zote()
rahisi = Bidhaa.vitu.chuja(bei__ndogo_kuliko=5000).panga_kwa("bei")
sukari = Bidhaa.vitu.pata(jina="Sukari")
sukari.bei = 3500
sukari.hifadhi()
```

Viambishi vya kuchuja: `__ina`, `__inaanza_na`, `__kubwa_kuliko`, `__ndogo_kuliko`, `__kubwa_au_sawa`, `__ndogo_au_sawa`, `__mojawapo`, `__ni_tupu`.

## Mtazamo: kutengeneza ukurasa

```
kutoka tovuti.vipengele leta Ukurasa, Kichwa, Jedwali
kutoka .miundo leta Bidhaa

unda orodha_ya_bidhaa(ombi):
    ukurasa = Ukurasa("Bidhaa")
    ukurasa.ongeza(
        Kichwa("Bidhaa zetu"),
        Jedwali(["Jina", "Bei"], [[b.jina, b.bei] kwa b katika Bidhaa.vitu.zote()]),
    )
    rudisha ukurasa.jibu(ombi)
```

## Fomu

```
kutoka tovuti.mkato leta elekeza
kutoka tovuti.vipengele leta Ukurasa, Fomu, Ingizo

unda ongeza_bidhaa(ombi):
    kama ombi.imetumwa:
        Bidhaa.vitu.tengeneza(jina=ombi.TUMA["jina"], bei=namba(ombi.TUMA["bei"]))
        rudisha elekeza("/bidhaa/")
    ukurasa = Ukurasa("Ongeza bidhaa")
    ukurasa.ongeza(Fomu(Ingizo("jina", "Jina"), Ingizo("bei", "Bei", aina="namba"),
                        kitufe="Hifadhi"))
    rudisha ukurasa.jibu(ombi)
```

## Anwani

```
kutoka tovuti.anwani leta njia
kutoka . leta mitazamo

mifumo_ya_anwani = [
    njia("", mitazamo.orodha_ya_bidhaa),
    njia("ongeza/", mitazamo.ongeza_bidhaa),
    njia("<namba:kitambulisho>/", mitazamo.bidhaa_moja),
]
```

## Zoezi

Ongeza uga `maelezo` kwenye `Bidhaa`, andaa hifadhidata, na uonyeshe maelezo kwenye jedwali.
