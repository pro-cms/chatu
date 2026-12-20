"""Maelezo ya maneno ya lugha, vijengwa na makosa ya Chatu."""

from .zana import vifungu

# ------------------------------------------------------------ maneno ya lugha
MANENO = vifungu(r'''
@ Kweli
Thamani ya ukweli: jibu la "ndiyo". Ulinganisho wowote ulio sahihi hutoa Kweli.
Huanza kwa herufi kubwa. Kinyume chake ni Uongo.
---
andika(5 > 3)
mvua_inanyesha = Kweli
kama mvua_inanyesha:
    andika("Chukua mwavuli")
@ Uongo
Thamani ya ukweli: jibu la "hapana". Ulinganisho usio sahihi hutoa Uongo.
Huanza kwa herufi kubwa. Kinyume chake ni Kweli.
---
andika(5 > 30)
duka_limefungwa = Uongo
kama si duka_limefungwa:
    andika("Karibu dukani")
@ Hakuna
Thamani maalum inayomaanisha "hapana kitu hapa". Kazi isiyorudisha chochote
hurudisha Hakuna. Tumia `ni Hakuna` kuuliza kama kigeu hakina thamani.
---
jibu = Hakuna
kama jibu ni Hakuna:
    andika("Bado hakuna jibu")
@ na
Huunganisha masharti mawili: jibu ni Kweli pale tu ambapo yote mawili ni kweli.
---
umri = 20
ana_kitambulisho = Kweli
kama umri >= 18 na ana_kitambulisho:
    andika("Anaruhusiwa kupiga kura")
@ au
Huunganisha masharti mawili: jibu ni Kweli iwapo angalau moja ni kweli.
---
siku = "Jumamosi"
kama siku == "Jumamosi" au siku == "Jumapili":
    andika("Ni mwisho wa wiki")
@ si
Hugeuza sharti: Kweli huwa Uongo, na Uongo huwa Kweli. `si katika` huuliza kama
kitu hakimo ndani ya mkusanyiko, na `si ni` huuliza kama vitu viwili si kimoja.
---
amechoka = Uongo
kama si amechoka:
    andika("Tuendelee na kazi")
andika("embe" si katika ["chungwa", "ndizi"])
@ kama
Huanzisha uamuzi. Mistari iliyo chini yake (iliyosogezwa ndani) huendeshwa pale tu
sharti linapokuwa kweli. Pia hutumika ndani ya usemi mmoja: `a kama sharti sivyo b`.
---
bei = 1500
kama bei > 1000:
    andika("Ni ghali")
hali = "moto" kama bei > 1000 sivyo "baridi"
andika(hali)
@ au_kama
Sharti la pili (au la tatu, la nne...) baada ya `kama`. Hukaguliwa pale tu masharti
yaliyotangulia yanaposhindwa. La kwanza linalofaulu ndilo linaloendeshwa; mengine huachwa.
---
alama = 65
kama alama >= 80:
    andika("Daraja A")
au_kama alama >= 60:
    andika("Daraja B")
au_kama alama >= 40:
    andika("Daraja C")
sivyo:
    andika("Rudia mtihani")
@ sivyo
Sehemu ya mwisho ya uamuzi: huendeshwa pale ambapo hakuna sharti lililofaulu.
Pia hufuata kitanzi (`kwa` au `wakati`) na huendeshwa kitanzi kikiisha bila `vunja`,
na hufuata `jaribu` na huendeshwa pale ambapo hakuna kosa lililotokea.
---
salio = 300
kama salio >= 500:
    andika("Unaweza kununua")
sivyo:
    andika("Salio halitoshi")
@ kwa
Kitanzi kinachopitia kila kitu ndani ya mkusanyiko, kimoja baada ya kingine.
Huandikwa `kwa jina katika mkusanyiko:`. Kila mzunguko, `jina` hupewa kitu kinachofuata.
---
matunda = ["embe", "ndizi", "papai"]
kwa tunda katika matunda:
    andika("Napenda", tunda)
kwa i katika masafa(3):
    andika("Mzunguko wa", i)
@ katika
Hutumika kwa njia mbili. Ndani ya kitanzi cha `kwa`, hutaja mkusanyiko unaopitiwa.
Peke yake, huuliza kama kitu kimo ndani ya mkusanyiko na hutoa Kweli au Uongo.
---
andika("ndizi" katika ["embe", "ndizi"])
andika("z" katika "Tanzania")
kwa herufi katika "abc":
    andika(herufi)
@ wakati
Kitanzi kinachorudia mistari yake muda wote sharti linapokuwa kweli. Sharti hukaguliwa
kabla ya kila mzunguko. Hakikisha kuna kitu kinachobadilika ili kitanzi kiishe.
---
hesabu = 3
wakati hesabu > 0:
    andika(hesabu)
    hesabu = hesabu - 1
andika("Tayari!")
@ vunja
Husimamisha kitanzi papo hapo na kutoka nje yake, hata kama bado kuna vitu vya kupitia.
---
kwa namba_moja katika [4, 7, 12, 9]:
    kama namba_moja > 10:
        andika("Nimeipata:", namba_moja)
        vunja
@ endelea
Huruka sehemu iliyobaki ya mzunguko huu na kwenda moja kwa moja kwenye mzunguko unaofuata.
---
kwa i katika masafa(6):
    kama i % 2 == 0:
        endelea
    andika(i, "ni witiri")
@ pita
Kauli isiyofanya chochote. Hutumika mahali ambapo lugha inahitaji mstari lakini bado
huna cha kuandika, kama kazi au darasa utakalolijaza baadaye.
---
unda kazi_ya_baadaye():
    pita

kazi_ya_baadaye()
@ unda
Huunda kazi na kuipa jina. Kazi ni kifungu cha maagizo unachokiandika mara moja na
kukiita mara nyingi. Huandikwa `unda jina(hoja):`, kisha maagizo yake husogezwa ndani
chini yake. Mambo matatu hutokea: maagizo hayo huhifadhiwa bila kuendeshwa; hoja ambazo
kazi inapokea hukumbukwa; na jina hupewa kazi hiyo, kama kigeu kinavyopewa thamani.
Maagizo huendeshwa pale tu unapoiita kazi kwa jina lake na mabano, kama `salimia("Asha")`.
Kwa hiyo kazi lazima iundwe kabla ya mstari unaoiita. Hoja inaweza kupewa thamani ya
kawaida kwa `jina=thamani`. `unda` ndani ya darasa huunda njia ya darasa hilo.
Kwa kuwa `unda` ni neno la lugha, haliwezi kutumika kama jina la kigeu.
---
unda salimia(jina, salamu="Habari"):
    andika(salamu + ",", jina + "!")

# Hadi hapa hakuna kilichoandikwa: kazi imeundwa tu.
salimia("Asha")
salimia("Juma", salamu="Shikamoo")

# Jina la kazi ni kigeu cha kawaida: linaweza kupewa jina jingine.
karibisha = salimia
karibisha("Neema")
@ rudisha
Humaliza kazi na kurudisha jibu kwa aliyeiita. Kazi isiyo na `rudisha` hurudisha Hakuna.
Unaweza kurudisha vitu kadhaa kwa kuvitenganisha kwa koma.
---
unda eneo_la_mstatili(urefu_wake, upana):
    rudisha urefu_wake * upana

andika(eneo_la_mstatili(4, 5))
@ lamda
Hutengeneza kazi ndogo isiyo na jina, ya usemi mmoja tu. Huandikwa `lamda hoja: usemi`.
Hufaa pale unapohitaji kazi fupi mara moja, kama ufunguo wa kupanga.
---
mara_mbili = lamda x: x * 2
andika(mara_mbili(7))
majina = ["Zawadi", "Ali", "Mwanaidi"]
andika(panga(majina, ufunguo=lamda jina: urefu(jina)))
@ zalisha
Hutumika ndani ya kazi kuifanya kizalishi: kazi inayotoa thamani moja moja badala ya
zote kwa pamoja. Kila `zalisha` hutoa thamani kisha kazi husimama hadi thamani
inayofuata iombwe. Hufaa kwa mfululizo mrefu bila kujaza kumbukumbu.
`zalisha kutoka` hutoa kila kitu cha mkusanyiko mwingine.
---
unda hesabu_hadi(mwisho):
    i = 1
    wakati i <= mwisho:
        zalisha i
        i = i + 1

kwa namba_moja katika hesabu_hadi(3):
    andika(namba_moja)
@ darasa
Hutengeneza darasa: kiolezo cha kuunda vitu vyenye sifa (data) na njia (kazi) zake.
Kazi ya `__anzisha__` huitwa kila kitu kipya kinapoundwa. `binafsi` ni kitu chenyewe.
Darasa linaweza kurithi darasa jingine kwa kuliandika ndani ya mabano.
---
darasa Mnyama:
    unda __anzisha__(binafsi, jina):
        binafsi.jina = jina

    unda lia(binafsi):
        andika(binafsi.jina, "analia")

darasa Paka(Mnyama):
    unda lia(binafsi):
        andika(binafsi.jina, "anasema nyau")

Paka("Simba mdogo").lia()
@ leta
Huleta moduli (faili au maktaba yenye kazi zilizo tayari) ili uitumie kwenye programu.
Baada ya kuleta, tumia `moduli.jina`. Pia huleta faili zako nyingine za `.sw`.
---
leta hisabati
andika(hisabati.kipeuo(49))
@ kutoka
Huleta majina machache tu kutoka kwenye moduli, ili uyatumie bila kutaja jina la moduli.
Huandikwa `kutoka moduli leta jina`. Pia hutumika kama `rusha ... kutoka kosa` na
`zalisha kutoka mkusanyiko`.
---
kutoka hisabati leta kipeuo, pai
andika(kipeuo(81))
andika(pai)
@ iwe
Hukipa kitu jina jingine. Hutumika na `leta` (jina fupi la moduli), na `tumia`
(jina la kitu kilichofunguliwa) na na `shika` (jina la kosa lililoshikwa).
---
leta hisabati iwe h
andika(h.sakafu(7.9))
jaribu:
    namba("abc")
shika KosaLaThamani iwe kosa:
    andika("Kosa:", kosa)
@ jaribu
Huanzisha sehemu ya msimbo inayoweza kuleta kosa. Kosa likitokea ndani yake, programu
haisimami; badala yake huenda kwenye sehemu ya `shika` inayolingana.
---
jaribu:
    jibu = 10 / 0
shika KosaLaKugawaKwaSifuri:
    andika("Huwezi kugawa kwa sifuri")
@ shika
Hushika kosa lililotokea ndani ya `jaribu` na kuendesha mistari yake badala ya kusimamisha
programu. Taja aina ya kosa unalotaka kulishika; `iwe` hukupa kosa lenyewe. Unaweza
kuwa na `shika` kadhaa, au kushika aina kadhaa kwa `shika (KosaA, KosaB)`.
---
jaribu:
    orodha_yangu = [1, 2, 3]
    andika(orodha_yangu[10])
shika KosaLaFaharasa iwe kosa:
    andika("Nafasi hiyo haipo:", kosa)
shika Kosa:
    andika("Kosa jingine")
@ hatimaye
Sehemu ya `jaribu` inayoendeshwa kila mara mwishoni, kosa litokee au lisitokee.
Hufaa kwa kazi za kumalizia, kama kufunga faili au muunganisho.
---
jaribu:
    andika("Naanza kazi")
hatimaye:
    andika("Nimemaliza, kosa liwepo au lisiwepo")
@ rusha
Huleta kosa kwa makusudi, ili kumjulisha anayetumia msimbo wako kwamba jambo si sahihi.
Huandikwa `rusha AinaYaKosa("ujumbe")`. `rusha` peke yake ndani ya `shika` hulirusha
tena kosa lililoshikwa.
---
unda weka_umri(umri):
    kama umri < 0:
        rusha KosaLaThamani("umri hauwezi kuwa chini ya sifuri")
    rudisha umri

jaribu:
    weka_umri(-5)
shika KosaLaThamani iwe kosa:
    andika(kosa)
@ thibitisha
Hukagua kwamba sharti ni kweli. Likiwa si kweli, programu husimama kwa
KosaLaUthibitisho pamoja na ujumbe ulioutoa. Hutumika kujihakikishia kwamba msimbo
unafanya unavyotarajia.
---
jumla_ya_bei = 2000 + 500
thibitisha jumla_ya_bei == 2500, "hesabu ya bei si sahihi"
andika("Hesabu iko sawa")
@ tumia
Hutumia kitu kinachohitaji kufunguliwa na kufungwa (kama faili), kisha hukifunga chenyewe
mistari yake ikiisha, hata kosa likitokea. Huandikwa `tumia kitu iwe jina:`.
---
tumia fungua("salamu.txt", "andika") iwe faili:
    faili.andika("Habari za leo\n")
tumia fungua("salamu.txt") iwe faili:
    andika(faili.soma())
@ futa
Hufuta kigeu, kipengele cha orodha au ufunguo wa kamusi. Baada ya kufutwa, jina hilo
halipo tena.
---
bei = {"embe": 500, "ndizi": 200}
futa bei["ndizi"]
andika(bei)
@ ni
Huuliza kama majina mawili yanaelekeza kwenye kitu kilekile hasa (si vitu viwili
vinavyofanana tu). Hutumika zaidi na Hakuna: `x ni Hakuna`. Kinyume chake ni `si ni`.
Kulinganisha thamani tumia `==`.
---
a = [1, 2]
b = a
c = [1, 2]
andika(a ni b)
andika(a ni c)
andika(a == c)
@ kiulimwengu
Hutangaza ndani ya kazi kwamba jina fulani ni kigeu cha programu nzima (kilicho nje ya
kazi zote), ili kazi iweze kukibadilisha badala ya kutengeneza kigeu kipya cha ndani.
---
wageni = 0

unda pokea_mgeni():
    kiulimwengu wageni
    wageni = wageni + 1

pokea_mgeni()
pokea_mgeni()
andika(wageni)
@ ya_nje
Hutangaza ndani ya kazi iliyo ndani ya kazi nyingine kwamba jina fulani ni kigeu cha
kazi ya nje, ili kazi ya ndani iweze kukibadilisha.
---
unda tengeneza_kihesabu():
    idadi = 0

    unda ongeza():
        ya_nje idadi
        idadi = idadi + 1
        rudisha idadi

    rudisha ongeza

hesabu = tengeneza_kihesabu()
hesabu()
andika(hesabu())
@ linganisha
Hulinganisha thamani moja na maumbo kadhaa, moja baada ya jingine, na kuendesha sehemu
ya `ikiwa` ya kwanza inayolingana. Ni njia safi ya kuandika maamuzi mengi juu ya kitu kimoja.
---
amri = "anza"
linganisha amri:
    ikiwa "anza":
        andika("Tunaanza")
    ikiwa "simama":
        andika("Tunasimama")
    ikiwa _:
        andika("Sielewi amri hiyo")
@ ikiwa
Tawi moja ndani ya `linganisha`: hutaja umbo ambalo thamani inalinganishwa nalo.
`ikiwa _:` hulingana na chochote, na huwekwa mwisho. Unaweza kuongeza sharti kwa `kama`.
---
alama = 75
linganisha alama:
    ikiwa 100:
        andika("Kamili")
    ikiwa x kama x >= 50:
        andika("Amefaulu")
    ikiwa _:
        andika("Hajafaulu")
@ sambamba
Pamoja na `unda`, huunda kazi ya sambamba: kazi inayoweza kusimama ikisubiri jambo (kama jibu la
mtandao) na kuziachia kazi nyingine ziendelee. Hutumika pia kama `sambamba kwa` na
`sambamba tumia`. Ni kwa programu za juu zinazofanya mambo mengi kwa wakati mmoja.
---
sambamba unda pakua(anwani):
    rudisha "maudhui ya " + anwani

andika(aina(pakua).__jina__)
@ subiri
Ndani ya kazi ya sambamba, husubiri kazi nyingine ya sambamba imalize na kupokea jibu
lake, huku kazi nyingine zikiendelea.
---
sambamba unda pakua(anwani):
    rudisha "maudhui ya " + anwani

sambamba unda kuu():
    maudhui = subiri pakua("mfano.tz")
    andika(maudhui)

andika(aina(kuu).__jina__)
''')

# ------------------------------------------------------------------ vijengwa
VIJENGWA = vifungu(r'''
@ andika
Huonyesha vitu kwenye skrini, kisha huenda mstari mpya. Vitu kadhaa hutenganishwa kwa
nafasi. `kitenganishi=` hubadilisha kinachowekwa kati ya vitu, `mwisho=` hubadilisha
kinachowekwa mwishoni, na `faili=` huandika kwenye faili badala ya skrini.
---
andika("Habari, dunia!")
andika("Jumla:", 2 + 3)
andika("a", "b", "c", kitenganishi="-")
andika("Bila mstari mpya", mwisho=" ")
andika("...naendelea")
@ ingiza
Humwonyesha mtumiaji swali, husubiri aandike jibu na kubonyeza Enter, kisha hurudisha
alichoandika kama maandishi. Kupata namba, geuza kwa `namba()` au `desimali()`.
---
jina = ingiza("Jina lako ni nani? ")
andika("Karibu,", jina)
@ urefu
Hurudisha idadi ya vitu vilivyomo: herufi za maandishi, vipengele vya orodha, funguo za
kamusi, na kadhalika.
---
andika(urefu("Tanzania"))
andika(urefu([10, 20, 30]))
@ masafa
Hutoa mfululizo wa namba kamili. `masafa(5)` ni 0 hadi 4. `masafa(2, 6)` ni 2 hadi 5.
`masafa(0, 10, 2)` huruka kwa hatua ya 2. Namba ya mwisho haimo. Hutumika zaidi na `kwa`.
---
kwa i katika masafa(1, 4):
    andika(i)
andika(orodha(masafa(0, 10, 2)))
@ namba
Aina ya namba kamili (zisizo na desimali), na pia kazi ya kugeuza kitu kuwa namba kamili.
Maandishi kama "25" huwa 25; desimali hukatwa sehemu ya desimali. `msingi=` husoma
maandishi ya msingi mwingine.
---
andika(namba("25") + 5)
andika(namba(7.9))
andika(namba("101", msingi=2))
@ desimali
Aina ya namba zenye nukta ya desimali, na pia kazi ya kugeuza kitu kuwa namba ya desimali.
---
andika(desimali("3.5") * 2)
andika(desimali(4))
@ maandishi
Aina ya maandishi (herufi zilizo ndani ya alama za nukuu), na pia kazi ya kugeuza kitu
chochote kuwa maandishi.
---
umri = 30
andika("Nina miaka " + maandishi(umri))
@ buli
Aina ya thamani za ukweli (Kweli na Uongo), na pia kazi ya kugeuza kitu kuwa Kweli au
Uongo. Sifuri, maandishi matupu, mikusanyiko mitupu na Hakuna huwa Uongo; vingine vyote
huwa Kweli.
---
andika(buli(0), buli(7))
andika(buli(""), buli("neno"))
@ orodha
Aina ya orodha: mkusanyiko wenye mpangilio unaoweza kubadilishwa, huandikwa kwa mabano ya
mraba `[ ]`. Kama kazi, hugeuza mkusanyiko wowote kuwa orodha.
---
matunda = ["embe", "ndizi"]
matunda.ongeza("papai")
andika(matunda)
andika(orodha("abc"))
@ kamusi
Aina ya kamusi: mkusanyiko wa jozi za ufunguo na thamani, huandikwa kwa mabano ya msokoto
`{ufunguo: thamani}`. Unapata thamani kwa kutaja ufunguo wake.
---
bei = {"embe": 500, "ndizi": 200}
andika(bei["embe"])
bei["papai"] = 1000
andika(kamusi(a=1, b=2))
@ kifungu
Aina ya kifungu: mkusanyiko wenye mpangilio usioweza kubadilishwa baada ya kuundwa,
huandikwa kwa mabano ya kawaida `( )`. Hufaa kwa data isiyobadilika, kama viwianishi.
---
mahali = (6.8, 39.3)
andika(mahali[0])
andika(kifungu([1, 2, 3]))
@ seti
Aina ya seti: mkusanyiko usio na mpangilio na usioruhusu kitu kujirudia. Hufaa kuondoa
marudio na kuuliza haraka kama kitu kimo.
---
namba_zangu = seti([1, 2, 2, 3, 3, 3])
andika(namba_zangu)
andika(2 katika namba_zangu)
@ seti_ganda
Seti isiyoweza kubadilishwa baada ya kuundwa. Kwa sababu hiyo inaweza kuwa ufunguo wa
kamusi au kipengele cha seti nyingine.
---
rangi = seti_ganda(["nyekundu", "kijani"])
andika("kijani" katika rangi)
@ aina
Hurudisha aina ya kitu: je, ni namba, maandishi, orodha, au darasa gani.
---
andika(aina(42))
andika(aina("neno"))
andika(aina([1, 2]))
@ ni_aina
Huuliza kama kitu ni cha aina fulani (au cha mojawapo ya aina kadhaa). Hurudisha Kweli au Uongo.
---
andika(ni_aina(5, namba))
andika(ni_aina("tano", (namba, desimali)))
@ ni_darasa_dogo
Huuliza kama darasa moja linarithi kutoka darasa jingine. Hurudisha Kweli au Uongo.
---
andika(ni_darasa_dogo(KosaLaThamani, Kosa))
@ jumla
Hujumlisha namba zote zilizomo kwenye mkusanyiko. `mwanzo=` ni namba ya kuanzia.
---
andika(jumla([10, 20, 30]))
andika(jumla([1, 2], mwanzo=100))
@ kubwa_zaidi
Hurudisha kitu kikubwa kuliko vyote kwenye mkusanyiko, au kati ya hoja ulizotoa.
`ufunguo=` ni kazi ya kuamua kipimo cha ukubwa.
---
andika(kubwa_zaidi([4, 9, 2]))
andika(kubwa_zaidi("embe", "papai", "fenesi", ufunguo=urefu))
@ ndogo_zaidi
Hurudisha kitu kidogo kuliko vyote kwenye mkusanyiko, au kati ya hoja ulizotoa.
`ufunguo=` ni kazi ya kuamua kipimo cha udogo.
---
andika(ndogo_zaidi([4, 9, 2]))
@ thamani_kamili
Hurudisha ukubwa wa namba bila alama yake: namba hasi huwa chanya.
---
andika(thamani_kamili(-12))
@ kadiria
Hukadiria namba hadi namba kamili iliyo karibu, au hadi idadi ya tarakimu za desimali
uliyotaja. Namba iliyo katikati kabisa (kama 2.5) huenda kwenye namba shufwa iliyo karibu.
---
andika(kadiria(3.7))
andika(kadiria(3.14159, 2))
@ kipeo
Hupandisha namba kwa kipeo: `kipeo(2, 3)` ni 2 mara 2 mara 2. Hoja ya tatu, ikitolewa,
hutoa baki la jibu likigawanywa kwa namba hiyo. Ni sawa na alama `**`.
---
andika(kipeo(2, 3))
andika(kipeo(2, 10, 1000))
@ gawa_baki
Hugawa namba mbili na kurudisha kifungu cha majibu mawili: mara ngapi inaingia, na baki.
---
andika(gawa_baki(17, 5))
@ panga
Hurudisha orodha mpya iliyopangwa kutoka ndogo hadi kubwa (au kialfabeti), bila
kubadilisha mkusanyiko wa awali. `kinyume=Kweli` hupanga kutoka kubwa hadi ndogo;
`ufunguo=` ni kazi ya kuamua kigezo cha kupanga.
---
andika(panga([3, 1, 2]))
andika(panga(["Zawadi", "Ali"], kinyume=Kweli))
andika(panga(["papai", "embe"], ufunguo=urefu))
@ geuza
Hutoa vitu vya mkusanyiko kuanzia cha mwisho hadi cha kwanza. Tumia `orodha()` kuviona vyote.
---
andika(orodha(geuza([1, 2, 3])))
@ tia_namba
Hupitia mkusanyiko huku ikikipa kila kitu namba yake ya nafasi. Hutoa jozi za
(namba, kitu). `mwanzo=` huchagua namba ya kwanza (kawaida ni 0).
---
kwa nafasi, tunda katika tia_namba(["embe", "ndizi"], mwanzo=1):
    andika(nafasi, tunda)
@ unganisha
Huunganisha mikusanyiko miwili au zaidi kipengele kwa kipengele: cha kwanza na cha kwanza,
cha pili na cha pili. Husimama mkusanyiko mfupi zaidi unapoisha.
---
majina = ["Asha", "Juma"]
umri = [25, 31]
kwa jina, miaka katika unganisha(majina, umri):
    andika(jina, miaka)
@ ramani
Hutumia kazi moja kwa kila kitu cha mkusanyiko na kutoa majibu yake moja moja.
---
andika(orodha(ramani(maandishi, [1, 2, 3])))
andika(orodha(ramani(lamda x: x * x, [1, 2, 3])))
@ chuja
Hubakiza vitu vile tu ambavyo kazi uliyotoa inavirudishia Kweli.
---
andika(orodha(chuja(lamda x: x > 10, [4, 15, 8, 22])))
@ vyote
Hurudisha Kweli iwapo kila kitu kwenye mkusanyiko ni kweli (au mkusanyiko ni mtupu).
---
alama = [70, 85, 90]
andika(vyote(a >= 50 kwa a katika alama))
@ chochote
Hurudisha Kweli iwapo angalau kitu kimoja kwenye mkusanyiko ni kweli.
---
alama = [30, 45, 90]
andika(chochote(a >= 80 kwa a katika alama))
@ fungua
Hufungua faili na kurudisha kitu cha faili cha kusoma au kuandika. Hali ni "soma"
(kawaida), "andika" (huanza upya na kufuta yaliyokuwepo), "ongeza" (huandika mwishoni)
au "unda" (hushindwa faili likiwepo). Tumia pamoja na `tumia` ili faili lifungwe lenyewe.
---
tumia fungua("orodha.txt", "andika") iwe faili:
    faili.andika("maziwa\nmkate\n")
tumia fungua("orodha.txt") iwe faili:
    kwa mstari katika faili:
        andika(mstari.nyoa())
@ msaada
Huonyesha maelezo ya kitu kwa Kiswahili: neno la lugha, kijengwa, kosa, moduli au aina,
pamoja na sifa na njia zake. Andika jina la neno la lugha ndani ya alama za nukuu.
---
msaada(urefu)
msaada("kwa")
@ orodhesha
Hurudisha orodha ya majina ya sifa na njia za kitu. Bila hoja, hurudisha majina yaliyopo
kwenye programu yako kwa sasa.
---
andika(orodhesha([])[:3])
@ wakilisha
Hurudisha maandishi yanayoonyesha kitu jinsi kinavyoandikwa kwenye msimbo; kwa mfano
maandishi huonekana pamoja na alama zake za nukuu. Hufaa wakati wa kutafuta makosa.
---
andika(wakilisha("neno"))
andika(wakilisha([1, "a"]))
@ umbiza
Hugeuza thamani kuwa maandishi kwa umbo ulilotaja, kama idadi ya desimali au mikato ya maelfu.
---
andika(umbiza(3.14159, ".2f"))
andika(umbiza(1500000, ","))
@ herufi
Hurudisha herufi yenye namba fulani ya Unicode. Kinyume chake ni `namba_ya_herufi`.
---
andika(herufi(65))
@ namba_ya_herufi
Hurudisha namba ya Unicode ya herufi moja. Kinyume chake ni `herufi`.
---
andika(namba_ya_herufi("A"))
@ binari
Hurudisha maandishi ya namba kamili katika msingi wa 2 (sifuri na moja), yakianza na 0b.
---
andika(binari(10))
@ okta
Hurudisha maandishi ya namba kamili katika msingi wa 8, yakianza na 0o.
---
andika(okta(64))
@ heksa
Hurudisha maandishi ya namba kamili katika msingi wa 16, yakianza na 0x.
---
andika(heksa(255))
@ kwa_ascii
Kama `wakilisha`, lakini herufi zisizo za ASCII (kama zenye lafudhi) huandikwa kwa misimbo yake.
---
andika(kwa_ascii("café"))
@ baiti
Aina ya mfululizo wa baiti usiobadilika: data ghafi kama inavyohifadhiwa au kutumwa
mtandaoni, si maandishi. Maandishi hugeuzwa kuwa baiti kwa njia ya `simba`.
---
data = "Habari".simba()
andika(data)
andika(baiti([72, 105]))
@ safu_baiti
Kama `baiti`, lakini inaweza kubadilishwa baada ya kuundwa.
---
data = safu_baiti(b"abc")
data[0] = 65
andika(data)
@ mwonekano_wa_kumbukumbu
Hukuruhusu kusoma na kubadilisha baiti za kitu kingine moja kwa moja bila kuzinakili.
Ni kwa kazi za juu za data kubwa.
---
mwonekano = mwonekano_wa_kumbukumbu(b"abc")
andika(mwonekano[0])
@ changamano
Aina ya namba changamano: namba zenye sehemu halisi na sehemu dhahania. Hutumika katika
hisabati ya juu na uhandisi.
---
z = changamano(3, 4)
andika(z.sehemu_halisi, z.sehemu_dhahania)
andika(thamani_kamili(z))
@ kipande
Hueleza sehemu ya mfululizo: mwanzo, mwisho na hatua. Ni sawa na maandishi ya `[mwanzo:mwisho:hatua]`.
---
tatu_za_kwanza = kipande(0, 3)
andika([10, 20, 30, 40, 50][tatu_za_kwanza])
@ rudia
Hurudisha kirudio cha mkusanyiko: kitu kinachotoa vipengele kimoja kimoja kila
unapokiomba kwa `kifuatacho`.
---
kirudio = rudia(["a", "b"])
andika(kifuatacho(kirudio))
andika(kifuatacho(kirudio))
@ kifuatacho
Hurudisha kitu kinachofuata kutoka kwenye kirudio. Vitu vikiisha, hutoa thamani ya pili
uliyotoa, au huleta kosa la MwishoWaRudio.
---
kirudio = rudia([1])
andika(kifuatacho(kirudio))
andika(kifuatacho(kirudio, "vimeisha"))
@ kitu
Darasa la msingi kabisa ambalo madarasa yote hurithi kutoka kwake. `kitu()` huunda kitu
kitupu kisicho na sifa, kinachofaa kama alama ya kipekee.
---
alama = kitu()
andika(ni_aina(alama, kitu))
@ mzazi
Ndani ya njia ya darasa, hukupa darasa mzazi ili uite njia yake. Hutumika zaidi kuita
`__anzisha__` ya mzazi kabla ya kuongeza mambo ya darasa lako.
---
darasa Mtu:
    unda __anzisha__(binafsi, jina):
        binafsi.jina = jina

darasa Mwanafunzi(Mtu):
    unda __anzisha__(binafsi, jina, shule):
        mzazi().__anzisha__(jina)
        binafsi.shule = shule

m = Mwanafunzi("Neema", "Azania")
andika(m.jina, m.shule)
@ sifa
Kipambo kinachogeuza njia ya darasa kuwa sifa: unaisoma bila mabano, lakini thamani yake
hukokotolewa kila unapoisoma.
---
darasa Mstatili:
    unda __anzisha__(binafsi, urefu_wake, upana):
        binafsi.urefu_wake = urefu_wake
        binafsi.upana = upana

    @sifa
    unda eneo(binafsi):
        rudisha binafsi.urefu_wake * binafsi.upana

andika(Mstatili(4, 5).eneo)
@ njia_tuli
Kipambo kinachofanya njia ya darasa isipokee `binafsi`: ni kazi ya kawaida iliyowekwa
ndani ya darasa kwa mpangilio tu.
---
darasa Hesabu:
    @njia_tuli
    unda mara_mbili(x):
        rudisha x * 2

andika(Hesabu.mara_mbili(8))
@ njia_ya_darasa
Kipambo kinachofanya njia ipokee darasa lenyewe (si kitu kimoja) kama hoja ya kwanza.
Hutumika zaidi kutengeneza njia mbadala za kuunda vitu.
---
darasa Mtu:
    unda __anzisha__(binafsi, jina):
        binafsi.jina = jina

    @njia_ya_darasa
    unda mgeni(darasa_lenyewe):
        rudisha darasa_lenyewe("Mgeni")

andika(Mtu.mgeni().jina)
@ pata_sifa
Hurudisha sifa ya kitu kwa kutaja jina lake kama maandishi. Hoja ya tatu ni thamani ya
kurudisha sifa isipokuwepo.
---
andika(pata_sifa("neno", "herufi_kubwa")())
andika(pata_sifa(5, "haipo", "sina"))
@ weka_sifa
Huweka sifa ya kitu kwa kutaja jina lake kama maandishi.
---
darasa Gari:
    pita

gari = Gari()
weka_sifa(gari, "rangi", "nyekundu")
andika(gari.rangi)
@ ina_sifa
Huuliza kama kitu kina sifa yenye jina fulani. Hurudisha Kweli au Uongo.
---
andika(ina_sifa([], "ongeza"))
andika(ina_sifa([], "ruka"))
@ futa_sifa
Hufuta sifa ya kitu kwa kutaja jina lake kama maandishi.
---
darasa Gari:
    pita

gari = Gari()
gari.rangi = "bluu"
futa_sifa(gari, "rangi")
andika(ina_sifa(gari, "rangi"))
@ inaitika
Huuliza kama kitu kinaweza kuitwa kwa mabano, kama kazi au darasa.
---
andika(inaitika(urefu), inaitika(5))
@ kitambulisho
Hurudisha namba ya kipekee ya kitu kwa muda wote kinapoishi kwenye kumbukumbu. Vitu
viwili tofauti vilivyo hai havina namba moja.
---
a = [1]
b = a
andika(kitambulisho(a) == kitambulisho(b))
@ heshi
Hurudisha namba inayowakilisha thamani ya kitu, inayotumiwa na kamusi na seti kukipata
haraka. Vitu vinavyobadilika, kama orodha, havina heshi.
---
andika(heshi("neno") == heshi("neno"))
@ vigeu
Hurudisha kamusi ya sifa za kitu na thamani zake. Bila hoja, ni sawa na `za_ndani()`.
---
darasa Mtu:
    unda __anzisha__(binafsi):
        binafsi.jina = "Asha"

andika(vigeu(Mtu()))
@ za_kiulimwengu
Hurudisha kamusi ya majina yote ya programu nzima (yaliyo nje ya kazi) na thamani zake.
---
bei = 500
andika(za_kiulimwengu()["bei"])
@ za_ndani
Hurudisha kamusi ya majina yaliyopo mahali ulipo sasa (kwa mfano ndani ya kazi) na thamani zake.
---
unda onyesha_vigeu():
    a = 1
    rudisha za_ndani()

andika(onyesha_vigeu())
@ tathmini
Hukokotoa usemi wa Chatu ulioandikwa kama maandishi na kurudisha jibu lake. Usiutumie
kwa maandishi kutoka kwa watu usiowaamini.
---
andika(tathmini("2 + 3 * 4"))
@ tekeleza
Huendesha msimbo wa Chatu ulioandikwa kama maandishi. Usiutumie kwa maandishi kutoka kwa
watu usiowaamini.
---
tekeleza('andika("Naendeshwa kutoka kwenye maandishi")')
@ andaa
Hutayarisha msimbo wa Chatu ulio kama maandishi ili uendeshwe baadaye kwa `tekeleza` au
`tathmini`. Hufaa msimbo uleule unapoendeshwa mara nyingi.
---
msimbo = andaa("3 * 7", "<mfano>", "eval")
andika(tathmini(msimbo))
@ kituo
Husimamisha programu mahali hapo na kufungua kitafuta-makosa, ili uchunguze thamani za
vigeu hatua kwa hatua.
---
# haiendeshwi
kituo()
@ toka
Humaliza programu papo hapo. Kwenye dirisha la maingiliano, hulifunga.
---
# haiendeshwi
toka()
@ ondoka
Sawa na `toka`: humaliza programu au kufunga dirisha la maingiliano.
---
# haiendeshwi
ondoka()
@ hakimiliki
Huonyesha taarifa ya hakimiliki ya lugha.
@ shukrani
Huonyesha shukrani kwa waliochangia lugha.
@ leseni
Huonyesha leseni ya lugha: masharti ya kuitumia na kuisambaza.
@ rudia_sambamba
Kama `rudia`, lakini kwa mikusanyiko ya sambamba: hurudisha kirudio cha sambamba.
@ kifuatacho_sambamba
Kama `kifuatacho`, lakini kwa kirudio cha sambamba; hutumika pamoja na `subiri`.
@ Kadhalika
Thamani maalum inayoandikwa pia kama `...`. Humaanisha "na kadhalika" au "sehemu hii
itajazwa baadaye". Baadhi ya maktaba za data huitumia kuchagua vipimo vyote.
---
unda nitaijaza_baadaye():
    ...

andika(Kadhalika)
@ Haijatekelezwa
Thamani maalum ambayo njia za ulinganisho na hesabu za darasa hurudisha kusema
"sijui kufanya hivi na aina hii", ili lugha ijaribu njia nyingine.
---
darasa Fedha:
    unda __anzisha__(binafsi, kiasi):
        binafsi.kiasi = kiasi

    unda __sawa__(binafsi, nyingine):
        kama si ni_aina(nyingine, Fedha):
            rudisha Haijatekelezwa
        rudisha binafsi.kiasi == nyingine.kiasi

andika(Fedha(5) == Fedha(5))
''')

# -------------------------------------------------------------------- makosa
MAKOSA = vifungu(r'''
@ Kosa
Mzazi wa makosa yote ya kawaida. Ukiandika `shika Kosa:` unashika karibu kosa lolote
linaloweza kutokea kwenye programu. Makosa yako mwenyewe yarithi kutoka hapa.
---
darasa KosaLaSalio(Kosa):
    pita

jaribu:
    rusha KosaLaSalio("salio halitoshi")
shika Kosa iwe kosa:
    andika("Limeshikwa:", kosa)
@ KosaLaMsingi
Mzazi wa makosa yote kabisa, yakiwemo yale ya kusimamisha programu (KutokaKwaMfumo na
KatizoLaKibodi). Kwa kawaida usilishike hili; shika `Kosa` badala yake.
@ KosaLaJina
Umetumia jina ambalo halijafafanuliwa. Mara nyingi ni kosa la tahajia, au kigeu
kimetumika kabla ya kupewa thamani, au umesahau alama za nukuu kwenye maandishi.
Kagua tahajia ya jina na uhakikishe limepewa thamani kabla ya kutumika.
---
jaribu:
    andika(jna)
shika KosaLaJina iwe kosa:
    andika(kosa)
@ KosaLaAina
Umetumia kitu cha aina isiyofaa kwa kitendo hicho: kwa mfano kujumlisha maandishi na
namba, au kuita kitu kisicho kazi. Geuza aina kwanza kwa `namba()` au `maandishi()`,
au kagua kwamba umetoa hoja sahihi.
---
jaribu:
    andika("Umri: " + 25)
shika KosaLaAina iwe kosa:
    andika(kosa)
andika("Umri: " + maandishi(25))
@ KosaLaThamani
Aina ya kitu ni sahihi lakini thamani yake haifai: kwa mfano `namba("abc")`. Kagua
thamani kabla ya kuitumia, au shika kosa hili unaposoma majibu ya mtumiaji.
---
jaribu:
    namba("kumi")
shika KosaLaThamani:
    andika("Tafadhali andika namba kwa tarakimu")
@ KosaLaFaharasa
Umeomba nafasi ambayo haipo kwenye orodha, kifungu au maandishi. Nafasi huanzia 0, kwa
hiyo orodha ya vitu vitatu ina nafasi 0, 1 na 2 tu. Kagua `urefu()` kabla ya kuomba.
---
matunda = ["embe", "ndizi"]
jaribu:
    andika(matunda[2])
shika KosaLaFaharasa:
    andika("Kuna matunda", urefu(matunda), "tu")
@ KosaLaUfunguo
Umeomba ufunguo ambao haumo kwenye kamusi. Tumia `kamusi.pata(ufunguo)` kupata Hakuna
badala ya kosa, au uliza kwanza kwa `ufunguo katika kamusi`.
---
bei = {"embe": 500}
jaribu:
    andika(bei["papai"])
shika KosaLaUfunguo:
    andika("Papai halipo; bei ya kawaida ni", bei.pata("papai", 0))
@ KosaLaSifa
Umeomba sifa au njia ambayo kitu hicho hakina. Mara nyingi ni kosa la tahajia, au kigeu
kina aina tofauti na unayodhani (kwa mfano ni Hakuna). Tumia `msaada(kitu)` kuona sifa zake.
---
jaribu:
    "neno".ongeza("x")
shika KosaLaSifa iwe kosa:
    andika(kosa)
@ KosaLaKugawaKwaSifuri
Umegawa namba kwa sifuri, jambo lisilowezekana kihisabati. Kagua kwamba kigawanyo si
sifuri kabla ya kugawa.
---
watu = 0
jaribu:
    andika(1000 / watu)
shika KosaLaKugawaKwaSifuri:
    andika("Hakuna watu wa kugawia")
@ KosaLaSintaksia
Msimbo haujaandikwa kwa kufuata kanuni za lugha, kwa hiyo hauwezi kuendeshwa kabisa:
kwa mfano umesahau nukta-pacha `:` mwishoni mwa `kama`, mabano hayajafungwa, au alama
za nukuu hazijafungwa. Angalia mstari uliotajwa na ule ulio juu yake.
---
jaribu:
    tekeleza("kama 5 > 3\n    andika(1)")
shika KosaLaSintaksia iwe kosa:
    andika("Kosa la sintaksia limeshikwa")
@ KosaLaNafasi
Mistari haijasogezwa ndani ipasavyo. Mistari iliyo chini ya `kama`, `kwa`, `wakati`,
`unda` au `darasa` lazima isogezwe ndani kwa nafasi sawa (kawaida nafasi nne).
---
jaribu:
    tekeleza("kama Kweli:\nandika(1)")
shika KosaLaNafasi:
    andika("Mstari wa pili ulipaswa kusogezwa ndani")
@ KosaLaTabo
Umechanganya tabo na nafasi katika kusogeza mistari ndani. Tumia nafasi tu (nne kwa
kila ngazi) katika faili zima.
@ KosaLaFailiHalipo
Faili au saraka uliyotaja haipo. Kagua tahajia ya jina na mahali faili lilipo, au unda
faili kwanza.
---
jaribu:
    fungua("halipo.txt")
shika KosaLaFailiHalipo:
    andika("Faili hilo halipo")
@ KosaLaFailiLipo
Umejaribu kuunda faili au saraka ambayo tayari ipo, kwa mfano kwa hali ya "unda".
Chagua jina jingine au tumia hali ya "andika" kama unataka kuliandika upya.
@ KosaLaRuhusa
Huna ruhusa ya kusoma, kuandika au kufuta faili au saraka hiyo. Kagua ruhusa zake au
chagua mahali pengine.
@ KosaLaNiSaraka
Umejaribu kufungua saraka kana kwamba ni faili. Taja faili lililo ndani ya saraka hiyo.
@ KosaLaSiSaraka
Umetumia faili mahali panapohitaji saraka, kwa mfano kuorodhesha vilivyomo ndani yake.
@ KosaLaMfumo
Mzazi wa makosa yanayotoka kwenye mfumo wa kompyuta: faili, saraka, mtandao na ruhusa.
Ukilishika hili unashika pia KosaLaFailiHalipo, KosaLaRuhusa na ndugu zake.
---
jaribu:
    fungua("halipo.txt")
shika KosaLaMfumo:
    andika("Tatizo la faili au mfumo")
@ KosaLaKuleta
Kuleta moduli au jina kumeshindikana: jina uliloomba halimo kwenye moduli hiyo, au
moduli ina kosa ndani yake. Kagua tahajia ya jina unaloleta.
---
jaribu:
    kutoka hisabati leta halipo
shika KosaLaKuleta:
    andika("Jina hilo halimo kwenye hisabati")
@ KosaLaModuliHaipo
Moduli uliyotaka kuleta haipatikani. Kagua tahajia ya jina lake, hakikisha faili lake
la `.sw` liko kwenye saraka ileile, au sakinisha maktaba hiyo kwanza.
---
jaribu:
    leta moduli_isiyopo
shika KosaLaModuliHaipo:
    andika("Moduli hiyo haipo")
@ KosaLaUthibitisho
Sharti la `thibitisha` halikuwa kweli. Maana yake msimbo haufanyi ulivyotarajia; soma
ujumbe wa kosa na ukague thamani zilizohusika.
---
jaribu:
    thibitisha 2 + 2 == 5, "hesabu si sahihi"
shika KosaLaUthibitisho iwe kosa:
    andika(kosa)
@ KosaLaHaijatekelezwa
Njia hii bado haijaandikwa. Madarasa mama huirusha kwenye njia ambazo madarasa
yanayorithi yanatakiwa kuziandika wenyewe.
---
darasa Umbo:
    unda eneo(binafsi):
        rusha KosaLaHaijatekelezwa("kila umbo liandike eneo lake")

jaribu:
    Umbo().eneo()
shika KosaLaHaijatekelezwa iwe kosa:
    andika(kosa)
@ KosaLaKujirudia
Kazi imejiita yenyewe mara nyingi mno bila kufika mwisho. Hakikisha kazi inayojiita ina
sharti la kusimama, na kila wito unalikaribia sharti hilo.
---
unda shuka(n):
    rudisha shuka(n + 1)

jaribu:
    shuka(1)
shika KosaLaKujirudia:
    andika("Kazi ilijiita bila kikomo")
@ KosaLaKigeuHakijawekwa
Ndani ya kazi, umetumia kigeu cha ndani kabla ya kukipa thamani. Mara nyingi hutokea
unapobadilisha kigeu cha nje ndani ya kazi bila kutangaza `kiulimwengu` au `ya_nje`.
---
idadi = 0

unda ongeza():
    idadi = idadi + 1

jaribu:
    ongeza()
shika KosaLaKigeuHakijawekwa:
    andika("Tangaza: kiulimwengu idadi")
@ KosaLaUtekelezaji
Kosa lililotokea wakati programu inaendeshwa ambalo halimo katika makundi mengine.
Soma ujumbe wake kujua kilichotokea.
@ KosaLaHesabu
Mzazi wa makosa ya hesabu: KosaLaKugawaKwaSifuri, KosaLaKufurika na KosaLaDesimali.
@ KosaLaKufurika
Jibu la hesabu ni kubwa mno kuweza kuhifadhiwa kama namba ya desimali.
---
jaribu:
    andika(10.0 ** 1000)
shika KosaLaKufurika:
    andika("Namba ni kubwa mno")
@ KosaLaDesimali
Kosa la hesabu za namba za desimali. Hutokea kwa nadra sana.
@ KosaLaUtafutaji
Mzazi wa KosaLaFaharasa na KosaLaUfunguo: kitu ulichotafuta kwenye mkusanyiko hakimo.
---
jaribu:
    [1, 2][5]
shika KosaLaUtafutaji:
    andika("Hakimo")
@ KosaLaMwishoWaFaili
`ingiza()` imefika mwisho wa maingizo bila kupata chochote cha kusoma, kwa mfano
mtumiaji amefunga maingizo.
@ KosaLaKumbukumbu
Kumbukumbu ya kompyuta imeisha. Programu inajaribu kuhifadhi data nyingi mno kwa pamoja;
ichakate kidogo kidogo.
@ KosaLaMudaKwisha
Kitendo kimechukua muda mrefu kuliko uliowekwa, kwa mfano kusubiri jibu la mtandao.
Jaribu tena au ongeza muda wa kusubiri.
@ KosaLaMuunganisho
Mzazi wa makosa ya muunganisho wa mtandao. Kagua kwamba mtandao upo na anwani ni sahihi.
@ KosaLaMuunganishoKukataliwa
Kompyuta ya upande wa pili imekataa muunganisho. Mara nyingi huduma haijawashwa au
namba ya mlango si sahihi.
@ KosaLaMuunganishoKusitishwa
Muunganisho umesitishwa na upande wako kabla ya kazi kukamilika.
@ KosaLaMuunganishoKuanzaUpya
Upande wa pili umekata muunganisho ghafla. Jaribu kuunganisha tena.
@ KosaLaBombaLililovunjika
Umejaribu kuandika kwenye muunganisho ambao upande wa pili umeshaufunga.
@ KosaLaKuzuiwa
Kitendo kingelazimika kusubiri, lakini kitu hicho kimewekwa kisisubiri.
@ KosaLaKukatizwa
Wito wa mfumo umekatizwa na ishara kutoka nje kabla ya kukamilika.
@ KosaLaMchakatoMtoto
Kitendo juu ya programu nyingine iliyoanzishwa na programu yako kimeshindikana.
@ KosaLaMchakatoHaupo
Programu (mchakato) uliyoitaja haipo au imeshamalizika.
@ KosaLaHifadhiYaMuda
Kitendo juu ya hifadhi ya muda ya baiti hakikuwezekana, kwa mfano kubadilisha ukubwa
wake wakati bado inatumika.
@ KosaLaRejeo
Umetumia rejeo dhaifu la kitu ambacho kimeshaondolewa kwenye kumbukumbu.
@ KosaLaNdaniYaMfumo
Kosa la ndani la injini ya lugha yenyewe, si la programu yako. Likitokea, toa taarifa
kwa watengenezaji wa Chatu.
@ KosaLaKufungaChatu
Kitendo kimejaribiwa wakati injini ya lugha inajifunga, kwa hiyo hakikuwezekana.
@ KosaLaUnicode
Mzazi wa makosa ya kusimba na kusimbua maandishi ya Unicode.
@ KosaLaKusimbuaUnicode
Baiti hazikuweza kugeuzwa kuwa maandishi kwa usimbaji uliotajwa. Mara nyingi faili
limehifadhiwa kwa usimbaji tofauti; taja `usimbaji=` sahihi unapolifungua.
---
jaribu:
    b"\xff".simbua("utf-8")
shika KosaLaKusimbuaUnicode:
    andika("Baiti hizi si za UTF-8")
@ KosaLaKusimbaUnicode
Maandishi hayakuweza kugeuzwa kuwa baiti kwa usimbaji uliotajwa, kwa sababu yana herufi
ambazo usimbaji huo hauna.
---
jaribu:
    "café".simba("ascii")
shika KosaLaKusimbaUnicode:
    andika("ASCII haina herufi é")
@ KosaLaKutafsiriUnicode
Kosa la Unicode lililotokea wakati wa kubadilisha herufi kwa jedwali la tafsiri.
@ KundiLaMakosa
Hubeba makosa kadhaa yaliyotokea kwa pamoja, kwa mfano kutoka kazi nyingi za sambamba.
Hushikwa kwa `shika*`.
---
jaribu:
    rusha KundiLaMakosa("mengi", [KosaLaThamani("a"), KosaLaAina("b")])
shika* KosaLaThamani iwe kundi:
    andika("Makosa ya thamani:", urefu(kundi.makosa))
shika* KosaLaAina:
    andika("Kuna kosa la aina pia")
@ KundiLaMakosaYaMsingi
Kama KundiLaMakosa, lakini linaweza kubeba pia makosa ya msingi kama KatizoLaKibodi.
@ MwishoWaRudio
Kirudio hakina kitu kingine cha kutoa. Kitanzi cha `kwa` hulishika lenyewe; utaliona tu
ukitumia `kifuatacho()` moja kwa moja.
---
kirudio = rudia([])
jaribu:
    kifuatacho(kirudio)
shika MwishoWaRudio:
    andika("Vitu vimeisha")
@ MwishoWaRudioSambamba
Kama MwishoWaRudio, lakini kwa kirudio cha sambamba.
@ KufungwaKwaKizalishi
Hurushwa ndani ya kizalishi kinapofungwa kabla ya kumaliza, ili kipate nafasi ya kusafisha.
@ KatizoLaKibodi
Mtumiaji amebonyeza Ctrl+C kusimamisha programu. Unaweza kulishika ili kuaga vizuri au
kuhifadhi kazi kabla ya kutoka.
@ KutokaKwaMfumo
Hurushwa na `toka()` kumaliza programu. Si kosa halisi; kwa kawaida halishikwi.
@ Onyo
Mzazi wa maonyo yote. Onyo si kosa: programu huendelea, lakini unajulishwa jambo
linalostahili kuangaliwa.
@ OnyoLaMtumiaji
Onyo la kawaida linalotolewa na msimbo wa mtumiaji mwenyewe.
@ OnyoLaKuachwa
Kipengele unachotumia kimepitwa na wakati na kitaondolewa katika toleo lijalo. Tumia
kipengele kipya kilichopendekezwa.
@ OnyoLaKuachwaBaadaye
Kipengele unachotumia kitaanza kuhesabiwa kuwa kimepitwa na wakati siku zijazo.
@ OnyoLaBaadaye
Tabia ya kipengele hiki itabadilika katika toleo lijalo.
@ OnyoLaSintaksia
Msimbo umeandikwa kwa namna yenye shaka ingawa unakubalika, kwa mfano `ni` ikilinganisha na namba.
@ OnyoLaUtekelezaji
Tabia yenye shaka imeonekana wakati programu inaendeshwa.
@ OnyoLaRasilimali
Rasilimali, kama faili, haikufungwa ipasavyo. Tumia `tumia` ili ifungwe yenyewe.
@ OnyoLaKuleta
Jambo lenye shaka limeonekana wakati wa kuleta moduli.
@ OnyoLaUnicode
Jambo lenye shaka kuhusu maandishi ya Unicode.
@ OnyoLaBaiti
Jambo lenye shaka kuhusu baiti, kwa mfano kulinganisha baiti na maandishi.
@ OnyoLaUsimbaji
Faili limefunguliwa bila kutaja usimbaji mahali ambapo ungepaswa kutajwa.
''')
