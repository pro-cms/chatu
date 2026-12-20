"""Maelezo ya moduli za maktaba ya kawaida."""

from .zana import mistari

MODULI = mistari("""
hisabati: Kazi za hesabu za juu: vipeuo, sini, kosini, logi na viwango kama pai.
nasibu: Hutoa namba za kubahatisha, huchagua kitu kimoja kwenye orodha na huchanganya mpangilio wa orodha.
muda: Hupima muda unaopita, husimamisha programu kwa sekunde kadhaa na husoma saa ya kompyuta.
tarehe: Aina za kuhifadhi tarehe, saa na vipindi vya muda, pamoja na kukokotoa tofauti kati yake.
json: Hubadilisha kamusi na orodha kuwa maandishi ya JSON, na kuyasoma tena kutoka kwenye maandishi au faili.
csv: Husoma na kuandika faili za CSV, yaani majedwali ambayo thamani zake hutenganishwa kwa koma.
mfumo: Huwasiliana na mfumo wa kompyuta: saraka, faili, vigeu vya mazingira na michakato inayoendelea.
mfumo.njia: Kazi za kushughulikia njia za faili kama maandishi: kuunga, kugawa na kukagua kama zipo.
njia: Hutoa darasa la Njia linalowakilisha mahali pa faili au saraka, pamoja na kazi za kuisoma na kuiandika.
mafaili: Kazi za kunakili, kuhamisha na kufuta faili na saraka nzima, pamoja na kutengeneza vifurushi.
mfumo_wa_chatu: Taarifa za programu inayoendeshwa sasa: hoja zake, toleo, ingizo, tokeo na moduli zilizopakiwa.
ruwaza: Hutafuta na kubadilisha vipande vya maandishi vinavyofuata ruwaza maalum, kwa mfano namba za simu.
herufi: Makundi ya herufi yaliyo tayari, kama herufi ndogo, tarakimu na alama, pamoja na violezo vya maandishi.
mikusanyiko: Aina za ziada za kuhifadhi vitu vingi, kama kihesabu, foleni na kamusi zenye thamani ya msingi.
marudio: Zana za kupitia vitu kimoja kimoja: kuunganisha mifuatano, kuikata, na kutoa michanganyiko na mipangilio.
zana_za_kazi: Zana zinazofanya kazi juu ya kazi nyingine, kama kuhifadhi majibu kwenye akiba na kujaza hoja mapema.
takwimu: Hukokotoa takwimu za namba, kama wastani, kati, inayojirudia zaidi na mkengeuko sanifu.
desimali_kamili: Namba za desimali zisizopoteza usahihi, zinazofaa kwa hesabu za fedha.
sehemu: Namba za sehemu zenye kiasi na asili, kama 1/3, zinazokokotolewa bila kupoteza usahihi.
nakala: Hutengeneza nakala ya kitu ili kubadilisha nakala kusiathiri kitu cha awali.
teuzi: Hutengeneza madarasa yenye majina maalum yasiyobadilika, kama siku za wiki au rangi.
madarasa_ya_data: Hurahisisha kuunda madarasa ya kuhifadhi data kwa kuandika nyuga zake tu.
mtandao: Hufungua anwani za mtandao, hupakua kurasa na faili, na hutuma maombi ya HTTP.
changanua_anwani: Hugawa anwani za mtandao (URL) katika sehemu zake na husimba maandishi ili yafae ndani ya anwani.
tafuta_faili: Hutafuta faili ambazo majina yake yanalingana na ruwaza yenye nyota, kama "*.txt".
siri: Hutoa namba na maandishi ya kubahatisha yaliyo salama kwa nywila na funguo za siri.
heshi: Hukokotoa heshi za data, yaani alama fupi inayotambulisha data bila kuifichua, kama SHA-256.
kitambulisho: Hutengeneza vitambulisho vya kipekee ambavyo ni vigumu mno kufanana na vingine popote duniani.
faili_za_muda: Hutengeneza faili na saraka za muda ambazo hufutwa zenyewe baada ya kutumika.
zipu: Husoma na kutengeneza faili za ZIP, yaani vifurushi vinavyobeba faili nyingi zilizobanwa.
kivinjari: Hufungua anwani za mtandao kwenye kivinjari cha kompyuta yako.
kunja_maandishi: Hukunja maandishi marefu yawe mistari mifupi, huyafupisha na hurekebisha nafasi za mwanzo wa mistari.
jukwaa: Hutoa taarifa za kompyuta inayotumika: mfumo wake, toleo, kichakataji na jina lake.
nywila: Huomba nywila kutoka kwa mtumiaji bila kuionyesha kwenye skrini inapoandikwa.
base64: Husimba baiti kuwa herufi za kawaida ili zipite salama ndani ya maandishi, na kuzisimbua tena.
vipengele: Vipengele vya kutengeneza ukurasa wa tovuti, kama kichwa, aya, picha na jedwali, bila kuandika lugha nyingine.
""")

MAJINA = {}
MADARASA = {}

# ---------------------------------------------------------------- hisabati
MAJINA["math"] = mistari("""
pai: Kiwango cha pai (3.14159...), uwiano wa mzingo wa duara na kipenyo chake.
e: Kiwango cha e (2.71828...), kizio cha logi asilia kinachotumika katika hesabu za ukuaji.
tau: Kiwango cha tau (6.28318...), sawa na pai mara mbili; uwiano wa mzingo wa duara na nusu kipenyo chake.
isiyo_na_mwisho: Thamani ya desimali iliyo kubwa kuliko namba yoyote; inawakilisha kisicho na mwisho.
si_namba: Thamani maalum ya desimali inayoonyesha kwamba jibu la hesabu si namba halali.
kipeuo: Hurudisha kipeuo cha pili cha namba. Mfano: kipeuo(16) ni 4.0.
kipeuo_kamili: Hurudisha kipeuo cha pili kama namba kamili, sehemu ya desimali ikiachwa. Mfano: kipeuo_kamili(17) ni 4.
kipeuo_cha_tatu: Hurudisha kipeuo cha tatu cha namba. Mfano: kipeuo_cha_tatu(27) ni 3.0.
sakafu: Hurudisha namba kamili kubwa zaidi isiyozidi namba uliyotoa. Mfano: sakafu(3.7) ni 3.
dari: Hurudisha namba kamili ndogo zaidi isiyopungua namba uliyotoa. Mfano: dari(3.2) ni 4.
kata: Huondoa sehemu ya desimali na kurudisha namba kamili iliyobaki. Mfano: kata(-3.7) ni -3.
kipeo: Hurudisha namba ya kwanza ikiwa imeinuliwa kwa kipeo cha namba ya pili, kama desimali. Mfano: kipeo(2, 3) ni 8.0.
kipeo_cha_e: Hurudisha e iliyoinuliwa kwa kipeo ulichotoa. Mfano: kipeo_cha_e(0) ni 1.0.
kipeo_cha_2: Hurudisha 2 iliyoinuliwa kwa kipeo ulichotoa. Mfano: kipeo_cha_2(3) ni 8.0.
kipeo_cha_e_toa_1: Hurudisha e kwa kipeo ulichotoa, toa 1; ni sahihi zaidi kwa namba zilizo karibu sana na sifuri.
thamani_kamili: Hurudisha ukubwa wa namba bila alama ya hasi, kama desimali. Mfano: thamani_kamili(-3) ni 3.0.
faktoria: Hurudisha zao la namba kamili zote kuanzia 1 hadi namba uliyotoa. Mfano: faktoria(5) ni 120.
kigawanyo_kikubwa: Hurudisha namba kamili kubwa zaidi inayogawa namba zote ulizotoa bila baki. Mfano: kigawanyo_kikubwa(12, 18) ni 6.
kigawe_kidogo: Hurudisha namba kamili ndogo zaidi inayogawanyika kwa kila namba uliyotoa. Mfano: kigawe_kidogo(4, 6) ni 12.
sini: Hurudisha sini ya pembe iliyotolewa kwa radiani. Mfano: sini(0) ni 0.0.
kosini: Hurudisha kosini ya pembe iliyotolewa kwa radiani. Mfano: kosini(0) ni 1.0.
tanjenti: Hurudisha tanjenti ya pembe iliyotolewa kwa radiani. Mfano: tanjenti(0) ni 0.0.
sini_kinyume: Hurudisha pembe, kwa radiani, ambayo sini yake ni namba uliyotoa. Mfano: sini_kinyume(0) ni 0.0.
kosini_kinyume: Hurudisha pembe, kwa radiani, ambayo kosini yake ni namba uliyotoa. Mfano: kosini_kinyume(1) ni 0.0.
tanjenti_kinyume: Hurudisha pembe, kwa radiani, ambayo tanjenti yake ni namba uliyotoa. Mfano: tanjenti_kinyume(0) ni 0.0.
tanjenti_kinyume_2: Hurudisha pembe, kwa radiani, ya nukta yenye wima y na ulalo x, ikizingatia alama za zote mbili. Hoja ni (y, x).
sini_haipa: Hurudisha sini ya haipaboli ya namba uliyotoa. Mfano: sini_haipa(0) ni 0.0.
kosini_haipa: Hurudisha kosini ya haipaboli ya namba uliyotoa. Mfano: kosini_haipa(0) ni 1.0.
tanjenti_haipa: Hurudisha tanjenti ya haipaboli ya namba uliyotoa. Mfano: tanjenti_haipa(0) ni 0.0.
sini_haipa_kinyume: Hurudisha namba ambayo sini yake ya haipaboli ni namba uliyotoa. Mfano: sini_haipa_kinyume(0) ni 0.0.
kosini_haipa_kinyume: Hurudisha namba ambayo kosini yake ya haipaboli ni namba uliyotoa. Mfano: kosini_haipa_kinyume(1) ni 0.0.
tanjenti_haipa_kinyume: Hurudisha namba ambayo tanjenti yake ya haipaboli ni namba uliyotoa. Mfano: tanjenti_haipa_kinyume(0) ni 0.0.
logi: Hurudisha logi asilia ya namba, au logi kwa kizio unachotoa kama hoja ya pili. Mfano: logi(8, 2) ni 3.0.
logi2: Hurudisha logi ya namba kwa kizio cha 2. Mfano: logi2(8) ni 3.0.
logi10: Hurudisha logi ya namba kwa kizio cha 10. Mfano: logi10(1000) ni 3.0.
logi_ya_1_jumlisha: Hurudisha logi asilia ya 1 jumlisha namba uliyotoa; ni sahihi zaidi kwa namba zilizo karibu na sifuri.
kuwa_nyuzi: Hubadilisha pembe kutoka radiani kuwa nyuzi. Mfano: kuwa_nyuzi(pai) ni 180.0.
kuwa_radiani: Hubadilisha pembe kutoka nyuzi kuwa radiani. Mfano: kuwa_radiani(180) ni sawa na pai.
ni_si_namba: Hurudisha Kweli ikiwa thamani uliyotoa ni si_namba, vinginevyo hurudisha Uongo.
haina_mwisho: Hurudisha Kweli ikiwa namba ni isiyo na mwisho, iwe chanya au hasi; vinginevyo Uongo.
ina_mwisho: Hurudisha Kweli ikiwa namba ni ya kawaida, yaani si isiyo na mwisho wala si_namba.
zinakaribiana: Hurudisha Kweli ikiwa namba mbili zinakaribiana kiasi cha kuhesabiwa sawa. Mfano: zinakaribiana(0.1 + 0.2, 0.3) ni Kweli.
kiegama: Hurudisha urefu wa kiegama cha pembetatu mraba kutokana na pande zake fupi. Mfano: kiegama(3, 4) ni 5.0.
umbali: Hurudisha umbali kati ya nukta mbili zilizotolewa kama vifungu vya namba. Mfano: umbali((0, 0), (3, 4)) ni 5.0.
zidisho: Huzidisha namba zote za orodha na kurudisha jibu. Mfano: zidisho([2, 3, 4]) ni 24.
jumla_sahihi: Hujumlisha desimali za orodha bila makosa madogo ya ukadiriaji. Mfano: jumla_sahihi([0.1] * 10) ni 1.0.
jumla_ya_zidisho: Huzidisha vitu vya orodha mbili kimoja kwa kimoja kisha hujumlisha majibu. Mfano: jumla_ya_zidisho([1, 2], [3, 4]) ni 11.
michanganyiko: Hurudisha idadi ya njia za kuchagua vitu k kati ya n bila kujali mpangilio. Mfano: michanganyiko(5, 2) ni 10.
mipangilio: Hurudisha idadi ya njia za kuchagua vitu k kati ya n ukijali mpangilio. Mfano: mipangilio(5, 2) ni 20.
nakili_alama: Hurudisha ukubwa wa namba ya kwanza ukiwa na alama ya namba ya pili. Mfano: nakili_alama(3, -1) ni -3.0.
baki_ya_karibu: Hurudisha tofauti kati ya namba ya kwanza na kigawe cha namba ya pili kilicho karibu nayo zaidi. Mfano: baki_ya_karibu(7, 4) ni -1.0.
baki_ya_desimali: Hurudisha baki ya kugawa namba mbili kama desimali, yenye alama ya namba ya kwanza. Mfano: baki_ya_desimali(-7, 3) ni -1.0.
tenga_sehemu: Hutenga namba kuwa kifungu cha sehemu ya desimali na sehemu kamili. Mfano: tenga_sehemu(3.5) ni (0.5, 3.0).
tenga_kipeo: Hurudisha kifungu (m, k) ambapo namba ni sawa na m mara 2 kwa kipeo k. Mfano: tenga_kipeo(8) ni (0.5, 4).
unga_kipeo: Hurudisha namba ya kwanza mara 2 iliyoinuliwa kwa kipeo cha namba ya pili. Mfano: unga_kipeo(0.5, 4) ni 8.0.
zidisha_jumlisha: Hurudisha namba ya kwanza mara ya pili, jumlisha ya tatu, kwa ukadiriaji mmoja tu. Mfano: zidisha_jumlisha(2, 3, 4) ni 10.0.
gama: Hurudisha thamani ya kazi ya gama, inayopanua faktoria hadi kwenye desimali. Mfano: gama(5) ni 24.0.
logi_ya_gama: Hurudisha logi asilia ya ukubwa, bila alama ya hasi, wa kazi ya gama kwa namba uliyotoa.
kazi_ya_kosa: Hurudisha thamani ya kazi ya kosa, inayotumika katika takwimu na uwezekano. Mfano: kazi_ya_kosa(0) ni 0.0.
kazi_ya_kosa_kamilishi: Hurudisha 1 toa kazi_ya_kosa ya namba uliyotoa. Mfano: kazi_ya_kosa_kamilishi(0) ni 1.0.
inayofuata: Hurudisha desimali inayofuata mara baada ya namba ya kwanza, ukielekea upande wa namba ya pili.
hatua_ndogo: Hurudisha tofauti kati ya desimali uliyotoa na desimali inayofuata baada yake kwa ukubwa.
""")

# ------------------------------------------------------------------ nasibu
_NASIBU = mistari("""
nasibu: Hurudisha desimali ya kubahatisha kuanzia 0.0 hadi chini ya 1.0.
namba_nasibu: Hurudisha namba kamili ya kubahatisha kati ya mipaka miwili, yote miwili ikiwemo. Mfano: namba_nasibu(1, 6) hutoa namba ya dadu.
masafa_nasibu: Hurudisha namba ya kubahatisha kutoka kwenye masafa, bila kufikia mwisho. Mfano: masafa_nasibu(0, 10, 2) hutoa 0, 2, 4, 6 au 8.
desimali_nasibu: Hurudisha desimali ya kubahatisha kati ya namba mbili ulizotoa. Mfano: desimali_nasibu(1, 2) hutoa kama 1.37.
chagua: Hurudisha kitu kimoja cha kubahatisha kutoka kwenye orodha. Mfano: chagua(["chai", "kahawa"]).
chagua_kadhaa: Hurudisha orodha ya vitu vya kubahatisha; kitu kimoja kinaweza kuchaguliwa zaidi ya mara moja. Mfano: chagua_kadhaa([1, 2, 3], idadi=5).
changanya: Huchanganya mpangilio wa vitu ndani ya orodha yenyewe kwa kubahatisha; hurudisha Hakuna.
sampuli: Hurudisha orodha mpya ya vitu vya kubahatisha, kila kitu kikichaguliwa mara moja tu. Mfano: sampuli([1, 2, 3, 4], 2).
mbegu: Huweka mahali pa kuanzia pa namba za kubahatisha ili mfuatano uleule upatikane kila mara. Mfano: mbegu(42).
biti_nasibu: Hurudisha namba kamili ya kubahatisha yenye idadi ya biti uliyotoa. Mfano: biti_nasibu(8) hutoa namba kati ya 0 na 255.
baiti_nasibu: Hurudisha baiti za kubahatisha kwa idadi uliyotoa. Mfano: baiti_nasibu(4) hutoa baiti nne.
pata_hali: Hurudisha hali ya ndani ya kitoa namba za kubahatisha ili uihifadhi na kuirudisha baadaye.
weka_hali: Hurudisha kitoa namba za kubahatisha kwenye hali uliyoihifadhi awali kwa pata_hali.
gauss: Hurudisha desimali ya kubahatisha inayofuata usambazaji wa kawaida; hoja ni wastani na mkengeuko sanifu.
usambazaji_wa_kawaida: Hurudisha desimali ya kubahatisha ya usambazaji wa kawaida; hoja ni wastani na mkengeuko sanifu, kama gauss.
pembetatu: Hurudisha desimali ya kubahatisha kati ya chini na juu, inayoangukia mara nyingi karibu na kilele ulichotoa.
""")
MAJINA["random"] = {**_NASIBU, **mistari("""
Nasibu: Darasa la kitoa namba za kubahatisha chenye hali yake binafsi, tofauti na kile cha pamoja cha moduli.
NasibuYaMfumo: Darasa la kitoa namba za kubahatisha kinachotumia chanzo cha mfumo wa kompyuta; hakitabiriki na hakitumii mbegu.
""")}
MADARASA["random.Random"] = _NASIBU

# -------------------------------------------------------------------- muda
MAJINA["time"] = mistari("""
sasa: Hurudisha idadi ya sekunde, kama desimali, tangu tarehe 1 Januari 1970 saa sita usiku kwa UTC.
sasa_nano: Hurudisha idadi ya nanosekunde, kama namba kamili, tangu tarehe 1 Januari 1970 kwa UTC.
lala: Husimamisha programu kwa sekunde ulizotoa kisha huendelea. Mfano: lala(2) husubiri sekunde mbili.
kipima_muda: Hurudisha sekunde za saa sahihi sana; tofauti ya vipimo viwili ni muda ambao kazi imechukua.
saa_isiyorudi_nyuma: Hurudisha sekunde za saa ambayo hairudi nyuma hata saa ya kompyuta ikirekebishwa; hufaa kupima vipindi.
muda_wa_mchakato: Hurudisha sekunde ambazo kichakataji kimetumia kuendesha programu hii, bila kuhesabu muda wa kulala.
muda_wa_hapa: Hubadilisha sekunde kuwa muda wa kanda yako wenye mwaka, mwezi, siku na saa; bila hoja hutumia sasa.
muda_wa_dunia: Hubadilisha sekunde kuwa muda wa UTC wenye mwaka, mwezi, siku na saa; bila hoja hutumia sasa.
kuwa_sekunde: Hubadilisha muda wa kanda yako wenye mwaka, mwezi, siku na saa kuwa sekunde tangu 1970.
umbiza_muda: Hurudisha muda kama maandishi kwa umbo unalotaka. Mfano: umbiza_muda("%d/%m/%Y") hutoa kama "20/12/2026".
soma_muda: Husoma maandishi ya muda kwa umbo ulilotoa na kurudisha muda wenye mwaka, mwezi na siku. Mfano: soma_muda("20/12/2026", "%d/%m/%Y").
muda_kwa_maandishi: Hubadilisha sekunde kuwa maandishi ya tarehe na saa ya kanda yako; bila hoja hutumia sasa.
tofauti_ya_kanda: Idadi ya sekunde ambazo kanda yako iko magharibi mwa UTC; kwa Afrika Mashariki ni -10800.
majina_ya_kanda: Kifungu chenye majina mawili ya kanda yako ya saa: la kawaida na la saa za kiangazi.
""")
MADARASA["time.struct_time"] = mistari("""
mwaka: Mwaka wa muda huu kama namba kamili, kwa mfano 2026.
mwezi: Mwezi wa muda huu kama namba kuanzia 1 (Januari) hadi 12 (Desemba).
siku: Siku ya mwezi ya muda huu kama namba kuanzia 1 hadi 31.
saa: Saa ya muda huu kama namba kuanzia 0 hadi 23.
dakika: Dakika ya muda huu kama namba kuanzia 0 hadi 59.
sekunde: Sekunde ya muda huu kama namba, kwa kawaida kuanzia 0 hadi 59.
siku_ya_wiki: Siku ya wiki kama namba kuanzia 0 (Jumatatu) hadi 6 (Jumapili).
siku_ya_mwaka: Siku ya mwaka kama namba kuanzia 1 hadi 366; tarehe 1 Januari ni 1.
""")

# ------------------------------------------------------------------ tarehe
MAJINA["datetime"] = mistari("""
Tarehe: Darasa la tarehe yenye mwaka, mwezi na siku. Mfano: Tarehe(2026, 12, 20).
TareheNaSaa: Darasa la tarehe pamoja na saa. Mfano: TareheNaSaa(2026, 12, 20, 14, 30).
Saa: Darasa la saa ya siku yenye saa, dakika na sekunde, bila tarehe. Mfano: Saa(14, 30).
Kipindi: Darasa la urefu wa muda, kama siku au saa, unaoweza kujumlishwa au kutolewa kwenye tarehe. Mfano: Kipindi(siku=7).
Kanda: Darasa la kanda ya saa yenye tofauti isiyobadilika na UTC. Mfano: Kanda(Kipindi(saa=3)).
TaarifaZaKanda: Darasa la msingi la kanda za saa; hutumiwa na wanaotengeneza kanda zao wenyewe.
UTC: Kanda ya saa ya UTC, saa ya kimataifa ambayo kanda nyingine zote hupimwa kutoka kwake.
MWAKA_WA_CHINI: Mwaka mdogo zaidi unaokubalika kwenye tarehe, ambao ni 1.
MWAKA_WA_JUU: Mwaka mkubwa zaidi unaokubalika kwenye tarehe, ambao ni 9999.
""")
MADARASA["datetime.date"] = mistari("""
mwaka: Mwaka wa tarehe hii kama namba kamili, kwa mfano 2026.
mwezi: Mwezi wa tarehe hii kama namba kuanzia 1 (Januari) hadi 12 (Desemba).
siku: Siku ya mwezi ya tarehe hii kama namba kuanzia 1 hadi 31.
leo: Hurudisha tarehe ya leo kulingana na saa ya kompyuta yako. Mfano: Tarehe.leo().
siku_ya_wiki: Hurudisha siku ya wiki kama namba kuanzia 0 (Jumatatu) hadi 6 (Jumapili).
siku_ya_wiki_iso: Hurudisha siku ya wiki kama namba kuanzia 1 (Jumatatu) hadi 7 (Jumapili).
umbo_la_iso: Hurudisha tarehe kama maandishi ya umbo la mwaka-mwezi-siku. Mfano: "2026-12-20".
kutoka_iso: Hutengeneza tarehe kutoka kwenye maandishi ya umbo la mwaka-mwezi-siku. Mfano: Tarehe.kutoka_iso("2026-12-20").
umbiza: Hurudisha tarehe kama maandishi kwa umbo unalotaka. Mfano: umbiza("%d/%m/%Y") hutoa "20/12/2026".
badilisha: Hurudisha tarehe mpya ambayo sehemu ulizotaja zimebadilishwa. Mfano: badilisha(siku=1) hutoa siku ya kwanza ya mwezi.
kwa_maandishi: Hurudisha tarehe kama maandishi ya umbo la zamani la Kiingereza lenye siku ya wiki, mwezi, siku na mwaka.
kifungu_cha_muda: Hurudisha tarehe kama muda wenye mwaka, mwezi, siku na saa, unaotumiwa na moduli ya muda.
namba_ya_siku: Hurudisha idadi ya siku tangu tarehe 1 Januari mwaka 1, ambayo yenyewe ni siku ya 1.
kutoka_namba_ya_siku: Hutengeneza tarehe kutoka kwenye idadi ya siku tangu tarehe 1 Januari mwaka 1.
kutoka_muhuri: Hutengeneza tarehe ya kanda yako kutoka kwenye idadi ya sekunde tangu 1970.
kalenda_ya_iso: Hurudisha kifungu chenye mwaka, namba ya wiki na siku ya wiki kwa kalenda ya ISO.
kutoka_kalenda_ya_iso: Hutengeneza tarehe kutoka kwenye mwaka, namba ya wiki na siku ya wiki. Mfano: Tarehe.kutoka_kalenda_ya_iso(2026, 51, 7).
ndogo_zaidi: Tarehe ya mapema zaidi inayowezekana, yaani tarehe 1 Januari mwaka 1.
kubwa_zaidi: Tarehe ya mwisho kabisa inayowezekana, yaani tarehe 31 Desemba mwaka 9999.
usahihi: Tofauti ndogo zaidi kati ya tarehe mbili zisizo sawa, ambayo ni kipindi cha siku moja.
""")
MADARASA["datetime.time"] = mistari("""
saa: Saa ya muda huu kama namba kuanzia 0 hadi 23.
dakika: Dakika ya muda huu kama namba kuanzia 0 hadi 59.
sekunde: Sekunde ya muda huu kama namba kuanzia 0 hadi 59.
maikrosekunde: Sehemu ya sekunde kama namba kuanzia 0 hadi 999999; maikrosekunde milioni moja ni sekunde moja.
kanda: Kanda ya saa iliyoambatishwa kwenye saa hii, au Hakuna ikiwa haina kanda.
tofauti_na_utc: Hurudisha kipindi ambacho saa hii inatofautiana na UTC, au Hakuna ikiwa haina kanda.
jina_la_kanda: Hurudisha jina la kanda ya saa kama maandishi, au Hakuna ikiwa haina kanda.
saa_za_kiangazi: Hurudisha kipindi kilichoongezwa kwa ajili ya saa za kiangazi, au Hakuna ikiwa hakijulikani.
mkunjo: Namba 0 au 1 inayotofautisha saa mbili zinazojirudia pale saa inaporudishwa nyuma mwishoni mwa kiangazi.
umbo_la_iso: Hurudisha saa kama maandishi ya umbo la saa:dakika:sekunde. Mfano: "14:30:00".
kutoka_iso: Hutengeneza saa kutoka kwenye maandishi ya umbo la saa:dakika:sekunde. Mfano: Saa.kutoka_iso("14:30").
umbiza: Hurudisha saa kama maandishi kwa umbo unalotaka. Mfano: umbiza("%H:%M") hutoa "14:30".
badilisha: Hurudisha saa mpya ambayo sehemu ulizotaja zimebadilishwa. Mfano: badilisha(dakika=0).
ndogo_zaidi: Saa ya mapema zaidi ya siku, yaani saa sita kamili usiku (00:00).
kubwa_zaidi: Saa ya mwisho kabisa ya siku, yaani 23:59:59 na maikrosekunde 999999.
usahihi: Tofauti ndogo zaidi kati ya saa mbili zisizo sawa, ambayo ni kipindi cha maikrosekunde moja.
""")
MADARASA["datetime.datetime"] = mistari("""
saa: Saa ya muda huu kama namba kuanzia 0 hadi 23.
dakika: Dakika ya muda huu kama namba kuanzia 0 hadi 59.
sekunde: Sekunde ya muda huu kama namba kuanzia 0 hadi 59.
maikrosekunde: Sehemu ya sekunde kama namba kuanzia 0 hadi 999999; maikrosekunde milioni moja ni sekunde moja.
kanda: Kanda ya saa iliyoambatishwa kwenye muda huu, au Hakuna ikiwa hauna kanda.
tofauti_na_utc: Hurudisha kipindi ambacho muda huu unatofautiana na UTC, au Hakuna ikiwa hauna kanda.
jina_la_kanda: Hurudisha jina la kanda ya saa kama maandishi, au Hakuna ikiwa muda hauna kanda.
saa_za_kiangazi: Hurudisha kipindi kilichoongezwa kwa ajili ya saa za kiangazi, au Hakuna ikiwa hakijulikani.
mkunjo: Namba 0 au 1 inayotofautisha nyakati mbili zinazojirudia pale saa inaporudishwa nyuma mwishoni mwa kiangazi.
umbo_la_iso: Hurudisha tarehe na saa kama maandishi ya umbo la ISO. Mfano: "2026-12-20T14:30:00".
kutoka_iso: Hutengeneza tarehe na saa kutoka kwenye maandishi ya umbo la ISO. Mfano: TareheNaSaa.kutoka_iso("2026-12-20T14:30").
umbiza: Hurudisha tarehe na saa kama maandishi kwa umbo unalotaka. Mfano: umbiza("%d/%m/%Y %H:%M") hutoa "20/12/2026 14:30".
badilisha: Hurudisha tarehe na saa mpya ambayo sehemu ulizotaja zimebadilishwa. Mfano: badilisha(saa=0, dakika=0).
ndogo_zaidi: Tarehe na saa ya mapema zaidi inayowezekana, yaani 1 Januari mwaka 1 saa 00:00.
kubwa_zaidi: Tarehe na saa ya mwisho kabisa inayowezekana, yaani 31 Desemba mwaka 9999 saa 23:59:59.
usahihi: Tofauti ndogo zaidi kati ya nyakati mbili zisizo sawa, ambayo ni kipindi cha maikrosekunde moja.
sasa: Hurudisha tarehe na saa ya sasa hivi kulingana na saa ya kompyuta. Mfano: TareheNaSaa.sasa().
tarehe_tu: Hurudisha sehemu ya tarehe peke yake, yaani mwaka, mwezi na siku, bila saa.
saa_tu: Hurudisha sehemu ya saa peke yake, bila tarehe na bila kanda.
saa_na_kanda: Hurudisha sehemu ya saa peke yake pamoja na kanda yake ya saa.
muhuri_wa_muda: Hurudisha idadi ya sekunde, kama desimali, tangu 1 Januari 1970 kwa UTC hadi muda huu.
unganisha: Huunganisha tarehe na saa kuwa kitu kimoja. Mfano: TareheNaSaa.unganisha(Tarehe(2026, 12, 20), Saa(14, 30)).
soma_umbo: Husoma maandishi kwa umbo ulilotoa na kutengeneza tarehe na saa. Mfano: TareheNaSaa.soma_umbo("20/12/2026", "%d/%m/%Y").
kwa_kanda: Hurudisha muda uleule ukiwa umebadilishwa kwenda kanda nyingine ya saa. Mfano: kwa_kanda(UTC).
""")
MADARASA["datetime.timedelta"] = mistari("""
siku: Idadi ya siku kamili zilizomo kwenye kipindi hiki; inaweza kuwa hasi.
sekunde: Sekunde zinazobaki baada ya kuondoa siku kamili, kuanzia 0 hadi 86399.
maikrosekunde: Maikrosekunde zinazobaki baada ya kuondoa siku na sekunde kamili, kuanzia 0 hadi 999999.
jumla_ya_sekunde: Hurudisha urefu wote wa kipindi kwa sekunde, kama desimali. Mfano: Kipindi(saa=1).jumla_ya_sekunde() ni 3600.0.
ndogo_zaidi: Kipindi kidogo zaidi kinachowezekana, ambacho ni siku hasi 999999999.
kubwa_zaidi: Kipindi kikubwa zaidi kinachowezekana, ambacho ni siku 999999999 na karibu saa 24.
usahihi: Tofauti ndogo zaidi kati ya vipindi viwili visivyo sawa, ambayo ni maikrosekunde moja.
""")
MADARASA["datetime.tzinfo"] = mistari("""
tofauti_na_utc: Hurudisha kipindi ambacho kanda hii inatofautiana na UTC kwa tarehe na saa uliyotoa.
jina_la_kanda: Hurudisha jina la kanda hii kama maandishi kwa tarehe na saa uliyotoa.
saa_za_kiangazi: Hurudisha kipindi cha nyongeza ya saa za kiangazi kwa tarehe na saa uliyotoa, au Hakuna.
kutoka_utc: Hubadilisha tarehe na saa iliyo kwa UTC kuwa tarehe na saa ya kanda hii.
""")
MADARASA["datetime.timezone"] = mistari("""
utc: Kanda ya saa ya UTC, isiyo na tofauti yoyote na saa ya kimataifa.
ndogo_zaidi: Kanda yenye tofauti ndogo zaidi inayoruhusiwa, yaani saa 23 na dakika 59 nyuma ya UTC.
kubwa_zaidi: Kanda yenye tofauti kubwa zaidi inayoruhusiwa, yaani saa 23 na dakika 59 mbele ya UTC.
""")

# -------------------------------------------------------------------- json
MAJINA["json"] = mistari("""
hifadhi: Huandika kitu, kama kamusi au orodha, ndani ya faili iliyofunguliwa kwa umbo la JSON. Mfano: hifadhi(data, faili).
kuwa_maandishi: Hubadilisha kitu kuwa maandishi ya JSON. Mfano: kuwa_maandishi({"jina": "Asha"}) ni '{"jina": "Asha"}'.
pakia: Husoma JSON kutoka kwenye faili iliyofunguliwa na kurudisha kamusi au orodha iliyomo. Mfano: pakia(faili).
soma_maandishi: Hubadilisha maandishi ya JSON kuwa kamusi, orodha au thamani nyingine. Mfano: soma_maandishi("[1, 2]") ni [1, 2].
KosaLaJSON: Kosa linalotokea pale maandishi yanayosomwa hayafuati kanuni za JSON.
""")
MADARASA["json.decoder.JSONDecodeError"] = mistari("""
ujumbe: Maelezo mafupi ya tatizo lililopatikana kwenye maandishi ya JSON, bila kutaja mahali.
maandishi: Maandishi yote ya JSON yaliyokuwa yakisomwa pale kosa lilipotokea.
nafasi: Namba ya herufi, kuanzia 0, mahali ambapo usomaji wa JSON ulishindwa.
mstari: Namba ya mstari, kuanzia 1, ambamo kosa la JSON lilipatikana.
safu: Namba ya herufi ndani ya mstari, kuanzia 1, mahali kosa la JSON lilipopatikana.
""")

# --------------------------------------------------------------------- csv
MAJINA["csv"] = mistari("""
kisomaji: Hutengeneza kisomaji cha faili ya CSV kinachotoa kila mstari kama orodha ya maandishi. Mfano: kisomaji(faili).
kiandishi: Hutengeneza kiandishi kinachoandika orodha kama mistari ya CSV ndani ya faili. Mfano: kiandishi(faili).
KisomajiKamusi: Darasa la kisomaji kinachotoa kila mstari wa CSV kama kamusi; funguo ni vichwa vya safu.
KiandishiKamusi: Darasa la kiandishi kinachoandika kamusi kama mistari ya CSV kwa kufuata majina ya safu uliyotoa.
KosaLaCSV: Kosa linalotokea pale faili ya CSV inaposhindwa kusomwa au kuandikwa ipasavyo.
NUKUU_ZOTE: Chaguo la kuweka alama za nukuu kwenye kila thamani inayoandikwa kwenye CSV.
NUKUU_CHACHE: Chaguo la kuweka alama za nukuu pale tu zinapohitajika, kwa mfano kwenye thamani yenye koma.
NUKUU_ZISIZO_NAMBA: Chaguo la kuweka alama za nukuu kwenye kila thamani isiyo namba; wakati wa kusoma, zisizo na nukuu huwa desimali.
BILA_NUKUU: Chaguo la kutoweka alama za nukuu kwenye thamani yoyote inayoandikwa kwenye CSV.
""")
MADARASA["_csv.reader"] = mistari("""
namba_ya_mstari: Idadi ya mistari ya faili ambayo kisomaji kimeshaisoma hadi sasa.
""")
MADARASA["_csv.writer"] = mistari("""
andika_mstari: Huandika orodha moja kama mstari mmoja wa CSV. Mfano: andika_mstari(["Asha", 25]).
andika_mistari: Huandika orodha ya orodha, kila moja ikiwa mstari wake wa CSV. Mfano: andika_mistari([["a", 1], ["b", 2]]).
""")
MADARASA["csv.DictReader"] = mistari("""
majina_ya_safu: Orodha ya majina ya safu; yasipotolewa husomwa kutoka mstari wa kwanza wa faili.
namba_ya_mstari: Idadi ya mistari ya faili ambayo kisomaji kimeshaisoma hadi sasa.
""")
MADARASA["csv.DictWriter"] = mistari("""
andika_vichwa: Huandika mstari wa kwanza wenye majina ya safu kwenye faili ya CSV.
andika_mstari: Huandika kamusi moja kama mstari mmoja wa CSV. Mfano: andika_mstari({"jina": "Asha", "umri": 25}).
andika_mistari: Huandika orodha ya kamusi, kila kamusi ikiwa mstari wake wa CSV.
majina_ya_safu: Orodha ya majina ya safu inayoamua mpangilio wa thamani kwenye kila mstari unaoandikwa.
""")

# ------------------------------------------------------------------- mfumo
MAJINA["os"] = mistari("""
njia: Moduli ndogo yenye kazi za kushughulikia njia za faili, kama kuunga na kukagua kama zipo.
jina: Jina la aina ya mfumo wa kompyuta: "posix" kwa Linux na macOS, au "nt" kwa Windows.
mazingira: Kamusi ya vigeu vya mazingira ya mfumo. Mfano: mazingira["HOME"] ni saraka ya nyumbani ya mtumiaji.
kitenganishi: Alama inayotenganisha saraka ndani ya njia: "/" kwenye Linux na macOS, na mkwaju wa nyuma kwenye Windows.
mwisho_wa_mstari: Alama ambazo mfumo huu hutumia kumaliza mstari wa maandishi ndani ya faili.
saraka_ya_sasa: Hurudisha njia ya saraka ambamo programu inafanyia kazi sasa hivi, kama maandishi.
badili_saraka: Hubadilisha saraka ya kufanyia kazi iwe ile uliyotoa. Mfano: badili_saraka("picha").
orodhesha_saraka: Hurudisha orodha ya majina ya faili na saraka zilizomo ndani ya saraka. Mfano: orodhesha_saraka(".").
kagua_saraka: Hupitia vilivyomo kwenye saraka na kutoa kila kimoja pamoja na taarifa zake, kama jina na aina.
unda_saraka: Hutengeneza saraka mpya moja; hutoa kosa ikiwa tayari ipo. Mfano: unda_saraka("ripoti").
unda_saraka_zote: Hutengeneza saraka pamoja na saraka zote za juu zinazokosekana. Mfano: unda_saraka_zote("a/b/c").
ondoa: Hufuta faili moja kabisa; haifuti saraka. Mfano: ondoa("zamani.txt").
ondoa_saraka: Hufuta saraka moja ambayo lazima iwe tupu; vinginevyo hutoa kosa.
ondoa_saraka_zote: Hufuta saraka tupu kisha saraka zake za juu, moja baada ya nyingine, maadamu nazo ni tupu.
badili_jina: Hubadilisha jina la faili au saraka, au kuihamisha. Mfano: badili_jina("a.txt", "b.txt").
badilisha: Hubadilisha jina la faili au saraka, na kufuta kimya faili iliyopo tayari kwenye jina jipya.
tembea: Hupitia saraka na saraka zote za ndani yake, ikitoa kwa kila moja njia yake, saraka zake na faili zake.
taarifa: Hurudisha taarifa za faili au saraka, kama ukubwa wake na muda ilipobadilishwa mara ya mwisho.
badili_ruhusa: Hubadilisha ruhusa za faili, yaani nani anaweza kuisoma, kuiandika au kuiendesha.
inaruhusiwa: Hurudisha Kweli ikiwa programu ina ruhusa uliyouliza, kama kusoma au kuandika, juu ya njia hiyo.
unda_kiungo: Hutengeneza kiungo, yaani njia ya mkato inayoelekeza kwenye faili au saraka nyingine.
pata_mazingira: Hurudisha thamani ya kigeu cha mazingira, au Hakuna kisipokuwepo. Mfano: pata_mazingira("HOME").
amri: Huendesha amri ya mfumo iliyotolewa kama maandishi na kurudisha namba ya hali yake ya kumaliza.
namba_ya_mchakato: Hurudisha namba inayotambulisha mchakato wa programu hii ndani ya mfumo.
mtumiaji: Hurudisha jina la mtumiaji aliyeingia kwenye kompyuta kupitia dirisha hili la amri.
idadi_ya_vichakataji: Hurudisha idadi ya vichakataji vya kompyuta hii, au Hakuna isipojulikana.
baiti_nasibu: Hurudisha baiti za kubahatisha kutoka kwenye mfumo, zilizo salama kwa siri. Mfano: baiti_nasibu(16).
ukubwa_wa_dirisha: Hurudisha ukubwa wa dirisha la amri kama idadi ya safu na ya mistari.
taarifa_za_mfumo: Hurudisha taarifa za mfumo wa kompyuta: jina lake, jina la kompyuta, toleo na aina ya mashine.
ua_mchakato: Hutuma ishara kwa mchakato wenye namba uliyotoa, kwa kawaida ili kuusimamisha.
""")
MADARASA["os.stat_result"] = mistari("""
ukubwa: Ukubwa wa faili kwa baiti, kama namba kamili; faili tupu ina 0.
ruhusa: Namba inayobeba aina ya faili na ruhusa zake za kusoma, kuandika na kuendesha.
muda_wa_kubadilishwa: Muda ambao yaliyomo kwenye faili yalibadilishwa mara ya mwisho, kwa sekunde tangu 1970.
muda_wa_kuundwa: Muda wa kuundwa kwa faili kwenye Windows, au wa kubadilishwa kwa taarifa zake kwenye mifumo mingine, kwa sekunde.
muda_wa_kufikiwa: Muda ambao faili ilifunguliwa au kusomwa mara ya mwisho, kwa sekunde tangu 1970.
""")
MADARASA["posix.DirEntry nt.DirEntry"] = mistari("""
jina: Jina la faili au saraka hii peke yake, bila njia ya saraka inayoibeba.
njia: Njia nzima ya faili au saraka hii, ikianzia kwenye saraka iliyokaguliwa.
ni_faili: Hurudisha Kweli ikiwa kipengele hiki ni faili ya kawaida, vinginevyo Uongo.
ni_saraka: Hurudisha Kweli ikiwa kipengele hiki ni saraka, vinginevyo hurudisha Uongo.
ni_kiungo: Hurudisha Kweli ikiwa kipengele hiki ni kiungo kinachoelekeza kwenye faili au saraka nyingine.
taarifa: Hurudisha taarifa za kipengele hiki, kama ukubwa wake na muda kilipobadilishwa mara ya mwisho.
""")
MADARASA["os.terminal_size"] = mistari("""
safu: Idadi ya herufi zinazotoshea kwenye mstari mmoja wa dirisha la amri.
mistari: Idadi ya mistari ya maandishi inayotoshea kwenye dirisha la amri kwa wakati mmoja.
""")
MAJINA["posixpath ntpath os.path"] = mistari("""
unga: Huunganisha sehemu za njia kwa kitenganishi sahihi cha mfumo. Mfano: unga("picha", "paka.png") ni "picha/paka.png".
ipo: Hurudisha Kweli ikiwa njia inaelekeza kwenye faili au saraka iliyopo, vinginevyo Uongo.
ni_faili: Hurudisha Kweli ikiwa njia inaelekeza kwenye faili ya kawaida iliyopo, vinginevyo Uongo.
ni_saraka: Hurudisha Kweli ikiwa njia inaelekeza kwenye saraka iliyopo, vinginevyo Uongo.
ni_kiungo: Hurudisha Kweli ikiwa njia ni kiungo kinachoelekeza kwenye faili au saraka nyingine.
ni_kamili: Hurudisha Kweli ikiwa njia inaanzia kwenye mzizi wa mfumo. Mfano: ni_kamili("/nyumbani/asha") ni Kweli.
jina_la_faili: Hurudisha sehemu ya mwisho ya njia. Mfano: jina_la_faili("picha/paka.png") ni "paka.png".
jina_la_saraka: Hurudisha njia bila sehemu yake ya mwisho. Mfano: jina_la_saraka("picha/paka.png") ni "picha".
njia_kamili: Hurudisha njia kamili inayoanzia kwenye mzizi, ikitumia saraka ya sasa kukamilisha njia fupi.
njia_halisi: Hurudisha njia kamili baada ya kufuata viungo vyote hadi kwenye faili au saraka halisi.
njia_kutoka: Hurudisha njia ya kufika kwenye faili ukianzia saraka ya sasa au saraka nyingine uliyotoa.
gawa: Hugawa njia kuwa kifungu cha saraka na sehemu ya mwisho. Mfano: gawa("picha/paka.png") ni ("picha", "paka.png").
gawa_kiendelezi: Hugawa njia kuwa kifungu cha jina na kiendelezi. Mfano: gawa_kiendelezi("paka.png") ni ("paka", ".png").
ukubwa: Hurudisha ukubwa wa faili kwa baiti. Mfano: ukubwa("paka.png") hutoa kama 20480.
muda_wa_kubadilishwa: Hurudisha muda ambao faili ilibadilishwa mara ya mwisho, kwa sekunde tangu 1970.
muda_wa_kuundwa: Hurudisha muda wa kuundwa kwa faili kwenye Windows, au wa kubadilishwa kwa taarifa zake kwenye mifumo mingine.
muda_wa_kufikiwa: Hurudisha muda ambao faili ilifunguliwa au kusomwa mara ya mwisho, kwa sekunde tangu 1970.
panua_nyumbani: Hubadilisha alama "~" mwanzoni mwa njia kuwa saraka ya nyumbani ya mtumiaji. Mfano: panua_nyumbani("~/picha").
panua_vigeu: Hubadilisha majina ya vigeu vya mazingira ndani ya njia, kama "$HOME", kuwa thamani zake.
sawazisha: Hurahisisha njia kwa kuondoa vitenganishi vya ziada na nukta. Mfano: sawazisha("a//b/../c") ni "a/c".
ni_faili_ileile: Hurudisha Kweli ikiwa njia mbili zinaelekeza kwenye faili au saraka ileile.
njia_ya_pamoja: Hurudisha sehemu ndefu zaidi ya mwanzo inayoshirikiwa na njia zote. Mfano: njia_ya_pamoja(["/a/b/c", "/a/b/d"]) ni "/a/b".
kitenganishi: Alama inayotenganisha saraka ndani ya njia: "/" kwenye Linux na macOS, na mkwaju wa nyuma kwenye Windows.
""")

# -------------------------------------------------------------------- njia
MAJINA["pathlib"] = mistari("""
Njia: Darasa la njia ya faili au saraka kwenye kompyuta, lenye kazi za kusoma, kuandika na kukagua. Mfano: Njia("ripoti.txt").
NjiaYaJina: Darasa la njia inayoshughulikiwa kama jina tu, bila kugusa faili zilizo kwenye kompyuta.
""")
_NJIA_TUPU = mistari("""
jina: Sehemu ya mwisho ya njia. Mfano: Njia("picha/paka.png").jina ni "paka.png".
shina: Jina la faili bila kiendelezi chake cha mwisho. Mfano: Njia("paka.png").shina ni "paka".
kiendelezi: Kiendelezi cha mwisho cha faili pamoja na nukta yake. Mfano: Njia("paka.png").kiendelezi ni ".png".
viendelezi: Orodha ya viendelezi vyote vya faili. Mfano: Njia("data.tar.gz").viendelezi ni [".tar", ".gz"].
mzazi: Njia ya saraka inayobeba faili au saraka hii. Mfano: Njia("picha/paka.png").mzazi ni Njia("picha").
wazazi: Mfuatano wa saraka zote za juu za njia hii, kuanzia ya karibu zaidi hadi mzizi.
sehemu: Kifungu cha vipande vyote vya njia. Mfano: Njia("a/b/c.txt").sehemu ni ("a", "b", "c.txt").
mzizi: Mzizi wa njia kama maandishi, kwa mfano "/", au maandishi matupu ikiwa njia si kamili.
kiendeshi: Herufi ya kiendeshi cha njia kwenye Windows, kama "C:", au maandishi matupu kwenye mifumo mingine.
nanga: Kiendeshi na mzizi vikiwa vimeunganishwa. Mfano: Njia("/nyumbani/asha").nanga ni "/".
ni_kamili: Hurudisha Kweli ikiwa njia inaanzia kwenye mzizi wa mfumo, vinginevyo Uongo.
iko_ndani_ya: Hurudisha Kweli ikiwa njia hii iko ndani ya njia nyingine. Mfano: Njia("a/b").iko_ndani_ya("a") ni Kweli.
husiana_na: Hurudisha sehemu ya njia inayobaki baada ya kuondoa njia nyingine mwanzoni. Mfano: Njia("a/b/c").husiana_na("a") ni Njia("b/c").
unga: Hurudisha njia mpya kwa kuongeza vipande mwishoni. Mfano: Njia("picha").unga("paka.png") ni Njia("picha/paka.png").
na_jina: Hurudisha njia mpya yenye jina jingine la mwisho. Mfano: Njia("a/b.txt").na_jina("c.txt") ni Njia("a/c.txt").
na_shina: Hurudisha njia mpya yenye shina jingine, kiendelezi kikibaki. Mfano: Njia("a/b.txt").na_shina("c") ni Njia("a/c.txt").
na_kiendelezi: Hurudisha njia mpya yenye kiendelezi kingine. Mfano: Njia("b.txt").na_kiendelezi(".csv") ni Njia("b.csv").
inalingana: Hurudisha Kweli ikiwa mwisho wa njia unalingana na ruwaza yenye nyota. Mfano: Njia("a/b.txt").inalingana("*.txt") ni Kweli.
inalingana_yote: Hurudisha Kweli ikiwa njia nzima inalingana na ruwaza yenye nyota. Mfano: Njia("a/b.txt").inalingana_yote("a/*.txt") ni Kweli.
kwa_posix: Hurudisha njia kama maandishi yanayotumia "/" kutenganisha saraka, hata kwenye Windows.
kwa_anwani: Hurudisha njia kamili kama anwani inayoanza na "file://", inayoweza kufunguliwa na kivinjari.
""")
MADARASA["pathlib.PurePath pathlib._local.PurePath"] = _NJIA_TUPU
MADARASA["pathlib.Path pathlib._local.Path"] = {**_NJIA_TUPU, **mistari("""
ipo: Hurudisha Kweli ikiwa faili au saraka ya njia hii ipo kwenye kompyuta, vinginevyo Uongo.
ni_faili: Hurudisha Kweli ikiwa njia hii inaelekeza kwenye faili ya kawaida iliyopo, vinginevyo Uongo.
ni_saraka: Hurudisha Kweli ikiwa njia hii inaelekeza kwenye saraka iliyopo, vinginevyo Uongo.
ni_kiungo: Hurudisha Kweli ikiwa njia hii ni kiungo kinachoelekeza kwenye faili au saraka nyingine.
unda_saraka: Hutengeneza saraka mpya kwenye njia hii; hutoa kosa ikiwa tayari ipo. Mfano: Njia("ripoti").unda_saraka().
ondoa_saraka: Hufuta saraka ya njia hii, ambayo lazima iwe tupu; vinginevyo hutoa kosa.
ondoa: Hufuta faili ya njia hii kabisa; haifuti saraka. Mfano: Njia("zamani.txt").ondoa().
badili_jina: Hubadilisha jina la faili au saraka na kurudisha njia mpya. Mfano: Njia("a.txt").badili_jina("b.txt").
badilisha: Huhamishia faili au saraka kwenye jina jipya, ikifuta kimya faili iliyopo hapo, na kurudisha njia mpya.
gusa: Hutengeneza faili tupu ikiwa haipo; ikiwa ipo, husasisha muda wake wa kubadilishwa.
soma_maandishi: Hufungua faili, husoma yote yaliyomo kama maandishi na kuyarudisha. Mfano: Njia("barua.txt").soma_maandishi().
andika_maandishi: Huandika maandishi kwenye faili, ikifuta yaliyokuwemo, na kurudisha idadi ya herufi. Mfano: Njia("barua.txt").andika_maandishi("Habari").
soma_baiti: Hufungua faili, husoma yote yaliyomo kama baiti na kuzirudisha.
andika_baiti: Huandika baiti kwenye faili, ikifuta yaliyokuwemo, na kurudisha idadi ya baiti zilizoandikwa.
fungua: Hufungua faili ya njia hii na kurudisha faili iliyo tayari kusomwa au kuandikwa.
orodhesha: Hutoa njia ya kila faili na saraka iliyomo moja kwa moja ndani ya saraka hii.
tafuta: Hutoa njia zote ndani ya saraka hii zinazolingana na ruwaza yenye nyota. Mfano: Njia("picha").tafuta("*.png").
tafuta_kwa_kina: Kama tafuta, lakini hutafuta pia ndani ya saraka zote za ndani. Mfano: Njia(".").tafuta_kwa_kina("*.txt").
tembea: Hupitia saraka hii na zote za ndani yake, ikitoa kwa kila moja njia yake, saraka zake na faili zake.
njia_halisi: Hurudisha njia kamili baada ya kufuata viungo vyote na kuondoa nukta za ziada.
njia_kamili: Hurudisha njia kamili inayoanzia kwenye mzizi, bila kufuata viungo wala kuondoa nukta.
taarifa: Hurudisha taarifa za faili au saraka, kama ukubwa wake na muda ilipobadilishwa mara ya mwisho.
badili_ruhusa: Hubadilisha ruhusa za faili, yaani nani anaweza kuisoma, kuiandika au kuiendesha.
mmiliki: Hurudisha jina la mtumiaji anayemiliki faili au saraka hii.
kikundi: Hurudisha jina la kikundi cha watumiaji kinachomiliki faili au saraka hii.
nyumbani: Hurudisha njia ya saraka ya nyumbani ya mtumiaji. Mfano: Njia.nyumbani().
saraka_ya_sasa: Hurudisha njia ya saraka ambamo programu inafanyia kazi sasa. Mfano: Njia.saraka_ya_sasa().
panua_nyumbani: Hurudisha njia mpya ambayo alama "~" ya mwanzoni imebadilishwa kuwa saraka ya nyumbani ya mtumiaji.
ni_faili_ileile: Hurudisha Kweli ikiwa njia hii na nyingine uliyotoa zinaelekeza kwenye faili ileile.
unda_kiungo: Hufanya njia hii iwe kiungo kinachoelekeza kwenye faili au saraka uliyotoa.
soma_kiungo: Hurudisha njia ambayo kiungo hiki kinaelekeza kwake moja kwa moja.
nakili: Hunakili faili au saraka hii kwenda njia uliyotoa na kurudisha njia ya nakala.
nakili_ndani_ya: Hunakili faili au saraka hii kuiweka ndani ya saraka uliyotoa, kwa jina lilelile.
hamisha: Huhamisha faili au saraka hii kwenda njia uliyotoa na kurudisha njia mpya.
hamisha_ndani_ya: Huhamisha faili au saraka hii kuiweka ndani ya saraka uliyotoa, kwa jina lilelile.
""")}

# ----------------------------------------------------------------- mafaili
MAJINA["shutil"] = mistari("""
nakili: Hunakili faili kwenda faili au saraka nyingine na kurudisha njia ya nakala. Mfano: nakili("a.txt", "hifadhi").
nakili_na_taarifa: Hunakili faili pamoja na taarifa zake, kama muda ilipobadilishwa mara ya mwisho.
nakili_faili: Hunakili yaliyomo ya faili moja kwenda faili nyingine, bila ruhusa wala taarifa zake. Mfano: nakili_faili("a.txt", "b.txt").
nakili_saraka: Hunakili saraka nzima pamoja na vyote vilivyomo kwenda mahali papya. Mfano: nakili_saraka("picha", "picha_nakala").
hamisha: Huhamisha faili au saraka kwenda mahali pengine na kurudisha njia mpya. Mfano: hamisha("a.txt", "zamani").
ondoa_saraka: Hufuta saraka nzima pamoja na faili na saraka zote zilizomo; haziwezi kurudishwa.
nafasi_ya_diski: Hurudisha nafasi ya diski kwa baiti: jumla, iliyotumika na iliyobaki. Mfano: nafasi_ya_diski("/").
tafuta_programu: Hurudisha njia ya programu yenye jina ulilotoa, au Hakuna isipopatikana kwenye kompyuta.
unda_kifurushi: Hufunga saraka nzima kuwa faili moja ya kifurushi, kama ZIP, na kurudisha jina lake. Mfano: unda_kifurushi("picha", "zip", "picha").
fungua_kifurushi: Hufungua faili ya kifurushi, kama ZIP, na kuweka vilivyomo ndani ya saraka uliyotoa.
ukubwa_wa_dirisha: Hurudisha ukubwa wa dirisha la amri kama idadi ya safu na ya mistari.
""")
MADARASA["shutil.usage"] = mistari("""
jumla: Ukubwa wote wa diski kwa baiti, ikiwemo nafasi iliyotumika na iliyobaki.
iliyotumika: Nafasi ya diski ambayo tayari imejazwa na faili, kwa baiti.
iliyobaki: Nafasi ya diski ambayo bado iko wazi kwa matumizi, kwa baiti.
""")

# ---------------------------------------------------------- mfumo_wa_chatu
MAJINA["sys"] = mistari("""
hoja: Orodha ya maneno yaliyoandikwa kwenye mstari wa amri wakati wa kuanzisha programu; la kwanza ni jina la programu.
njia: Orodha ya saraka ambamo moduli hutafutwa pale programu inapoomba kuleta moduli.
toleo: Maandishi yanayoeleza toleo la injini inayoendesha programu, pamoja na tarehe ilipotengenezwa.
taarifa_za_toleo: Kifungu chenye namba za toleo la injini: kuu, ndogo na ndogo zaidi.
jukwaa: Maandishi mafupi yanayotaja aina ya mfumo wa kompyuta, kama "linux", "darwin" au "win32".
ingizo: Faili ya ingizo la kawaida, ambamo programu husoma kile mtumiaji anachoandika kwenye kibodi.
tokeo: Faili ya tokeo la kawaida, ambamo andika hupeleka maandishi yanayoonekana kwenye skrini.
tokeo_la_makosa: Faili ya tokeo la makosa, ambamo ujumbe wa makosa na maonyo hupelekwa.
moduli: Kamusi ya moduli zote zilizokwisha kupakiwa; funguo ni majina ya moduli.
ukubwa_wa_juu: Namba kamili kubwa zaidi inayoweza kutumika kama faharasa au urefu wa mkusanyiko kwenye kompyuta hii.
ukubwa_wa: Hurudisha nafasi ya kumbukumbu, kwa baiti, ambayo kitu kinatumia. Mfano: ukubwa_wa([1, 2, 3]).
programu: Njia kamili ya programu ya injini inayoendesha maagizo yako kwenye kompyuta hii.
kikomo_cha_kujiita: Hurudisha idadi ya juu ya mara ambazo kazi zinaweza kuitana ndani kwa ndani kabla ya kosa kutokea.
weka_kikomo_cha_kujiita: Huweka idadi ya juu ya mara ambazo kazi zinaweza kuitana ndani kwa ndani. Mfano: weka_kikomo_cha_kujiita(2000).
taarifa_za_kosa: Hurudisha kifungu chenye aina ya kosa linaloshughulikiwa sasa, kosa lenyewe na mahali lilipotokea.
usimbaji_msingi: Hurudisha jina la usimbaji unaotumika kubadilisha maandishi kuwa baiti, ambalo ni "utf-8".
""")
MADARASA["sys.version_info"] = mistari("""
kuu: Namba kuu ya toleo, ya kwanza kabisa; kwa toleo 3.13.1 ni 3.
ndogo: Namba ya pili ya toleo; kwa toleo 3.13.1 ni 13.
ndogo_zaidi: Namba ya tatu ya toleo, ya marekebisho madogo; kwa toleo 3.13.1 ni 1.
""")

# ------------------------------------------------------------------ ruwaza
MAJINA["re"] = mistari("""
tafuta: Hutafuta mahali pa kwanza ruwaza inapolingana popote kwenye maandishi; hurudisha linganisho au Hakuna. Mfano: tafuta("[0-9]+", "Nina miaka 25").
linganisha_mwanzo: Hukagua kama ruwaza inalingana kuanzia mwanzo wa maandishi; hurudisha linganisho au Hakuna.
linganisha_yote: Hukagua kama maandishi yote, mwanzo hadi mwisho, yanalingana na ruwaza; hurudisha linganisho au Hakuna.
tafuta_zote: Hurudisha orodha ya vipande vyote vinavyolingana na ruwaza. Mfano: tafuta_zote("[0-9]+", "a1 b22") ni ["1", "22"].
rudia_zote: Hutoa linganisho moja baada ya jingine kwa kila mahali ruwaza inapolingana kwenye maandishi.
badilisha: Hurudisha maandishi mapya ambamo kila kipande kinacholingana kimebadilishwa. Mfano: badilisha("[0-9]", "#", "a1b2") ni "a#b#".
badilisha_na_hesabu: Kama badilisha, lakini hurudisha kifungu cha maandishi mapya na idadi ya mabadiliko, kwa mfano ("a#b#", 2).
gawa: Hugawa maandishi kila mahali ruwaza inapolingana na kurudisha orodha. Mfano: gawa("[,;]", "a,b;c") ni ["a", "b", "c"].
andaa: Hutayarisha ruwaza mara moja ili itumike mara nyingi kwa haraka; hurudisha kitu cha Ruwaza. Mfano: andaa("[0-9]+").
kinga_alama: Hurudisha maandishi ambamo alama zenye maana maalum kwenye ruwaza zimewekewa kinga ili zisomwe kama herufi za kawaida.
safisha: Hufuta akiba ya ruwaza zilizotayarishwa ambazo moduli huzihifadhi ili kuharakisha kazi.
Ruwaza: Darasa la ruwaza iliyotayarishwa kwa andaa, lenye njia za kutafuta na kubadilisha maandishi.
Linganisho: Darasa la matokeo ya utafutaji uliofanikiwa; hueleza kipande kilicholingana na mahali kilipo.
KosaLaRuwaza: Kosa linalotokea pale ruwaza uliyoandika ina makosa na haiwezi kutayarishwa.
PUUZA_HERUFI_KUBWA: Bendera inayofanya ruwaza ilingane bila kujali herufi kubwa au ndogo; "a" hulingana pia na "A".
MISTARI_MINGI: Bendera inayofanya alama "^" na "$" zilingane mwanzoni na mwishoni mwa kila mstari, si wa maandishi yote tu.
NUKTA_YOTE: Bendera inayofanya nukta ilingane na herufi yoyote, ikiwemo alama ya mstari mpya.
YENYE_MAELEZO: Bendera inayoruhusu kuandika ruwaza kwa nafasi na maelezo ndani yake ili isomeke kwa urahisi.
ASCII: Bendera inayofanya makundi ya herufi na tarakimu yalingane na herufi za ASCII pekee, si za lugha zote.
""")
MADARASA["re.Pattern"] = mistari("""
tafuta: Hutafuta mahali pa kwanza ruwaza hii inapolingana popote kwenye maandishi; hurudisha linganisho au Hakuna.
linganisha_mwanzo: Hukagua kama ruwaza hii inalingana kuanzia mwanzo wa maandishi; hurudisha linganisho au Hakuna.
linganisha_yote: Hukagua kama maandishi yote, mwanzo hadi mwisho, yanalingana na ruwaza hii; hurudisha linganisho au Hakuna.
tafuta_zote: Hurudisha orodha ya vipande vyote vya maandishi vinavyolingana na ruwaza hii.
rudia_zote: Hutoa linganisho moja baada ya jingine kwa kila mahali ruwaza hii inapolingana kwenye maandishi.
badilisha: Hurudisha maandishi mapya ambamo kila kipande kinacholingana na ruwaza hii kimebadilishwa. Mfano: badilisha("#", "a1b2").
badilisha_na_hesabu: Kama badilisha, lakini hurudisha kifungu cha maandishi mapya na idadi ya mabadiliko yaliyofanyika.
gawa: Hugawa maandishi kila mahali ruwaza hii inapolingana na kurudisha orodha ya vipande.
ruwaza: Maandishi ya ruwaza yaliyotumika kutengeneza kitu hiki cha Ruwaza.
bendera: Namba inayowakilisha bendera zote zilizotumika wakati ruwaza hii ilipotayarishwa.
idadi_ya_makundi: Idadi ya makundi, yaani sehemu zilizo ndani ya mabano, yaliyomo kwenye ruwaza hii.
faharasa_ya_makundi: Kamusi inayounganisha jina la kila kundi lenye jina na namba yake ndani ya ruwaza.
""")
MADARASA["re.Match"] = mistari("""
kundi: Hurudisha kipande kilicholingana; kundi(0) au bila hoja ni chote, kundi(1) ni cha mabano ya kwanza.
makundi: Hurudisha kifungu chenye vipande vya makundi yote ya mabano yaliyomo kwenye ruwaza.
kamusi_ya_makundi: Hurudisha kamusi ya makundi yenye majina; funguo ni majina na thamani ni vipande vilivyolingana.
mwanzo: Hurudisha faharasa ambapo kipande kilicholingana kinaanzia ndani ya maandishi.
mwisho: Hurudisha faharasa inayofuata mara baada ya herufi ya mwisho ya kipande kilicholingana.
masafa: Hurudisha kifungu cha mwanzo na mwisho wa kipande kilicholingana, kwa mfano (5, 9).
maandishi: Maandishi yote yaliyotafutwa ndani yake ili kupata linganisho hili.
ruwaza: Kitu cha Ruwaza kilichotumika kutafuta na kupata linganisho hili.
panua: Hurudisha maandishi ya kiolezo ambamo marejeo ya makundi yamejazwa vipande vilivyolingana.
jina_la_kundi_la_mwisho: Jina la kundi la mwisho lililolingana, au Hakuna ikiwa kundi hilo halina jina.
faharasa_ya_mwisho: Namba ya kundi la mwisho lililolingana, au Hakuna ikiwa hakuna kundi lililolingana.
""")

# ------------------------------------------------------------------ herufi
MAJINA["string"] = mistari("""
herufi_za_ascii: Maandishi yenye herufi zote 52 za alfabeti ya Kilatini, ndogo kisha kubwa, yaani a hadi z na A hadi Z.
herufi_ndogo: Maandishi yenye herufi ndogo zote 26, yaani "abcdefghijklmnopqrstuvwxyz".
herufi_kubwa: Maandishi yenye herufi kubwa zote 26, yaani "ABCDEFGHIJKLMNOPQRSTUVWXYZ".
tarakimu: Maandishi yenye tarakimu zote kumi za kuandikia namba, yaani "0123456789".
alama: Maandishi yenye alama zote za uakifishaji na nyinginezo, kama nukta, koma, kiulizo na mabano.
nafasi: Maandishi yenye herufi zote zisizoonekana, kama nafasi tupu, kituo cha jedwali na mstari mpya.
tarakimu_za_heksa: Maandishi yenye tarakimu za mfumo wa kumi na sita, yaani "0123456789abcdefABCDEF".
tarakimu_za_okta: Maandishi yenye tarakimu za mfumo wa nane, yaani "01234567".
zinazochapika: Maandishi yenye herufi zote zinazoweza kuchapwa: tarakimu, herufi, alama na nafasi.
herufi_kubwa_kila_neno: Hurudisha maandishi ambamo herufi ya kwanza ya kila neno ni kubwa na nyingine ni ndogo. Mfano: herufi_kubwa_kila_neno("habari za leo") ni "Habari Za Leo".
Kiolezo: Darasa la maandishi yenye nafasi za kujazwa zinazoanza na "$". Mfano: Kiolezo("Habari $jina").
""")
MADARASA["string.Template"] = mistari("""
jaza: Hurudisha maandishi ambamo kila nafasi imejazwa thamani; hutoa kosa ikiwa thamani inakosekana. Mfano: jaza(jina="Asha").
jaza_salama: Kama jaza, lakini nafasi isiyo na thamani huachwa kama ilivyo badala ya kutoa kosa.
kiolezo: Maandishi ya awali ya kiolezo, kabla ya nafasi zake kujazwa thamani.
""")

# ------------------------------------------------------------- mikusanyiko
MAJINA["collections"] = mistari("""
Kihesabu: Kamusi inayohesabu mara ambazo kila kitu kinatokea. Mfano: Kihesabu("ndizi") huonyesha "i" imetokea mara 2.
KamusiYenyeMsingi: Kamusi inayotengeneza thamani ya kuanzia yenyewe pale ufunguo usiokuwepo unapoombwa. Mfano: KamusiYenyeMsingi(orodha).
KamusiYenyeMpangilio: Kamusi inayokumbuka mpangilio ambao funguo ziliongezwa na inayoweza kuzihamisha mwanzoni au mwishoni.
Foleni: Mkusanyiko unaoruhusu kuongeza na kuondoa vitu haraka pande zote mbili. Mfano: Foleni([1, 2, 3]).
kifungu_chenye_majina: Hutengeneza darasa la kifungu ambacho kila nafasi ina jina. Mfano: Nukta = kifungu_chenye_majina("Nukta", "x y").
KamusiZilizounganishwa: Huunganisha kamusi kadhaa zionekane kama moja; ufunguo hutafutwa kwenye ya kwanza, kisha zinazofuata.
""")
MADARASA["collections.Counter"] = mistari("""
za_kawaida_zaidi: Hurudisha orodha ya vifungu vya (kitu, idadi), kuanzia kilichotokea mara nyingi zaidi. Mfano: za_kawaida_zaidi(3).
vitu_vyote: Hutoa kila kitu mara nyingi kadiri ya hesabu yake. Mfano: Kihesabu(a=2, b=1) hutoa "a", "a", "b".
punguza: Hupunguza hesabu za vitu kwa kutumia mkusanyiko mwingine; hesabu zinaweza kushuka chini ya sifuri.
jumla: Hurudisha jumla ya hesabu zote. Mfano: Kihesabu(a=2, b=1).jumla() ni 3.
""")
MADARASA["collections.defaultdict"] = mistari("""
kiwanda_cha_msingi: Kazi inayoitwa bila hoja kutengeneza thamani ya ufunguo usiokuwepo; inaweza kuwa Hakuna.
""")
MADARASA["collections.OrderedDict"] = mistari("""
hamisha_mwishoni: Huhamisha ufunguo uliopo uwe wa mwisho kwenye kamusi; ukitoa mwishoni=Uongo huwa wa kwanza.
""")
MADARASA["collections.deque"] = mistari("""
ongeza: Huongeza kitu kimoja mwishoni, yaani upande wa kulia wa foleni.
ongeza_kushoto: Huongeza kitu kimoja mwanzoni, yaani upande wa kushoto wa foleni.
chomoa: Huondoa kitu cha mwisho, upande wa kulia wa foleni, na kukirudisha.
chomoa_kushoto: Huondoa kitu cha kwanza, upande wa kushoto wa foleni, na kukirudisha.
panua: Huongeza vitu vyote vya mkusanyiko mwingine upande wa kulia wa foleni. Mfano: panua([4, 5]).
panua_kushoto: Huongeza vitu vya mkusanyiko mwingine upande wa kushoto kimoja kimoja, hivyo mpangilio wake hugeuka.
zungusha: Husogeza vitu vyote hatua kadhaa kwenda kulia; vya mwisho huhamia mwanzoni. Namba hasi husogeza kushoto.
urefu_wa_juu: Idadi ya juu ya vitu ambavyo foleni inaweza kubeba, au Hakuna ikiwa haina kikomo.
safisha: Huondoa vitu vyote kwenye foleni na kuiacha ikiwa tupu.
nakili: Hurudisha foleni mpya yenye vitu vilevile; vitu vyenyewe havinakiliwi.
hesabu: Hurudisha idadi ya mara ambazo kitu ulichotoa kinatokea ndani ya foleni.
faharasa: Hurudisha nafasi ya kwanza ambapo kitu ulichotoa kinapatikana; hutoa kosa kisipokuwepo.
chomeka: Huingiza kitu kwenye nafasi uliyotaja ndani ya foleni. Mfano: chomeka(0, "kwanza").
ondoa: Huondoa kitu cha kwanza kinacholingana na thamani uliyotoa; hutoa kosa kisipokuwepo.
pindua: Hugeuza mpangilio wa vitu ndani ya foleni yenyewe, cha mwisho kuwa cha kwanza; hurudisha Hakuna.
""")
MADARASA["collections.ChainMap"] = mistari("""
kamusi_zote: Orodha ya kamusi zote zilizounganishwa, kuanzia ile inayotafutwa kwanza.
mtoto_mpya: Hurudisha muungano mpya wenye kamusi mpya mbele, ikifuatiwa na kamusi zote za sasa.
wazazi: Muungano wa kamusi zote isipokuwa ya kwanza; hufaa kuruka kamusi ya mbele wakati wa kutafuta.
pata: Hurudisha thamani ya ufunguo, au thamani mbadala uliyotoa ikiwa ufunguo haupo kwenye kamusi yoyote.
vipengele: Hutoa jozi zote za ufunguo na thamani zinazoonekana kwenye muungano wa kamusi.
funguo: Hutoa funguo zote zinazopatikana kwenye kamusi zilizounganishwa, kila ufunguo mara moja.
thamani: Hutoa thamani za funguo zote zinazoonekana kwenye muungano wa kamusi.
chomoa: Huondoa ufunguo kwenye kamusi ya kwanza tu na kurudisha thamani yake.
sasisha: Huongeza au kubadilisha funguo na thamani kwenye kamusi ya kwanza tu.
safisha: Huondoa funguo zote kwenye kamusi ya kwanza tu; kamusi nyingine hazibadiliki.
nakili: Hurudisha muungano mpya wenye nakala ya kamusi ya kwanza na kamusi nyingine zilezile.
""")

# ----------------------------------------------------------------- marudio
MAJINA["itertools"] = mistari("""
hesabu: Hutoa namba zinazofuatana bila mwisho kuanzia namba uliyotoa. Mfano: hesabu(5) hutoa 5, 6, 7 na kuendelea.
zungusha: Hutoa vitu vya mkusanyiko kimoja kimoja na kuanza upya bila mwisho. Mfano: zungusha("ab") hutoa a, b, a, b na kuendelea.
rudia: Hutoa kitu kilekile tena na tena, bila mwisho au mara ulizotaja. Mfano: rudia("x", 3) hutoa x, x, x.
unganisha: Hutoa vitu vya mkusanyiko wa kwanza, kisha wa pili, kama mfuatano mmoja. Mfano: unganisha([1, 2], [3]) hutoa 1, 2, 3.
limbikiza: Hutoa jumla zinazoendelea kukua hatua kwa hatua. Mfano: limbikiza([1, 2, 3]) hutoa 1, 3, 6.
michanganyiko: Hutoa makundi yote ya vitu vya urefu uliotaja bila kujali mpangilio. Mfano: michanganyiko("abc", 2) hutoa ab, ac, bc.
michanganyiko_na_marudio: Kama michanganyiko, lakini kitu kimoja kinaweza kurudiwa. Mfano: michanganyiko_na_marudio("ab", 2) hutoa aa, ab, bb.
mipangilio: Hutoa mipangilio yote inayowezekana ya vitu, ukijali mpangilio. Mfano: mipangilio("ab") hutoa ab, ba.
zidisho: Hutoa kila jozi ya kitu cha mkusanyiko wa kwanza na cha pili. Mfano: zidisho("ab", "12") hutoa a1, a2, b1, b2.
unganisha_ndefu: Huoanisha vitu vya mikusanyiko nafasi kwa nafasi hadi mrefu zaidi uishe; mapengo hujazwa Hakuna au kijazo ulichotoa.
kata: Hutoa sehemu tu ya mfuatano kwa mwanzo, mwisho na hatua. Mfano: kata("abcdef", 2) hutoa a, b.
chukua_wakati: Hutoa vitu maadamu sharti ni Kweli, kisha husimama kabisa pale sharti linapokuwa Uongo mara ya kwanza.
acha_wakati: Huruka vitu maadamu sharti ni Kweli, kisha hutoa vyote vinavyobaki kuanzia pale sharti linapokuwa Uongo.
panga_kwa_makundi: Hukusanya vitu vinavyofuatana vyenye ufunguo sawa na kutoa kila ufunguo pamoja na kundi lake.
tumia_kwa_vifungu: Huita kazi kwa kila kifungu, vitu vya kifungu vikiwa hoja zake. Mfano: kazi ya kujumlisha na [(1, 2), (3, 4)] hutoa 3, 7.
chuja_uongo: Hutoa vitu ambavyo kazi ya sharti inarudisha Uongo kwavyo, kinyume cha kuchuja kwa kawaida.
chuja_kwa_alama: Hutoa vitu ambavyo alama yake kwenye mkusanyiko wa pili ni ya kweli. Mfano: chuja_kwa_alama("abc", [1, 0, 1]) hutoa a, c.
wawili_wawili: Hutoa jozi za vitu vinavyofuatana. Mfano: wawili_wawili("abcd") hutoa ab, bc, cd.
mafungu: Hugawa vitu katika vifungu vya ukubwa uliotaja; cha mwisho kinaweza kuwa kifupi. Mfano: mafungu("abcde", 2) hutoa ab, cd, e.
nakili_marudio: Hugawa mfuatano mmoja kuwa mifuatano kadhaa huru yenye vitu vilevile. Mfano: nakili_marudio(data, 2) hurudisha miwili.
""")
MADARASA["itertools.chain"] = mistari("""
kutoka_marudio: Kama unganisha, lakini hupokea mkusanyiko mmoja wenye mikusanyiko ndani. Mfano: kutoka_marudio([[1, 2], [3]]) hutoa 1, 2, 3.
""")

# ----------------------------------------------------------- zana_za_kazi
MAJINA["functools"] = mistari("""
kunja_kwa_kazi: Huunganisha vitu vya mkusanyiko kuwa thamani moja kwa kutumia kazi ya hoja mbili hatua kwa hatua, kushoto kwenda kulia.
sehemu_ya_kazi: Hutengeneza kazi mpya ambayo baadhi ya hoja zake zimekwisha kujazwa. Mfano: sehemu_ya_kazi(salimu, "Habari").
akiba: Kipambo kinachohifadhi majibu ya kazi ili hoja zilezile zisikokotolewe tena; hutunza majibu ya karibuni tu hadi ukubwa wa juu.
akiba_yote: Kipambo kinachohifadhi majibu yote ya kazi bila kikomo ili hoja zilezile zisikokotolewe tena.
iga_kazi: Kipambo kinachofanya kazi inayofunika nyingine ibebe jina na maelezo ya kazi ya awali.
sifa_ya_akiba: Kipambo kinachogeuza njia ya darasa kuwa sifa inayokokotolewa mara moja tu kisha kuhifadhiwa.
mpangilio_kamili: Kipambo cha darasa kinachojaza njia za kulinganisha zinazokosekana ukiwa umeandika moja tu pamoja na ya usawa.
linganisho_kuwa_ufunguo: Hubadilisha kazi ya zamani ya kulinganisha vitu viwili kuwa kazi ya ufunguo inayotumika kupanga.
tuma_kwa_aina: Kipambo kinachofanya kazi moja iwe na matoleo tofauti yanayochaguliwa kulingana na aina ya hoja ya kwanza.
""")
MADARASA["functools._lru_cache_wrapper"] = mistari("""
taarifa_za_akiba: Hurudisha takwimu za akiba: mara majibu yalipopatikana, yalipokosekana, ukubwa wa juu na ukubwa wa sasa.
safisha_akiba: Hufuta majibu yote yaliyohifadhiwa kwenye akiba ya kazi hii na kuanza upya.
""")
MADARASA["functools.partial"] = mistari("""
kazi: Kazi ya awali ambayo itaitwa pamoja na hoja zilizojazwa mapema.
hoja: Kifungu cha hoja za nafasi zilizojazwa mapema, zitakazotangulia hoja mpya wakati wa kuita.
hoja_zenye_majina: Kamusi ya hoja zenye majina zilizojazwa mapema, zitakazotumika wakati wa kuita kazi.
""")

# ----------------------------------------------------------------- takwimu
MAJINA["statistics"] = mistari("""
wastani: Hurudisha wastani wa namba, yaani jumla yake ikigawanywa kwa idadi yake. Mfano: wastani([2, 4, 6]) ni 4.
wastani_wa_desimali: Hurudisha wastani kama desimali kila mara, kwa haraka zaidi. Mfano: wastani_wa_desimali([2, 4, 6]) ni 4.0.
kati: Hurudisha thamani ya katikati namba zikipangwa; zikiwa idadi shufwa, wastani wa mbili za kati. Mfano: kati([1, 3, 5]) ni 3.
kati_ya_chini: Hurudisha thamani ya katikati; namba zikiwa idadi shufwa, huchagua ndogo kati ya mbili za kati. Mfano: kati_ya_chini([1, 3, 5, 7]) ni 3.
kati_ya_juu: Hurudisha thamani ya katikati; namba zikiwa idadi shufwa, huchagua kubwa kati ya mbili za kati. Mfano: kati_ya_juu([1, 3, 5, 7]) ni 5.
inayojirudia: Hurudisha thamani inayotokea mara nyingi zaidi. Mfano: inayojirudia([1, 2, 2, 3]) ni 2.
zinazojirudia: Hurudisha orodha ya thamani zote zinazotokea mara nyingi zaidi. Mfano: zinazojirudia([1, 1, 2, 2]) ni [1, 2].
mkengeuko_sanifu: Hurudisha mkengeuko sanifu wa sampuli, kipimo cha jinsi namba zilivyotawanyika kutoka kwenye wastani.
mkengeuko_sanifu_wa_wote: Hurudisha mkengeuko sanifu pale data ni kundi zima, si sampuli yake tu.
achano: Hurudisha achano la sampuli, kipimo cha mtawanyiko kinachotokana na miraba ya tofauti kati ya kila namba na wastani.
achano_la_wote: Hurudisha achano pale data ni kundi zima, si sampuli yake tu.
wastani_wa_kijiometri: Hurudisha kipeuo cha n cha zao la namba n. Mfano: wastani_wa_kijiometri([2, 8]) ni 4.0.
wastani_wa_harmoniki: Hurudisha idadi ya namba ikigawanywa kwa jumla ya vinyume vyake; hufaa kwa wastani wa mwendo. Mfano: wastani_wa_harmoniki([40, 60]) ni 48.0.
kwantili: Hurudisha orodha ya mipaka inayogawa data katika mafungu yenye idadi sawa; kwa kawaida mafungu manne.
uhusiano: Hurudisha namba kati ya -1 na 1 inayoonyesha jinsi orodha mbili za namba zinavyobadilika pamoja.
achano_shirikishi: Hurudisha kipimo cha jinsi orodha mbili za namba zinavyobadilika pamoja; huwa chanya zikiongezeka pamoja.
mstari_wa_mwelekeo: Hurudisha mteremko na kikatizo cha mstari ulionyooka unaokaribia zaidi nukta za orodha mbili.
KosaLaTakwimu: Kosa linalotokea pale takwimu haiwezi kukokotolewa, kwa mfano wastani wa orodha tupu.
""")
MADARASA["statistics.LinearRegression"] = mistari("""
mteremko: Kiasi ambacho thamani ya pili huongezeka pale ya kwanza inapoongezeka kwa 1.
kikatizo: Thamani ya mstari pale thamani ya kwanza ni sifuri, yaani unapokatiza mhimili wima.
""")

# --------------------------------------------------------- desimali_kamili
MAJINA["decimal"] = mistari("""
DesimaliKamili: Darasa la namba za desimali zisizopoteza usahihi. Mfano: DesimaliKamili("0.1") + DesimaliKamili("0.2") ni DesimaliKamili("0.3").
pata_muktadha: Hurudisha muktadha wa sasa wa hesabu, wenye mipangilio kama usahihi na ukadiriaji.
weka_muktadha: Huweka muktadha uliotoa uwe ndio unaotumika kwa hesabu zinazofuata.
muktadha_wa_hapa: Hutoa muktadha wa muda unaotumika ndani ya fungu la "tumia" tu; baadaye ule wa awali hurudi.
KADIRIA_NUSU_JUU: Chaguo la ukadiriaji ambapo nusu huenda mbali na sifuri; 2.5 huwa 3.
KADIRIA_NUSU_SHUFWA: Chaguo la ukadiriaji ambapo nusu huenda kwenye tarakimu shufwa iliyo karibu; 2.5 huwa 2 na 3.5 huwa 4.
KADIRIA_NUSU_CHINI: Chaguo la ukadiriaji ambapo nusu huenda kuelekea sifuri; 2.5 huwa 2.
KADIRIA_KUELEKEA_SIFURI: Chaguo la ukadiriaji linalokata kuelekea sifuri kila mara; 2.9 huwa 2 na -2.9 huwa -2.
KADIRIA_MBALI_NA_SIFURI: Chaguo la ukadiriaji linalokwenda mbali na sifuri kila mara; 2.1 huwa 3 na -2.1 huwa -3.
KADIRIA_SAKAFU: Chaguo la ukadiriaji linalokwenda chini kila mara; 2.9 huwa 2 na -2.1 huwa -3.
KADIRIA_DARI: Chaguo la ukadiriaji linalokwenda juu kila mara; 2.1 huwa 3 na -2.9 huwa -2.
KosaLaOperesheni: Kosa linalotokea pale hesabu ya desimali kamili haina maana, kwa mfano kusoma maandishi yasiyo namba.
KosaLaKugawaKwaSifuri: Kosa linalotokea pale desimali kamili isiyo sifuri inapogawanywa kwa sifuri.
""")
MADARASA["decimal.Decimal"] = mistari("""
kadiria_kwa: Hukadiria namba iwe na nafasi za desimali sawa na za mfano uliotoa. Mfano: DesimaliKamili("3.14159").kadiria_kwa(DesimaliKamili("0.01")) ni 3.14.
kipeuo: Hurudisha kipeuo cha pili cha namba hii kwa usahihi wa muktadha. Mfano: DesimaliKamili(16).kipeuo() ni 4.
kuwa_namba_kamili: Hukadiria namba hadi namba kamili iliyo karibu, jibu likibaki desimali kamili. Mfano: 2.7 huwa 3.
kuwa_kifungu: Hurudisha kifungu chenye alama, tarakimu na kipeo vinavyounda namba hii.
kama_uwiano: Hurudisha kifungu cha namba kamili mbili ambazo uwiano wake ni sawa na namba hii. Mfano: DesimaliKamili("0.5") hutoa (1, 2).
ni_sifuri: Hurudisha Kweli ikiwa namba hii ni sifuri, vinginevyo hurudisha Uongo.
ni_si_namba: Hurudisha Kweli ikiwa thamani hii ni si namba, vinginevyo hurudisha Uongo.
ni_hasi: Hurudisha Kweli ikiwa namba ina alama ya hasi, ikiwemo sifuri hasi; vinginevyo Uongo.
haina_mwisho: Hurudisha Kweli ikiwa namba hii ni isiyo na mwisho, iwe chanya au hasi.
sawazisha: Huondoa sifuri za ziada za mwishoni. Mfano: DesimaliKamili("2.500").sawazisha() ni DesimaliKamili("2.5").
thamani_kamili: Hurudisha ukubwa wa namba hii bila alama ya hasi. Mfano: DesimaliKamili("-3.5") hutoa DesimaliKamili("3.5").
linganisha: Hulinganisha na namba nyingine; hurudisha -1 ikiwa hii ni ndogo, 0 zikiwa sawa, na 1 ikiwa ni kubwa.
kutoka_desimali: Hutengeneza desimali kamili yenye thamani halisi ya desimali ya kawaida. Mfano: DesimaliKamili.kutoka_desimali(0.5).
""")
MADARASA["decimal.Context"] = mistari("""
usahihi: Idadi ya tarakimu muhimu zinazotunzwa kwenye majibu ya hesabu; kwa kawaida ni 28.
ukadiriaji: Chaguo la ukadiriaji linalotumika pale jibu lina tarakimu nyingi kuliko usahihi unaoruhusiwa.
""")

# ------------------------------------------------------------------ sehemu
MAJINA["fractions"] = mistari("""
Sehemu: Darasa la namba za sehemu zisizopoteza usahihi. Mfano: Sehemu(1, 3) + Sehemu(1, 6) ni Sehemu(1, 2).
""")
MADARASA["fractions.Fraction"] = mistari("""
kiasi: Namba ya juu ya sehemu baada ya kurahisishwa. Mfano: Sehemu(2, 4).kiasi ni 1.
asili: Namba ya chini ya sehemu baada ya kurahisishwa. Mfano: Sehemu(2, 4).asili ni 2.
punguza_asili: Hurudisha sehemu iliyo karibu zaidi ambayo asili yake haizidi namba uliyotoa. Mfano: Sehemu(314, 100).punguza_asili(10) ni Sehemu(22, 7).
kama_uwiano: Hurudisha kifungu cha kiasi na asili. Mfano: Sehemu(3, 4).kama_uwiano() ni (3, 4).
ni_namba_kamili: Hurudisha Kweli ikiwa sehemu ni namba kamili, yaani asili yake ni 1.
kutoka_desimali: Hutengeneza sehemu yenye thamani halisi ya desimali. Mfano: Sehemu.kutoka_desimali(0.5) ni Sehemu(1, 2).
kutoka_desimali_kamili: Hutengeneza sehemu yenye thamani halisi ya desimali kamili uliyotoa.
""")

# ------------------------------------------------------------------ nakala
MAJINA["copy"] = mistari("""
nakili: Hurudisha nakala ya juu juu ya kitu; vitu vilivyomo ndani vinashirikiwa na kitu cha awali.
nakili_kwa_kina: Hurudisha nakala kamili ya kitu pamoja na vyote vilivyomo ndani; kubadilisha nakala hakuathiri cha awali.
""")

# ------------------------------------------------------------------- teuzi
MAJINA["enum"] = mistari("""
Teuzi: Darasa la msingi la kutengeneza kundi la majina maalum yenye thamani zisizobadilika, kama rangi au siku.
TeuziNamba: Teuzi ambayo wanachama wake pia ni namba kamili na wanaweza kulinganishwa na namba.
TeuziMaandishi: Teuzi ambayo wanachama wake pia ni maandishi na wanaweza kutumika popote maandishi yanapohitajika.
Bendera: Teuzi ambayo wanachama wake wanaweza kuunganishwa kwa alama "|" kuwakilisha machaguo kadhaa kwa pamoja.
BenderaNamba: Bendera ambayo wanachama wake pia ni namba kamili na wanaweza kuunganishwa kwa alama "|".
otomatiki: Hujaza thamani ya mwanachama wa teuzi yenyewe, kwa kawaida namba zinazofuatana kuanzia 1. Mfano: NYEKUNDU = otomatiki().
za_kipekee: Kipambo kinachohakikisha hakuna wanachama wawili wa teuzi wenye thamani sawa; vinginevyo hutoa kosa.
""")
MADARASA["enum.Enum"] = mistari("""
jina: Jina la mwanachama huyu wa teuzi kama maandishi, kwa mfano "NYEKUNDU".
thamani: Thamani iliyopewa mwanachama huyu wa teuzi wakati teuzi ilipoandikwa, kwa mfano 1.
""")

# -------------------------------------------------------- madarasa_ya_data
MAJINA["dataclasses"] = mistari("""
darasa_la_data: Kipambo kinachoongeza kwenye darasa njia za kuunda vitu, kuvionyesha na kuvilinganisha, kutokana na nyuga zake.
uga: Hueleza mipangilio maalum ya uga mmoja, kama thamani ya msingi. Mfano: uga(kiwanda_cha_msingi=orodha).
kuwa_kamusi: Hubadilisha kitu cha darasa la data kuwa kamusi; funguo ni majina ya nyuga.
kuwa_kifungu: Hubadilisha kitu cha darasa la data kuwa kifungu cha thamani za nyuga zake.
badilisha: Hurudisha kitu kipya cha aina ileile ambacho nyuga ulizotaja zimebadilishwa. Mfano: badilisha(mtu, umri=30).
nyuga: Hurudisha kifungu chenye taarifa za kila uga wa darasa la data au wa kitu chake.
ni_darasa_la_data: Hurudisha Kweli ikiwa hoja ni darasa la data au kitu cha darasa la data.
""")
MADARASA["dataclasses.Field"] = mistari("""
jina: Jina la uga kama lilivyoandikwa ndani ya darasa la data.
aina: Aina ya thamani iliyotajwa kwa uga huu ndani ya darasa la data.
chaguo_msingi: Thamani ambayo uga hupewa pale hakuna thamani iliyotolewa wakati wa kuunda kitu.
""")

# ----------------------------------------------------------------- mtandao
MAJINA["urllib.request"] = mistari("""
fungua_anwani: Hufungua anwani ya mtandao na kurudisha jibu linaloweza kusomwa. Mfano: fungua_anwani("https://mfano.tz").
Ombi: Darasa la ombi la mtandao lenye anwani, data, vichwa na mbinu. Mfano: Ombi("https://mfano.tz").
pakua: Hupakua kilichopo kwenye anwani ya mtandao na kukihifadhi kwenye faili. Mfano: pakua(anwani, "picha.png").
KosaLaHTTP: Kosa linalotokea pale seva inapojibu kwa namba ya hali ya kushindwa, kama 404 au 500.
KosaLaAnwani: Kosa linalotokea pale anwani haifikiki, kwa mfano hakuna mtandao au jina la seva halipo.
""")
MADARASA["http.client.HTTPResponse"] = mistari("""
hali: Namba ya hali ya jibu la seva; 200 humaanisha ombi limefanikiwa.
sababu: Maelezo mafupi ya seva yanayoambatana na namba ya hali, kwa mfano "OK".
vichwa: Vichwa vya jibu, yaani taarifa za ziada kutoka kwa seva kama aina ya maudhui.
anwani: Anwani halisi ambayo jibu limetoka, baada ya seva kuelekeza ombi kwingine ikiwa ilifanya hivyo.
pata_kichwa: Hurudisha thamani ya kichwa chenye jina ulilotoa, au Hakuna kisipokuwepo. Mfano: pata_kichwa("Content-Type").
""")
MADARASA["urllib.request.Request"] = mistari("""
anwani: Anwani kamili ya mtandao ambayo ombi hili litatumwa kwake.
data: Baiti zitakazotumwa pamoja na ombi, au Hakuna ikiwa ombi halibebi data.
vichwa: Kamusi ya vichwa vitakavyotumwa pamoja na ombi, kama aina ya maudhui.
mbinu: Mbinu ya HTTP ya ombi kama maandishi, kwa mfano "GET" ya kupata au "POST" ya kutuma.
ongeza_kichwa: Huongeza kichwa kimoja kwenye ombi. Mfano: ongeza_kichwa("Accept", "application/json").
""")
MADARASA["urllib.error.URLError"] = mistari("""
sababu: Chanzo cha kosa, kama maandishi au kosa jingine, kinachoeleza kwa nini anwani haikufikiwa.
""")
MADARASA["urllib.error.HTTPError"] = mistari("""
namba_ya_hali: Namba ya hali ambayo seva ilijibu nayo, kwa mfano 404 ukurasa usipopatikana.
sababu: Maelezo mafupi ya seva kuhusu kosa, kwa mfano "Not Found" kwa namba ya hali 404.
vichwa: Vichwa vya jibu la kosa, yaani taarifa za ziada zilizotumwa na seva.
""")
MADARASA["email.message.Message"] = mistari("""
pata: Hurudisha thamani ya kichwa chenye jina ulilotoa, au thamani mbadala kisipokuwepo.
funguo: Hurudisha orodha ya majina ya vichwa vyote vilivyomo kwenye jibu.
vipengele: Hurudisha orodha ya vifungu vya (jina, thamani) kwa kila kichwa kilichomo.
thamani: Hurudisha orodha ya thamani za vichwa vyote vilivyomo kwenye jibu.
""")
MAJINA["urllib.parse"] = mistari("""
changanua: Hugawa anwani ya mtandao katika sehemu zake, kama itifaki, mwenyeji, njia na hoja. Mfano: changanua("https://mfano.tz/habari?ukurasa=2").
simba_hoja: Hubadilisha kamusi kuwa maandishi ya hoja za anwani. Mfano: simba_hoja({"jina": "Asha", "umri": 25}) ni "jina=Asha&umri=25".
soma_hoja: Hubadilisha maandishi ya hoja za anwani kuwa kamusi ya orodha. Mfano: soma_hoja("a=1&b=2") ni {"a": ["1"], "b": ["2"]}.
simba_anwani: Hubadilisha herufi zisizoruhusiwa kwenye anwani kuwa misimbo ya asilimia. Mfano: simba_anwani("habari za leo") ni "habari%20za%20leo".
simbua_anwani: Hurudisha misimbo ya asilimia kuwa herufi zake halisi. Mfano: simbua_anwani("habari%20za") ni "habari za".
unga: Huunganisha anwani ya msingi na anwani fupi kuwa anwani kamili. Mfano: unga("https://mfano.tz/a/", "b") ni "https://mfano.tz/a/b".
""")
MADARASA["urllib.parse.ParseResult"] = mistari("""
itifaki: Sehemu ya mwanzo ya anwani inayotaja itifaki, kwa mfano "https".
mwenyeji_na_kituo: Jina la mwenyeji pamoja na namba ya kituo ikiwepo, kwa mfano "mfano.tz:8080".
njia: Sehemu ya anwani inayofuata jina la mwenyeji na kutaja ukurasa, kwa mfano "/habari/leo".
hoja: Sehemu ya anwani inayofuata alama "?", yenye majina na thamani, kwa mfano "ukurasa=2".
kipande: Sehemu ya anwani inayofuata alama "#", inayotaja mahali maalum ndani ya ukurasa.
mwenyeji: Jina la kompyuta ya seva lililomo kwenye anwani, kwa herufi ndogo, kwa mfano "mfano.tz".
kituo: Namba ya kituo iliyotajwa kwenye anwani kama namba kamili, au Hakuna isipotajwa.
""")

# ------------------------------------------------------- moduli ndogo ndogo
MAJINA["glob"] = mistari("""
tafuta: Hurudisha orodha ya njia zinazolingana na ruwaza yenye nyota. Mfano: tafuta("*.txt") hutoa faili zote za maandishi.
rudia_tafuta: Kama tafuta, lakini hutoa njia moja baada ya nyingine badala ya orodha nzima kwa mara moja.
kinga_alama: Hurudisha jina ambamo alama maalum kama "*" na "?" zimewekewa kinga ili zitafutwe kama herufi za kawaida.
""")

MAJINA["secrets"] = mistari("""
tokeni_ya_heksa: Hurudisha maandishi ya kubahatisha ya tarakimu za heksa yaliyo salama kwa siri. Mfano: tokeni_ya_heksa(16) hutoa herufi 32.
tokeni_ya_anwani: Hurudisha maandishi ya kubahatisha yaliyo salama kwa siri na yanayofaa kuwekwa ndani ya anwani ya mtandao.
tokeni_ya_baiti: Hurudisha baiti za kubahatisha zilizo salama kwa siri. Mfano: tokeni_ya_baiti(16) hutoa baiti 16.
chagua: Hurudisha kitu kimoja kilichochaguliwa kwa kubahatisha kwa njia salama kutoka kwenye mkusanyiko.
namba_chini_ya: Hurudisha namba kamili ya kubahatisha iliyo salama, kuanzia 0 hadi chini ya namba uliyotoa.
linganisha_salama: Hurudisha Kweli ikiwa maandishi mawili ni sawa, kwa njia isiyovujisha taarifa kupitia muda wa kulinganisha.
""")

MAJINA["hashlib"] = mistari("""
sha256: Hutengeneza kitu cha kukokotoa heshi ya SHA-256 ya baiti. Mfano: sha256(b"habari").heshi_ya_heksa().
sha512: Hutengeneza kitu cha kukokotoa heshi ya SHA-512, iliyo ndefu zaidi kuliko ya SHA-256.
sha1: Hutengeneza kitu cha kukokotoa heshi ya SHA-1; si salama tena kwa kulinda siri.
md5: Hutengeneza kitu cha kukokotoa heshi ya MD5; si salama kwa siri, hufaa kukagua tu kama faili zimefanana.
mpya: Hutengeneza kitu cha kukokotoa heshi kwa jina la mbinu uliyotoa. Mfano: mpya("sha256").
zinazopatikana: Seti ya majina ya mbinu zote za heshi zinazopatikana kwenye kompyuta hii.
""")
MADARASA["_hashlib.HASH"] = mistari("""
sasisha: Huongeza baiti zaidi kwenye data inayokokotolewa heshi; inaweza kuitwa mara nyingi.
heshi_ya_heksa: Hurudisha heshi ya data yote iliyoongezwa kama maandishi ya tarakimu za heksa.
heshi_ya_baiti: Hurudisha heshi ya data yote iliyoongezwa hadi sasa kama baiti.
jina: Jina la mbinu ya heshi inayotumika na kitu hiki, kwa mfano "sha256".
nakili: Hurudisha nakala ya kitu hiki cha heshi ikiwa na data yote iliyokwisha kuongezwa.
""")

MAJINA["uuid"] = mistari("""
kitambulisho_nasibu: Hutengeneza kitambulisho cha kipekee kwa kubahatisha. Mfano: kitambulisho_nasibu() hutoa kama 9f1c2e4a-7b3d-4c8e-a1f0-5d6e7f8a9b0c.
kitambulisho_cha_muda: Hutengeneza kitambulisho cha kipekee kutokana na muda wa sasa na anwani ya kompyuta hii.
Kitambulisho: Darasa la kitambulisho cha kipekee cha biti 128. Mfano: Kitambulisho("12345678-1234-5678-1234-567812345678").
""")
MADARASA["uuid.UUID"] = mistari("""
heksa: Kitambulisho kama maandishi ya tarakimu 32 za heksa, bila vistari.
namba: Kitambulisho kama namba kamili moja kubwa ya biti 128.
baiti: Kitambulisho kikiwa kimeandikwa kama mfuatano wa baiti 16.
toleo: Namba ya toleo la kitambulisho, inayoonyesha jinsi kilivyotengenezwa; cha kubahatisha ni 4.
""")

MAJINA["tempfile"] = mistari("""
SarakaYaMuda: Hutengeneza saraka ya muda inayofutwa pamoja na vilivyomo pale fungu la "tumia" linapoisha.
FailiYaMuda: Hutengeneza faili ya muda isiyo na jina linaloonekana, inayofutwa yenyewe inapofungwa.
FailiYaMudaYenyeJina: Hutengeneza faili ya muda yenye jina linaloonekana kwenye saraka, inayofutwa yenyewe inapofungwa.
unda_saraka_ya_muda: Hutengeneza saraka ya muda na kurudisha njia yake; lazima uifute mwenyewe baadaye.
unda_faili_ya_muda: Hutengeneza faili ya muda na kurudisha kifungu cha namba ya faili na njia yake; ifute mwenyewe.
saraka_ya_muda: Hurudisha njia ya saraka ambamo mfumo huweka faili za muda.
""")
MADARASA["tempfile.TemporaryDirectory"] = mistari("""
jina: Njia ya saraka ya muda iliyotengenezwa kwenye kompyuta, kama maandishi.
safisha: Hufuta saraka ya muda pamoja na vyote vilivyomo ndani yake mara moja.
""")
MADARASA["tempfile._TemporaryFileWrapper"] = mistari("""
jina: Njia ya faili ya muda kwenye kompyuta, kama maandishi, inayoweza kutumika kuifungua tena.
soma: Husoma yaliyomo kwenye faili kuanzia mahali pa sasa na kuyarudisha; unaweza kutaja kiasi cha kusoma.
andika: Huandika maandishi au baiti kwenye faili na kurudisha idadi iliyoandikwa.
funga: Hufunga faili ya muda; kwa kawaida faili hiyo hufutwa hapo hapo.
nenda: Huhamisha mahali pa kusoma na kuandika ndani ya faili. Mfano: nenda(0) hurudi mwanzoni.
soma_mstari: Husoma mstari mmoja kutoka kwenye faili na kuurudisha; hurudisha tupu faili ikiisha.
soma_mistari: Husoma mistari yote iliyobaki kwenye faili na kuirudisha kama orodha.
andika_mistari: Huandika kila kipande cha orodha kwenye faili, bila kuongeza alama ya mstari mpya.
safisha: Hulazimisha data inayosubiri kwenye kumbukumbu iandikwe kwenye faili mara moja.
""")

MAJINA["zipfile"] = mistari("""
FailiYaZipu: Darasa la kufungua faili ya ZIP ili kusoma au kuongeza faili ndani yake. Mfano: FailiYaZipu("picha.zip").
ni_zipu: Hurudisha Kweli ikiwa faili uliyotoa ni faili halali ya ZIP, vinginevyo Uongo.
KosaLaZipu: Kosa linalotokea pale faili inayofunguliwa si ZIP halali au imeharibika.
ZIPU_ILIYOBANWA: Chaguo la kubana faili zinapowekwa ndani ya ZIP ili zichukue nafasi ndogo.
ZIPU_BILA_KUBANA: Chaguo la kuweka faili ndani ya ZIP jinsi zilivyo, bila kuzibana.
""")
MADARASA["zipfile.ZipFile"] = mistari("""
majina: Hurudisha orodha ya majina ya faili zote zilizomo ndani ya ZIP.
taarifa_zote: Hurudisha orodha ya taarifa za kila faili iliyomo ndani ya ZIP, kama jina na ukubwa.
pata_taarifa: Hurudisha taarifa za faili moja iliyomo ndani ya ZIP kwa jina lake.
dondoa: Hutoa faili moja kutoka ndani ya ZIP na kuiweka kwenye saraka; hurudisha njia yake.
dondoa_zote: Hutoa faili zote kutoka ndani ya ZIP na kuziweka kwenye saraka uliyotoa. Mfano: dondoa_zote("picha").
andika: Huongeza faili iliyopo kwenye kompyuta ndani ya ZIP. Mfano: andika("ripoti.txt").
andika_maandishi: Hutengeneza faili ndani ya ZIP moja kwa moja kutoka kwenye maandishi au baiti. Mfano: andika_maandishi("salamu.txt", "Habari").
soma: Hurudisha yaliyomo ya faili moja iliyomo ndani ya ZIP kama baiti. Mfano: soma("salamu.txt").
fungua: Hufungua faili moja iliyomo ndani ya ZIP na kurudisha faili inayoweza kusomwa kidogo kidogo.
funga: Hufunga faili ya ZIP; ni lazima baada ya kuandika ili ZIP ikamilike.
kagua: Husoma faili zote zilizomo kukagua kama zimeharibika; hurudisha jina la ya kwanza mbovu, au Hakuna.
andika_orodha: Huonyesha kwenye skrini jedwali la faili zilizomo ndani ya ZIP, pamoja na tarehe na ukubwa.
""")
MADARASA["zipfile.ZipInfo"] = mistari("""
jina_la_faili: Jina la faili hii jinsi lilivyohifadhiwa ndani ya ZIP, pamoja na saraka zake.
ukubwa: Ukubwa wa faili kwa baiti kabla ya kubanwa, yaani ukubwa wake halisi.
ukubwa_uliobanwa: Ukubwa wa faili kwa baiti baada ya kubanwa ndani ya ZIP.
tarehe_na_saa: Kifungu cha namba sita cha muda faili ilipobadilishwa mwisho, yaani mwaka, mwezi, siku, saa, dakika na sekunde.
ni_saraka: Hurudisha Kweli ikiwa kipengele hiki ndani ya ZIP ni saraka, si faili.
""")

MAJINA["webbrowser"] = mistari("""
fungua: Hufungua anwani ya mtandao kwenye kivinjari cha kawaida cha kompyuta. Mfano: fungua("https://mfano.tz").
fungua_dirisha_jipya: Hufungua anwani ya mtandao kwenye dirisha jipya la kivinjari, inapowezekana.
fungua_kichupo_kipya: Hufungua anwani ya mtandao kwenye kichupo kipya cha kivinjari, inapowezekana.
""")

MAJINA["textwrap"] = mistari("""
kunja: Hugawa maandishi marefu kuwa orodha ya mistari isiyozidi upana uliotaja. Mfano: kunja("habari za leo", upana=8) ni ["habari", "za leo"].
jaza: Kama kunja, lakini hurudisha maandishi mamoja ambamo mistari imetenganishwa kwa alama ya mstari mpya.
fupisha: Hufupisha maandishi yatoshee upana uliotaja, ikiweka kishika nafasi mwishoni. Mfano: fupisha("habari za leo", upana=12) ni "habari [...]".
ondoa_nafasi_za_mwanzo: Huondoa nafasi za mwanzoni zinazofanana kwenye mistari yote ya maandishi, ili yaanzie pembeni kushoto.
ingiza_ndani: Huongeza kiambishi, kama nafasi kadhaa, mwanzoni mwa kila mstari wa maandishi. Mfano: ingiza_ndani("a", "  ") ni "  a".
""")

MAJINA["platform"] = mistari("""
mfumo: Hurudisha jina la mfumo wa kompyuta, kama "Linux", "Darwin" (macOS) au "Windows".
mashine: Hurudisha aina ya mashine ya kompyuta, kwa mfano "x86_64" au "arm64".
jina_la_kompyuta: Hurudisha jina la kompyuta hii kwenye mtandao, kama maandishi.
toleo: Hurudisha toleo la mfumo wa kompyuta kama maandishi, kwa mfano "6.8.0".
kichakataji: Hurudisha jina la kichakataji cha kompyuta, au maandishi matupu lisipojulikana.
jukwaa: Hurudisha maandishi marefu yanayoeleza mfumo, toleo lake na aina ya mashine kwa pamoja.
toleo_la_injini: Hurudisha toleo la injini inayoendesha programu kama maandishi, kwa mfano "3.13.1".
""")

MAJINA["getpass"] = mistari("""
ingiza_nywila: Humwomba mtumiaji aandike nywila bila kuionyesha kwenye skrini, kisha huirudisha kama maandishi. Mfano: ingiza_nywila("Nywila yako").
mtumiaji: Hurudisha jina la mtumiaji aliyeingia kwenye kompyuta, kutoka kwenye vigeu vya mazingira au mfumo.
""")

MAJINA["base64"] = mistari("""
simba: Husimba baiti kuwa baiti za herufi za Base64. Mfano: simba(b"habari") ni b"aGFiYXJp".
simbua: Hurudisha baiti za awali kutoka kwenye data iliyosimbwa kwa Base64. Mfano: simbua(b"aGFiYXJp") ni b"habari".
simba_kwa_anwani: Kama simba, lakini hutumia "-" na "_" badala ya "+" na "/" ili matokeo yafae ndani ya anwani.
simbua_kwa_anwani: Hurudisha baiti za awali kutoka kwenye data iliyosimbwa kwa simba_kwa_anwani.
""")
