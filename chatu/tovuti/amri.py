"""Amri za tovuti: chatu anzisha tovuti, chatu endesha tovuti, ..."""

import io
import os
import re
import secrets
import sys

_JINA_HALALI = re.compile(r"[^\W\d]\w*")

MIPANGILIO = '''\
# Mipangilio ya tovuti yako.

UTATUZI = Kweli        # Weka Uongo kabla ya kuiweka tovuti hadharani.
UFUNGUO_WA_SIRI = "{ufunguo}"

# Programu za tovuti hii. Amri `chatu anzisha programu` huongeza jina hapa.
PROGRAMU = [
]

LUGHA = "sw"
KANDA_YA_SAA = "Africa/Dar_es_Salaam"
HIFADHIDATA = "hifadhidata.sqlite3"
'''

ANWANI = '''\
# Anwani za tovuti: kila anwani inaelekeza kwenye mtazamo wake.
kutoka tovuti leta usimamizi
kutoka tovuti.anwani leta njia, jumuisha
leta mitazamo

mifumo_ya_anwani = [
    njia("", mitazamo.nyumbani, jina="nyumbani"),
    njia("usimamizi/", usimamizi.tovuti_ya_usimamizi.anwani),
]
'''

MITAZAMO = '''\
# Mitazamo: kila kazi hupokea ombi la mtumiaji na kurudisha ukurasa.
kutoka tovuti.vipengele leta Ukurasa, Kichwa, Aya, Kiungo, Kadi, Safu

MENYU = [("Nyumbani", "/"), ("Usimamizi", "/usimamizi/")]


fafanua nyumbani(ombi):
    ukurasa = Ukurasa("{jina}", menyu=MENYU)
    ukurasa.ongeza(
        Kichwa("Karibu kwenye {jina}!"),
        Aya("Tovuti yako inafanya kazi. Ukurasa huu umeandikwa kwenye faili la mitazamo.sw."),
        Safu(
            Kadi("1. Badilisha ukurasa huu",
                 Aya("Fungua mitazamo.sw, badilisha maandishi, kisha fungua ukurasa upya.")),
            Kadi("2. Ongeza programu",
                 Aya("Endesha amri: chatu anzisha programu vitabu")),
            Kadi("3. Simamia data",
                 Aya(Kiungo("Fungua ukurasa wa usimamizi", "/usimamizi/"))),
        ),
    )
    rudisha ukurasa.jibu(ombi)
'''

MIUNDO = '''\
# Miundo: kila darasa ni jedwali moja kwenye hifadhidata.
kutoka tovuti leta miundo


darasa {Kitu}(miundo.Muundo):
    jina = miundo.UgaWaMaandishi(urefu_wa_juu=100)
    maelezo = miundo.UgaWaMaandishiMarefu(tupu_inaruhusiwa=Kweli)
    tarehe = miundo.UgaWaTareheNaSaa(sasa_ikiundwa=Kweli)

    darasa Maelezo:
        mpangilio = ["-tarehe"]
        jina_la_kuonyesha = "{kitu}"
        jina_la_wingi = "{programu}"

    fafanua __maandishi__(binafsi):
        rudisha binafsi.jina
'''

USIMAMIZI = '''\
# Miundo iliyosajiliwa hapa huonekana kwenye ukurasa wa usimamizi.
kutoka tovuti leta usimamizi
kutoka .miundo leta {Kitu}


@usimamizi.sajili({Kitu})
darasa UsimamiziWa{Kitu}(usimamizi.UsimamiziWaMuundo):
    orodha_ya_kuonyesha = ["jina", "tarehe"]
    nyuga_za_kutafuta = ["jina"]
'''

MITAZAMO_YA_PROGRAMU = '''\
kutoka tovuti.mkato leta elekeza
kutoka tovuti.vipengele leta (
    Ukurasa, Kichwa, Aya, Jedwali, Kitufe, Fomu, Ingizo, EneoLaMaandishi, Tahadhari,
)
kutoka .miundo leta {Kitu}

MENYU = [("Nyumbani", "/"), ("{Programu}", "/{programu}/"), ("Usimamizi", "/usimamizi/")]


fafanua orodha_ya_vitu(ombi):
    vitu = {Kitu}.vitu.zote()
    ukurasa = Ukurasa("{Programu}", menyu=MENYU)
    ukurasa.ongeza(Kichwa("{Programu}"))
    kama vitu.ipo():
        ukurasa.ongeza(Jedwali(
            ["Jina", "Maelezo", "Tarehe"],
            [[kitu.jina, kitu.maelezo, kitu.tarehe.umbiza("%d/%m/%Y")] kwa kitu katika vitu],
        ))
    vinginevyo:
        ukurasa.ongeza(Tahadhari("Bado hakuna kitu. Ongeza cha kwanza."))
    ukurasa.ongeza(Kitufe("Ongeza", "/{programu}/ongeza/"))
    rudisha ukurasa.jibu(ombi)


fafanua ongeza_kitu(ombi):
    kama ombi.imetumwa:
        {Kitu}.vitu.unda(jina=ombi.TUMA["jina"], maelezo=ombi.TUMA.pata("maelezo", ""))
        rudisha elekeza("/{programu}/")
    ukurasa = Ukurasa("Ongeza", menyu=MENYU)
    ukurasa.ongeza(
        Kichwa("Ongeza"),
        Fomu(
            Ingizo("jina", "Jina"),
            EneoLaMaandishi("maelezo", "Maelezo", inahitajika=Uongo),
            kitufe="Hifadhi",
        ),
    )
    rudisha ukurasa.jibu(ombi)
'''

ANWANI_ZA_PROGRAMU = '''\
kutoka tovuti.anwani leta njia
kutoka . leta mitazamo

jina_la_programu = "{programu}"

mifumo_ya_anwani = [
    njia("", mitazamo.orodha_ya_vitu, jina="orodha"),
    njia("ongeza/", mitazamo.ongeza_kitu, jina="ongeza"),
]
'''


def _andika(njia, maudhui):
    os.makedirs(os.path.dirname(njia) or ".", exist_ok=True)
    with open(njia, "w", encoding="utf-8") as faili:
        faili.write(maudhui)


def _kosa(ujumbe):
    sys.stderr.write(f"chatu: {ujumbe}\n")
    return 2


def _jina_si_halali(jina):
    from ..kamusi import MANENO_MSINGI, MODULI

    if not _JINA_HALALI.fullmatch(jina):
        return "jina liwe neno moja la herufi, tarakimu na _ tu, lisianze na tarakimu"
    if jina in MANENO_MSINGI or jina in MODULI or jina in (
            "mipangilio", "anwani", "mitazamo", "violezo", "tuli", "chatu", "django"):
        return f"jina '{jina}' tayari linatumika na Chatu; chagua jingine"
    return None


def anzisha_tovuti(jina):
    tatizo = _jina_si_halali(jina)
    if tatizo:
        return _kosa(tatizo)
    if os.path.exists(jina):
        return _kosa(f"'{jina}' tayari ipo hapa")
    _andika(os.path.join(jina, "mipangilio.sw"),
            MIPANGILIO.format(ufunguo=secrets.token_urlsafe(40)))
    _andika(os.path.join(jina, "anwani.sw"), ANWANI)
    _andika(os.path.join(jina, "mitazamo.sw"), MITAZAMO.format(jina=jina.capitalize()))
    os.makedirs(os.path.join(jina, "violezo"))
    os.makedirs(os.path.join(jina, "tuli"))
    print(f"Tovuti '{jina}' imeanzishwa. Hatua zinazofuata:\n"
          f"  cd {jina}\n"
          "  chatu andaa hifadhidata\n"
          "  chatu endesha tovuti")
    return 0


def _ongeza_kwenye_orodha(njia, jina_la_orodha, mstari):
    """Ongeza `mstari` mwishoni mwa orodha `jina_la_orodha = [ ... ]` kwenye faili."""
    with open(njia, encoding="utf-8") as faili:
        maudhui = faili.read()
    m = re.search(rf"^{jina_la_orodha} = \[\n(?:.*\n)*?\]", maudhui, re.M)
    if not m or mstari.strip() in maudhui:
        return bool(m)
    mpya = m[0][:-1] + f"    {mstari}\n]"
    with open(njia, "w", encoding="utf-8") as faili:
        faili.write(maudhui[:m.start()] + mpya + maudhui[m.end():])
    return True


def anzisha_programu(jina):
    if not os.path.isfile("mipangilio.sw"):
        return _kosa("hapa si ndani ya tovuti (hakuna mipangilio.sw). "
                     "Ingia kwenye saraka ya tovuti kwanza.")
    tatizo = _jina_si_halali(jina)
    if tatizo:
        return _kosa(tatizo)
    if os.path.exists(jina):
        return _kosa(f"'{jina}' tayari ipo hapa")
    kitu = "kitu"
    majina = {"programu": jina, "Programu": jina.capitalize(),
              "kitu": kitu, "Kitu": kitu.capitalize()}
    _andika(os.path.join(jina, "miundo.sw"), MIUNDO.format(**majina))
    _andika(os.path.join(jina, "usimamizi.sw"), USIMAMIZI.format(**majina))
    _andika(os.path.join(jina, "mitazamo.sw"), MITAZAMO_YA_PROGRAMU.format(**majina))
    _andika(os.path.join(jina, "anwani.sw"), ANWANI_ZA_PROGRAMU.format(**majina))
    os.makedirs(os.path.join(jina, "violezo", jina))
    sawa = _ongeza_kwenye_orodha("mipangilio.sw", "PROGRAMU", f'"{jina}",')
    sawa = _ongeza_kwenye_orodha(
        "anwani.sw", "mifumo_ya_anwani",
        f'njia("{jina}/", jumuisha("{jina}.anwani")),') and sawa
    print(f"Programu '{jina}' imeanzishwa.")
    if not sawa:
        print(f'Ongeza "{jina}" kwenye PROGRAMU ndani ya mipangilio.sw, na\n'
              f'  njia("{jina}/", jumuisha("{jina}.anwani")),\n'
              "kwenye mifumo_ya_anwani ndani ya anwani.sw.")
    print("Hatua inayofuata:\n  chatu andaa hifadhidata\n  chatu endesha tovuti\n"
          f"Kisha fungua http://127.0.0.1:8000/{jina}/")
    return 0


def _washa():
    """Andaa Django kwa tovuti iliyo kwenye saraka ya sasa. Hurudisha kosa au Hakuna."""
    if not os.path.isfile("mipangilio.sw"):
        return ("hapa si ndani ya tovuti (hakuna mipangilio.sw). "
                "Anzisha tovuti kwa: chatu anzisha tovuti jina")
    try:
        import django
    except ImportError:
        return ("zana za tovuti (Django) hazijasakinishwa. "
                f"Zisakinishe kwa: {sys.executable} -m pip install django")
    import logging

    os.environ["DJANGO_SETTINGS_MODULE"] = "chatu.tovuti.daraja"
    os.environ.setdefault("CHATU_TOVUTI", os.getcwd())
    django.setup()
    from . import kati  # noqa: F401  (husajili vigeuzi vya anwani vya Kiswahili)

    # Saraka ya uhamisho ya kila programu ya mtumiaji lazima iwepo.
    from django.apps import apps
    from django.conf import settings

    for jina in settings.PROGRAMU_ZA_MTUMIAJI:
        saraka = os.path.join(apps.get_app_config(jina.rpartition(".")[2]).path, "uhamisho")
        if not os.path.isfile(os.path.join(saraka, "__init__.py")):
            _andika(os.path.join(saraka, "__init__.py"), "")
    logging.getLogger("django.utils.autoreload").setLevel(logging.WARNING)
    return None


def _na_makosa(kazi):
    """Endesha `kazi`; makosa ya programu ya mtumiaji huelezwa kwa Kiswahili."""
    from ..makosa import chapisha_kosa

    try:
        tatizo = _washa()
        if tatizo:
            return _kosa(tatizo)
        return kazi() or 0
    except KeyboardInterrupt:
        sys.stderr.write("\nImesimamishwa.\n")
        return 130
    except SystemExit:
        raise
    except BaseException as kosa:
        chapisha_kosa(kosa)
        return 1


def andaa_hifadhidata():
    def kazi():
        from django.core.management import call_command

        matokeo, makosa = io.StringIO(), io.StringIO()
        try:
            call_command("makemigrations", interactive=False, verbosity=1,
                         stdout=matokeo, stderr=makosa)
        except SystemExit:
            return _kosa(
                "muundo umeongezewa uga usio na thamani ya kuanzia. Mpe uga huo "
                "chaguo_msingi=..., au hakuna_inaruhusiwa=Kweli, kisha jaribu tena.")
        mabadiliko = [m.strip()[2:] for m in matokeo.getvalue().splitlines()
                      if m.strip().startswith(("+ ", "- ", "~ "))]
        call_command("migrate", interactive=False, verbosity=0)
        if mabadiliko:
            print(f"Mabadiliko {len(mabadiliko)} ya miundo yamehifadhiwa.")
        print("Hifadhidata iko tayari.")

    return _na_makosa(kazi)


def unda_msimamizi():
    def kazi():
        import getpass

        from django.contrib.auth import get_user_model
        from django.contrib.auth.password_validation import validate_password
        from django.core.exceptions import ValidationError

        Mtumiaji = get_user_model()
        soma_nywila = getpass.getpass if sys.stdin.isatty() else input
        jina = input("Jina la mtumiaji: ").strip()
        if not jina:
            return _kosa("jina la mtumiaji linahitajika")
        if Mtumiaji.objects.filter(username=jina).exists():
            return _kosa(f"mtumiaji '{jina}' tayari yupo")
        barua = input("Barua pepe (si lazima): ").strip()
        nywila = soma_nywila("Nywila: ")
        if nywila != soma_nywila("Nywila (rudia): "):
            return _kosa("nywila hazifanani")
        try:
            validate_password(nywila)
        except ValidationError as kosa:
            return _kosa("nywila haikubaliki: " + " ".join(kosa.messages))
        Mtumiaji.objects.create_superuser(jina, barua, nywila)
        print(f"Msimamizi '{jina}' ameundwa. Ingia kwenye /usimamizi/")

    return _na_makosa(kazi)


def kagua_tovuti():
    def kazi():
        from django.core.management import call_command
        from django.urls import get_resolver

        call_command("check", verbosity=0, stdout=io.StringIO())
        get_resolver().url_patterns   # husoma anwani.sw na mitazamo yote
        print("Tovuti haina tatizo lililoonekana.")

    return _na_makosa(kazi)


def endesha_tovuti(anwani="127.0.0.1:8000"):
    mwenyeji, _, kituo = anwani.rpartition(":")
    if not kituo.isdigit():
        return _kosa("anwani iwe kama 127.0.0.1:8000")
    mwenyeji = mwenyeji or "127.0.0.1"

    def kazi():
        from django.contrib.staticfiles.handlers import StaticFilesHandler
        from django.core.servers.basehttp import get_internal_wsgi_application, run
        from django.db import connection
        from django.db.migrations.executor import MigrationExecutor
        from django.utils import autoreload

        def seva():
            from ..makosa import chapisha_kosa

            try:
                mtendaji = MigrationExecutor(connection)
                if mtendaji.migration_plan(mtendaji.loader.graph.leaf_nodes()):
                    print("Onyo: hifadhidata haijaandaliwa. Endesha: chatu andaa hifadhidata")
                print(f"Tovuti inaendeshwa: http://{mwenyeji}:{kituo}/\n"
                      "Bonyeza Ctrl-C kuisimamisha.", flush=True)
                run(mwenyeji, int(kituo), StaticFilesHandler(get_internal_wsgi_application()),
                    threading=True)
            except OSError as kosa:
                if getattr(kosa, "errno", None) in (48, 98, 10048):
                    sys.stderr.write(f"chatu: kituo {kituo} tayari kinatumika. Jaribu: "
                                     f"chatu endesha tovuti 127.0.0.1:{int(kituo) + 1}\n")
                else:
                    chapisha_kosa(kosa)
                os._exit(1)

        autoreload.run_with_reloader(seva)

    return _na_makosa(kazi)
