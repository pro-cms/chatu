"""Maelezo ya aina za msingi, njia zake na majina maalum (ya mistari miwili ya chini)."""

from ..kamusi import MAJINA_MAALUM as _MAJINA_MAALUM
from ..kamusi import msingi as _msingi
from .zana import mistari

_MAANDISHI = mistari('''
anza_kwa_kubwa: Hurudisha maandishi yenye herufi ya kwanza kubwa na nyingine zote ndogo. Mfano: "habari ZA leo".anza_kwa_kubwa() ni "Habari za leo".
herufi_ndogo_kabisa: Hurudisha maandishi kwa herufi ndogo kwa namna kali zaidi, inayofaa kulinganisha maneno bila kujali ukubwa wa herufi katika lugha zote.
weka_katikati: Hurudisha maandishi yaliyowekwa katikati ya upana uliotaja, yakijazwa nafasi (au herufi uliyochagua) pande zote. Mfano: "a".weka_katikati(5, "*") ni "**a**".
hesabu: Hurudisha mara ngapi kipande kinaonekana ndani ya maandishi. Mfano: "ndizi".hesabu("i") ni 2.
simba: Hugeuza maandishi kuwa baiti kwa usimbaji uliotajwa (kawaida UTF-8), tayari kuhifadhiwa au kutumwa.
inaishia_na: Huuliza kama maandishi yanaishia na kipande fulani. Mfano: "picha.png".inaishia_na(".png") ni Kweli.
panua_tabo: Hurudisha maandishi ambayo kila alama ya tabo imebadilishwa kuwa nafasi.
tafuta: Hurudisha nafasi ya kwanza ambapo kipande kinaanzia, au -1 kisipopatikana. Mfano: "habari".tafuta("b") ni 2.
umbiza: Hujaza mabano ya msokoto `{}` yaliyomo kwenye maandishi kwa thamani ulizotoa. Mfano: "Habari, {}!".umbiza("Asha") ni "Habari, Asha!".
umbiza_kwa_kamusi: Kama umbiza, lakini thamani huchukuliwa kutoka kwenye kamusi moja kwa majina yaliyo ndani ya mabano ya msokoto.
faharasa: Hurudisha nafasi ya kwanza ya kipande, kama tafuta, lakini huleta KosaLaThamani kisipopatikana.
ni_herufi_au_tarakimu: Huuliza kama herufi zote ni za alfabeti au tarakimu, na maandishi si matupu.
ni_herufi: Huuliza kama herufi zote ni za alfabeti, na maandishi si matupu. Mfano: "Asha".ni_herufi() ni Kweli.
ni_ascii: Huuliza kama herufi zote ni za ASCII (herufi za msingi za Kilatini, tarakimu na alama za kawaida).
ni_desimali: Huuliza kama herufi zote ni tarakimu za desimali (0 hadi 9), na maandishi si matupu.
ni_tarakimu: Huuliza kama herufi zote ni tarakimu, na maandishi si matupu. Mfano: "2024".ni_tarakimu() ni Kweli.
ni_jina_halali: Huuliza kama maandishi yanafaa kuwa jina la kigeu: huanza kwa herufi au mstari wa chini, bila nafasi.
ni_herufi_ndogo: Huuliza kama herufi zote za alfabeti zilizomo ni ndogo.
ni_namba: Huuliza kama herufi zote ni za namba, zikiwemo sehemu kama ½ na tarakimu za lugha nyingine.
inachapika: Huuliza kama herufi zote zinaweza kuonyeshwa kwenye skrini (hakuna herufi za udhibiti kama mstari mpya).
ni_nafasi: Huuliza kama maandishi yana nafasi tupu tu (nafasi, tabo, mstari mpya), na si matupu.
ni_kichwa: Huuliza kama kila neno linaanza kwa herufi kubwa na kufuatwa na herufi ndogo.
ni_herufi_kubwa: Huuliza kama herufi zote za alfabeti zilizomo ni kubwa.
unga: Huunganisha maandishi ya mkusanyiko kuwa maandishi mamoja, yakitenganishwa na maandishi haya. Mfano: ", ".unga(["a", "b"]) ni "a, b".
panga_kushoto: Hurudisha maandishi yaliyosogezwa kushoto ndani ya upana uliotaja, yakijazwa nafasi upande wa kulia.
herufi_ndogo: Hurudisha maandishi yote kwa herufi ndogo. Mfano: "HABARI".herufi_ndogo() ni "habari".
nyoa_kushoto: Hurudisha maandishi bila nafasi tupu (au herufi ulizotaja) za mwanzoni.
tengeneza_jedwali: Hutengeneza jedwali la kubadilisha herufi, linalotumiwa na njia ya tafsiri.
tenga: Hugawa maandishi mara moja pale kitenganishi kinapoonekana kwanza, na kurudisha kifungu cha sehemu tatu: kabla, kitenganishi, baada.
ondoa_mwanzo: Hurudisha maandishi bila kipande fulani cha mwanzoni, kama kipo. Mfano: "Bw. Ali".ondoa_mwanzo("Bw. ") ni "Ali".
ondoa_mwisho: Hurudisha maandishi bila kipande fulani cha mwishoni, kama kipo. Mfano: "picha.png".ondoa_mwisho(".png") ni "picha".
badilisha: Hurudisha maandishi ambayo kila kipande cha zamani kimebadilishwa na kipya. Mfano: "paka".badilisha("p", "k") ni "kaka".
tafuta_kulia: Hurudisha nafasi ya mwisho ambapo kipande kinaanzia, au -1 kisipopatikana.
faharasa_kulia: Hurudisha nafasi ya mwisho ya kipande, lakini huleta KosaLaThamani kisipopatikana.
panga_kulia: Hurudisha maandishi yaliyosogezwa kulia ndani ya upana uliotaja, yakijazwa nafasi upande wa kushoto.
tenga_kulia: Kama tenga, lakini hugawa pale kitenganishi kinapoonekana mara ya mwisho.
gawa_kulia: Kama gawa, lakini huanza kugawa kutoka upande wa kulia; hufaa unapoweka kikomo cha idadi ya migawanyo.
nyoa_kulia: Hurudisha maandishi bila nafasi tupu (au herufi ulizotaja) za mwishoni.
gawa: Hugawa maandishi kuwa orodha ya vipande, pale penye nafasi au kitenganishi ulichotaja. Mfano: "a,b,c".gawa(",") ni ["a", "b", "c"].
gawa_mistari: Hugawa maandishi kuwa orodha ya mistari yake.
inaanza_na: Huuliza kama maandishi yanaanza na kipande fulani. Mfano: "Tanzania".inaanza_na("Tan") ni Kweli.
nyoa: Hurudisha maandishi bila nafasi tupu (au herufi ulizotaja) za mwanzoni na mwishoni. Mfano: "  jina  ".nyoa() ni "jina".
badili_herufi: Hurudisha maandishi ambayo herufi kubwa zimekuwa ndogo na ndogo zimekuwa kubwa.
kichwa: Hurudisha maandishi ambayo kila neno linaanza kwa herufi kubwa. Mfano: "dar es salaam".kichwa() ni "Dar Es Salaam".
tafsiri: Hurudisha maandishi ambayo herufi zimebadilishwa kwa kufuata jedwali lililotengenezwa na tengeneza_jedwali.
herufi_kubwa: Hurudisha maandishi yote kwa herufi kubwa. Mfano: "habari".herufi_kubwa() ni "HABARI".
jaza_sifuri: Hurudisha maandishi yaliyojazwa sifuri upande wa kushoto hadi kufikia upana uliotaja. Mfano: "7".jaza_sifuri(3) ni "007".
simbua: Hugeuza baiti kuwa maandishi kwa usimbaji uliotajwa (kawaida UTF-8).
kutoka_heksa: Hutengeneza thamani kutoka kwenye maandishi ya heksa. Mfano: baiti.kutoka_heksa("4869") ni b"Hi".
heksa: Hurudisha maandishi ya heksa yanayowakilisha thamani hii.
badili_ukubwa: Hubadilisha idadi ya baiti zilizomo, kwa kukata za mwisho au kuongeza baiti za sifuri.
''')

_ORODHA = mistari('''
ongeza: Huongeza kitu kimoja mwishoni mwa orodha. Mfano: matunda.ongeza("embe").
safisha: Huondoa vitu vyote, na kuacha mkusanyiko mtupu.
nakili: Hurudisha nakala mpya ya mkusanyiko; kubadilisha nakala hakubadilishi wa awali.
hesabu: Hurudisha mara ngapi kitu kinaonekana. Mfano: [1, 2, 1].hesabu(1) ni 2.
panua: Huongeza mwishoni vitu vyote vya mkusanyiko mwingine. Mfano: a.panua([4, 5]).
faharasa: Hurudisha nafasi ya kwanza ya kitu; huleta KosaLaThamani kisipokuwepo. Mfano: ["a", "b"].faharasa("b") ni 1.
chomeka: Huingiza kitu kwenye nafasi uliyotaja, na kusogeza vilivyofuata. Mfano: orodha_yangu.chomeka(0, "wa kwanza").
chomoa: Huondoa na kurudisha kitu cha nafasi uliyotaja (kawaida cha mwisho). Mfano: [1, 2, 3].chomoa() ni 3.
ondoa: Huondoa kitu cha kwanza chenye thamani uliyotaja; huleta kosa kisipokuwepo.
pindua: Hugeuza mpangilio wa vitu papo hapo: cha mwisho huwa cha kwanza.
panga: Hupanga vitu vya orodha yenyewe kutoka ndogo hadi kubwa. `kinyume=Kweli` hupanga kinyume; `ufunguo=` ni kazi ya kigezo.
''')

_KAMUSI = mistari('''
safisha: Huondoa jozi zote, na kuacha kamusi tupu.
nakili: Hurudisha nakala mpya ya kamusi; kubadilisha nakala hakubadilishi ya awali.
kutoka_funguo: Hutengeneza kamusi mpya yenye funguo ulizotoa, zote zikiwa na thamani moja. Mfano: kamusi.kutoka_funguo(["a", "b"], 0).
pata: Hurudisha thamani ya ufunguo; ufunguo usipokuwepo hurudisha Hakuna au thamani ya pili uliyotoa, bila kosa. Mfano: bei.pata("papai", 0).
vipengele: Hurudisha jozi zote za (ufunguo, thamani). Mfano: kwa tunda, kiasi katika bei.vipengele().
funguo: Hurudisha funguo zote za kamusi.
chomoa: Huondoa ufunguo na kurudisha thamani yake.
chomoa_kipengele: Huondoa na kurudisha jozi ya (ufunguo, thamani) iliyoongezwa mwisho.
weka_chaguo_msingi: Hurudisha thamani ya ufunguo; usipokuwepo, huuweka kwanza kwa thamani uliyotoa.
sasisha: Huongeza au kubadilisha jozi kwa kutumia kamusi nyingine au jozi ulizotoa. Mfano: bei.sasisha({"embe": 600}).
thamani: Hurudisha thamani zote za kamusi.
''')

_SETI = mistari('''
weka: Huongeza kitu kwenye seti; kikiwepo tayari hakuna kinachobadilika.
safisha: Huondoa vitu vyote, na kuacha seti tupu.
nakili: Hurudisha nakala mpya ya seti.
tofauti: Hurudisha seti mpya ya vitu vilivyomo humu lakini havimo kwenye seti nyingine. Sawa na alama `-`.
sasisha_tofauti: Huondoa humu vitu vyote vilivyomo kwenye seti nyingine.
tupa: Huondoa kitu kama kimo; kisipokuwepo hakuna kosa.
makutano: Hurudisha seti mpya ya vitu vilivyomo kwenye seti zote mbili. Sawa na alama `&`.
sasisha_makutano: Hubakiza humu vitu vile tu vilivyomo pia kwenye seti nyingine.
ni_tengano: Huuliza kama seti mbili hazina kitu chochote cha pamoja.
ni_seti_ndogo: Huuliza kama kila kitu cha seti hii kimo pia kwenye seti nyingine.
ni_seti_kuu: Huuliza kama seti hii ina kila kitu cha seti nyingine.
chomoa: Huondoa na kurudisha kitu kimoja chochote kutoka kwenye seti.
ondoa: Huondoa kitu; huleta KosaLaUfunguo kisipokuwepo.
tofauti_linganifu: Hurudisha seti mpya ya vitu vilivyomo kwenye seti moja tu kati ya mbili, si zote. Sawa na alama `^`.
sasisha_tofauti_linganifu: Hubakiza humu vitu vilivyomo kwenye seti moja tu kati ya mbili.
muungano: Hurudisha seti mpya ya vitu vyote vya seti zote mbili. Sawa na alama `|`.
sasisha: Huongeza humu vitu vyote vya mkusanyiko mwingine.
''')

_NAMBA = mistari('''
kama_uwiano: Hurudisha jozi ya namba kamili mbili ambazo uwiano wake ni sawa na namba hii. Mfano: (0.5).kama_uwiano() ni (1, 2).
idadi_ya_biti: Hurudisha idadi ya biti zenye thamani 1 katika umbo la binari la namba.
urefu_wa_biti: Hurudisha idadi ya biti zinazohitajika kuandika namba kwa binari. Mfano: (5).urefu_wa_biti() ni 3.
kiambatani: Hurudisha kiambatani cha namba changamano: sehemu dhahania hubadilishwa alama.
asili: Sehemu ya chini ya namba ikiandikwa kama sehemu; kwa namba kamili ni 1.
kiasi: Sehemu ya juu ya namba ikiandikwa kama sehemu; kwa namba kamili ni namba yenyewe.
kutoka_baiti: Hutengeneza namba kamili kutoka kwenye mfululizo wa baiti.
kutoka_namba: Hutengeneza thamani ya aina hii kutoka kwenye namba nyingine.
kutoka_heksa: Hutengeneza namba ya desimali kutoka kwenye maandishi ya heksa.
heksa: Hurudisha maandishi ya heksa yanayowakilisha namba hii ya desimali.
sehemu_dhahania: Sehemu dhahania ya namba; kwa namba za kawaida ni 0.
sehemu_halisi: Sehemu halisi ya namba; kwa namba za kawaida ni namba yenyewe.
ni_namba_kamili: Huuliza kama namba haina sehemu ya desimali. Mfano: (4.0).ni_namba_kamili() ni Kweli.
kuwa_baiti: Hugeuza namba kamili kuwa mfululizo wa baiti wa urefu uliotaja.
''')

_MASAFA = mistari('''
hesabu: Hurudisha mara ngapi thamani inaonekana.
faharasa: Hurudisha nafasi ya kwanza ya thamani; huleta KosaLaThamani isipokuwepo.
mwanzo: Namba ambayo mfululizo unaanzia.
hatua: Kiasi kinachoongezwa kutoka namba moja hadi inayofuata.
mwisho: Namba ambayo mfululizo unaishia kabla ya kuifikia (yenyewe haimo).
faharasa_zake: Hurudisha (mwanzo, mwisho, hatua) halisi za kipande kwa mfululizo wa urefu uliotaja.
''')

_KUMBUKUMBU = mistari('''
mfululizo_wa_c: Kweli iwapo baiti zimepangwa mfululizo kwa mtindo wa safu-mlalo kwanza.
badili_aina: Hurudisha mwonekano mpya wa baiti zilezile zikisomwa kwa aina au umbo jingine.
mfululizo: Kweli iwapo baiti zimekaa mfululizo bila mapengo kwenye kumbukumbu.
hesabu: Hurudisha mara ngapi thamani inaonekana.
mfululizo_wa_f: Kweli iwapo baiti zimepangwa mfululizo kwa mtindo wa safu-wima kwanza.
umbizo: Maandishi yanayoeleza aina ya kila kipengele (kwa mfano B kwa baiti moja).
heksa: Hurudisha maandishi ya heksa ya baiti zilizomo.
faharasa: Hurudisha nafasi ya kwanza ya thamani.
ukubwa_wa_kipengele: Idadi ya baiti za kila kipengele.
idadi_ya_baiti: Jumla ya baiti zinazoonekana kwenye mwonekano huu.
idadi_ya_vipimo: Idadi ya vipimo vya data (1 kwa mstari, 2 kwa jedwali).
kitu: Kitu cha awali ambacho mwonekano huu unakiangalia.
kusoma_tu: Kweli iwapo baiti haziwezi kubadilishwa kupitia mwonekano huu.
achilia: Huachilia kumbukumbu ya kitu cha awali; baada ya hapo mwonekano hautumiki tena.
umbo: Kifungu cha urefu wa kila kipimo cha data.
hatua_za_baiti: Idadi ya baiti za kuruka ili kufika kipengele kinachofuata katika kila kipimo.
vianzio_vidogo: Taarifa ya ndani ya safu zisizokaa mfululizo; kwa kawaida ni kifungu kitupu.
kuwa_baiti: Hurudisha nakala ya data kama baiti.
kuwa_orodha: Hurudisha data kama orodha ya vipengele.
kuwa_kusoma_tu: Hurudisha mwonekano wa data ileile usioruhusu kubadilisha.
''')

_SIFA = mistari('''
kifutaji: Kipambo cha kutaja kazi inayoitwa sifa inapofutwa kwa `futa`.
kazi_ya_kufuta: Kazi inayoitwa sifa inapofutwa.
kazi_ya_kupata: Kazi inayoitwa sifa inaposomwa.
kazi_ya_kuweka: Kazi inayoitwa sifa inapopewa thamani.
kipataji: Kipambo cha kutaja kazi inayoitwa sifa inaposomwa.
kiwekaji: Kipambo cha kutaja kazi inayoitwa sifa inapopewa thamani, ili ukague thamani kwanza.
''')

_KIZALISHI = mistari('''
funga: Hufunga kizalishi; hakitatoa thamani nyingine.
tuma: Hutuma thamani ndani ya kizalishi (inakuwa jibu la `zalisha`) na kurudisha thamani inayofuata.
rusha_kosa: Hurusha kosa ndani ya kizalishi mahali kiliposimama.
''')

_KOSA = mistari('''
ongeza_dokezo: Huongeza maelezo ya ziada yatakayoonyeshwa chini ya ujumbe wa kosa.
hoja: Kifungu cha hoja ambazo kosa liliundwa nazo; ya kwanza kwa kawaida ni ujumbe.
na_ufuatiliaji: Huliwekea kosa ufuatiliaji uliotaja na kulirudisha.
herufi_zilizoandikwa: Idadi ya herufi zilizofanikiwa kuandikwa kabla ya kosa la kuzuiwa.
msimbo: Namba ya hali ambayo programu ilitoka nayo (kwa KutokaKwaMfumo).
tengeneza_kundi: Hutengeneza kundi jipya la aina ileile lenye makosa uliyotoa.
mwanzo: Nafasi ya kwanza ya data yenye tatizo (kwa makosa ya Unicode).
mwisho: Nafasi inayofuata baada ya data yenye tatizo (kwa makosa ya Unicode).
mstari_wa_mwisho: Namba ya mstari ambapo kosa la sintaksia linaishia.
nafasi_ya_mwisho: Nafasi ndani ya mstari ambapo kosa la sintaksia linaishia.
namba_ya_kosa: Namba ya kosa kutoka kwenye mfumo wa kompyuta.
makosa: Kifungu cha makosa yaliyomo ndani ya kundi la makosa.
jina_la_faili: Jina la faili lililohusika na kosa.
jina_la_faili_la_pili: Jina la faili la pili lililohusika, kwa vitendo vya faili mbili kama kuhamisha.
mstari: Namba ya mstari ambapo kosa la sintaksia lilitokea.
ujumbe: Ujumbe wa kundi la makosa.
ujumbe_mfupi: Ujumbe mfupi wa kosa bila taarifa za mahali.
jina: Jina lililohusika na kosa (kigeu, sifa au moduli iliyokosekana).
jina_kutoka: Jina ambalo halikupatikana wakati wa `kutoka ... leta`.
kitu: Kitu kilichokuwa kinasimbwa au kusimbuliwa kosa lilipotokea.
kitu_chenyewe: Kitu ambacho sifa yake ilikosekana.
nafasi: Nafasi ndani ya mstari ambapo kosa la sintaksia lilitokea.
njia: Njia ya faili la moduli iliyohusika na kosa la kuleta.
sababu: Maelezo mafupi ya sababu ya kosa la Unicode.
maelezo_ya_kosa: Maelezo ya kosa kutoka kwenye mfumo wa kompyuta.
kundi_dogo: Hurudisha kundi lenye makosa yale tu yanayolingana na sharti ulilotoa.
gawanya: Hugawa kundi kuwa makundi mawili: yanayolingana na sharti, na yasiyolingana.
maandishi: Mstari wa msimbo wenye kosa la sintaksia.
thamani: Thamani iliyorudishwa na kizalishi kilipomaliza (kwa MwishoWaRudio).
usimbaji: Jina la usimbaji uliotumika kosa la Unicode lilipotokea.
''')

_FAILI = mistari('''
hifadhi_ya_muda: Faili la baiti lililo chini ya faili hili la maandishi.
funga: Hufunga faili. Baada ya hapo haliwezi kusomwa wala kuandikwa. `tumia` hufanya hivi yenyewe.
imefungwa: Kweli iwapo faili limeshafungwa.
tenganisha: Hutenganisha faili la baiti lililo chini na kulirudisha; faili hili halitumiki tena.
usimbaji: Jina la usimbaji unaotumika kugeuza baiti kuwa maandishi, kwa mfano utf-8.
makosa: Namna makosa ya usimbaji yanavyoshughulikiwa.
namba_ya_faili: Hurudisha namba ambayo mfumo wa kompyuta unalitambua nayo faili hili.
safisha: Hulazimisha data iliyosubiri kwenye hifadhi ya muda iandikwe kwenye faili sasa hivi.
ni_terminali: Huuliza kama faili limeunganishwa na dirisha la amri.
hifadhi_kwa_mstari: Kweli iwapo data huandikwa kila mstari unapokamilika.
hali: Hali ambayo faili lilifunguliwa nayo (kusoma, kuandika au kuongeza).
jina: Jina la faili.
mistari_mipya: Aina za alama za mstari mpya zilizoonekana wakati wa kusoma.
chungulia: Hurudisha baiti zinazofuata bila kusogeza nafasi ya kusoma.
ghafi: Faili ghafi lililo chini kabisa, lisilo na hifadhi ya muda.
soma: Husoma na kurudisha maudhui yote ya faili, au idadi ya herufi uliyotaja. Mfano: maudhui = faili.soma().
soma_mara_moja: Husoma baiti kwa wito mmoja tu wa mfumo.
inasomeka: Huuliza kama faili linaweza kusomwa.
soma_ndani: Husoma baiti na kuziweka ndani ya safu ya baiti uliyotoa.
soma_ndani_mara_moja: Kama soma_ndani, lakini kwa wito mmoja tu wa mfumo.
soma_mstari: Husoma na kurudisha mstari mmoja unaofuata, pamoja na alama yake ya mstari mpya.
soma_mistari: Husoma mistari yote iliyobaki na kuirudisha kama orodha.
sanidi_upya: Hubadilisha mipangilio ya faili, kama usimbaji, bila kulifunga.
nenda: Husogeza nafasi ya kusoma au kuandika hadi mahali ulipotaja. Mfano: faili.nenda(0) hurudi mwanzo.
inahamishika: Huuliza kama nafasi ya kusoma inaweza kusogezwa.
nafasi: Hurudisha nafasi ya sasa ya kusoma au kuandika ndani ya faili.
kata: Hukata faili liishie kwenye nafasi ya sasa (au ukubwa uliotaja).
inaandikika: Huuliza kama faili linaweza kuandikwa.
andika: Huandika maandishi kwenye faili na kurudisha idadi ya herufi zilizoandikwa. Haiongezi mstari mpya yenyewe; ongeza "\\n".
andika_moja_kwa_moja: Kweli iwapo data huandikwa moja kwa moja bila kusubiri kwenye hifadhi ya muda.
andika_mistari: Huandika kila maandishi ya orodha kwenye faili, bila kuongeza alama za mstari mpya.
''')

# Aina za msingi: jina la Kiswahili na maelezo ya aina yenyewe.
AINA = {
    "builtins.str": ("maandishi", "Mfululizo wa herufi ulio ndani ya alama za nukuu. Haubadiliki: kila njia hurudisha maandishi mapya."),
    "builtins.list": ("orodha", "Mkusanyiko wenye mpangilio unaoweza kubadilishwa: kuongeza, kuondoa na kupanga vitu."),
    "builtins.tuple": ("kifungu", "Mkusanyiko wenye mpangilio usioweza kubadilishwa baada ya kuundwa."),
    "builtins.dict": ("kamusi", "Mkusanyiko wa jozi za ufunguo na thamani; thamani hupatikana kwa ufunguo wake."),
    "builtins.set": ("seti", "Mkusanyiko usio na mpangilio wala marudio, wenye vitendo vya muungano na makutano."),
    "builtins.frozenset": ("seti_ganda", "Seti isiyoweza kubadilishwa baada ya kuundwa."),
    "builtins.int": ("namba", "Namba kamili, chanya au hasi, isiyo na kikomo cha ukubwa."),
    "builtins.float": ("desimali", "Namba yenye nukta ya desimali."),
    "builtins.complex": ("changamano", "Namba yenye sehemu halisi na sehemu dhahania."),
    "builtins.bytes": ("baiti", "Mfululizo wa baiti usiobadilika: data ghafi."),
    "builtins.bytearray": ("safu_baiti", "Mfululizo wa baiti unaoweza kubadilishwa."),
    "builtins.range": ("masafa", "Mfululizo wa namba kamili kutoka mwanzo hadi kabla ya mwisho."),
    "builtins.slice": ("kipande", "Maelezo ya sehemu ya mfululizo: mwanzo, mwisho na hatua."),
    "builtins.memoryview": ("mwonekano_wa_kumbukumbu", "Dirisha la kuangalia baiti za kitu kingine bila kuzinakili."),
    "builtins.property": ("sifa", "Sifa ya darasa inayokokotolewa na kazi."),
    "builtins.generator": ("kizalishi", "Kitu kinachotoa thamani moja moja, kinachotengenezwa na kazi yenye `zalisha`."),
    "builtins.BaseException": ("Kosa", "Kila kosa ni kitu chenye sifa hizi, kulingana na aina yake."),
    "_io._IOBase": ("faili", "Kitu kinachorudishwa na `fungua()`: hukuruhusu kusoma na kuandika faili."),
}

_VYANZO = {
    "builtins.str": [_MAANDISHI],
    "builtins.bytes": [_MAANDISHI],
    "builtins.bytearray": [_ORODHA, _MAANDISHI],
    "builtins.list": [_ORODHA],
    "builtins.tuple": [_ORODHA],
    "builtins.dict": [_KAMUSI],
    "builtins.set": [_SETI],
    "builtins.frozenset": [_SETI],
    "builtins.int": [_NAMBA],
    "builtins.float": [_NAMBA],
    "builtins.complex": [_NAMBA],
    "builtins.range": [_MASAFA],
    "builtins.slice": [_MASAFA],
    "builtins.memoryview": [_KUMBUKUMBU],
    "builtins.property": [_SIFA],
    "builtins.generator": [_KIZALISHI],
    "builtins.BaseException": [_KOSA],
    "_io._IOBase": [_FAILI],
}

NJIA = {}
for _ufunguo, _maneno in _msingi.MADARASA.items():
    NJIA[_ufunguo] = {}
    for _neno in _maneno:
        for _chanzo in _VYANZO.get(_ufunguo, []):
            if _neno in _chanzo:
                NJIA[_ufunguo][_neno] = _chanzo[_neno]
                break

# ---------------------------------------------------------- majina maalum
MAJINA_MAALUM = mistari('''
__anzisha__: Huitwa kila kitu kipya cha darasa kinapoundwa; hapa ndipo sifa za mwanzo huwekwa. Hoja ya kwanza ni `binafsi`.
__unda__: Huitwa kabla ya `__anzisha__` kutengeneza kitu chenyewe. Hutumika kwa nadra, kwa aina zisizobadilika.
__futa__: Huitwa kitu kinapoondolewa kabisa kwenye kumbukumbu.
__maandishi__: Hurudisha maandishi ya kirafiki ya kitu, yanayotumiwa na `andika()` na `maandishi()`.
__wakilisha__: Hurudisha maandishi ya kiufundi ya kitu, yanayotumiwa na `wakilisha()` na dirisha la maingiliano.
__umbiza__: Huamua kitu kinavyoonekana ndani ya maandishi ya `f"..."` na `umbiza()`.
__baiti__: Huamua kitu kinavyogeuzwa kuwa baiti kwa `baiti()`.
__buli__: Huamua kama kitu ni Kweli au Uongo ndani ya `kama` na `buli()`.
__namba__: Huamua kitu kinavyogeuzwa kuwa namba kamili kwa `namba()`.
__desimali__: Huamua kitu kinavyogeuzwa kuwa namba ya desimali kwa `desimali()`.
__changamano__: Huamua kitu kinavyogeuzwa kuwa namba changamano.
__faharasa__: Huruhusu kitu kutumika kama namba ya nafasi ndani ya mabano ya mraba.
__heshi__: Hurudisha namba ya heshi ya kitu, ili kitumike kama ufunguo wa kamusi au ndani ya seti.
__urefu__: Huamua jibu la `urefu(kitu)`.
__ina__: Huamua jibu la `kitu_fulani katika kitu`.
__rudia__: Hurudisha kirudio, ili kitu kiweze kupitiwa kwa kitanzi cha `kwa`.
__kifuatacho__: Hurudisha kitu kinachofuata cha kirudio; hurusha MwishoWaRudio vikiisha.
__geuza__: Huamua jibu la `geuza(kitu)`.
__pata_kipengele__: Huamua kinachorudishwa kwa `kitu[ufunguo]`.
__weka_kipengele__: Huamua kinachotokea kwa `kitu[ufunguo] = thamani`.
__futa_kipengele__: Huamua kinachotokea kwa `futa kitu[ufunguo]`.
__haipo__: Huitwa na kamusi ufunguo unapokosekana, ili darasa litoe thamani mbadala.
__pata_sifa__: Huitwa sifa inapoombwa na haipatikani kwa njia ya kawaida.
__pata_kila_sifa__: Huitwa kila sifa yoyote inapoombwa. Tumia kwa uangalifu mkubwa.
__weka_sifa__: Huitwa kila sifa inapopewa thamani.
__futa_sifa__: Huitwa sifa inapofutwa.
__orodhesha__: Huamua majina yanayorudishwa na `orodhesha(kitu)`.
__ita__: Huruhusu kitu kuitwa kama kazi: `kitu(hoja)`.
__ingia__: Huitwa mwanzoni mwa `tumia kitu iwe jina:`; kinachorudishwa ndicho hupewa jina.
__ondoka__: Huitwa mwishoni mwa `tumia`, hata kosa likitokea; hapa ndipo kitu hufungwa.
__ingia_sambamba__: Kama `__ingia__`, kwa `sambamba tumia`.
__ondoka_sambamba__: Kama `__ondoka__`, kwa `sambamba tumia`.
__rudia_sambamba__: Kama `__rudia__`, kwa `sambamba kwa`.
__kifuatacho_sambamba__: Kama `__kifuatacho__`, kwa kirudio cha sambamba.
__subiri__: Huruhusu kitu kusubiriwa kwa `subiri`.
__sawa__: Huamua jibu la `a == b`.
__si_sawa__: Huamua jibu la `a != b`.
__ndogo__: Huamua jibu la `a < b`; pia hutumiwa na `panga()`.
__ndogo_au_sawa__: Huamua jibu la `a <= b`.
__kubwa__: Huamua jibu la `a > b`.
__kubwa_au_sawa__: Huamua jibu la `a >= b`.
__hasi__: Huamua jibu la `-a`.
__chanya__: Huamua jibu la `+a`.
__thamani_kamili__: Huamua jibu la `thamani_kamili(a)`.
__pindua__: Huamua jibu la `~a`.
__gawa_baki__: Huamua jibu la `gawa_baki(a, b)`.
__gawa_baki_kulia__: Kama `__gawa_baki__`, kitu kikiwa hoja ya pili.
__kadiria__: Huamua jibu la `kadiria(a)`.
__kata__: Huamua jibu la kukata sehemu ya desimali.
__sakafu__: Huamua jibu la `hisabati.sakafu(a)`.
__dari__: Huamua jibu la `hisabati.dari(a)`.
__pata__: Njia ya kieleza-sifa: huitwa sifa ya darasa inaposomwa kupitia kitu.
__weka__: Njia ya kieleza-sifa: huitwa sifa ya darasa inapopewa thamani.
__ondoa__: Njia ya kieleza-sifa: huitwa sifa ya darasa inapofutwa.
__weka_jina__: Huitwa kieleza-sifa kinapowekwa ndani ya darasa, kikiambiwa jina lake.
__anzisha_darasa_dogo__: Huitwa kwenye darasa mama kila darasa jipya linaporithi kutoka kwake.
__pata_kipengele_cha_darasa__: Huamua maana ya `Darasa[aina]`, inayotumika kwenye maelezo ya aina.
__kagua_kitu__: Huamua jibu la `ni_aina(kitu, Darasa)`.
__kagua_darasa_dogo__: Huamua jibu la `ni_darasa_dogo(A, Darasa)`.
__andaa__: Hutayarisha kamusi ya majina kabla ya mwili wa darasa kuendeshwa.
__baada_ya_kuanzisha__: Katika darasa la data, huitwa mara baada ya `__anzisha__` iliyotengenezwa.
__hoja_za_kulinganisha__: Kifungu cha majina ya sifa yanayotumika kwa mpangilio ndani ya `linganisha ... ikiwa Darasa(a, b)`.
__nafasi__: Orodha ya majina ya sifa pekee ambazo vitu vya darasa vinaruhusiwa kuwa nazo; hupunguza kumbukumbu.
__jina__: Jina la moduli, darasa au kazi. Kwenye faili unaloliendesha moja kwa moja ni "__kuu__".
__jina_kamili__: Jina la darasa au kazi pamoja na mahali lilipofafanuliwa, kama Darasa.njia.
__moduli__: Jina la moduli ambamo darasa au kazi ilifafanuliwa.
__faili__: Njia ya faili ambalo moduli ilisomwa kutoka kwake.
__maelezo__: Maandishi ya maelezo yaliyoandikwa mstari wa kwanza wa kazi, darasa au moduli.
__kamusi__: Kamusi ya sifa za kitu na thamani zake.
__darasa__: Darasa la kitu.
__wazazi__: Kifungu cha madarasa ambayo darasa hili linarithi moja kwa moja.
__mzazi__: Darasa mzazi wa kwanza wa darasa hili.
__mpangilio_wa_wazazi__: Mpangilio ambao madarasa mama hutafutwa sifa inapoombwa.
__madarasa_madogo__: Hurudisha orodha ya madarasa yanayorithi moja kwa moja kutoka darasa hili.
__maelezo_ya_aina__: Kamusi ya aina zilizotajwa kwa hoja na vigeu.
__ukubwa__: Hurudisha ukubwa wa kitu kwenye kumbukumbu, kwa baiti.
__vyote__: Orodha ya majina ambayo moduli hutoa kwa `kutoka moduli leta *`. Kwenye msimbo huandikwa `__zote__`.
__toleo__: Namba ya toleo la moduli au kifurushi.
__kifurushi__: Jina la kifurushi ambamo moduli imo.
__njia__: Orodha ya saraka za kifurushi ambamo moduli zake hutafutwa.
__chanzo__: Kosa lililosababisha kosa hili, lililowekwa kwa `rusha ... kutoka kosa`.
__muktadha__: Kosa lililokuwa likishughulikiwa kosa hili lilipotokea.
__ufuatiliaji__: Ufuatiliaji wa kosa: orodha ya mistari iliyopitiwa hadi kosa lilipotokea.
__madokezo__: Orodha ya madokezo yaliyoongezwa kwenye kosa kwa `ongeza_dokezo`.
__binafsi__: Kitu ambacho njia imefungwa nacho.
__kazi__: Kazi halisi iliyo ndani ya njia.
__msimbo__: Kitu cha msimbo uliotayarishwa wa kazi.
__chaguo_msingi__: Kifungu cha thamani za kawaida za hoja za kazi.
__za_kiulimwengu__: Kamusi ya majina ya programu nzima ambayo kazi huyaona.
__leta__: Kazi ya ndani inayotumiwa na kauli ya `leta`.
''')

_SHUGHULI = {
    "jumlisha": "+", "toa": "-", "zidisha": "*", "gawa": "/", "gawa_kamili": "//",
    "baki": "%", "kipeo": "**", "zidisha_matriki": "@", "na": "&", "au": "|",
    "au_pekee": "^", "sogeza_kushoto": "<<", "sogeza_kulia": ">>",
}
for _jina, _alama in _SHUGHULI.items():
    MAJINA_MAALUM[f"__{_jina}__"] = f"Huamua jibu la `a {_alama} b` kitu kikiwa upande wa kushoto."
    MAJINA_MAALUM[f"__{_jina}_kulia__"] = (
        f"Huamua jibu la `a {_alama} b` kitu kikiwa upande wa kulia, pale wa kushoto asipojua la kufanya.")
    MAJINA_MAALUM[f"__{_jina}_hapa__"] = (
        f"Huamua kinachotokea kwa `a {_alama}= b`: kitu hujibadilisha chenyewe.")

assert set(_MAJINA_MAALUM) <= set(MAJINA_MAALUM), sorted(set(_MAJINA_MAALUM) - set(MAJINA_MAALUM))
