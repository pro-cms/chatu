# Chatu

Chatu ni lugha ya programu kwa Kiswahili. Maneno ya lugha, vijengwa, makosa, moduli na zana za kutengeneza tovuti vyote vina majina ya Kiswahili, ili mtu ajifunze kuandika programu bila kuhitaji Kiingereza.

- Tovuti na masomo: https://pro-cms.github.io/chatu/
- Marejeo ya kila neno: https://pro-cms.github.io/chatu/marejeo.html
- Jaribu ndani ya kivinjari: https://pro-cms.github.io/chatu/jaribu.html

```
fafanua salamu(jina):
    kama jina == "":
        rudisha "Habari, mgeni!"
    sivyo:
        rudisha f"Habari, {jina}!"

kwa jina katika ["Asha", "Juma", ""]:
    andika(salamu(jina))
```

## Kusakinisha

Kwenye macOS na Linux, bandika mstari huu kwenye dirisha la amri:

```
curl -fsSL https://pro-cms.github.io/chatu/sakinisha.sh | sh
```

Kwenye Windows, ndani ya PowerShell:

```
irm https://pro-cms.github.io/chatu/sakinisha.ps1 | iex
```

Kisakinishi huweka Chatu ndani ya `~/.chatu`. Chatu huhitaji Python 3.12 au mpya zaidi; isipokuwepo, kisakinishi huileta chenyewe. Mwongozo kamili: https://pro-cms.github.io/chatu/sakinisha.html

Kwa `pip`:

```
pip install "chatu[tovuti] @ https://github.com/pro-cms/chatu/archive/refs/heads/main.zip"
```

## Kihariri

Kiendelezi cha VS Code kimo ndani ya Chatu. Kinapaka msimbo rangi, kinaeleza neno ukiligusa, kinakamilisha maneno, kinaendesha programu kwa F5 na kinaonyesha makosa ya sintaksia kwa Kiswahili.

```
chatu sakinisha kihariri
```

## Msaada ndani ya lugha

Kila neno la lugha, kijengwa, kosa, njia na jina la moduli lina maelezo ya Kiswahili.

```
chatu eleza kwa
chatu eleza orodha.ongeza
chatu eleza KosaLaJina
```

Ndani ya programu au dirisha la maingiliano: `msaada(andika)`, `msaada("kwa")`, `msaada(orodha)`.

## Amri

Amri hufuata mpangilio wa Kiswahili: kitenzi kwanza.

| Amri | Kazi yake |
| --- | --- |
| `chatu` | fungua dirisha la maingiliano |
| `chatu endesha programu.sw` | endesha programu |
| `chatu tekeleza "andika(2 + 2)"` | endesha msimbo ulioandikwa hapo hapo |
| `chatu kagua programu.sw` | kagua sintaksia bila kuendesha |
| `chatu eleza neno` | eleza neno lolote |
| `chatu sakinisha kihariri` | weka kiendelezi cha Chatu kwenye VS Code |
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
- **Maelezo:** maelezo ya Kiswahili ya kila neno (zaidi ya 1,800), ndani ya `msaada()`, `chatu eleza`, kihariri na tovuti.
- **Kihariri:** kiendelezi cha VS Code chenye rangi, maelezo, ukamilishaji na vifupisho.
- **Masomo:** masomo 11, kwenye amri na kwenye tovuti.

## Kanuni kuu

Majina anayoyatunga mtumiaji hayabadilishwi kamwe. Chatu hutafsiri tu majina ya lugha na ya maktaba, kwa kuangalia aina halisi ya kila kitu wakati programu inaendeshwa. Kwa hiyo kigeu chako cha `jumla` au uga wako wa `jina` hubaki vilevile.

## Muundo wa msimbo

| Mahali | Kazi yake |
| --- | --- |
| `chatu/kamusi/` | maneno yote: `msingi.py`, `maktaba.py`, `tovuti.py` |
| `chatu/mtafsiri.py` | huandaa msimbo wa Chatu ili uendeshwe |
| `chatu/injini.py` | hutafsiri majina wakati wa kuendesha |
| `chatu/maelezo/` | maelezo ya kila neno: `lugha.py`, `aina.py`, `maktaba.py`, `tovuti.py` |
| `chatu/msaada.py` | `msaada()` na `chatu eleza` |
| `chatu/makosa.py`, `chatu/ujumbe.py` | makosa kwa Kiswahili |
| `chatu/tovuti/` | daraja la Django, violezo, kurasa za makosa, amri |
| `chatu/maktaba/` | moduli za Chatu yenyewe (`vipengele`, nyongeza za `tarehe`) |
| `chatu/masomo/` | masomo |
| `kihariri/vscode/` | kiendelezi cha VS Code |
| `zana/jenga_kihariri.py` | hujenga sarufi ya rangi na faili la `.vsix` kutoka kwenye kamusi |
| `zana/jenga_hati.py`, `zana/marejeo.py` | hujenga tovuti ya maelezo ndani ya `docs/` |
| `majaribio/` | majaribio |

Kubadilisha neno ni mstari mmoja kwenye `chatu/kamusi/`, na maelezo yake kwenye `chatu/maelezo/`. Kisha endesha `python3.13 zana/jenga_kihariri.py` na `python3.13 zana/jenga_hati.py`; majaribio hukataa neno lisilo na maelezo.

## Ambayo bado

- Maneno yaliyochaguliwa yanahitaji kupitiwa na wazungumzaji wa Kiswahili. Pendekeza neno bora kwenye [GitHub](https://github.com/pro-cms/chatu/issues).
- Moduli za Python ambazo hazimo kwenye kamusi bado zina majina ya Kiingereza.
- Ujumbe wa makosa usiojulikana na Chatu huonekana kwa Kiingereza.
- Violezo vya tovuti bado hutumia vitambulisho vya HTML; moduli ya `vipengele` ndiyo njia isiyohitaji HTML.
- `"{}".umbiza(Kweli)` na `"%s" % Kweli` hutoa `True`.
- Kisakinishi cha Windows (`sakinisha.ps1`) kimeandikwa lakini hakijajaribiwa kwenye Windows.
- Kiendelezi cha VS Code bado hakimo kwenye soko la VS Code; husakinishwa kwa `chatu sakinisha kihariri`.
- Moduli ya michoro (`turtle`) bado.

## Majaribio

```
python3.13 -m unittest discover majaribio
```

Majaribio ya tovuti yanahitaji Django; bila hiyo yanarukwa.

## Leseni

MIT. Tazama `LICENSE`.
