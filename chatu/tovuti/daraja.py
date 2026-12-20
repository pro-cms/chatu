"""Mipangilio ya Django, inayotokana na `mipangilio.sw` ya mtumiaji.

Mtumiaji huandika majina ya Kiswahili (UTATUZI, PROGRAMU, ...). Faili hili
huyageuza kuwa mipangilio ambayo Django inaielewa, na kujaza iliyobaki.
"""

import importlib
import os
import sys
from pathlib import Path

from ..kiletaji import weka_kiletaji

weka_kiletaji()

MZIZI = Path(os.environ.get("CHATU_TOVUTI") or os.getcwd()).resolve()
if str(MZIZI) not in sys.path:
    sys.path.insert(0, str(MZIZI))

_mtumiaji = importlib.import_module("mipangilio")


def _pata(jina, chaguo_msingi):
    return getattr(_mtumiaji, jina, chaguo_msingi)


BASE_DIR = MZIZI
DEBUG = bool(_pata("UTATUZI", True))
SECRET_KEY = _pata("UFUNGUO_WA_SIRI", "chatu-ufunguo-wa-majaribio-tu")
ALLOWED_HOSTS = list(_pata("WENYEJI", ["*"] if DEBUG else []))

PROGRAMU_ZA_MTUMIAJI = list(_pata("PROGRAMU", []))
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.humanize",
    *PROGRAMU_ZA_MTUMIAJI,
]
MIGRATION_MODULES = {jina.rpartition(".")[2]: f"{jina}.uhamisho"
                     for jina in PROGRAMU_ZA_MTUMIAJI}

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "chatu.tovuti.kati.KatiYaChatu",
]

ROOT_URLCONF = "anwani"

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": False,
    "OPTIONS": {
        "loaders": [
            "chatu.tovuti.violezo.Kipakiaji",
            "django.template.loaders.app_directories.Loader",
        ],
        "context_processors": [
            "django.template.context_processors.request",
            "django.contrib.auth.context_processors.auth",
            "django.contrib.messages.context_processors.messages",
            "chatu.tovuti.violezo.muktadha_wa_chatu",
        ],
        "builtins": [
            "django.templatetags.static",
            "django.contrib.humanize.templatetags.humanize",
        ],
    },
}]

DATABASES = {"default": {
    "ENGINE": "django.db.backends.sqlite3",
    "NAME": MZIZI / _pata("HIFADHIDATA", "hifadhidata.sqlite3"),
}}

LANGUAGE_CODE = _pata("LUGHA", "sw")
TIME_ZONE = _pata("KANDA_YA_SAA", "Africa/Dar_es_Salaam")
USE_I18N = True
USE_TZ = True

STATIC_URL = "tuli/"
STATICFILES_DIRS = [MZIZI / "tuli"] if (MZIZI / "tuli").is_dir() else []
MEDIA_URL = "faili/"
MEDIA_ROOT = MZIZI / "faili"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = _pata("ANWANI_YA_KUINGIA", "/ingia/")
LOGIN_REDIRECT_URL = _pata("BAADA_YA_KUINGIA", "/")
LOGOUT_REDIRECT_URL = _pata("BAADA_YA_KUTOKA", "/")
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
]
