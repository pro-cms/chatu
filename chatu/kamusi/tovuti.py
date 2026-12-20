"""Kamusi ya Django: kutengeneza tovuti kwa Kiswahili.

Moduli huletwa kwa `kutoka tovuti leta miundo, fomu, ...`.
"""

from .zana import m

MODULI = m("""
tovuti=django tovuti.miundo=django.db.models tovuti.anwani=django.urls
tovuti.mkato=django.shortcuts tovuti.majibu=django.http tovuti.fomu=django.forms
tovuti.usimamizi=django.contrib.admin tovuti.mitazamo=django.views.generic
tovuti.watumiaji=django.contrib.auth
tovuti.watumiaji.miundo=django.contrib.auth.models
tovuti.watumiaji.fomu=django.contrib.auth.forms
tovuti.watumiaji.vipambo=django.contrib.auth.decorators
tovuti.watumiaji.mitazamo=django.contrib.auth.views
tovuti.ujumbe=django.contrib.messages tovuti.kurasa=django.core.paginator
tovuti.makosa=django.core.exceptions tovuti.saa=django.utils.timezone
tovuti.vipengele=chatu.maktaba.vipengele
""")

MAJINA = {}
MADARASA = {}
HOJA = {}
ZIADA = {}

# Sifa zinazokokotolewa na Chatu: "darasa" -> {sifa: "moduli:kazi"}.
SIFA_ZA_ZIADA = {
    "django.http.request.HttpRequest": {
        "imetumwa": "chatu.tovuti.nyongeza:imetumwa",
    },
}

# Majina ya moduli ya mtumiaji ambayo Django huyatafuta kwa jina la Kiingereza.
VIGEU_VYA_MODULI = m("""
mifumo_ya_anwani=urlpatterns jina_la_programu=app_name
mshughulikiaji_404=handler404 mshughulikiaji_500=handler500
""")

# Faili za programu: Django hutafuta jina la kulia, mtumiaji huandika la kushoto.
FAILI_ZA_PROGRAMU = m("miundo=models usimamizi=admin majaribio=tests")

# Viambishi vya kuchuja: Kitabu.vitu.chuja(jina__ina="chatu").
VIAMBISHI = m("""
ni_sawa=iexact ni_sawa_hasa=exact ina=icontains ina_hasa=contains
inaanza_na=istartswith inaanza_na_hasa=startswith inaishia_na=iendswith
inaishia_na_hasa=endswith kubwa_kuliko=gt kubwa_au_sawa=gte ndogo_kuliko=lt
ndogo_au_sawa=lte kati_ya=range ni_hakuna=isnull mojawapo=in ruwaza=regex
mwaka=year mwezi=month siku=day siku_ya_wiki=week_day saa=hour dakika=minute
sekunde=second tarehe=date ufunguo_mkuu=pk kitambulisho=id
""")

# ------------------------------------------------------------------ miundo
MAJINA["django.db.models"] = m("""
Muundo=Model Meneja=Manager
UgaWaMaandishi=CharField UgaWaMaandishiMarefu=TextField UgaWaNamba=IntegerField
UgaWaNambaChanya=PositiveIntegerField UgaWaNambaKubwa=BigIntegerField
UgaWaDesimali=FloatField UgaWaDesimaliKamili=DecimalField UgaWaBuli=BooleanField
UgaWaTarehe=DateField UgaWaTareheNaSaa=DateTimeField UgaWaSaa=TimeField
UgaWaKipindi=DurationField UgaWaBaruaPepe=EmailField UgaWaAnwani=URLField
UgaWaJinaFupi=SlugField UgaWaFaili=FileField UgaWaPicha=ImageField
UgaWaJSON=JSONField UgaWaUUID=UUIDField UgaWaKiotomatiki=AutoField
UgaMkubwaWaKiotomatiki=BigAutoField
UfunguoWaNje=ForeignKey UgaWaMmojaKwaMmoja=OneToOneField
UgaWaWengiKwaWengi=ManyToManyField
FUTA_ZOTE=CASCADE LINDA=PROTECT WEKA_HAKUNA=SET_NULL WEKA_MSINGI=SET_DEFAULT
USIFANYE_KITU=DO_NOTHING
Q=Q F=F Idadi=Count Jumla=Sum Wastani=Avg KubwaZaidi=Max NdogoZaidi=Min
Thamani=Value Faharasa=Index KizuiziChaKipekee=UniqueConstraint
ChaguoZaMaandishi=TextChoices ChaguoZaNamba=IntegerChoices
""")
HOJA["django.db.models.*"] = m("""
urefu_wa_juu=max_length hakuna_inaruhusiwa=null tupu_inaruhusiwa=blank
chaguo_msingi=default ya_kipekee=unique chaguo=choices
jina_la_kuonyesha=verbose_name maelezo_ya_msaada=help_text ikifutwa=on_delete
jina_la_kinyume=related_name sasa_ikiundwa=auto_now_add sasa_ikihifadhiwa=auto_now
tarakimu_za_juu=max_digits nafasi_za_desimali=decimal_places pakia_kwenye=upload_to
ufunguo_mkuu=primary_key inahaririwa=editable faharasa_ya_hifadhidata=db_index
vithibitishaji=validators kupitia=through tofauti=distinct kichujio=filter
nyuga=fields jina=name sharti=condition bapa=flat chaguo_msingi_za=defaults
nyuga_za_kusasisha=update_fields
""")
MADARASA["django.db.models.base.Model"] = m("""
hifadhi=save ondoa=delete kagua=clean kagua_kamili=full_clean
soma_upya=refresh_from_db ufunguo_mkuu=pk kitambulisho=id? vitu=objects?
Maelezo=Meta? KosaLaKutokuwepo=DoesNotExist? KosaLaVingi=MultipleObjectsReturned?
pata_anwani_kamili=get_absolute_url?
""")
MADARASA["django.db.models.base.Model.Meta"] = m("""
mpangilio=ordering jina_la_kuonyesha=verbose_name jina_la_wingi=verbose_name_plural
jina_la_jedwali=db_table ya_kipekee_pamoja=unique_together vizuizi=constraints
faharasa=indexes dhahania=abstract jina_la_programu=app_label
ya_karibuni_kwa=get_latest_by ruhusa=permissions
""")
_MASWALI = m("""
zote=all chuja=filter bila=exclude pata=get tengeneza=create pata_au_tengeneza=get_or_create
sasisha_au_tengeneza=update_or_create panga_kwa=order_by idadi=count ipo=exists
wa_kwanza=first wa_mwisho=last kama_kamusi=values kama_orodha=values_list
sasisha=update tofauti=distinct pindua=reverse bila_kitu=none jumlisha=aggregate
kokotoa=annotate leta_husiani=select_related
leta_husiani_mapema=prefetch_related unda_kwa_wingi=bulk_create
wa_karibuni=latest wa_zamani=earliest kwa_wingi=in_bulk nyuga_pekee=only
ahirisha=defer tarehe=dates muungano=union ina=contains
""")
MADARASA["django.db.models.query.QuerySet"] = {
    **_MASWALI, **m("ondoa=delete muundo=model? swali=query imepangwa=ordered")}
MADARASA["django.db.models.manager.BaseManager"] = {**_MASWALI, **m("muundo=model?")}
_HUSIANI = m("ongeza=add tenganisha=remove safisha=clear weka=set")
MADARASA[
    "django.db.models.fields.related_descriptors."
    "create_reverse_many_to_one_manager.<locals>.RelatedManager "
    "django.db.models.fields.related_descriptors."
    "create_forward_many_to_many_manager.<locals>.ManyRelatedManager"
] = _HUSIANI
MADARASA["django.db.models.enums.Choices"] = m("chaguo=choices? lebo=label? majina=names?")

# ------------------------------------------------------- majibu na maombi
MAJINA["django.http"] = m("""
Jibu=HttpResponse JibuLaJSON=JsonResponse JibuLaKuelekeza=HttpResponseRedirect
JibuHalipo=HttpResponseNotFound JibuLaMarufuku=HttpResponseForbidden
JibuLaOmbiBaya=HttpResponseBadRequest JibuLaFaili=FileResponse Kosa404=Http404
Ombi=HttpRequest
""")
MADARASA["django.http.request.HttpRequest"] = m("""
mbinu=method? PATA=GET? TUMA=POST? FAILI=FILES? VIDAKUZI=COOKIES? META=META?
mtumiaji=user? kikao=session? njia=path? vichwa=headers mwili=body
jenga_anwani_kamili=build_absolute_uri ni_salama=is_secure pata_mwenyeji=get_host
pata_njia_kamili=get_full_path
""")
MADARASA["django.utils.datastructures.MultiValueDict"] = m("pata_orodha=getlist")
MADARASA["django.http.response.HttpResponseBase"] = m("""
namba_ya_hali=status_code vichwa=headers? weka_kidakuzi=set_cookie
ondoa_kidakuzi=delete_cookie
""")
MADARASA["django.http.response.HttpResponse"] = m("maudhui=content andika=write")
HOJA["django.http.*"] = m("hali=status aina_ya_maudhui=content_type salama=safe")

MAJINA["django.shortcuts"] = m("""
onyesha=render elekeza=redirect pata_au_404=get_object_or_404
orodha_au_404=get_list_or_404
""")
HOJA["django.shortcuts.*"] = m("muktadha=context hali=status ya_kudumu=permanent")

# ------------------------------------------------------------------ anwani
MAJINA["django.urls"] = m("""
njia=path njia_ya_ruwaza=re_path jumuisha=include anwani_ya=reverse
anwani_ya_baadaye=reverse_lazy
""")
HOJA["django.urls.*"] = m(
    "jina=name nafasi_ya_majina=namespace hoja=args hoja_zenye_majina=kwargs")

# -------------------------------------------------------------------- fomu
MAJINA["django.forms"] = m("""
Fomu=Form FomuYaMuundo=ModelForm KosaLaUthibitisho=ValidationError
UgaWaMaandishi=CharField UgaWaNamba=IntegerField UgaWaDesimali=FloatField
UgaWaDesimaliKamili=DecimalField UgaWaBuli=BooleanField UgaWaTarehe=DateField
UgaWaTareheNaSaa=DateTimeField UgaWaSaa=TimeField UgaWaBaruaPepe=EmailField
UgaWaAnwani=URLField UgaWaChaguo=ChoiceField UgaWaChaguoNyingi=MultipleChoiceField
UgaWaFaili=FileField UgaWaPicha=ImageField UgaWaChaguoLaMuundo=ModelChoiceField
IngizoLaMaandishi=TextInput EneoLaMaandishi=Textarea IngizoLaNywila=PasswordInput
IngizoLaNamba=NumberInput IngizoLaBaruaPepe=EmailInput IngizoLaTarehe=DateInput
IngizoLililofichwa=HiddenInput Chagua=Select ChaguaNyingi=SelectMultiple
VitufeVyaChaguo=RadioSelect KisandukuChaTiki=CheckboxInput
VisandukuVyaTiki=CheckboxSelectMultiple IngizoLaFaili=FileInput
""")
MADARASA["django.forms.forms.BaseForm"] = m("""
ni_halali=is_valid data_safi=cleaned_data? makosa=errors kama_aya=as_p
kama_jedwali=as_table kama_orodha=as_ul kama_sehemu=as_div ongeza_kosa=add_error
kagua=clean imebadilika=has_changed nyuga=fields? data=data? mwanzo=initial?
""")
MADARASA["django.forms.models.BaseModelForm"] = m(
    "hifadhi=save kitu=instance? Maelezo=Meta?")
MADARASA["django.forms.models.BaseModelForm.Meta"] = m("""
muundo=model nyuga=fields bila=exclude lebo=labels vifaa=widgets
maandishi_ya_msaada=help_texts
""")
HOJA["django.forms.*"] = m("""
lebo=label inahitajika=required mwanzo=initial kifaa=widget
maandishi_ya_msaada=help_text urefu_wa_juu=max_length urefu_wa_chini=min_length
thamani_ya_juu=max_value thamani_ya_chini=min_value chaguo=choices kitu=instance
hifadhi_sasa=commit sifa=attrs seti_ya_maswali=queryset faili=files
""")

# --------------------------------------------------------------- usimamizi
MAJINA["django.contrib.admin"] = m("""
tovuti_ya_usimamizi=site sajili=register UsimamiziWaMuundo=ModelAdmin
JedwaliLaNdani=TabularInline RundoLaNdani=StackedInline onyesho=display
""")
MADARASA["django.contrib.admin.sites.AdminSite"] = m("""
sajili=register anwani=urls kichwa_cha_tovuti=site_header jina_la_tovuti=site_title
kichwa_cha_faharasa=index_title
""")
MADARASA["django.contrib.admin.options.BaseModelAdmin"] = m("""
nyuga=fields bila=exclude nyuga_za_kusoma_tu=readonly_fields mpangilio=ordering
nyuga_za_kujijaza=prepopulated_fields
""")
MADARASA["django.contrib.admin.options.ModelAdmin"] = m("""
orodha_ya_kuonyesha=list_display orodha_ya_vichujio=list_filter
nyuga_za_kutafuta=search_fields orodha_ya_kuhariri=list_editable
vitu_kwa_ukurasa=list_per_page vya_ndani=inlines ngazi_ya_tarehe=date_hierarchy
vitendo=actions
""")
MADARASA["django.contrib.admin.options.InlineModelAdmin"] = m("muundo=model ziada=extra")
HOJA["django.contrib.admin.*"] = m("maelezo=description mpangilio=ordering buli=boolean")

# ---------------------------------------------------------------- mitazamo
MAJINA["django.views.generic"] = m("""
Mtazamo=View MtazamoWaKiolezo=TemplateView MtazamoWaOrodha=ListView
MtazamoWaKitu=DetailView MtazamoWaKuunda=CreateView MtazamoWaKuhariri=UpdateView
MtazamoWaKuondoa=DeleteView MtazamoWaFomu=FormView MtazamoWaKuelekeza=RedirectView
""")
MADARASA["django.views.generic.base.View"] = m("""
kama_mtazamo=as_view pata=get? tuma=post? ombi=request? hoja=args?
hoja_zenye_majina=kwargs? muundo=model? jina_la_kiolezo=template_name?
jina_la_kitu=context_object_name? vitu_kwa_ukurasa=paginate_by?
seti_ya_maswali=queryset? nyuga=fields? anwani_ya_mafanikio=success_url?
darasa_la_fomu=form_class? mpangilio=ordering? muktadha_wa_ziada=extra_context?
kitu=object? orodha_ya_vitu=object_list? pata_seti_ya_maswali=get_queryset?
pata_muktadha=get_context_data? pata_kitu=get_object? fomu_halali=form_valid?
fomu_batili=form_invalid? pata_anwani_ya_mafanikio=get_success_url?
anwani=url? jina_la_anwani=pattern_name?
""")

# --------------------------------------------------------------- watumiaji
MAJINA["django.contrib.auth"] = m("""
ingia=login toka_nje=logout thibitisha_mtumiaji=authenticate
pata_muundo_wa_mtumiaji=get_user_model
""")
HOJA["django.contrib.auth.*"] = m("""
jina_la_mtumiaji=username nywila=password barua_pepe=email
anwani_ya_kuingia=login_url jina_la_kiolezo=template_name
ukurasa_unaofuata=next_page
""")
MAJINA["django.contrib.auth.models"] = m("Mtumiaji=User Kikundi=Group")
MAJINA["django.contrib.auth.forms"] = m(
    "FomuYaKujisajili=UserCreationForm FomuYaKuingia=AuthenticationForm")
MAJINA["django.contrib.auth.decorators"] = m("lazima_aingie=login_required")
MAJINA["django.contrib.auth.views"] = m(
    "MtazamoWaKuingia=LoginView MtazamoWaKutoka=LogoutView")
MADARASA["django.contrib.auth.base_user.AbstractBaseUser"] = m("""
ameingia=is_authenticated ni_mgeni=is_anonymous weka_nywila=set_password
kagua_nywila=check_password ingio_la_mwisho=last_login? nywila=password?
ni_hai=is_active
""")
MADARASA["django.contrib.auth.models.AbstractUser"] = m("""
jina_la_mtumiaji=username? barua_pepe=email? jina_la_kwanza=first_name?
jina_la_mwisho=last_name? ni_mfanyakazi=is_staff? tarehe_ya_kujiunga=date_joined?
pata_jina_kamili=get_full_name
""")
MADARASA["django.contrib.auth.models.PermissionsMixin"] = m(
    "ni_msimamizi_mkuu=is_superuser? ana_ruhusa=has_perm")
MADARASA["django.contrib.auth.models.AnonymousUser"] = m("""
ameingia=is_authenticated ni_mgeni=is_anonymous jina_la_mtumiaji=username
ni_mfanyakazi=is_staff ni_msimamizi_mkuu=is_superuser ni_hai=is_active
""")
MADARASA["django.contrib.auth.models.UserManager"] = m(
    "unda_mtumiaji=create_user unda_msimamizi_mkuu=create_superuser")

# ---------------------------------------------------------- moduli ndogo
MAJINA["django.contrib.messages"] = m(
    "mafanikio=success taarifa=info onyo=warning kosa=error")

MAJINA["django.core.paginator"] = m("Kurasa=Paginator")
MADARASA["django.core.paginator.Paginator"] = m("""
ukurasa=page pata_ukurasa=get_page idadi_ya_kurasa=num_pages idadi=count
masafa_ya_kurasa=page_range
""")
MADARASA["django.core.paginator.Page"] = m("""
una_unaofuata=has_next una_uliotangulia=has_previous
namba_ya_unaofuata=next_page_number namba_ya_uliotangulia=previous_page_number
namba=number? orodha_ya_vitu=object_list? kurasa=paginator?
""")

MAJINA["django.core.exceptions"] = m("""
KosaLaUthibitisho=ValidationError KosaLaKutokuwepo=ObjectDoesNotExist
KosaLaRuhusa=PermissionDenied
""")
MAJINA["django.utils.timezone"] = m("sasa=now leo=localdate wakati_wa_hapa=localtime")

# ----------------------------------------------------------------- violezo
VITAMBULISHO = m("""
kwa=for mwisho_kwa=endfor tupu=empty kama=if au_kama=elif sivyo=else
mwisho_kama=endif panua=extends sehemu=block mwisho_sehemu=endblock
jumuisha=include anwani=url tuli=static pakia=load tokeni_ya_csrf=csrf_token
tumia=with mwisho_tumia=endwith maoni=comment mwisho_maoni=endcomment sasa=now
zungusha=cycle ghafi=verbatim mwisho_ghafi=endverbatim
""")
MANENO_YA_VIOLEZO = m("""
na=and au=or si=not katika=in ni=is iwe=as Kweli=True Uongo=False Hakuna=None
tumia=with pekee=only kinyume=reversed ubinadamu=humanize
""")
VICHUJIO = m("""
urefu=length herufi_kubwa=upper herufi_ndogo=lower kichwa=title
herufi_kubwa_mwanzo=capfirst tarehe=date saa=time chaguo_msingi=default
kama_hakuna=default_if_none salama=safe kata_maneno=truncatewords
kata_herufi=truncatechars unga=join cha_kwanza=first cha_mwisho=last ongeza=add
wingi=pluralize mistari_mipya=linebreaks mikato_ya_mistari=linebreaksbr
umbo_la_desimali=floatformat namba_yenye_mikato=intcomma kipande=slice
panga_kwa=dictsort salimisha=escape ondoa_vitambulisho=striptags tangu=timesince
hadi=timeuntil ndiyo_hapana=yesno andaa_kwa_anwani=urlencode
idadi_ya_maneno=wordcount
""")
# Njia za vigeu: {{ kitanzi.namba }}, {{ sehemu.mzazi }}.
VIGEU_VYA_VIOLEZO = {
    "kitanzi": ("forloop", m("""
namba=counter namba0=counter0 cha_kwanza=first cha_mwisho=last urefu=length
kitanzi_cha_nje=parentloop
""")),
    "sehemu": ("block", m("mzazi=super")),
}

# ------------------------------------------------------ makosa ya tovuti
MAJINA["django.template.exceptions"] = m(
    "KosaLaKiolezoHakipo=TemplateDoesNotExist "
    "KosaLaSintaksiaYaKiolezo=TemplateSyntaxError")
MAJINA["django.urls.exceptions"] = m("KosaLaAnwaniHaipo=NoReverseMatch")
MAJINA["django.db.utils"] = m("""
KosaLaHifadhidata=DatabaseError KosaLaUendeshaji=OperationalError
KosaLaUadilifu=IntegrityError
""")
MAJINA["django.core.exceptions"].update(m("""
KosaLaUsanidi=ImproperlyConfigured KosaLaUga=FieldError
KosaLaKutokuwepo=ObjectDoesNotExist KosaLaVingi=MultipleObjectsReturned
"""))
HOJA["django.db.models.query_utils.Q"] = m("kitambulisho=id ufunguo_mkuu=pk")
