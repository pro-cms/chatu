"""Kamusi za maktaba ya kawaida ya Python: moduli ambazo wanaoanza hutumia zaidi.

Jina la Kiswahili ndilo linaloonekana kwa mtumiaji. Majina ambayo hayamo humu
hayaonyeshwi na `msaada()` wala `orodhesha()`.
"""

from .zana import m

MODULI = m("""
hisabati=math nasibu=random muda=time tarehe=datetime json=json csv=csv
mfumo=os mfumo.njia=os.path njia=pathlib mafaili=shutil mfumo_wa_chatu=sys
ruwaza=re herufi=string mikusanyiko=collections marudio=itertools
zana_za_kazi=functools takwimu=statistics desimali_kamili=decimal sehemu=fractions
nakala=copy teuzi=enum madarasa_ya_data=dataclasses mtandao=urllib.request
changanua_anwani=urllib.parse tafuta_faili=glob siri=secrets heshi=hashlib
kitambulisho=uuid faili_za_muda=tempfile zipu=zipfile kivinjari=webbrowser
kunja_maandishi=textwrap jukwaa=platform nywila=getpass base64=base64
vipengele=chatu.maktaba.vipengele
""")

# Moduli za Chatu zenyewe zinazoongeza majina kwenye moduli ya Python.
ZIADA = {
    "datetime": ("chatu.maktaba.tarehe",
                 ["jina_la_siku", "jina_la_mwezi", "SIKU_ZA_WIKI", "MIEZI"]),
}

MAJINA = {}
MADARASA = {}
HOJA = {}

# ---------------------------------------------------------------- hisabati
MAJINA["math"] = m("""
pai=pi e=e tau=tau isiyo_na_mwisho=inf si_namba=nan
kipeuo=sqrt kipeuo_kamili=isqrt kipeuo_cha_tatu=cbrt sakafu=floor dari=ceil kata=trunc
kipeo=pow kipeo_cha_e=exp kipeo_cha_2=exp2 kipeo_cha_e_toa_1=expm1
thamani_kamili=fabs faktoria=factorial kigawanyo_kikubwa=gcd kigawe_kidogo=lcm
sini=sin kosini=cos tanjenti=tan sini_kinyume=asin kosini_kinyume=acos
tanjenti_kinyume=atan tanjenti_kinyume_2=atan2 sini_haipa=sinh kosini_haipa=cosh
tanjenti_haipa=tanh sini_haipa_kinyume=asinh kosini_haipa_kinyume=acosh
tanjenti_haipa_kinyume=atanh
logi=log logi2=log2 logi10=log10 logi_ya_1_jumlisha=log1p
kuwa_nyuzi=degrees kuwa_radiani=radians ni_si_namba=isnan haina_mwisho=isinf ina_mwisho=isfinite
zinakaribiana=isclose kiegama=hypot umbali=dist zidisho=prod jumla_sahihi=fsum
jumla_ya_zidisho=sumprod michanganyiko=comb mipangilio=perm nakili_alama=copysign
baki_ya_karibu=remainder baki_ya_desimali=fmod tenga_sehemu=modf tenga_kipeo=frexp
unga_kipeo=ldexp zidisha_jumlisha=fma? gama=gamma logi_ya_gama=lgamma
kazi_ya_kosa=erf kazi_ya_kosa_kamilishi=erfc inayofuata=nextafter hatua_ndogo=ulp
""")
HOJA["math.*"] = m("mwanzo=start uvumilivu=rel_tol uvumilivu_kamili=abs_tol hatua=steps")

# ------------------------------------------------------------------ nasibu
_NASIBU = m("""
nasibu=random namba_nasibu=randint masafa_nasibu=randrange desimali_nasibu=uniform
chagua=choice chagua_kadhaa=choices changanya=shuffle sampuli=sample mbegu=seed
biti_nasibu=getrandbits baiti_nasibu=randbytes pata_hali=getstate weka_hali=setstate
gauss=gauss usambazaji_wa_kawaida=normalvariate pembetatu=triangular
""")
MAJINA["random"] = {**_NASIBU, "Nasibu": "Random", "NasibuYaMfumo": "SystemRandom"}
MADARASA["random.Random"] = _NASIBU
HOJA["random.Random.choices"] = m("uzito=weights uzito_limbikizi=cum_weights idadi=k")
HOJA["random.Random.sample"] = m("idadi=k hesabu=counts")

# -------------------------------------------------------------------- muda
MAJINA["time"] = m("""
sasa=time sasa_nano=time_ns lala=sleep kipima_muda=perf_counter
saa_isiyorudi_nyuma=monotonic muda_wa_mchakato=process_time
muda_wa_hapa=localtime muda_wa_dunia=gmtime kuwa_sekunde=mktime
umbiza_muda=strftime soma_muda=strptime muda_kwa_maandishi=ctime
tofauti_ya_kanda=timezone majina_ya_kanda=tzname
""")
MADARASA["time.struct_time"] = m("""
mwaka=tm_year mwezi=tm_mon siku=tm_mday saa=tm_hour dakika=tm_min sekunde=tm_sec
siku_ya_wiki=tm_wday siku_ya_mwaka=tm_yday
""")

# ------------------------------------------------------------------ tarehe
MAJINA["datetime"] = m("""
Tarehe=date TareheNaSaa=datetime Saa=time Kipindi=timedelta Kanda=timezone
TaarifaZaKanda=tzinfo UTC=UTC MWAKA_WA_CHINI=MINYEAR MWAKA_WA_JUU=MAXYEAR
""")
_TAREHE = m("""
mwaka=year mwezi=month siku=day leo=today siku_ya_wiki=weekday
siku_ya_wiki_iso=isoweekday umbo_la_iso=isoformat kutoka_iso=fromisoformat
umbiza=strftime badilisha=replace kwa_maandishi=ctime kifungu_cha_muda=timetuple
namba_ya_siku=toordinal kutoka_namba_ya_siku=fromordinal kutoka_muhuri=fromtimestamp
kalenda_ya_iso=isocalendar kutoka_kalenda_ya_iso=fromisocalendar
ndogo_zaidi=min kubwa_zaidi=max usahihi=resolution
""")
_SAA = m("""
saa=hour dakika=minute sekunde=second maikrosekunde=microsecond kanda=tzinfo
tofauti_na_utc=utcoffset jina_la_kanda=tzname saa_za_kiangazi=dst mkunjo=fold
umbo_la_iso=isoformat kutoka_iso=fromisoformat umbiza=strftime badilisha=replace
ndogo_zaidi=min kubwa_zaidi=max usahihi=resolution
""")
MADARASA["datetime.date"] = _TAREHE
MADARASA["datetime.time"] = _SAA
MADARASA["datetime.datetime"] = {**_SAA, **m("""
sasa=now tarehe_tu=date saa_tu=time saa_na_kanda=timetz muhuri_wa_muda=timestamp
unganisha=combine soma_umbo=strptime kwa_kanda=astimezone
""")}
MADARASA["datetime.timedelta"] = m("""
siku=days sekunde=seconds maikrosekunde=microseconds jumla_ya_sekunde=total_seconds
ndogo_zaidi=min kubwa_zaidi=max usahihi=resolution
""")
MADARASA["datetime.tzinfo"] = m(
    "tofauti_na_utc=utcoffset jina_la_kanda=tzname saa_za_kiangazi=dst kutoka_utc=fromutc")
MADARASA["datetime.timezone"] = m("utc=utc ndogo_zaidi=min kubwa_zaidi=max")
HOJA["datetime.*"] = m("""
mwaka=year mwezi=month siku=day saa=hour dakika=minute sekunde=second
maikrosekunde=microsecond kanda=tzinfo eneo_la_kanda=tz mkunjo=fold
wiki=weeks milisekunde=milliseconds kitenganishi=sep usahihi=timespec
""")
HOJA["datetime.timedelta"] = m("""
siku=days saa=hours dakika=minutes sekunde=seconds wiki=weeks
milisekunde=milliseconds maikrosekunde=microseconds
""")

# -------------------------------------------------------------------- json
MAJINA["json"] = m("""
hifadhi=dump kuwa_maandishi=dumps pakia=load soma_maandishi=loads
KosaLaJSON=JSONDecodeError
""")
MADARASA["json.decoder.JSONDecodeError"] = m(
    "ujumbe=msg? maandishi=doc? nafasi=pos? mstari=lineno? safu=colno?")
HOJA["json.*"] = m("""
nafasi=indent ascii_tu=ensure_ascii panga_funguo=sort_keys chaguo_msingi=default
vitenganishi=separators ruka_funguo=skipkeys kigeuzi_cha_kitu=object_hook
soma_desimali=parse_float soma_namba=parse_int
""")

# --------------------------------------------------------------------- csv
MAJINA["csv"] = m("""
kisomaji=reader kiandishi=writer KisomajiKamusi=DictReader KiandishiKamusi=DictWriter
KosaLaCSV=Error NUKUU_ZOTE=QUOTE_ALL NUKUU_CHACHE=QUOTE_MINIMAL
NUKUU_ZISIZO_NAMBA=QUOTE_NONNUMERIC BILA_NUKUU=QUOTE_NONE
""")
MADARASA["_csv.reader"] = m("namba_ya_mstari=line_num?")
MADARASA["_csv.writer"] = m("andika_mstari=writerow? andika_mistari=writerows?")
MADARASA["csv.DictReader"] = m("majina_ya_safu=fieldnames namba_ya_mstari=line_num?")
MADARASA["csv.DictWriter"] = m(
    "andika_vichwa=writeheader andika_mstari=writerow andika_mistari=writerows "
    "majina_ya_safu=fieldnames?")
HOJA["csv.* _csv.*"] = m("""
kitenganishi=delimiter alama_ya_nukuu=quotechar majina_ya_safu=fieldnames
nukuu=quoting mwisho_wa_mstari=lineterminator
""")

# ------------------------------------------------------------------- mfumo
MAJINA["os"] = m("""
njia=path jina=name mazingira=environ kitenganishi=sep mwisho_wa_mstari=linesep
saraka_ya_sasa=getcwd badili_saraka=chdir orodhesha_saraka=listdir kagua_saraka=scandir
unda_saraka=mkdir unda_saraka_zote=makedirs ondoa=remove ondoa_saraka=rmdir
ondoa_saraka_zote=removedirs badili_jina=rename badilisha=replace tembea=walk
taarifa=stat badili_ruhusa=chmod inaruhusiwa=access unda_kiungo=symlink
pata_mazingira=getenv amri=system namba_ya_mchakato=getpid mtumiaji=getlogin
idadi_ya_vichakataji=cpu_count baiti_nasibu=urandom ukubwa_wa_dirisha=get_terminal_size
taarifa_za_mfumo=uname? ua_mchakato=kill
""")
MADARASA["os.stat_result"] = m("""
ukubwa=st_size ruhusa=st_mode muda_wa_kubadilishwa=st_mtime muda_wa_kuundwa=st_ctime
muda_wa_kufikiwa=st_atime
""")
MADARASA["posix.DirEntry nt.DirEntry"] = m(
    "jina=name njia=path ni_faili=is_file ni_saraka=is_dir ni_kiungo=is_symlink taarifa=stat")
MADARASA["os.terminal_size"] = m("safu=columns mistari=lines")
HOJA["os.* posix.* nt.*"] = m("""
ikiwepo_sawa=exist_ok ruhusa=mode juu_kwanza=topdown fuata_viungo=followlinks
chaguo_msingi=default
""")
MAJINA["posixpath ntpath os.path"] = m("""
unga=join ipo=exists ni_faili=isfile ni_saraka=isdir ni_kiungo=islink ni_kamili=isabs
jina_la_faili=basename jina_la_saraka=dirname njia_kamili=abspath njia_halisi=realpath
njia_kutoka=relpath gawa=split gawa_kiendelezi=splitext ukubwa=getsize
muda_wa_kubadilishwa=getmtime muda_wa_kuundwa=getctime muda_wa_kufikiwa=getatime
panua_nyumbani=expanduser panua_vigeu=expandvars sawazisha=normpath
ni_faili_ileile=samefile njia_ya_pamoja=commonpath kitenganishi=sep
""")
HOJA["posixpath.* ntpath.* genericpath.*"] = m("mwanzo=start")

# -------------------------------------------------------------------- njia
MAJINA["pathlib"] = m("Njia=Path NjiaYaJina=PurePath")
_NJIA_TUPU = m("""
jina=name shina=stem kiendelezi=suffix viendelezi=suffixes mzazi=parent wazazi=parents
sehemu=parts mzizi=root kiendeshi=drive nanga=anchor ni_kamili=is_absolute
iko_ndani_ya=is_relative_to husiana_na=relative_to unga=joinpath na_jina=with_name
na_shina=with_stem na_kiendelezi=with_suffix inalingana=match
inalingana_yote=full_match? kwa_posix=as_posix kwa_anwani=as_uri
""")
_NJIA = {**_NJIA_TUPU, **m("""
ipo=exists ni_faili=is_file ni_saraka=is_dir ni_kiungo=is_symlink
unda_saraka=mkdir ondoa_saraka=rmdir ondoa=unlink badili_jina=rename
badilisha=replace gusa=touch soma_maandishi=read_text andika_maandishi=write_text
soma_baiti=read_bytes andika_baiti=write_bytes fungua=open
orodhesha=iterdir tafuta=glob tafuta_kwa_kina=rglob tembea=walk
njia_halisi=resolve njia_kamili=absolute taarifa=stat badili_ruhusa=chmod
mmiliki=owner kikundi=group nyumbani=home saraka_ya_sasa=cwd
panua_nyumbani=expanduser ni_faili_ileile=samefile unda_kiungo=symlink_to
soma_kiungo=readlink nakili=copy? nakili_ndani_ya=copy_into? hamisha=move?
hamisha_ndani_ya=move_into?
""")}
MADARASA["pathlib.PurePath pathlib._local.PurePath"] = _NJIA_TUPU
MADARASA["pathlib.Path pathlib._local.Path"] = _NJIA
HOJA["pathlib.* pathlib._local.* pathlib._abc.*"] = m("""
na_wazazi=parents ikiwepo_sawa=exist_ok isipokuwepo_sawa=missing_ok ruhusa=mode
usimbaji=encoding makosa=errors mstari_mpya=newline juu_kwanza=top_down
fuata_viungo=follow_symlinks
""")

# ----------------------------------------------------------------- mafaili
MAJINA["shutil"] = m("""
nakili=copy nakili_na_taarifa=copy2 nakili_faili=copyfile nakili_saraka=copytree
hamisha=move ondoa_saraka=rmtree nafasi_ya_diski=disk_usage tafuta_programu=which
unda_kifurushi=make_archive fungua_kifurushi=unpack_archive
ukubwa_wa_dirisha=get_terminal_size
""")
MADARASA["shutil.usage"] = m("jumla=total iliyotumika=used iliyobaki=free")
HOJA["shutil.*"] = m("puuza_makosa=ignore_errors saraka_zikiwepo_sawa=dirs_exist_ok")

# ---------------------------------------------------------- mfumo_wa_chatu
MAJINA["sys"] = m("""
hoja=argv njia=path toleo=version taarifa_za_toleo=version_info jukwaa=platform
ingizo=stdin tokeo=stdout tokeo_la_makosa=stderr moduli=modules
ukubwa_wa_juu=maxsize ukubwa_wa=getsizeof programu=executable
kikomo_cha_kujiita=getrecursionlimit weka_kikomo_cha_kujiita=setrecursionlimit
taarifa_za_kosa=exc_info usimbaji_msingi=getdefaultencoding
""")
MADARASA["sys.version_info"] = m("kuu=major ndogo=minor ndogo_zaidi=micro")

# ------------------------------------------------------------------ ruwaza
_RUWAZA = m("""
tafuta=search linganisha_mwanzo=match linganisha_yote=fullmatch tafuta_zote=findall
rudia_zote=finditer badilisha=sub badilisha_na_hesabu=subn gawa=split
""")
MAJINA["re"] = {**_RUWAZA, **m("""
andaa=compile kinga_alama=escape safisha=purge Ruwaza=Pattern Linganisho=Match
KosaLaRuwaza=error PUUZA_HERUFI_KUBWA=IGNORECASE MISTARI_MINGI=MULTILINE
NUKTA_YOTE=DOTALL YENYE_MAELEZO=VERBOSE ASCII=ASCII
""")}
MADARASA["re.Pattern"] = {**_RUWAZA, **m(
    "ruwaza=pattern bendera=flags idadi_ya_makundi=groups faharasa_ya_makundi=groupindex")}
MADARASA["re.Match"] = m("""
kundi=group makundi=groups kamusi_ya_makundi=groupdict mwanzo=start mwisho=end
masafa=span maandishi=string ruwaza=re panua=expand jina_la_kundi_la_mwisho=lastgroup
faharasa_ya_mwisho=lastindex
""")
HOJA["re.*"] = m("bendera=flags idadi=count idadi_ya_juu=maxsplit chaguo_msingi=default")

# ------------------------------------------------------------------ herufi
MAJINA["string"] = m("""
herufi_za_ascii=ascii_letters herufi_ndogo=ascii_lowercase herufi_kubwa=ascii_uppercase
tarakimu=digits alama=punctuation nafasi=whitespace tarakimu_za_heksa=hexdigits
tarakimu_za_okta=octdigits zinazochapika=printable
herufi_kubwa_kila_neno=capwords Kiolezo=Template
""")
MADARASA["string.Template"] = m("jaza=substitute jaza_salama=safe_substitute kiolezo=template?")

# ------------------------------------------------------------- mikusanyiko
MAJINA["collections"] = m("""
Kihesabu=Counter KamusiYenyeMsingi=defaultdict KamusiYenyeMpangilio=OrderedDict
Foleni=deque kifungu_chenye_majina=namedtuple KamusiZilizounganishwa=ChainMap
""")
MADARASA["collections.Counter"] = m(
    "za_kawaida_zaidi=most_common vitu_vyote=elements punguza=subtract jumla=total")
MADARASA["collections.defaultdict"] = m("kiwanda_cha_msingi=default_factory")
MADARASA["collections.OrderedDict"] = m("hamisha_mwishoni=move_to_end")
MADARASA["collections.deque"] = m("""
ongeza=append ongeza_kushoto=appendleft chomoa=pop chomoa_kushoto=popleft
panua=extend panua_kushoto=extendleft zungusha=rotate urefu_wa_juu=maxlen
safisha=clear nakili=copy hesabu=count faharasa=index chomeka=insert ondoa=remove
pindua=reverse
""")
MADARASA["collections.ChainMap"] = m("""
kamusi_zote=maps? mtoto_mpya=new_child wazazi=parents pata=get vipengele=items
funguo=keys thamani=values chomoa=pop sasisha=update safisha=clear nakili=copy
""")
HOJA["collections.*"] = m("urefu_wa_juu=maxlen mwishoni=last chaguo_msingi=defaults")

# ----------------------------------------------------------------- marudio
MAJINA["itertools"] = m("""
hesabu=count zungusha=cycle rudia=repeat unganisha=chain limbikiza=accumulate
michanganyiko=combinations michanganyiko_na_marudio=combinations_with_replacement
mipangilio=permutations zidisho=product unganisha_ndefu=zip_longest kata=islice
chukua_wakati=takewhile acha_wakati=dropwhile panga_kwa_makundi=groupby
tumia_kwa_vifungu=starmap chuja_uongo=filterfalse chuja_kwa_alama=compress
wawili_wawili=pairwise mafungu=batched nakili_marudio=tee
""")
MADARASA["itertools.chain"] = m("kutoka_marudio=from_iterable")
HOJA["itertools.*"] = m(
    "marudio=repeat kijazo=fillvalue ufunguo=key mwanzo=initial mara=times hatua=step")

# ----------------------------------------------------------- zana_za_kazi
MAJINA["functools"] = m("""
kunja_kwa_kazi=reduce sehemu_ya_kazi=partial akiba=lru_cache akiba_yote=cache iga_kazi=wraps
sifa_ya_akiba=cached_property mpangilio_kamili=total_ordering
linganisho_kuwa_ufunguo=cmp_to_key tuma_kwa_aina=singledispatch
""")
MADARASA["functools._lru_cache_wrapper"] = m(
    "taarifa_za_akiba=cache_info safisha_akiba=cache_clear")
MADARASA["functools.partial"] = m("kazi=func hoja=args hoja_zenye_majina=keywords")
HOJA["functools.*"] = m("ukubwa_wa_juu=maxsize")

# ----------------------------------------------------------------- takwimu
MAJINA["statistics"] = m("""
wastani=mean wastani_wa_desimali=fmean kati=median kati_ya_chini=median_low
kati_ya_juu=median_high inayojirudia=mode zinazojirudia=multimode
mkengeuko_sanifu=stdev mkengeuko_sanifu_wa_wote=pstdev achano=variance
achano_la_wote=pvariance wastani_wa_kijiometri=geometric_mean
wastani_wa_harmoniki=harmonic_mean kwantili=quantiles uhusiano=correlation
achano_shirikishi=covariance mstari_wa_mwelekeo=linear_regression
KosaLaTakwimu=StatisticsError
""")
MADARASA["statistics.LinearRegression"] = m("mteremko=slope kikatizo=intercept")
HOJA["statistics.*"] = m("idadi=n uzito=weights")

# --------------------------------------------------------- desimali_kamili
MAJINA["decimal"] = m("""
DesimaliKamili=Decimal pata_muktadha=getcontext weka_muktadha=setcontext
muktadha_wa_hapa=localcontext KADIRIA_NUSU_JUU=ROUND_HALF_UP
KADIRIA_NUSU_SHUFWA=ROUND_HALF_EVEN KADIRIA_NUSU_CHINI=ROUND_HALF_DOWN
KADIRIA_KUELEKEA_SIFURI=ROUND_DOWN KADIRIA_MBALI_NA_SIFURI=ROUND_UP KADIRIA_SAKAFU=ROUND_FLOOR
KADIRIA_DARI=ROUND_CEILING KosaLaOperesheni=InvalidOperation
KosaLaKugawaKwaSifuri=DivisionByZero
""")
MADARASA["decimal.Decimal"] = m("""
kadiria_kwa=quantize kipeuo=sqrt kuwa_namba_kamili=to_integral_value
kuwa_kifungu=as_tuple kama_uwiano=as_integer_ratio ni_sifuri=is_zero
ni_si_namba=is_nan ni_hasi=is_signed haina_mwisho=is_infinite sawazisha=normalize
thamani_kamili=copy_abs linganisha=compare kutoka_desimali=from_float
""")
MADARASA["decimal.Context"] = m("usahihi=prec ukadiriaji=rounding")
HOJA["decimal.*"] = m("usahihi=prec ukadiriaji=rounding")

# ------------------------------------------------------------------ sehemu
MAJINA["fractions"] = m("Sehemu=Fraction")
MADARASA["fractions.Fraction"] = m("""
kiasi=numerator asili=denominator punguza_asili=limit_denominator
kama_uwiano=as_integer_ratio ni_namba_kamili=is_integer
kutoka_desimali=from_float kutoka_desimali_kamili=from_decimal
""")
HOJA["fractions.*"] = m("asili_ya_juu=max_denominator")

# ------------------------------------------------------------------ nakala
MAJINA["copy"] = m("nakili=copy nakili_kwa_kina=deepcopy")

# ------------------------------------------------------------------- teuzi
MAJINA["enum"] = m("""
Teuzi=Enum TeuziNamba=IntEnum TeuziMaandishi=StrEnum Bendera=Flag
BenderaNamba=IntFlag otomatiki=auto za_kipekee=unique
""")
MADARASA["enum.Enum"] = m("jina=name? thamani=value?")

# -------------------------------------------------------- madarasa_ya_data
MAJINA["dataclasses"] = m("""
darasa_la_data=dataclass uga=field kuwa_kamusi=asdict kuwa_kifungu=astuple
badilisha=replace nyuga=fields ni_darasa_la_data=is_dataclass
""")
MADARASA["dataclasses.Field"] = m("jina=name aina=type chaguo_msingi=default")
HOJA["dataclasses.*"] = m("""
chaguo_msingi=default kiwanda_cha_msingi=default_factory ganda=frozen
mpangilio=order kwa_majina_tu=kw_only
""")

# ----------------------------------------------------------------- mtandao
MAJINA["urllib.request"] = m(
    "fungua_anwani=urlopen Ombi=Request pakua=urlretrieve KosaLaHTTP=HTTPError "
    "KosaLaAnwani=URLError")
MADARASA["http.client.HTTPResponse"] = m(
    "hali=status? sababu=reason? vichwa=headers? anwani=url? pata_kichwa=getheader")
MADARASA["urllib.request.Request"] = m(
    "anwani=full_url data=data? vichwa=headers? mbinu=method? ongeza_kichwa=add_header")
MADARASA["urllib.error.URLError"] = m("sababu=reason?")
MADARASA["urllib.error.HTTPError"] = m("namba_ya_hali=code? sababu=reason vichwa=headers?")
MADARASA["email.message.Message"] = m("pata=get funguo=keys vipengele=items thamani=values")
HOJA["urllib.request.*"] = m("vichwa=headers mbinu=method muda_wa_kusubiri=timeout")

MAJINA["urllib.parse"] = m("""
changanua=urlparse simba_hoja=urlencode soma_hoja=parse_qs simba_anwani=quote
simbua_anwani=unquote unga=urljoin
""")
MADARASA["urllib.parse.ParseResult"] = m("""
itifaki=scheme mwenyeji_na_kituo=netloc njia=path hoja=query kipande=fragment
mwenyeji=hostname kituo=port
""")
HOJA["urllib.parse.*"] = m("salama=safe usimbaji=encoding")

# ------------------------------------------------------- moduli ndogo ndogo
MAJINA["glob"] = m("tafuta=glob rudia_tafuta=iglob kinga_alama=escape")
HOJA["glob.*"] = m("kwa_kina=recursive saraka_ya_mwanzo=root_dir")

MAJINA["secrets"] = m("""
tokeni_ya_heksa=token_hex tokeni_ya_anwani=token_urlsafe tokeni_ya_baiti=token_bytes
chagua=choice namba_chini_ya=randbelow linganisha_salama=compare_digest
""")

MAJINA["hashlib"] = m("""
sha256=sha256 sha512=sha512 sha1=sha1 md5=md5 mpya=new
zinazopatikana=algorithms_available
""")
MADARASA["_hashlib.HASH"] = m(
    "sasisha=update heshi_ya_heksa=hexdigest heshi_ya_baiti=digest jina=name nakili=copy")

MAJINA["uuid"] = m(
    "kitambulisho_nasibu=uuid4 kitambulisho_cha_muda=uuid1 Kitambulisho=UUID")
MADARASA["uuid.UUID"] = m("heksa=hex namba=int baiti=bytes toleo=version")

MAJINA["tempfile"] = m("""
SarakaYaMuda=TemporaryDirectory FailiYaMuda=TemporaryFile
FailiYaMudaYenyeJina=NamedTemporaryFile unda_saraka_ya_muda=mkdtemp
unda_faili_ya_muda=mkstemp saraka_ya_muda=gettempdir
""")
MADARASA["tempfile.TemporaryDirectory"] = m("jina=name? safisha=cleanup")
MADARASA["tempfile._TemporaryFileWrapper"] = m("""
jina=name? soma=read? andika=write? funga=close nenda=seek? soma_mstari=readline?
soma_mistari=readlines? andika_mistari=writelines? safisha=flush?
""")
HOJA["tempfile.*"] = m(
    "kiambishi_tamati=suffix kiambishi_awali=prefix saraka=dir ifutwe=delete")

MAJINA["zipfile"] = m("""
FailiYaZipu=ZipFile ni_zipu=is_zipfile KosaLaZipu=BadZipFile
ZIPU_ILIYOBANWA=ZIP_DEFLATED ZIPU_BILA_KUBANA=ZIP_STORED
""")
MADARASA["zipfile.ZipFile"] = m("""
majina=namelist taarifa_zote=infolist pata_taarifa=getinfo dondoa=extract
dondoa_zote=extractall andika=write andika_maandishi=writestr soma=read
fungua=open funga=close kagua=testzip andika_orodha=printdir
""")
MADARASA["zipfile.ZipInfo"] = m("""
jina_la_faili=filename? ukubwa=file_size? ukubwa_uliobanwa=compress_size?
tarehe_na_saa=date_time? ni_saraka=is_dir
""")
HOJA["zipfile.*"] = m("ubanaji=compression njia=path jina_ndani=arcname")

MAJINA["webbrowser"] = m(
    "fungua=open fungua_dirisha_jipya=open_new fungua_kichupo_kipya=open_new_tab")

MAJINA["textwrap"] = m("""
kunja=wrap jaza=fill fupisha=shorten ondoa_nafasi_za_mwanzo=dedent
ingiza_ndani=indent
""")
HOJA["textwrap.*"] = m("upana=width kishika_nafasi=placeholder kiambishi=prefix")

MAJINA["platform"] = m("""
mfumo=system mashine=machine jina_la_kompyuta=node toleo=release
kichakataji=processor jukwaa=platform toleo_la_injini=python_version
""")

MAJINA["getpass"] = m("ingiza_nywila=getpass mtumiaji=getuser")

MAJINA["base64"] = m("""
simba=b64encode simbua=b64decode simba_kwa_anwani=urlsafe_b64encode
simbua_kwa_anwani=urlsafe_b64decode
""")
