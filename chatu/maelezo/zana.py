"""Husoma maelezo yaliyoandikwa kwa maandishi mafupi."""

from collections import namedtuple

Elezo = namedtuple("Elezo", "maelezo mfano")


def vifungu(maandishi):
    """Soma vifungu vya umbo hili:

        @ neno
        Maelezo, mstari mmoja au zaidi.
        ---
        mfano wa msimbo
    """
    matokeo, jina, mistari = {}, None, []

    def maliza():
        if jina is not None:
            maelezo, _, mfano = "\n".join(mistari).partition("\n---\n")
            matokeo[jina] = Elezo(" ".join(maelezo.split()), mfano.strip("\n"))

    for mstari in maandishi.strip("\n").splitlines():
        if mstari.startswith("@ "):
            maliza()
            jina, mistari = mstari[2:].strip(), []
        else:
            mistari.append(mstari)
    maliza()
    return matokeo


def mistari(maandishi):
    """Soma mistari ya umbo `neno: maelezo` kuwa kamusi."""
    matokeo = {}
    for mstari in maandishi.strip().splitlines():
        jina, _, maelezo = mstari.partition(": ")
        matokeo[jina.strip()] = maelezo.strip()
    return matokeo


def jina_la_moduli(python):
    from ..kamusi import MODULI_KINYUME

    return MODULI_KINYUME.get(python, python)


def jina_la_darasa(ufunguo):
    from ..kamusi import AINA, MADARASA_KINYUME

    if ufunguo in LEBO_ZA_MADARASA:
        return LEBO_ZA_MADARASA[ufunguo]
    if "RelatedManager" in ufunguo:
        return "vitu vinavyohusiana"
    moduli, _, jina = ufunguo.rpartition(".")
    if moduli == "builtins":
        return AINA.get(jina, jina)
    return MADARASA_KINYUME.get(moduli.lstrip("_").partition(".")[0], {}).get(jina, jina)


def moduli_zinazojulikana():
    from ..kamusi import MODULI_KINYUME

    return MODULI_KINYUME


# Madarasa ya ndani ya maktaba ambayo mtumiaji hayaoni kwa jina: lebo za Kiswahili.
LEBO_ZA_MADARASA = {
    "time.struct_time": "muda uliochanganuliwa",
    "os.stat_result": "taarifa za faili",
    "posix.DirEntry": "kiingizo cha saraka",
    "nt.DirEntry": "kiingizo cha saraka",
    "os.terminal_size": "ukubwa wa dirisha la amri",
    "shutil.usage": "matumizi ya diski",
    "functools._lru_cache_wrapper": "kazi yenye kumbukumbu",
    "statistics.LinearRegression": "mstari wa mwelekeo",
    "decimal.Context": "muktadha wa desimali",
    "dataclasses.Field": "uga wa darasa la data",
    "http.client.HTTPResponse": "jibu la mtandao",
    "email.message.Message": "vichwa vya jibu la mtandao",
    "urllib.parse.ParseResult": "anwani iliyochanganuliwa",
    "_hashlib.HASH": "kitu cha heshi",
    "tempfile._TemporaryFileWrapper": "faili la muda",
    "zipfile.ZipInfo": "taarifa za faili ndani ya zipu",
    "django.db.models.base.Model.Meta": "Maelezo ya muundo",
    "django.db.models.query.QuerySet": "swali la hifadhidata",
    "django.db.models.manager.BaseManager": "vitu vya muundo",
    "django.db.models.enums.Choices": "Chaguo",
    "django.utils.datastructures.MultiValueDict": "data ya ombi",
    "django.http.response.HttpResponseBase": "jibu",
    "django.forms.forms.BaseForm": "fomu",
    "django.forms.models.BaseModelForm": "fomu ya muundo",
    "django.forms.models.BaseModelForm.Meta": "Maelezo ya fomu",
    "django.contrib.admin.sites.AdminSite": "tovuti ya usimamizi",
    "django.contrib.admin.options.BaseModelAdmin": "usimamizi wa muundo",
    "django.contrib.admin.options.InlineModelAdmin": "muundo wa ndani",
    "django.contrib.auth.base_user.AbstractBaseUser": "mtumiaji",
    "django.contrib.auth.models.AbstractUser": "mtumiaji",
    "django.contrib.auth.models.PermissionsMixin": "mtumiaji",
    "django.contrib.auth.models.AnonymousUser": "mgeni (asiyeingia)",
    "django.contrib.auth.models.UserManager": "watumiaji",
    "django.core.paginator.Page": "ukurasa",
}
