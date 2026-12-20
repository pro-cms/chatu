"""Violezo vya Kiswahili: `{% kwa kitabu katika vitabu %}`.

Violezo vilivyo kwenye saraka za `violezo` hutafsiriwa kabla Django
haijavisoma. Vigeu kama `{{ mtumiaji.jina_la_mtumiaji }}` hutafsiriwa wakati
ukurasa unatengenezwa, kwa aina halisi ya kitu.
"""

import re
from pathlib import Path

from django.apps import apps
from django.conf import settings
from django.template.base import Variable, VariableDoesNotExist
from django.template.loaders.filesystem import Loader

from .. import injini
from ..kamusi.tovuti import (
    MANENO_YA_VIOLEZO,
    VICHUJIO,
    VIGEU_VYA_VIOLEZO,
    VITAMBULISHO,
)

_ALAMA = re.compile(r"\{%.*?%\}|\{\{.*?\}\}|\{#.*?#\}", re.S)
_VIPANDE = re.compile(r"""("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\s+|[^\s"']+)""")
_JINA = re.compile(r"[^\W\d]\w*(?:\.\w+)*")


def _kigeu(njia):
    """Tafsiri njia ya kigeu: `kitanzi.namba` -> `forloop.counter`."""
    sehemu = njia.split(".")
    if sehemu[0] in MANENO_YA_VIOLEZO and len(sehemu) == 1:
        return MANENO_YA_VIOLEZO[sehemu[0]]
    matokeo, jedwali = [], None
    for jina in sehemu:
        if jina in VIGEU_VYA_VIOLEZO and (jedwali is None or jina == "kitanzi_cha_nje"):
            python, jedwali = VIGEU_VYA_VIOLEZO[jina]
            matokeo.append(python)
        elif jedwali is not None and jina in jedwali:
            python = jedwali[jina]
            matokeo.append(python)
            if python != "parentloop":
                jedwali = None
        else:
            matokeo.append(jina)
    return ".".join(matokeo)


def _usemi(kipande, maneno=False):
    """Tafsiri `kigeu|kichujio:hoja|kichujio`, au neno la kitambulisho."""
    if maneno and kipande in MANENO_YA_VIOLEZO:
        return MANENO_YA_VIOLEZO[kipande]
    jina, sawa, thamani = kipande.partition("=")
    if sawa and jina.isidentifier() and not thamani.startswith("="):
        return f"{jina}={_usemi(thamani)}"       # hoja yenye jina: jina=thamani
    sehemu = kipande.split("|")
    matokeo = [_JINA.sub(lambda m: _kigeu(m[0]), sehemu[0])]
    for kichujio in sehemu[1:]:
        jina, nukta, hoja = kichujio.partition(":")
        hoja = _JINA.sub(lambda m: _kigeu(m[0]), hoja)
        matokeo.append(VICHUJIO.get(jina, jina) + nukta + hoja)
    return "|".join(matokeo)


def _ndani(maandishi, ni_kitambulisho):
    vipande = _VIPANDE.findall(maandishi)
    matokeo, kitambulisho = [], None
    for kipande in vipande:
        if kipande.isspace() or kipande[0] in "\"'":
            matokeo.append(kipande)
        elif ni_kitambulisho and kitambulisho is None:
            kitambulisho = kipande
            matokeo.append(VITAMBULISHO.get(kipande, kipande))
        else:
            matokeo.append(_usemi(kipande, maneno=ni_kitambulisho))
    return "".join(matokeo), kitambulisho


def tafsiri_kiolezo(chanzo):
    """Geuza kiolezo cha Kiswahili kuwa kiolezo cha Django."""
    ghafi = False

    def badili(m):
        nonlocal ghafi
        alama = m[0]
        if alama.startswith("{#"):
            return alama
        ni_kitambulisho = alama.startswith("{%")
        jina = alama[2:-2].strip().split(" ")[0]
        if ghafi and not (ni_kitambulisho and jina == "mwisho_ghafi"):
            return alama
        mpya, kitambulisho = _ndani(alama[2:-2], ni_kitambulisho)
        if kitambulisho == "ghafi":
            ghafi = True
        elif kitambulisho == "mwisho_ghafi":
            ghafi = False
        return alama[:2] + mpya + alama[-2:]

    return _ALAMA.sub(badili, chanzo)


class Kipakiaji(Loader):
    """Hupakia violezo kutoka saraka za `violezo` za tovuti na za programu zake."""

    def get_dirs(self):
        saraka = [Path(settings.BASE_DIR) / "violezo"]
        saraka += [Path(programu.path) / "violezo" for programu in apps.get_app_configs()]
        return [s for s in saraka if s.is_dir()]

    def get_contents(self, origin):
        return tafsiri_kiolezo(super().get_contents(origin))


def muktadha_wa_chatu(ombi):
    """Majina ya Kiswahili yanayopatikana kwenye kila kiolezo."""
    return {"ombi": ombi, "mtumiaji": getattr(ombi, "user", None)}


_tatua_asili = Variable._resolve_lookup


def _tatua(self, context):
    """Kigeu kisipopatikana kwa jina lake, jaribu tafsiri ya kila sehemu."""
    try:
        return _tatua_asili(self, context)
    except VariableDoesNotExist as kosa:
        kitu = context
        for jina in self.lookups:
            try:
                kitu = kitu[jina]
            except (TypeError, AttributeError, KeyError, ValueError, IndexError):
                try:
                    kitu = injini.sifa(kitu, jina)
                except Exception:
                    raise kosa from None
            if callable(kitu) and not getattr(kitu, "do_not_call_in_templates", False):
                if getattr(kitu, "alters_data", False):
                    return context.template.engine.string_if_invalid
                try:
                    kitu = kitu()
                except TypeError:
                    return context.template.engine.string_if_invalid
        return kitu


Variable._resolve_lookup = _tatua
