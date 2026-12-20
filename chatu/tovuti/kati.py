"""Kurasa za makosa kwa Kiswahili, na vigeuzi vya anwani vya Kiswahili."""

import html
import sys

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.http import Http404, HttpResponse
from django.urls import converters, register_converter

from ..makosa import eleza_kosa

# njia("vitabu/<namba:kitambulisho>/", ...)
for _jina, _kigeuzi in (
    ("namba", converters.IntConverter),
    ("maandishi", converters.StringConverter),
    ("jina_fupi", converters.SlugConverter),
    ("njia", converters.PathConverter),
):
    if _jina not in converters.get_converters():
        register_converter(_kigeuzi, _jina)

_UKURASA = """<!doctype html>
<html lang="sw"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{kichwa}</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;margin:0;background:#fdf6f4;color:#2b1d1a}}
header{{background:#b3261e;color:#fff;padding:20px 28px}}
header h1{{margin:0;font-size:22px}} header p{{margin:6px 0 0;opacity:.9}}
main{{padding:24px 28px;max-width:1000px}}
pre{{background:#fff;border:1px solid #e7cfc9;border-radius:8px;padding:16px;
overflow:auto;font:14px/1.5 ui-monospace,Menlo,monospace}}
li{{margin:4px 0}} code{{background:#fff;border:1px solid #e7cfc9;border-radius:4px;padding:1px 5px}}
</style></head><body>
<header><h1>{kichwa}</h1><p>{maelezo}</p></header>
<main>{mwili}</main></body></html>"""


def _ukurasa(kichwa, maelezo, mwili, hali):
    return HttpResponse(
        _UKURASA.format(kichwa=html.escape(kichwa), maelezo=html.escape(maelezo),
                        mwili=mwili),
        status=hali,
    )


def _ukurasa_haupo(ombi):
    from django.urls import get_resolver

    anwani = []
    for mfumo in get_resolver().url_patterns:
        anwani.append(f"<li><code>/{html.escape(str(mfumo.pattern))}</code></li>")
    mwili = (
        "<p>Anwani zinazojulikana na tovuti hii (kwenye <code>anwani.sw</code>):</p>"
        f"<ul>{''.join(anwani) or '<li>(hakuna)</li>'}</ul>"
        "<p>Unaona ukurasa huu kwa sababu <code>UTATUZI = Kweli</code> kwenye "
        "<code>mipangilio.sw</code>.</p>"
    )
    return _ukurasa("Ukurasa haupo", f"Hakuna ukurasa kwenye anwani {ombi.path}",
                    mwili, 404)


class KatiYaChatu:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, ombi):
        jibu = self.get_response(ombi)
        if (settings.DEBUG and jibu.status_code == 404
                and b"<title>Page not found at" in getattr(jibu, "content", b"")[:3000]):
            return _ukurasa_haupo(ombi)
        return jibu

    def process_exception(self, ombi, kosa):
        if not settings.DEBUG or isinstance(kosa, (Http404, PermissionDenied)):
            return None
        maelezo = eleza_kosa(kosa)
        sys.stderr.write(maelezo)
        mwili = (
            f"<pre>{html.escape(maelezo)}</pre>"
            "<p>Rekebisha kosa kwenye faili lililotajwa, kisha fungua ukurasa upya.</p>"
        )
        return _ukurasa("Kosa kwenye programu",
                        f"Kosa limetokea wakati wa kutengeneza ukurasa {ombi.path}",
                        mwili, 500)
