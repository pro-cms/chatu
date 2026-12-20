"""Maelezo ya majina ya tovuti (Django)."""

from .zana import mistari

MODULI = mistari("""
tovuti: Maktaba kuu ya kutengeneza tovuti kamili: hifadhidata, kurasa, fomu na usimamizi. Mfano: kutoka tovuti leta miundo.
tovuti.miundo: Ina Muundo na aina zote za nyuga za kuelezea data inayohifadhiwa kwenye hifadhidata.
tovuti.anwani: Ina kazi za kuunganisha anwani za tovuti na mitazamo yake, kama njia na jumuisha.
tovuti.mkato: Njia fupi za kazi za kila siku za mtazamo: onyesha, elekeza na pata_au_404.
tovuti.majibu: Aina za majibu ambayo mtazamo humrudishia mtumiaji, pamoja na Kosa404 la ukurasa usiopatikana.
tovuti.fomu: Ina madarasa ya kutengeneza fomu, nyuga zake na vifaa vya kuingizia data.
tovuti.usimamizi: Ukurasa wa msimamizi uliotayarishwa: sajili miundo yako hapa ili uisimamie kwa kivinjari.
tovuti.mitazamo: Mitazamo ya madarasa iliyotayarishwa kwa kazi za kawaida: orodha, kitu kimoja, kuunda, kuhariri na kuondoa.
tovuti.watumiaji: Kazi za kuwatambua watumiaji: kuingia, kutoka nje na kuthibitisha jina na nywila.
tovuti.watumiaji.miundo: Miundo ya Mtumiaji na Kikundi inayohifadhi watumiaji wa tovuti kwenye hifadhidata.
tovuti.watumiaji.fomu: Fomu zilizotayarishwa za kujisajili na kuingia kwenye tovuti.
tovuti.watumiaji.vipambo: Vipambo vya kulinda mitazamo, kama lazima_aingie kinachomtaka mtumiaji aingie kwanza.
tovuti.watumiaji.mitazamo: Mitazamo iliyotayarishwa ya ukurasa wa kuingia na wa kutoka nje.
tovuti.ujumbe: Hutuma ujumbe mfupi wa mara moja kwa mtumiaji, unaoonekana kwenye ukurasa unaofuata.
tovuti.kurasa: Hugawa orodha ndefu katika kurasa ndogo ndogo kwa kutumia darasa Kurasa.
tovuti.makosa: Makosa yanayotolewa na zana za tovuti, kama KosaLaUthibitisho na KosaLaRuhusa.
tovuti.saa: Kazi za tarehe na saa zinazozingatia kanda ya saa ya tovuti: sasa, leo na wakati_wa_hapa.
tovuti.vipengele: Vipengele vya kujenga ukurasa bila kuandika HTML: Ukurasa, Kichwa, Aya, Jedwali, Fomu na vingine.
""")

MAJINA = {}
MADARASA = {}

# ------------------------------------------------------------------ miundo
MAJINA["django.db.models"] = mistari("""
Muundo: Darasa mama la kila jedwali la hifadhidata. Kila sifa yake ni safu ya jedwali. Mfano: darasa Kitabu(miundo.Muundo).
Meneja: Darasa la kitu kinachouliza hifadhidata kwa niaba ya muundo; kila muundo hupewa kimoja kiitwacho vitu.
UgaWaMaandishi: Safu ya maandishi mafupi yenye urefu wa juu uliowekwa. Mfano: jina = miundo.UgaWaMaandishi(urefu_wa_juu=100).
UgaWaMaandishiMarefu: Safu ya maandishi marefu yasiyo na kikomo cha urefu, kama maelezo au makala.
UgaWaNamba: Safu ya namba kamili isiyo na desimali. Mfano: bei = miundo.UgaWaNamba().
UgaWaNambaChanya: Safu ya namba kamili ambayo haikubali namba hasi; hukubali sifuri na kuendelea.
UgaWaNambaKubwa: Safu ya namba kamili kubwa sana, zinazozidi uwezo wa UgaWaNamba.
UgaWaDesimali: Safu ya namba yenye desimali ya kukadiria, inayofaa vipimo kama uzito au urefu.
UgaWaDesimaliKamili: Safu ya namba yenye desimali sahihi kabisa, inayofaa fedha. Huhitaji tarakimu_za_juu na nafasi_za_desimali.
UgaWaBuli: Safu inayohifadhi Kweli au Uongo. Mfano: ipo_dukani = miundo.UgaWaBuli(chaguo_msingi=Kweli).
UgaWaTarehe: Safu ya tarehe pekee: mwaka, mwezi na siku, bila saa.
UgaWaTareheNaSaa: Safu ya tarehe pamoja na saa. Mfano: tarehe = miundo.UgaWaTareheNaSaa(sasa_ikiundwa=Kweli).
UgaWaSaa: Safu ya saa ya siku pekee: saa, dakika na sekunde, bila tarehe.
UgaWaKipindi: Safu ya muda uliopita kati ya nyakati mbili, kama siku tatu au saa mbili.
UgaWaBaruaPepe: Safu ya maandishi inayokagua kwamba thamani ni anwani halali ya barua pepe.
UgaWaAnwani: Safu ya maandishi inayokagua kwamba thamani ni anwani halali ya tovuti (URL).
UgaWaJinaFupi: Safu ya jina fupi la kutumika ndani ya anwani: herufi, tarakimu, kistari na mstari wa chini tu.
UgaWaFaili: Safu ya faili lililopakiwa na mtumiaji; faili huhifadhiwa kwenye saraka na njia yake kwenye jedwali.
UgaWaPicha: Kama UgaWaFaili, lakini hukagua kwamba faili lililopakiwa ni picha halali.
UgaWaJSON: Safu inayohifadhi kamusi au orodha nzima kwa umbo la JSON.
UgaWaUUID: Safu ya kitambulisho kirefu cha kipekee duniani, kisichoweza kubashiriwa kama namba za mfululizo.
UgaWaKiotomatiki: Safu ya namba kamili inayojiongeza yenyewe kwa kila kitu kipya; hutumika kama ufunguo mkuu.
UgaMkubwaWaKiotomatiki: Kama UgaWaKiotomatiki, lakini hubeba namba kubwa zaidi. Ndio ufunguo mkuu unaowekwa usipotaja mwingine.
UfunguoWaNje: Safu inayounganisha kila kitu na kitu kimoja cha muundo mwingine. Mfano: mwandishi = miundo.UfunguoWaNje(Mwandishi, ikifutwa=miundo.FUTA_ZOTE).
UgaWaMmojaKwaMmoja: Uhusiano ambao kitu kimoja huunganishwa na kitu kimoja tu cha muundo mwingine, kama mtumiaji na wasifu wake.
UgaWaWengiKwaWengi: Uhusiano ambao kitu kinaweza kuunganishwa na vitu vingi vya muundo mwingine, na kinyume chake, kama vitabu na waandishi.
FUTA_ZOTE: Thamani ya ikifutwa: kitu kinachorejelewa kikifutwa, vitu vyote vinavyokirejelea navyo hufutwa.
LINDA: Thamani ya ikifutwa: huzuia kitu kisifutwe iwapo bado kuna vitu vinavyokirejelea; hutoa kosa.
WEKA_HAKUNA: Thamani ya ikifutwa: kitu kinachorejelewa kikifutwa, uga huwekwa Hakuna. Uga lazima uwe na hakuna_inaruhusiwa=Kweli.
WEKA_MSINGI: Thamani ya ikifutwa: kitu kinachorejelewa kikifutwa, uga hurudishwa kwenye thamani yake ya chaguo_msingi.
USIFANYE_KITU: Thamani ya ikifutwa: zana za tovuti hazichukui hatua yoyote; hifadhidata yenyewe inaweza kutoa kosa.
Q: Hujenga sharti la kuchuja linaloweza kuunganishwa kwa | (au), & (na) na ~ (si). Mfano: Kitabu.vitu.chuja(Q(mwaka=2024) | Q(bei__ndogo_kuliko=5000)).
F: Hurejelea thamani ya uga mwingine ndani ya hifadhidata yenyewe. Mfano: Bidhaa.vitu.sasisha(bei=F("bei") + 100).
Idadi: Huhesabu vitu vinavyohusiana, ndani ya jumlisha au kokotoa. Mfano: Mwandishi.vitu.kokotoa(vitabu_vyake=Idadi("kitabu")).
Jumla: Hujumlisha thamani za uga wa namba. Mfano: Bidhaa.vitu.jumlisha(jumla=Jumla("bei")).
Wastani: Hukokotoa wastani wa thamani za uga wa namba. Mfano: Bidhaa.vitu.jumlisha(wastani=Wastani("bei")).
KubwaZaidi: Hupata thamani kubwa kuliko zote za uga. Mfano: Bidhaa.vitu.jumlisha(juu=KubwaZaidi("bei")).
NdogoZaidi: Hupata thamani ndogo kuliko zote za uga. Mfano: Bidhaa.vitu.jumlisha(chini=NdogoZaidi("bei")).
Thamani: Huweka thamani ya kawaida, kama namba au maandishi, ndani ya swali la hifadhidata. Mfano: kokotoa(aina=Thamani("mpya")).
Faharasa: Huiomba hifadhidata iandae faharasa ya nyuga fulani ili utafutaji uwe wa haraka. Huwekwa kwenye faharasa ya Maelezo.
KizuiziChaKipekee: Sharti la hifadhidata linalozuia vitu viwili kuwa na thamani zilezile kwenye nyuga zilizotajwa. Huwekwa kwenye vizuizi vya Maelezo.
ChaguoZaMaandishi: Darasa mama la kuorodhesha chaguo zinazoruhusiwa za uga wa maandishi, kila moja na lebo yake ya kuonyesha.
ChaguoZaNamba: Darasa mama la kuorodhesha chaguo zinazoruhusiwa za uga wa namba, kila moja na lebo yake ya kuonyesha.
""")

MADARASA["django.db.models.base.Model"] = mistari("""
hifadhi: Huandika kitu hiki kwenye hifadhidata: hukiunda kama ni kipya, hukisasisha kama kipo. Mfano: sukari.hifadhi().
ondoa: Hufuta kitu hiki kwenye hifadhidata. Hurudisha idadi ya vilivyofutwa na kamusi ya idadi kwa kila muundo.
kagua: Kazi unayoweza kuiandika upya ili kukagua nyuga kadhaa kwa pamoja; itoe KosaLaUthibitisho data ikiwa na tatizo.
kagua_kamili: Hukagua nyuga zote za kitu, kisha huita safisha na kukagua upekee. Hutoa KosaLaUthibitisho kukiwa na tatizo.
soma_upya: Husoma tena thamani za kitu hiki kutoka kwenye hifadhidata, na kufuta mabadiliko ambayo hayajahifadhiwa.
ufunguo_mkuu: Thamani ya ufunguo mkuu wa kitu, yaani namba yake ya kipekee kwenye jedwali, hata uga wake ukiwa na jina jingine.
kitambulisho: Namba ya kipekee ambayo hifadhidata humpa kila kitu kinapohifadhiwa mara ya kwanza. Ni Hakuna kabla ya kuhifadhiwa.
vitu: Meneja wa muundo: mlango wa kuuliza hifadhidata. Mfano: Kitabu.vitu.zote() au Kitabu.vitu.chuja(mwaka=2024).
Maelezo: Darasa dogo ndani ya muundo linaloweka mipangilio ya jedwali, kama mpangilio na jina_la_kuonyesha.
KosaLaKutokuwepo: Kosa linalotolewa na pata pale hakuna kitu kinachotimiza masharti. Mfano: isipokuwa Kitabu.KosaLaKutokuwepo.
KosaLaVingi: Kosa linalotolewa na pata pale vitu zaidi ya kimoja vinatimiza masharti, ilhali kilitarajiwa kimoja tu.
pata_anwani_kamili: Kazi unayoiandika ndani ya muundo irudishe anwani ya ukurasa wa kitu hicho. Mfano: rudisha anwani_ya("vitabu:kitabu", hoja=[binafsi.kitambulisho]).
""")

MADARASA["django.db.models.base.Model.Meta"] = mistari("""
mpangilio: Orodha ya nyuga za kupangia vitu vinaposomwa; kistari mbele ya jina hupanga kwa kushuka. Mfano: mpangilio = ["-tarehe"].
jina_la_kuonyesha: Jina la muundo kwa umoja linalosomeka kwa binadamu, kama linavyoonekana kwenye usimamizi. Mfano: "kitabu".
jina_la_wingi: Jina la muundo kwa wingi linaloonekana kwenye usimamizi. Mfano: jina_la_wingi = "vitabu".
jina_la_jedwali: Jina la jedwali litakalotumika ndani ya hifadhidata, badala ya lile linalotungwa kiotomatiki.
ya_kipekee_pamoja: Orodha ya nyuga ambazo thamani zake kwa pamoja haziruhusiwi kujirudia. Mfano: [["jina", "mwandishi"]].
vizuizi: Orodha ya masharti ambayo hifadhidata itayalinda, kama KizuiziChaKipekee.
faharasa: Orodha ya Faharasa ambazo hifadhidata itaziandaa ili kuharakisha utafutaji kwenye nyuga zilizotajwa.
dhahania: Ikiwa Kweli, muundo hauundiwi jedwali; hutumika tu kama darasa mama la kurithiwa na miundo mingine.
jina_la_programu: Jina la programu ambayo muundo huu ni sehemu yake, iwapo umeandikwa nje ya saraka ya programu hiyo.
ya_karibuni_kwa: Jina la uga, kwa kawaida wa tarehe, unaotumiwa na wa_karibuni na wa_zamani bila kutajiwa hoja.
ruhusa: Orodha ya ruhusa za ziada za muundo, kila moja ikiwa jozi ya jina na maelezo yake.
""")

_MASWALI = mistari("""
zote: Hurudisha vitu vyote vya muundo vilivyomo kwenye hifadhidata. Mfano: Kitabu.vitu.zote().
chuja: Hurudisha vitu vinavyotimiza masharti yote yaliyotolewa. Mfano: Kitabu.vitu.chuja(mwaka=2024, jina__ina="chatu").
bila: Hurudisha vitu visivyotimiza masharti; ni kinyume cha chuja. Mfano: Kitabu.vitu.bila(mwaka=2024).
pata: Hurudisha kitu kimoja tu kinachotimiza masharti. Hutoa KosaLaKutokuwepo kisipopatikana, na KosaLaVingi vikipatikana zaidi ya kimoja.
tengeneza: Hutengeneza kitu kipya, hukihifadhi kwenye hifadhidata na kukirudisha. Mfano: Bidhaa.vitu.tengeneza(jina="Sukari", bei=3200).
pata_au_tengeneza: Hutafuta kitu chenye masharti hayo; kisipopatikana hukiunda. Hurudisha jozi: kitu, na Kweli kama kimeundwa.
sasisha_au_tengeneza: Husasisha kitu kinachotimiza masharti kwa thamani za chaguo_msingi_za; kisipopatikana hukiunda. Hurudisha jozi: kitu, na Kweli kama kimeundwa.
panga_kwa: Hupanga vitu kwa uga uliotajwa; kistari mbele ya jina hupanga kwa kushuka. Mfano: Bidhaa.vitu.panga_kwa("-bei").
idadi: Hurudisha namba ya vitu vilivyomo, kwa kuihesabu ndani ya hifadhidata. Mfano: Kitabu.vitu.chuja(mwaka=2024).idadi().
ipo: Hurudisha Kweli kama kuna angalau kitu kimoja, la sivyo Uongo. Mfano: kama vitabu.ipo().
wa_kwanza: Hurudisha kitu cha kwanza kwa mpangilio uliopo, au Hakuna kama hakuna kitu chochote.
wa_mwisho: Hurudisha kitu cha mwisho kwa mpangilio uliopo, au Hakuna kama hakuna kitu chochote.
kama_kamusi: Hurudisha kamusi badala ya vitu, kila kamusi ikiwa na nyuga zilizotajwa. Mfano: Kitabu.vitu.kama_kamusi("jina", "mwaka").
kama_orodha: Hurudisha thamani za nyuga zilizotajwa bila majina yake. Mfano: Kitabu.vitu.kama_orodha("jina", bapa=Kweli) hutoa majina pekee.
sasisha: Hubadilisha nyuga za vitu vyote vilivyomo kwa mara moja na kurudisha idadi yake. Mfano: Bidhaa.vitu.chuja(bei=0).sasisha(ipo_dukani=Uongo).
tofauti: Huondoa matokeo yanayojirudia, ili kila moja libaki mara moja tu.
pindua: Hugeuza mpangilio wa vitu, cha mwisho kiwe cha kwanza. Hufanya kazi pale tu vitu vimepangwa.
bila_kitu: Hurudisha seti tupu isiyo na kitu chochote, bila kuuliza hifadhidata.
jumlisha: Hukokotoa muhtasari wa vitu vyote na kurudisha kamusi. Mfano: Bidhaa.vitu.jumlisha(jumla=Jumla("bei")) hutoa {"jumla": 9500}.
kokotoa: Humwongezea kila kitu sifa mpya iliyokokotolewa na hifadhidata. Mfano: Mwandishi.vitu.kokotoa(vitabu_vyake=Idadi("kitabu")).
leta_husiani: Huleta pamoja na kila kitu kile kinachorejelewa na UfunguoWaNje, kwa swali moja badala ya mengi. Mfano: Kitabu.vitu.leta_husiani("mwandishi").
leta_husiani_mapema: Huleta mapema vitu vingi vinavyohusiana na kila kitu, kwa swali moja la ziada kwa kila uhusiano. Hufaa UgaWaWengiKwaWengi.
unda_kwa_wingi: Huhifadhi orodha ya vitu vipya kwa mkupuo mmoja, haraka kuliko kimoja kimoja, na kurudisha orodha hiyo.
wa_karibuni: Hurudisha kitu chenye tarehe ya karibuni zaidi kwa uga uliotajwa. Hutoa KosaLaKutokuwepo kama hakuna kitu.
wa_zamani: Hurudisha kitu chenye tarehe ya zamani zaidi kwa uga uliotajwa. Hutoa KosaLaKutokuwepo kama hakuna kitu.
kwa_wingi: Hupokea orodha ya vitambulisho na kurudisha kamusi ya kila kitambulisho na kitu chake. Mfano: Kitabu.vitu.kwa_wingi([1, 2]).
nyuga_pekee: Husoma nyuga zilizotajwa tu kutoka hifadhidata; nyingine husomwa baadaye zikihitajika. Hupunguza mzigo.
ahirisha: Huacha kusoma nyuga zilizotajwa hadi zitakapohitajika; hufaa kwa nyuga nzito kama maandishi marefu.
tarehe: Hurudisha tarehe zisizojirudia za uga, kwa kipimo cha "year", "month", "week" au "day". Mfano: Kitabu.vitu.tarehe("tarehe", "year").
muungano: Huunganisha matokeo ya seti mbili au zaidi kuwa seti moja, bila kurudia vitu vilivyo sawa.
ina: Hurudisha Kweli kama kitu kilichotolewa kimo ndani ya matokeo haya, la sivyo Uongo. Mfano: vitabu.ina(kitabu).
muundo: Darasa la muundo ambalo vitu hivi vinatoka kwake. Mfano: Kitabu.vitu.muundo ni Kitabu.
""")

MADARASA["django.db.models.query.QuerySet"] = {**_MASWALI, **mistari("""
ondoa: Hufuta kwenye hifadhidata vitu vyote vilivyomo. Hurudisha idadi ya vilivyofutwa na kamusi ya idadi kwa kila muundo.
swali: Kitu cha ndani kinachobeba swali litakalopelekwa kwenye hifadhidata; ukikiandika unaona swali lenyewe.
imepangwa: Kweli kama vitu vina mpangilio maalum, kutokana na panga_kwa au mpangilio wa Maelezo; la sivyo Uongo.
""")}
MADARASA["django.db.models.manager.BaseManager"] = dict(_MASWALI)

MADARASA[
    "django.db.models.fields.related_descriptors."
    "create_reverse_many_to_one_manager.<locals>.RelatedManager "
    "django.db.models.fields.related_descriptors."
    "create_forward_many_to_many_manager.<locals>.ManyRelatedManager"
] = mistari("""
ongeza: Huunganisha vitu vilivyotolewa na kitu hiki. Mfano: kitabu.waandishi.ongeza(mwandishi).
tenganisha: Huvunja uhusiano kati ya kitu hiki na vitu vilivyotolewa, bila kuvifuta kwenye hifadhidata.
safisha: Huvunja uhusiano na vitu vyote vilivyounganishwa na kitu hiki, bila kuvifuta kwenye hifadhidata.
weka: Hubadilisha vitu vyote vilivyounganishwa viwe orodha mpya uliyotoa. Mfano: kitabu.waandishi.weka([juma, asha]).
""")

MADARASA["django.db.models.enums.Choices"] = mistari("""
chaguo: Orodha ya jozi za thamani na lebo yake, tayari kupewa hoja ya chaguo ya uga. Mfano: chaguo=Hali.chaguo.
lebo: Maandishi ya kuonyesha kwa binadamu ya chaguo moja. Mfano: Hali.MPYA.lebo.
majina: Orodha ya majina ya chaguo zote kama yalivyoandikwa ndani ya darasa.
""")

# ------------------------------------------------------- majibu na maombi
MAJINA["django.http"] = mistari("""
Jibu: Jibu la kawaida linalobeba maudhui ya kumrudishia mtumiaji. Mfano: rudisha Jibu("Habari dunia").
JibuLaJSON: Jibu linalogeuza kamusi kuwa JSON, kwa ajili ya programu nyingine. Mfano: rudisha JibuLaJSON({"jina": "Sukari"}).
JibuLaKuelekeza: Jibu linalomwambia kivinjari kifungue anwani nyingine. Mfano: rudisha JibuLaKuelekeza("/bidhaa/").
JibuHalipo: Jibu lenye namba ya hali 404, linalomaanisha ukurasa ulioombwa haupo.
JibuLaMarufuku: Jibu lenye namba ya hali 403, linalomaanisha mtumiaji haruhusiwi kuona ukurasa huo.
JibuLaOmbiBaya: Jibu lenye namba ya hali 400, linalomaanisha ombi la mtumiaji lina kasoro.
JibuLaFaili: Jibu linalomtumia mtumiaji faili, kama picha au hati. Mfano: rudisha JibuLaFaili(fungua("ripoti.pdf", "rb")).
Kosa404: Kosa la kutoa ndani ya mtazamo pale kitu kilichoombwa hakipo; mtumiaji huonyeshwa ukurasa wa "haupo". Mfano: toa Kosa404("Kitabu hakipo").
Ombi: Darasa la ombi la mtumiaji. Kila mtazamo hupokea kitu chake kama hoja ya kwanza, kwa kawaida huitwa ombi.
""")

MADARASA["django.http.request.HttpRequest"] = mistari("""
mbinu: Maandishi yanayotaja namna ombi lilivyotumwa: "GET" kwa kusoma ukurasa, "POST" kwa kutuma fomu.
PATA: Kamusi ya thamani zilizoandikwa ndani ya anwani baada ya alama ya kuuliza. Mfano: ombi.PATA.pata("tafuta", "").
TUMA: Kamusi ya data iliyotumwa kwa fomu. Mfano: jina = ombi.TUMA["jina"].
FAILI: Kamusi ya faili zilizopakiwa pamoja na fomu. Mfano: picha = ombi.FAILI["picha"].
VIDAKUZI: Kamusi ya vidakuzi ambavyo kivinjari cha mtumiaji kimetuma pamoja na ombi.
META: Kamusi ya taarifa za ziada za ombi, kama anwani ya mtandao ya mtumiaji na aina ya kivinjari chake.
mtumiaji: Mtumiaji aliyetuma ombi hili; akiwa hajaingia ni mgeni. Mfano: kama ombi.mtumiaji.ameingia.
kikao: Kamusi ya kuhifadhia data ya mtumiaji huyu kati ya ombi moja na jingine. Mfano: ombi.kikao["kapu"] = [3, 7].
njia: Sehemu ya anwani inayotaja ukurasa ulioombwa, bila jina la tovuti. Mfano: "/vitabu/3/".
vichwa: Kamusi ya vichwa vya HTTP vilivyokuja na ombi, yaani taarifa fupi kutoka kwa kivinjari.
mwili: Maudhui ghafi ya ombi kama baiti, jinsi yalivyotumwa bila kuchambuliwa.
jenga_anwani_kamili: Hurudisha anwani kamili ya ukurasa pamoja na jina la tovuti. Mfano: ombi.jenga_anwani_kamili("/vitabu/").
ni_salama: Hurudisha Kweli kama ombi limekuja kwa muunganisho uliosimbwa (HTTPS), la sivyo Uongo.
pata_mwenyeji: Hurudisha jina la tovuti lililotumika kwenye ombi, pamoja na kituo. Mfano: "127.0.0.1:8000".
pata_njia_kamili: Hurudisha njia pamoja na sehemu inayofuata alama ya kuuliza. Mfano: "/vitabu/?ukurasa=2".
""")

MADARASA["django.utils.datastructures.MultiValueDict"] = mistari("""
pata_orodha: Hurudisha orodha ya thamani zote za ufunguo mmoja, pale fomu imetuma zaidi ya moja. Mfano: ombi.TUMA.pata_orodha("rangi").
""")

MADARASA["django.http.response.HttpResponseBase"] = mistari("""
namba_ya_hali: Namba ya HTTP inayoeleza matokeo ya ombi: 200 ni sawa, 404 haupo, 500 kosa la tovuti.
vichwa: Kamusi ya vichwa vya HTTP vitakavyotumwa pamoja na jibu. Mfano: jibu.vichwa["Cache-Control"] = "no-cache".
weka_kidakuzi: Huagiza kivinjari kihifadhi kidakuzi chenye jina na thamani. Mfano: jibu.weka_kidakuzi("lugha", "sw").
ondoa_kidakuzi: Huagiza kivinjari kifute kidakuzi chenye jina lililotajwa. Mfano: jibu.ondoa_kidakuzi("lugha").
""")

MADARASA["django.http.response.HttpResponse"] = mistari("""
maudhui: Maudhui ya jibu kama baiti, yaani kile kitakachotumwa kwa kivinjari cha mtumiaji.
andika: Huongeza maandishi mwishoni mwa maudhui ya jibu. Mfano: jibu.andika("Mstari mwingine").
""")

MAJINA["django.shortcuts"] = mistari("""
onyesha: Hujaza kiolezo kwa kamusi ya data na kurudisha jibu. Mfano: rudisha onyesha(ombi, "vitabu/orodha.html", {"vitabu": vitabu}).
elekeza: Hurudisha jibu linalompeleka mtumiaji kwenye anwani nyingine au mtazamo wenye jina. Mfano: rudisha elekeza("/bidhaa/").
pata_au_404: Hurudisha kitu kimoja cha muundo; kisipopatikana mtumiaji huonyeshwa ukurasa wa "haupo". Mfano: pata_au_404(Kitabu, kitambulisho=3).
orodha_au_404: Hurudisha orodha ya vitu vinavyotimiza masharti; ikiwa tupu mtumiaji huonyeshwa ukurasa wa "haupo".
""")

# ------------------------------------------------------------------ anwani
MAJINA["django.urls"] = mistari("""
njia: Huunganisha anwani na mtazamo wake ndani ya mifumo_ya_anwani. Mfano: njia("vitabu/<namba:kitambulisho>/", mitazamo.kitabu, jina="kitabu").
njia_ya_ruwaza: Kama njia, lakini anwani huandikwa kwa ruwaza ya maandishi, kwa anwani zenye umbo lisilo la kawaida.
jumuisha: Huingiza anwani zote za programu nyingine chini ya anwani moja. Mfano: njia("vitabu/", jumuisha("vitabu.anwani")).
anwani_ya: Hurudisha anwani ya mtazamo kutokana na jina lake. Mfano: anwani_ya("vitabu:orodha") hutoa "/vitabu/".
anwani_ya_baadaye: Kama anwani_ya, lakini anwani hutafutwa pale tu inapohitajika; hufaa kwa sifa za madarasa kama anwani_ya_mafanikio.
""")

# -------------------------------------------------------------------- fomu
MAJINA["django.forms"] = mistari("""
Fomu: Darasa mama la fomu; kila sifa yake ni uga wa kujazwa na mtumiaji. Mfano: darasa FomuYaMawasiliano(fomu.Fomu).
FomuYaMuundo: Fomu inayojijenga kutoka kwenye nyuga za muundo, na inayoweza kuhifadhi kitu moja kwa moja kwa hifadhi.
KosaLaUthibitisho: Kosa la kutoa pale data iliyoingizwa haikubaliki. Mfano: toa KosaLaUthibitisho("Bei lazima iwe chanya").
UgaWaMaandishi: Uga wa fomu unaopokea maandishi. Mfano: jina = fomu.UgaWaMaandishi(urefu_wa_juu=100).
UgaWaNamba: Uga wa fomu unaopokea namba kamili na kukataa kisicho namba.
UgaWaDesimali: Uga wa fomu unaopokea namba yenye desimali ya kukadiria.
UgaWaDesimaliKamili: Uga wa fomu unaopokea namba yenye desimali sahihi kabisa, inayofaa fedha.
UgaWaBuli: Uga wa fomu wa Kweli au Uongo, unaoonekana kama kisanduku cha tiki.
UgaWaTarehe: Uga wa fomu unaopokea tarehe na kuigeuza kuwa kitu cha tarehe.
UgaWaTareheNaSaa: Uga wa fomu unaopokea tarehe pamoja na saa.
UgaWaSaa: Uga wa fomu unaopokea saa ya siku pekee.
UgaWaBaruaPepe: Uga wa fomu unaokagua kwamba kilichoandikwa ni anwani halali ya barua pepe.
UgaWaAnwani: Uga wa fomu unaokagua kwamba kilichoandikwa ni anwani halali ya tovuti (URL).
UgaWaChaguo: Uga wa fomu ambao mtumiaji huchagua jibu moja kutoka orodha. Mfano: fomu.UgaWaChaguo(chaguo=[("m", "Mpya"), ("z", "Zamani")]).
UgaWaChaguoNyingi: Uga wa fomu ambao mtumiaji huweza kuchagua majibu kadhaa kutoka orodha; hurudisha orodha.
UgaWaFaili: Uga wa fomu wa kupakia faili kutoka kwenye kifaa cha mtumiaji.
UgaWaPicha: Uga wa fomu wa kupakia faili, unaokagua kwamba ni picha halali.
UgaWaChaguoLaMuundo: Uga wa fomu ambao chaguo zake ni vitu vya muundo. Mfano: fomu.UgaWaChaguoLaMuundo(seti_ya_maswali=Mwandishi.vitu.zote()).
IngizoLaMaandishi: Kifaa cha fomu chenye kisanduku cha mstari mmoja cha kuandikia maandishi.
EneoLaMaandishi: Kifaa cha fomu chenye kisanduku kikubwa cha mistari mingi cha kuandikia maandishi marefu.
IngizoLaNywila: Kifaa cha fomu cha kuandikia nywila; herufi zinazoandikwa hufichwa kwa nukta.
IngizoLaNamba: Kifaa cha fomu cha kuandikia namba, chenye vishale vya kuongeza na kupunguza.
IngizoLaBaruaPepe: Kifaa cha fomu cha kuandikia anwani ya barua pepe.
IngizoLaTarehe: Kifaa cha fomu chenye kisanduku cha kuandikia au kuchagulia tarehe.
IngizoLililofichwa: Kifaa cha fomu kisichoonekana kwa mtumiaji, kinachobeba thamani pamoja na fomu inapotumwa.
Chagua: Kifaa cha fomu chenye orodha inayofunguka, ambamo mtumiaji huchagua jibu moja.
ChaguaNyingi: Kifaa cha fomu chenye orodha ambamo mtumiaji huweza kuchagua majibu kadhaa.
VitufeVyaChaguo: Kifaa cha fomu chenye vitufe vya duara, ambapo kimoja tu huchaguliwa kwa wakati mmoja.
KisandukuChaTiki: Kifaa cha fomu chenye kisanduku kimoja cha kuweka au kuondoa tiki.
VisandukuVyaTiki: Kifaa cha fomu chenye visanduku kadhaa vya tiki, ambapo mtumiaji huweza kuchagua zaidi ya kimoja.
IngizoLaFaili: Kifaa cha fomu chenye kitufe cha kuchagua faili la kupakia.
""")

MADARASA["django.forms.forms.BaseForm"] = mistari("""
ni_halali: Hukagua data yote ya fomu; hurudisha Kweli kama haina kosa, la sivyo Uongo. Mfano: kama fomu.ni_halali().
data_safi: Kamusi ya data iliyokaguliwa na kugeuzwa kuwa aina sahihi; hupatikana baada ya ni_halali. Mfano: fomu.data_safi["bei"].
makosa: Kamusi ya makosa ya fomu: kila jina la uga na orodha ya ujumbe wa makosa yake.
kama_aya: Hurudisha HTML ya fomu, kila uga ukiwa ndani ya aya yake. Kwenye kiolezo: {{ fomu.kama_aya }}.
kama_jedwali: Hurudisha HTML ya fomu, kila uga ukiwa mstari mmoja wa jedwali.
kama_orodha: Hurudisha HTML ya fomu, kila uga ukiwa kipengele kimoja cha orodha.
kama_sehemu: Hurudisha HTML ya fomu, kila uga ukiwa ndani ya sehemu yake (div ya HTML).
ongeza_kosa: Huongeza ujumbe wa kosa kwenye uga uliotajwa, au kwenye fomu nzima ukitoa Hakuna. Mfano: fomu.ongeza_kosa("bei", "Bei ni kubwa mno").
kagua: Kazi unayoweza kuiandika upya ili kukagua nyuga kadhaa kwa pamoja; hurudisha data_safi.
imebadilika: Hurudisha Kweli kama data iliyotumwa inatofautiana na thamani za mwanzo za fomu.
nyuga: Kamusi ya nyuga za fomu: kila jina la uga na kitu cha uga chenyewe.
data: Kamusi ya data ghafi iliyotumwa kwa fomu, kabla haijakaguliwa wala kugeuzwa.
mwanzo: Kamusi ya thamani za kuanzia zinazoonyeshwa kwenye nyuga kabla mtumiaji hajajaza chochote.
""")

MADARASA["django.forms.models.BaseModelForm"] = mistari("""
hifadhi: Huunda au husasisha kitu cha muundo kutokana na data ya fomu, hukihifadhi na kukirudisha. Kwa hifadhi_sasa=Uongo hakihifadhiwi bado.
kitu: Kitu cha muundo kinachohaririwa na fomu hii, au kitu kipya ambacho bado hakijahifadhiwa.
Maelezo: Darasa dogo ndani ya fomu linalotaja muundo unaotumika na nyuga zitakazoonekana.
""")

MADARASA["django.forms.models.BaseModelForm.Meta"] = mistari("""
muundo: Darasa la muundo ambalo fomu inajijenga kutoka kwake. Mfano: muundo = Kitabu.
nyuga: Orodha ya majina ya nyuga za muundo zitakazoonekana kwenye fomu. Mfano: nyuga = ["jina", "bei"].
bila: Orodha ya majina ya nyuga za muundo ambazo hazitaonekana kwenye fomu; nyingine zote huonekana.
lebo: Kamusi ya jina la uga na maandishi yatakayoonyeshwa kando yake. Mfano: lebo = {"jina": "Jina la kitabu"}.
vifaa: Kamusi ya jina la uga na kifaa cha kukionyeshea. Mfano: vifaa = {"maelezo": fomu.EneoLaMaandishi()}.
maandishi_ya_msaada: Kamusi ya jina la uga na maelezo mafupi ya kumsaidia mtumiaji kujaza uga huo.
""")

# --------------------------------------------------------------- usimamizi
MAJINA["django.contrib.admin"] = mistari("""
tovuti_ya_usimamizi: Ukurasa wa usimamizi wa tovuti yako. Mfano: njia("usimamizi/", usimamizi.tovuti_ya_usimamizi.anwani).
sajili: Kipambo kinachoweka muundo kwenye ukurasa wa usimamizi. Mfano: @usimamizi.sajili(Kitabu) juu ya darasa la usimamizi.
UsimamiziWaMuundo: Darasa mama la kupanga jinsi muundo unavyoonekana kwenye usimamizi: safu za orodha, utafutaji na vichujio.
JedwaliLaNdani: Huonyesha vitu vinavyohusiana ndani ya ukurasa wa kitu kikuu, kwa umbo la jedwali, kila kitu mstari mmoja.
RundoLaNdani: Huonyesha vitu vinavyohusiana ndani ya ukurasa wa kitu kikuu, kila kimoja kikiwa fomu kamili chini ya kingine.
onyesho: Kipambo cha kazi inayotumika kama safu kwenye orodha ya usimamizi; huipa kichwa na mpangilio. Mfano: @usimamizi.onyesho(maelezo="Bei").
""")

MADARASA["django.contrib.admin.sites.AdminSite"] = mistari("""
sajili: Huweka muundo kwenye ukurasa wa usimamizi. Mfano: usimamizi.tovuti_ya_usimamizi.sajili(Kitabu).
anwani: Anwani zote za ukurasa wa usimamizi, za kuwekwa ndani ya mifumo_ya_anwani kwa njia.
kichwa_cha_tovuti: Maandishi yanayoonekana juu ya kila ukurasa wa usimamizi. Mfano: "Usimamizi wa Duka".
jina_la_tovuti: Maandishi yanayoonekana mwishoni mwa kichwa cha kichupo cha kivinjari kwenye kurasa za usimamizi.
kichwa_cha_faharasa: Maandishi yanayoonekana juu ya ukurasa wa kwanza wa usimamizi, unaoorodhesha miundo yote.
""")

MADARASA["django.contrib.admin.options.BaseModelAdmin"] = mistari("""
nyuga: Orodha ya nyuga zitakazoonekana kwenye fomu ya kuhariri kitu, kwa mpangilio huo.
bila: Orodha ya nyuga ambazo hazitaonekana kwenye fomu ya kuhariri kitu.
nyuga_za_kusoma_tu: Orodha ya nyuga zinazoonyeshwa kwenye usimamizi lakini haziwezi kubadilishwa.
mpangilio: Orodha ya nyuga za kupangia vitu kwenye usimamizi. Mfano: mpangilio = ["-tarehe"].
nyuga_za_kujijaza: Kamusi ya uga unaojijaza kutokana na nyuga nyingine unapoandika. Mfano: {"jina_fupi": ["jina"]}.
""")

MADARASA["django.contrib.admin.options.ModelAdmin"] = mistari("""
orodha_ya_kuonyesha: Orodha ya nyuga zinazoonekana kama safu kwenye orodha ya vitu. Mfano: orodha_ya_kuonyesha = ["jina", "tarehe"].
orodha_ya_vichujio: Orodha ya nyuga zinazowekewa vichujio pembeni mwa orodha ya vitu. Mfano: ["mwaka"].
nyuga_za_kutafuta: Orodha ya nyuga zinazotafutwa na kisanduku cha kutafuta. Mfano: nyuga_za_kutafuta = ["jina"].
orodha_ya_kuhariri: Orodha ya nyuga zinazoweza kuhaririwa moja kwa moja kwenye orodha ya vitu, bila kufungua kitu.
vitu_kwa_ukurasa: Namba ya vitu vinavyoonyeshwa kwenye ukurasa mmoja wa orodha; kwa kawaida ni 100.
vya_ndani: Orodha ya madarasa ya JedwaliLaNdani au RundoLaNdani ya kuonyesha vitu vinavyohusiana ndani ya ukurasa wa kitu.
ngazi_ya_tarehe: Jina la uga wa tarehe; huweka juu ya orodha viungo vya kuchuja kwa mwaka, mwezi na siku.
vitendo: Orodha ya kazi zinazoweza kufanywa kwa vitu vingi vilivyochaguliwa kwenye orodha kwa mara moja.
""")

MADARASA["django.contrib.admin.options.InlineModelAdmin"] = mistari("""
muundo: Darasa la muundo ambalo vitu vyake vitaonyeshwa ndani ya ukurasa wa kitu kikuu.
ziada: Namba ya fomu tupu za ziada zinazoonyeshwa kwa ajili ya kuongeza vitu vipya; kwa kawaida ni 3.
""")

# ---------------------------------------------------------------- mitazamo
MAJINA["django.views.generic"] = mistari("""
Mtazamo: Darasa mama la mitazamo ya madarasa; andika kazi pata na tuma ndani yake kushughulikia maombi.
MtazamoWaKiolezo: Mtazamo unaoonyesha kiolezo kimoja bila kazi nyingine. Unahitaji jina_la_kiolezo tu. Mfano: jina_la_kiolezo = "kuhusu.html".
MtazamoWaOrodha: Mtazamo unaoonyesha orodha ya vitu vya muundo. Mfano: darasa OrodhaYaVitabu(MtazamoWaOrodha) lenye muundo = Kitabu.
MtazamoWaKitu: Mtazamo unaoonyesha kitu kimoja cha muundo, kinachotambuliwa kwa ufunguo mkuu ulio kwenye anwani.
MtazamoWaKuunda: Mtazamo unaoonyesha fomu ya kuunda kitu kipya, hukihifadhi, kisha humpeleka mtumiaji kwenye anwani_ya_mafanikio.
MtazamoWaKuhariri: Mtazamo unaoonyesha fomu yenye data ya kitu kilichopo, na kuhifadhi mabadiliko yake.
MtazamoWaKuondoa: Mtazamo unaomwomba mtumiaji athibitishe, kisha hufuta kitu na kumpeleka kwenye anwani_ya_mafanikio.
MtazamoWaFomu: Mtazamo unaoonyesha fomu yoyote, huikagua, na huita fomu_halali data ikiwa sahihi.
MtazamoWaKuelekeza: Mtazamo unaompeleka mtumiaji moja kwa moja kwenye anwani nyingine.
""")

MADARASA["django.views.generic.base.View"] = mistari("""
kama_mtazamo: Hugeuza darasa la mtazamo kuwa kazi inayoweza kuwekwa kwenye anwani. Mfano: njia("vitabu/", OrodhaYaVitabu.kama_mtazamo()).
pata: Kazi unayoiandika ndani ya darasa; huitwa mtumiaji anapofungua ukurasa. Hupokea ombi na hurudisha jibu.
tuma: Kazi unayoiandika ndani ya darasa; huitwa mtumiaji anapotuma fomu. Hupokea ombi na hurudisha jibu.
ombi: Ombi la mtumiaji linaloshughulikiwa sasa na mtazamo. Mfano: binafsi.ombi.mtumiaji.
hoja: Orodha ya thamani zisizo na majina zilizochukuliwa kutoka kwenye anwani.
hoja_zenye_majina: Kamusi ya thamani zenye majina zilizochukuliwa kutoka kwenye anwani. Mfano: binafsi.hoja_zenye_majina["kitambulisho"].
muundo: Darasa la muundo ambalo mtazamo unalishughulikia. Mfano: muundo = Kitabu.
jina_la_kiolezo: Njia ya faili la kiolezo litakalotumika kuonyesha ukurasa. Mfano: jina_la_kiolezo = "vitabu/orodha.html".
jina_la_kitu: Jina ambalo kitu au orodha itaitwa ndani ya kiolezo. Mfano: jina_la_kitu = "vitabu".
vitu_kwa_ukurasa: Namba ya vitu vya kuonyesha kwenye kila ukurasa wa orodha; ukiiweka, orodha hugawanywa kwa kurasa.
seti_ya_maswali: Vitu ambavyo mtazamo utavitumia badala ya vitu vyote vya muundo. Mfano: seti_ya_maswali = Kitabu.vitu.chuja(mwaka=2024).
nyuga: Orodha ya nyuga za muundo zitakazoonekana kwenye fomu ya kuunda au kuhariri. Mfano: nyuga = ["jina", "bei"].
anwani_ya_mafanikio: Anwani ya kumpeleka mtumiaji baada ya fomu kufanikiwa. Mfano: anwani_ya_mafanikio = anwani_ya_baadaye("vitabu:orodha").
darasa_la_fomu: Darasa la fomu litakalotumiwa na mtazamo. Mfano: darasa_la_fomu = FomuYaKitabu.
mpangilio: Uga au orodha ya nyuga za kupangia vitu vya orodha. Mfano: mpangilio = ["-tarehe"].
muktadha_wa_ziada: Kamusi ya data ya ziada ya kupelekwa kwenye kiolezo. Mfano: muktadha_wa_ziada = {"kichwa": "Vitabu vyote"}.
kitu: Kitu kimoja cha muundo ambacho mtazamo unakionyesha, unakihariri au unakiondoa.
orodha_ya_vitu: Vitu vyote ambavyo mtazamo wa orodha unavionyesha; ndani ya kiolezo hupatikana kwa jina hilohilo.
pata_seti_ya_maswali: Kazi ya kuandika upya ili kuchagua vitu vya kuonyesha, kwa mfano vya mtumiaji aliyeingia tu. Hurudisha seti ya vitu.
pata_muktadha: Kazi ya kuandika upya ili kuongeza data kwenye kiolezo; hurudisha kamusi ya muktadha.
pata_kitu: Kazi inayorudisha kitu kimoja kinachoshughulikiwa na mtazamo; iandike upya kubadilisha jinsi kinavyotafutwa.
fomu_halali: Kazi inayoitwa data ya fomu ikiwa sahihi; kwa kawaida huhifadhi, kisha humpeleka mtumiaji kwenye anwani_ya_mafanikio.
fomu_batili: Kazi inayoitwa data ya fomu ikiwa na makosa; kwa kawaida huonyesha fomu tena pamoja na makosa yake.
pata_anwani_ya_mafanikio: Kazi inayorudisha anwani ya kumpeleka mtumiaji baada ya fomu kufanikiwa; iandike upya anwani ikitegemea kitu.
anwani: Kwenye MtazamoWaKuelekeza, anwani ambayo mtumiaji atapelekwa. Mfano: anwani = "/vitabu/".
jina_la_anwani: Kwenye MtazamoWaKuelekeza, jina la anwani iliyosajiliwa ambayo mtumiaji atapelekwa. Mfano: jina_la_ruwaza = "vitabu:orodha".
""")

# --------------------------------------------------------------- watumiaji
MAJINA["django.contrib.auth"] = mistari("""
ingia: Humwingiza mtumiaji kwenye tovuti na kumkumbuka kwenye kikao chake. Mfano: ingia(ombi, mtumiaji).
toka_nje: Humtoa mtumiaji kwenye tovuti na kufuta data yote ya kikao chake. Mfano: toka_nje(ombi).
thibitisha_mtumiaji: Hukagua jina la mtumiaji na nywila; hurudisha mtumiaji vikiwa sahihi, la sivyo Hakuna. Mfano: thibitisha_mtumiaji(ombi, jina_la_mtumiaji="asha", nywila="siri").
pata_muundo_wa_mtumiaji: Hurudisha darasa la muundo wa mtumiaji linalotumika kwenye tovuti hii, kwa kawaida Mtumiaji.
""")

MAJINA["django.contrib.auth.models"] = mistari("""
Mtumiaji: Muundo wa mtu mwenye akaunti kwenye tovuti: jina la mtumiaji, nywila, barua pepe na ruhusa zake.
Kikundi: Muundo wa kundi la watumiaji wanaopewa ruhusa zilezile kwa pamoja, kama wahariri au wauzaji.
""")

MAJINA["django.contrib.auth.forms"] = mistari("""
FomuYaKujisajili: Fomu iliyotayarishwa ya kuunda mtumiaji mpya: jina la mtumiaji na nywila inayoandikwa mara mbili.
FomuYaKuingia: Fomu iliyotayarishwa ya kuingia: hupokea jina la mtumiaji na nywila na kuvikagua.
""")

MAJINA["django.contrib.auth.decorators"] = mistari("""
lazima_aingie: Kipambo cha mtazamo: mtumiaji ambaye hajaingia hupelekwa kwenye ukurasa wa kuingia. Mfano: @lazima_aingie juu ya unda.
""")

MAJINA["django.contrib.auth.views"] = mistari("""
MtazamoWaKuingia: Mtazamo uliotayarishwa unaoonyesha fomu ya kuingia na kumwingiza mtumiaji. Mfano: njia("ingia/", MtazamoWaKuingia.kama_mtazamo()).
MtazamoWaKutoka: Mtazamo uliotayarishwa unaomtoa mtumiaji nje ya tovuti pale fomu ya kutoka inapotumwa.
""")

MADARASA["django.contrib.auth.base_user.AbstractBaseUser"] = mistari("""
ameingia: Kweli kwa mtumiaji halisi aliyeingia; Uongo kwa mgeni. Mfano: kama ombi.mtumiaji.ameingia.
ni_mgeni: Uongo kwa mtumiaji halisi; Kweli kwa mgeni ambaye hajaingia.
weka_nywila: Huweka nywila mpya kwa kuisimba kwanza; kisha ita hifadhi. Mfano: mtumiaji.weka_nywila("siri mpya").
kagua_nywila: Hurudisha Kweli kama maandishi yaliyotolewa ndiyo nywila sahihi ya mtumiaji, la sivyo Uongo.
ingio_la_mwisho: Tarehe na saa ambayo mtumiaji aliingia mara ya mwisho; Hakuna kama hajawahi kuingia.
nywila: Nywila ya mtumiaji ikiwa imesimbwa; haisomeki. Usiibadilishe moja kwa moja, tumia weka_nywila.
ni_hai: Kweli kama akaunti inaruhusiwa kutumika. Iweke Uongo kumzuia mtumiaji bila kumfuta.
""")

MADARASA["django.contrib.auth.models.AbstractUser"] = mistari("""
jina_la_mtumiaji: Jina la kipekee ambalo mtumiaji hulitumia kuingia kwenye tovuti.
barua_pepe: Anwani ya barua pepe ya mtumiaji; inaweza kuwa tupu.
jina_la_kwanza: Jina la kwanza la mtumiaji; linaweza kuwa tupu.
jina_la_mwisho: Jina la mwisho la mtumiaji, yaani la ukoo; linaweza kuwa tupu.
ni_mfanyakazi: Kweli kama mtumiaji anaruhusiwa kuingia kwenye ukurasa wa usimamizi.
tarehe_ya_kujiunga: Tarehe na saa ambayo akaunti ya mtumiaji iliundwa.
pata_jina_kamili: Hurudisha jina la kwanza na la mwisho yakiwa yameunganishwa kwa nafasi. Mfano: "Asha Juma".
""")

MADARASA["django.contrib.auth.models.PermissionsMixin"] = mistari("""
ni_msimamizi_mkuu: Kweli kama mtumiaji ana ruhusa zote bila kupewa moja moja.
ana_ruhusa: Hurudisha Kweli kama mtumiaji ana ruhusa iliyotajwa. Mfano: mtumiaji.ana_ruhusa("vitabu.add_kitabu").
""")

MADARASA["django.contrib.auth.models.AnonymousUser"] = mistari("""
ameingia: Daima Uongo kwa mgeni, kwa sababu hajaingia kwenye tovuti.
ni_mgeni: Daima Kweli kwa mgeni ambaye hajaingia kwenye tovuti.
jina_la_mtumiaji: Daima maandishi tupu kwa mgeni, kwa sababu hana akaunti.
ni_mfanyakazi: Daima Uongo kwa mgeni; hawezi kuingia kwenye ukurasa wa usimamizi.
ni_msimamizi_mkuu: Daima Uongo kwa mgeni; hana ruhusa yoyote kwenye tovuti.
ni_hai: Daima Uongo kwa mgeni, kwa sababu hana akaunti inayotumika.
""")

MADARASA["django.contrib.auth.models.UserManager"] = mistari("""
unda_mtumiaji: Huunda mtumiaji mpya, husimba nywila yake na kumhifadhi. Mfano: Mtumiaji.vitu.unda_mtumiaji("asha", "asha@mfano.tz", "siri").
unda_msimamizi_mkuu: Huunda mtumiaji mwenye ruhusa zote, anayeweza kuingia kwenye usimamizi, na kumhifadhi.
""")

# ---------------------------------------------------------- moduli ndogo
MAJINA["django.contrib.messages"] = mistari("""
mafanikio: Humwekea mtumiaji ujumbe wa mafanikio utakaoonekana kwenye ukurasa unaofuata. Mfano: ujumbe.mafanikio(ombi, "Kitabu kimehifadhiwa").
taarifa: Humwekea mtumiaji ujumbe wa taarifa ya kawaida utakaoonekana kwenye ukurasa unaofuata. Mfano: ujumbe.taarifa(ombi, "Una vitabu 3").
onyo: Humwekea mtumiaji ujumbe wa tahadhari utakaoonekana kwenye ukurasa unaofuata. Mfano: ujumbe.onyo(ombi, "Bidhaa zinakaribia kwisha").
kosa: Humwekea mtumiaji ujumbe wa kosa utakaoonekana kwenye ukurasa unaofuata. Mfano: ujumbe.kosa(ombi, "Haikuwezekana kuhifadhi").
""")

MAJINA["django.core.paginator"] = mistari("""
Kurasa: Hugawa orodha ndefu katika kurasa zenye idadi sawa ya vitu. Mfano: kurasa = Kurasa(vitabu, 10).
""")

MADARASA["django.core.paginator.Paginator"] = mistari("""
ukurasa: Hurudisha ukurasa wenye namba iliyotajwa; hutoa kosa namba ikiwa si halali. Mfano: kurasa.ukurasa(1).
pata_ukurasa: Hurudisha ukurasa wenye namba iliyotajwa; namba isipofaa hurudisha wa kwanza au wa mwisho bila kosa. Mfano: kurasa.pata_ukurasa(ombi.PATA.pata("ukurasa")).
idadi_ya_kurasa: Namba ya kurasa zote zilizopatikana baada ya kugawa vitu.
idadi: Namba ya vitu vyote vilivyomo kwenye kurasa zote kwa jumla.
masafa_ya_kurasa: Mfululizo wa namba za kurasa kuanzia 1 hadi ya mwisho, wa kutumia kwenye kitanzi cha viungo vya kurasa.
""")

MADARASA["django.core.paginator.Page"] = mistari("""
una_unaofuata: Hurudisha Kweli kama kuna ukurasa mwingine baada ya huu, la sivyo Uongo.
una_uliotangulia: Hurudisha Kweli kama kuna ukurasa mwingine kabla ya huu, la sivyo Uongo.
namba_ya_unaofuata: Hurudisha namba ya ukurasa unaofuata; hutoa kosa kama huu ndio wa mwisho.
namba_ya_uliotangulia: Hurudisha namba ya ukurasa uliotangulia; hutoa kosa kama huu ndio wa kwanza.
namba: Namba ya ukurasa huu kati ya kurasa zote, kuanzia 1. Mfano: ukurasa.namba.
orodha_ya_vitu: Orodha ya vitu vilivyomo kwenye ukurasa huu pekee, si vya kurasa zote.
kurasa: Kitu cha Kurasa kilichozalisha ukurasa huu. Mfano: ukurasa.kurasa.idadi_ya_kurasa.
""")

MAJINA["django.core.exceptions"] = mistari("""
KosaLaUthibitisho: Kosa linalotolewa pale data haikubaliki, kwa mfano thamani ya uga isiyo halali. Hubeba ujumbe wa kumwonyesha mtumiaji.
KosaLaKutokuwepo: Kosa mama la makosa yote ya kutokuwepo ya miundo; hulidaka kosa la muundo wowote ambao kitu chake hakikupatikana.
KosaLaRuhusa: Kosa la kutoa pale mtumiaji haruhusiwi kufanya jambo; huonyeshwa ukurasa wa marufuku wenye namba ya hali 403.
KosaLaUsanidi: Kosa linalotolewa pale mipangilio ya tovuti ina kasoro, kwa mfano mpangilio unaohitajika haupo.
KosaLaUga: Kosa linalotolewa pale swali la hifadhidata linapotaja uga usiokuwepo kwenye muundo au kuutumia vibaya.
KosaLaVingi: Kosa linalotolewa na pata pale vitu zaidi ya kimoja vinatimiza masharti, ilhali kilitarajiwa kimoja tu.
""")

MAJINA["django.utils.timezone"] = mistari("""
sasa: Hurudisha tarehe na saa ya wakati huu, ikiwa na taarifa ya kanda ya saa. Mfano: kitabu.tarehe = sasa().
leo: Hurudisha tarehe ya leo kwa kanda ya saa ya tovuti, bila saa.
wakati_wa_hapa: Hugeuza tarehe na saa kuwa za kanda ya saa ya tovuti; bila hoja hurudisha wakati wa sasa.
""")

MAJINA["django.template.exceptions"] = mistari("""
KosaLaKiolezoHakipo: Kosa linalotolewa pale faili la kiolezo lililotajwa halipatikani kwenye saraka zozote za violezo.
KosaLaSintaksiaYaKiolezo: Kosa linalotolewa pale kiolezo kimeandikwa vibaya, kwa mfano kitambulisho hakijafungwa au hakijulikani.
""")

MAJINA["django.urls.exceptions"] = mistari("""
KosaLaAnwaniHaipo: Kosa linalotolewa pale anwani_ya au kitambulisho anwani kinapotajiwa jina lisilosajiliwa, au hoja zisizolingana na njia.
""")

MAJINA["django.db.utils"] = mistari("""
KosaLaHifadhidata: Kosa mama la matatizo yote yanayotoka kwenye hifadhidata.
KosaLaUendeshaji: Kosa la uendeshaji wa hifadhidata, kwa mfano jedwali halipo kwa sababu hifadhidata haijaandaliwa, au haifikiki.
KosaLaUadilifu: Kosa linalotolewa pale data inavunja sharti la hifadhidata, kama kurudia thamani ya uga wa kipekee.
""")

# ----------------------------------------------------------------- violezo
VITAMBULISHO = mistari("""
kwa: Hurudia sehemu ya kiolezo kwa kila kitu cha orodha. Mfano: {% kwa kitabu katika vitabu %}{{ kitabu.jina }}{% mwisho_kwa %}.
mwisho_kwa: Hufunga sehemu iliyoanzishwa na kwa; kila kwa lazima kiwe na mwisho_kwa chake.
tupu: Ndani ya kwa, huanzisha sehemu inayoonyeshwa pale orodha haina kitu. Mfano: {% tupu %}Hakuna vitabu.
kama: Huonyesha sehemu ya kiolezo pale tu sharti ni kweli. Mfano: {% kama mtumiaji.ameingia %}Karibu{% mwisho_kama %}.
au_kama: Ndani ya kama, hujaribu sharti jingine pale la kwanza si kweli. Mfano: {% au_kama bei > 1000 %}.
sivyo: Ndani ya kama, huanzisha sehemu inayoonyeshwa pale hakuna sharti lililokuwa kweli.
mwisho_kama: Hufunga sehemu iliyoanzishwa na kama; kila kama lazima kiwe na mwisho_kama chake.
panua: Hufanya kiolezo hiki kirithi kiolezo mama na kujaza sehemu zake; lazima kiwe cha kwanza. Mfano: {% panua "msingi.html" %}.
sehemu: Hutaja eneo lenye jina ambalo violezo vinavyorithi vinaweza kulijaza upya. Mfano: {% sehemu maudhui %}...{% mwisho_sehemu %}.
mwisho_sehemu: Hufunga eneo lililoanzishwa na sehemu; kila sehemu lazima iwe na mwisho_sehemu chake.
jumuisha: Huingiza kiolezo kingine mahali hapa. Mfano: {% jumuisha "vitabu/kadi.html" %}.
anwani: Huandika anwani ya mtazamo kutokana na jina lake. Mfano: {% anwani 'vitabu:kitabu' kitabu.kitambulisho %}.
tuli: Huandika anwani ya faili lililo kwenye saraka ya tuli, kama picha au mtindo. Mfano: {% tuli "picha/nembo.png" %}.
pakia: Huleta vitambulisho na vichujio vya ziada kutoka maktaba nyingine ili vitumike kwenye kiolezo hiki.
tokeni_ya_csrf: Huweka ndani ya fomu alama ya siri inayothibitisha kuwa fomu imetoka kwenye tovuti yako. Iweke ndani ya kila fomu inayotumwa.
tumia: Hulipa thamani jina fupi la kutumia ndani ya sehemu hii. Mfano: {% tumia jumla=vitabu.idadi %}{{ jumla }}{% mwisho_tumia %}.
mwisho_tumia: Hufunga sehemu iliyoanzishwa na tumia; baada yake jina fupi halipatikani tena.
maoni: Huanzisha sehemu ambayo haitaonekana kabisa kwenye ukurasa; hufaa kwa maelezo ya mwandishi wa kiolezo.
mwisho_maoni: Hufunga sehemu iliyoanzishwa na maoni; kinachofuata huonekana tena kwenye ukurasa.
sasa: Huandika tarehe na saa ya wakati huu kwa umbo ulilotaja. Mfano: {% sasa "d/m/Y" %} hutoa 20/12/2026.
zungusha: Ndani ya kitanzi, hutoa thamani inayofuata kati ya zilizotajwa kila mzunguko. Mfano: {% zungusha "nyeupe" "kijivu" %}.
ghafi: Huanzisha sehemu inayoonyeshwa jinsi ilivyoandikwa, bila kiolezo kuchambua alama zilizomo.
mwisho_ghafi: Hufunga sehemu iliyoanzishwa na ghafi; kinachofuata huchambuliwa tena kama kiolezo.
""")

VICHUJIO = mistari("""
urefu: Hutoa idadi ya vitu vya orodha au ya herufi za maandishi. Mfano: {{ vitabu|urefu }}.
herufi_kubwa: Hugeuza herufi zote za maandishi kuwa kubwa. Mfano: {{ jina|herufi_kubwa }} hutoa SUKARI.
herufi_ndogo: Hugeuza herufi zote za maandishi kuwa ndogo. Mfano: {{ jina|herufi_ndogo }} hutoa sukari.
kichwa: Hufanya herufi ya kwanza ya kila neno kuwa kubwa. Mfano: "duka la vitabu" huwa "Duka La Vitabu".
herufi_kubwa_mwanzo: Hufanya herufi ya kwanza ya maandishi yote kuwa kubwa; nyingine hubaki zilivyo.
tarehe: Huonyesha tarehe kwa umbo ulilotaja. Mfano: {{ kitabu.tarehe|tarehe:"d/m/Y" }} hutoa 20/12/2026.
saa: Huonyesha saa kwa umbo ulilotaja. Mfano: {{ tukio.muda|saa:"H:i" }} hutoa 14:30.
chaguo_msingi: Huonyesha thamani mbadala pale thamani ni tupu, sifuri, Uongo au Hakuna. Mfano: {{ maelezo|chaguo_msingi:"Hakuna maelezo" }}.
kama_hakuna: Huonyesha thamani mbadala pale tu thamani ni Hakuna; maandishi tupu na sifuri hubaki.
salama: Huonyesha maandishi kama HTML halisi bila kugeuza alama zake. Tumia kwa maandishi unayoyaamini tu.
kata_maneno: Hufupisha maandishi yabaki na idadi ya maneno uliyotaja, kisha huongeza nukta tatu. Mfano: {{ maelezo|kata_maneno:20 }}.
kata_herufi: Hufupisha maandishi yasizidi idadi ya herufi uliyotaja, pamoja na nukta tatu za mwisho. Mfano: {{ jina|kata_herufi:15 }}.
unga: Huunganisha vitu vya orodha kuwa maandishi mamoja kwa kiunganishi ulichotaja. Mfano: {{ majina|unga:", " }}.
cha_kwanza: Hutoa kitu cha kwanza cha orodha. Mfano: {{ vitabu|cha_kwanza }}.
cha_mwisho: Hutoa kitu cha mwisho cha orodha. Mfano: {{ vitabu|cha_mwisho }}.
ongeza: Hujumlisha hoja na thamani. Mfano: {{ idadi|ongeza:1 }} hutoa namba inayofuata.
wingi: Hutoa kiambishi cha wingi pale namba si 1. Mfano: {{ idadi|wingi:"kitabu,vitabu" }} hutoa kitabu kwa 1, vitabu kwa nyingine.
mistari_mipya: Hugeuza mistari mipya ya maandishi kuwa aya na mikato ya mstari ya HTML, ili ionekane kwenye ukurasa.
mikato_ya_mistari: Hugeuza kila mstari mpya wa maandishi kuwa mkato wa mstari wa HTML, bila kutengeneza aya.
umbo_la_desimali: Huonyesha namba kwa idadi ya nafasi za desimali uliyotaja. Mfano: {{ bei|umbo_la_desimali:2 }} hutoa 3200.50.
namba_yenye_mikato: Huweka mkato kati ya kila tarakimu tatu ili namba kubwa isomeke kwa urahisi. Mfano: 3200000 huwa 3,200,000.
kipande: Hutoa sehemu ya orodha au ya maandishi. Mfano: {{ vitabu|kipande:":5" }} hutoa vitano vya kwanza.
panga_kwa: Hupanga orodha ya kamusi kwa ufunguo uliotajwa. Mfano: {{ vitabu|panga_kwa:"jina" }}.
salimisha: Hugeuza alama za HTML zilizomo kwenye maandishi ziwe salama, ili zionekane kama maandishi badala ya kutekelezwa.
ondoa_vitambulisho: Huondoa alama zote za HTML kwenye maandishi na kubakiza maandishi matupu.
tangu: Hutoa muda uliopita tangu tarehe iliyotolewa hadi sasa. Mfano: {{ kitabu.tarehe|tangu }} hutoa "siku 3".
hadi: Hutoa muda uliobaki kuanzia sasa hadi tarehe ijayo iliyotolewa. Mfano: {{ tukio.tarehe|hadi }} hutoa "wiki 2".
ndiyo_hapana: Hugeuza Kweli, Uongo au Hakuna kuwa maneno uliyotaja. Mfano: {{ ipo_dukani|ndiyo_hapana:"ipo,haipo" }}.
andaa_kwa_anwani: Hugeuza maandishi yaweze kuwekwa salama ndani ya anwani, kwa kubadilisha nafasi na alama maalum.
idadi_ya_maneno: Hutoa idadi ya maneno yaliyomo kwenye maandishi. Mfano: {{ maelezo|idadi_ya_maneno }}.
""")

VIAMBISHI = mistari("""
ni_sawa: Thamani ya uga ni sawa na uliyotoa, bila kujali herufi kubwa au ndogo. Mfano: chuja(jina__ni_sawa="sukari").
ni_sawa_hasa: Thamani ya uga ni sawa kabisa na uliyotoa, herufi kubwa na ndogo zikizingatiwa. Mfano: chuja(jina__ni_sawa_hasa="Sukari").
ina: Maandishi ya uga yana kipande ulichotoa, bila kujali herufi kubwa au ndogo. Mfano: Kitabu.vitu.chuja(jina__ina="chatu").
ina_hasa: Maandishi ya uga yana kipande ulichotoa, herufi kubwa na ndogo zikizingatiwa. Mfano: chuja(jina__ina_hasa="Chatu").
inaanza_na: Maandishi ya uga yanaanza na kipande ulichotoa, bila kujali herufi kubwa au ndogo. Mfano: chuja(jina__inaanza_na="su").
inaanza_na_hasa: Maandishi ya uga yanaanza na kipande ulichotoa, herufi kubwa na ndogo zikizingatiwa.
inaishia_na: Maandishi ya uga yanaishia na kipande ulichotoa, bila kujali herufi kubwa au ndogo. Mfano: chuja(barua_pepe__inaishia_na=".tz").
inaishia_na_hasa: Maandishi ya uga yanaishia na kipande ulichotoa, herufi kubwa na ndogo zikizingatiwa.
kubwa_kuliko: Thamani ya uga ni kubwa kuliko uliyotoa. Mfano: Bidhaa.vitu.chuja(bei__kubwa_kuliko=5000).
kubwa_au_sawa: Thamani ya uga ni kubwa kuliko au sawa na uliyotoa. Mfano: chuja(bei__kubwa_au_sawa=5000).
ndogo_kuliko: Thamani ya uga ni ndogo kuliko uliyotoa. Mfano: Bidhaa.vitu.chuja(bei__ndogo_kuliko=5000).
ndogo_au_sawa: Thamani ya uga ni ndogo kuliko au sawa na uliyotoa. Mfano: chuja(bei__ndogo_au_sawa=5000).
kati_ya: Thamani ya uga iko kati ya thamani mbili ulizotoa, zenyewe zikiwemo. Mfano: chuja(bei__kati_ya=(1000, 5000)).
ni_hakuna: Kwa Kweli huchagua vitu ambavyo uga wake ni Hakuna; kwa Uongo vile vyenye thamani. Mfano: chuja(mwandishi__ni_tupu=Kweli).
mojawapo: Thamani ya uga ni mojawapo ya zilizomo kwenye orodha uliyotoa. Mfano: chuja(mwaka__mojawapo=[2023, 2024]).
ruwaza: Maandishi ya uga yanalingana na ruwaza ya maandishi uliyotoa, herufi kubwa na ndogo zikizingatiwa.
mwaka: Mwaka wa uga wa tarehe ni sawa na namba uliyotoa. Mfano: Kitabu.vitu.chuja(tarehe__mwaka=2024).
mwezi: Mwezi wa uga wa tarehe ni sawa na namba uliyotoa, 1 hadi 12. Mfano: chuja(tarehe__mwezi=12).
siku: Siku ya mwezi ya uga wa tarehe ni sawa na namba uliyotoa, 1 hadi 31. Mfano: chuja(tarehe__siku=20).
siku_ya_wiki: Siku ya wiki ya uga wa tarehe, kuanzia 1 kwa Jumapili hadi 7 kwa Jumamosi. Mfano: chuja(tarehe__siku_ya_wiki=2) ni Jumatatu.
saa: Saa ya uga wa tarehe na saa ni sawa na namba uliyotoa, 0 hadi 23. Mfano: chuja(tarehe__saa=14).
dakika: Dakika ya uga wa tarehe na saa ni sawa na namba uliyotoa, 0 hadi 59.
sekunde: Sekunde ya uga wa tarehe na saa ni sawa na namba uliyotoa, 0 hadi 59.
tarehe: Hulinganisha sehemu ya tarehe pekee ya uga wa tarehe na saa, bila kujali saa. Mfano: chuja(muda__tarehe=leo()).
ufunguo_mkuu: Hutaja ufunguo mkuu wa kitu, hata uga wake ukiwa na jina jingine. Mfano: Kitabu.vitu.pata(ufunguo_mkuu=3).
kitambulisho: Hutaja uga wa kitambulisho, yaani namba ya kipekee ya kitu. Mfano: Kitabu.vitu.chuja(kitambulisho__mojawapo=[1, 2]).
""")
