# Chatu

Chatu ni lugha ya programu kwa Kiswahili. Maneno ya lugha, vijengwa, makosa, moduli na zana za kutengeneza tovuti vyote vina majina ya Kiswahili, ili mtu ajifunze kuandika programu bila kuhitaji Kiingereza.

- Tovuti na masomo: https://pro-cms.github.io/chatu/
- Jaribu ndani ya kivinjari: https://pro-cms.github.io/chatu/jaribu.html

```
fafanua salamu(jina):
    kama jina == "":
        rudisha "Habari, mgeni!"
    vinginevyo:
        rudisha f"Habari, {jina}!"

kwa jina katika ["Asha", "Juma", ""]:
    andika(salamu(jina))
```

## Kusakinisha

Unahitaji Python 3.12 au mpya zaidi.

```
pip install "chatu[tovuti] @ git+https://github.com/pro-cms/chatu"
```

Au, kwenye macOS na Linux, tumia hati ya kusakinisha iliyomo humu:

```
sh sakinisha.sh
```

## Amri

Amri hufuata mpangilio wa Kiswahili: kitenzi kwanza.

| Amri | Kazi yake |
| --- | --- |
| `chatu` | fungua dirisha la maingiliano |
| `chatu endesha programu.sw` | endesha programu |
| `chatu tekeleza "andika(2 + 2)"` | endesha msimbo ulioandikwa hapo hapo |
| `chatu onyesha masomo` | orodhesha masomo |
| `chatu onyesha somo 1` | onyesha somo |
| `chatu onyesha maneno` | onyesha maneno ya lugha |
| `chatu anzisha tovuti duka` | anzisha tovuti mpya |
| `chatu anzisha programu vitabu` | ongeza programu ndani ya tovuti |
| `chatu andaa hifadhidata` | hifadhi mabadiliko ya miundo |
| `chatu unda msimamizi` | unda mtumiaji wa usimamizi |
| `chatu endesha tovuti` | endesha tovuti |
| `chatu kagua tovuti` | kagua kama tovuti ina tatizo |

## Yaliyomo

- **Lugha ya msingi:** maneno yote ya lugha, vijengwa vyote, makosa yote, na njia zote za maandishi, orodha, kamusi, seti, namba na faili.
- **Maktaba:** moduli 34 za kawaida kwa Kiswahili (`hisabati`, `nasibu`, `tarehe`, `json`, `csv`, `njia`, `mfumo`, `ruwaza`, `takwimu`, `mikusanyiko`, ...).
- **Makosa:** ujumbe wa makosa kwa Kiswahili, pamoja na pendekezo la jina sahihi.
- **Tovuti:** miundo, mitazamo, fomu, usimamizi na violezo vya Django kwa Kiswahili.
- **Vipengele:** moduli ya `vipengele` ya kutengeneza kurasa bila HTML wala CSS.
- **Masomo:** masomo 11, kwenye amri na kwenye tovuti.

## Kanuni kuu

Majina anayoyatunga mtumiaji hayabadilishwi kamwe. Chatu hutafsiri tu majina ya lugha na ya maktaba, kwa kuangalia aina halisi ya kila kitu wakati programu inaendeshwa. Kwa hiyo kigeu chako cha `jumla` au uga wako wa `jina` hubaki vilevile.

## Muundo wa msimbo

| Mahali | Kazi yake |
| --- | --- |
| `chatu/kamusi/` | maneno yote: `msingi.py`, `maktaba.py`, `tovuti.py` |
| `chatu/mtafsiri.py` | huandaa msimbo wa Chatu ili uendeshwe |
| `chatu/injini.py` | hutafsiri majina wakati wa kuendesha |
| `chatu/makosa.py`, `chatu/ujumbe.py` | makosa kwa Kiswahili |
| `chatu/tovuti/` | daraja la Django, violezo, kurasa za makosa, amri |
| `chatu/maktaba/` | moduli za Chatu yenyewe (`vipengele`, nyongeza za `tarehe`) |
| `chatu/masomo/` | masomo |
| `zana/jenga_hati.py` | hujenga tovuti ya maelezo ndani ya `docs/` |
| `majaribio/` | majaribio |

Kubadilisha neno ni mstari mmoja kwenye `chatu/kamusi/`.

## Ambayo bado

- Maneno yaliyochaguliwa yanahitaji kupitiwa na wazungumzaji wa Kiswahili. Pendekeza neno bora kwenye [GitHub](https://github.com/pro-cms/chatu/issues).
- Moduli za Python ambazo hazimo kwenye kamusi bado zina majina ya Kiingereza.
- Ujumbe wa makosa usiojulikana na Chatu huonekana kwa Kiingereza.
- Violezo vya tovuti bado hutumia vitambulisho vya HTML; moduli ya `vipengele` ndiyo njia isiyohitaji HTML.
- `"{}".umbiza(Kweli)` na `"%s" % Kweli` hutoa `True`.
- Moduli ya michoro (`turtle`) na kisakinishi cha Windows bado.

## Majaribio

```
python3.13 -m unittest discover majaribio
```

Majaribio ya tovuti yanahitaji Django; bila hiyo yanarukwa.

## Leseni

MIT. Tazama `LICENSE`.
