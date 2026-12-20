"""Vipengele vya kurasa: tengeneza ukurasa wa tovuti bila kuandika HTML wala CSS.

    kutoka vipengele leta Ukurasa, Kichwa, Aya

    ukurasa = Ukurasa("Duka langu")
    ukurasa.ongeza(Kichwa("Karibu!"), Aya("Tunauza vitabu."))
    ukurasa.fungua()          # hufungua ukurasa kwenye kivinjari

Ndani ya tovuti, mtazamo hurudisha `ukurasa.jibu(ombi)`.
"""

import html as _html
import os as _os
import tempfile as _tempfile
import webbrowser as _webbrowser

__all__ = [
    "Ukurasa", "Kichwa", "Aya", "Kiungo", "Picha", "Orodha", "Jedwali", "Kitufe",
    "Kadi", "Safu", "Sehemu", "Mstari", "Tahadhari", "Fomu", "Ingizo",
    "EneoLaMaandishi", "Chaguo", "Tiki", "FomuYaTovuti", "Ghafi", "RANGI",
]

RANGI = {
    "kijani": "#0f7b4f", "buluu": "#1d5fd1", "nyekundu": "#c0322b",
    "zambarau": "#6b3fc4", "machungwa": "#c65a11", "nyeusi": "#1f2328",
}
_AINA_ZA_INGIZO = {
    "maandishi": "text", "namba": "number", "nywila": "password",
    "barua_pepe": "email", "tarehe": "date", "saa": "time", "simu": "tel",
    "anwani": "url", "faili": "file", "iliyofichwa": "hidden",
}
_AINA_ZA_TAHADHARI = {"taarifa", "mafanikio", "onyo", "kosa"}
_MBINU = {"tuma": "post", "pata": "get"}

_MTINDO = """
:root{--rangi:%(rangi)s;--maandishi:#1f2328;--hafifu:#5c6570;--mpaka:#dfe3e8;
--usuli:#f6f7f9;--kadi:#fff}
*{box-sizing:border-box}
body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
color:var(--maandishi);background:var(--usuli)}
.juu{background:var(--kadi);border-bottom:1px solid var(--mpaka)}
.juu div{max-width:960px;margin:auto;padding:14px 20px;display:flex;flex-wrap:wrap;
gap:8px 22px;align-items:center}
.juu strong{font-size:19px;color:var(--rangi);margin-right:auto}
.juu a{color:var(--maandishi);text-decoration:none;font-size:15px}
.juu a:hover{color:var(--rangi)}
main{max-width:960px;margin:auto;padding:28px 20px 56px}
h1{font-size:34px;line-height:1.2;margin:0 0 14px;letter-spacing:-.01em}
h2{font-size:25px;margin:30px 0 10px} h3{font-size:19px;margin:22px 0 8px}
p{margin:0 0 14px} a{color:var(--rangi)}
img{max-width:100%%;height:auto;border-radius:10px;display:block}
ul,ol{margin:0 0 14px;padding-left:24px} li{margin:3px 0}
hr{border:0;border-top:1px solid var(--mpaka);margin:26px 0}
.jedwali{overflow-x:auto;margin:0 0 18px;background:var(--kadi);
border:1px solid var(--mpaka);border-radius:10px}
table{border-collapse:collapse;width:100%%;font-size:16px}
th,td{text-align:left;padding:10px 14px;border-bottom:1px solid var(--mpaka)}
th{font-size:14px;color:var(--hafifu);font-weight:600}
tr:last-child td{border-bottom:0}
.kitufe{display:inline-block;background:var(--rangi);color:#fff;border:0;
border-radius:8px;padding:10px 18px;font:inherit;font-weight:600;cursor:pointer;
text-decoration:none}
.kitufe:hover{filter:brightness(.92)}
.kadi{background:var(--kadi);border:1px solid var(--mpaka);border-radius:12px;
padding:18px 20px;margin:0 0 16px}
.kadi h3{margin-top:0}
.safu{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
margin:0 0 16px} .safu>*{margin-bottom:0}
.tahadhari{border-radius:8px;padding:11px 15px;margin:0 0 16px;border:1px solid}
.taarifa{background:#eef4ff;border-color:#bfd3fb;color:#17408f}
.mafanikio{background:#eaf7ef;border-color:#b5e0c5;color:#0d5c39}
.onyo{background:#fff6e0;border-color:#f0d58c;color:#7a5200}
.kosa{background:#fdecea;border-color:#f3bcb6;color:#8c1d16}
form{background:var(--kadi);border:1px solid var(--mpaka);border-radius:12px;
padding:20px;margin:0 0 18px;max-width:560px}
label{display:block;font-size:15px;font-weight:600;margin:0 0 5px}
form>div,form p{margin:0 0 14px}
input,select,textarea{width:100%%;font:inherit;padding:9px 11px;
border:1px solid #b9c0c8;border-radius:8px;background:#fff;color:inherit}
input[type=checkbox],input[type=radio]{width:auto;margin-right:8px}
input:focus,select:focus,textarea:focus{outline:2px solid var(--rangi);
outline-offset:1px;border-color:var(--rangi)}
.tiki label{display:inline;font-weight:400}
.errorlist{list-style:none;padding:0;margin:0 0 6px;color:#8c1d16;font-size:15px}
.helptext{color:var(--hafifu);font-size:14px}
"""


def _safi(kitu):
    """Maandishi ya `kitu`, salama kuwekwa ndani ya ukurasa."""
    from ..vijengwa import kwa_maandishi

    return _html.escape(kwa_maandishi(kitu))


def _chora(kitu, muktadha):
    if isinstance(kitu, Kipengele):
        return kitu.html(muktadha)
    if isinstance(kitu, (list, tuple)):
        return "".join(_chora(k, muktadha) for k in kitu)
    return _safi(kitu)


class Kipengele:
    """Mzazi wa vipengele vyote."""

    def html(self, muktadha=None):
        raise NotImplementedError

    def __str__(self):
        return self.html({})


class Ghafi(Kipengele):
    """HTML iliyoandikwa na wewe mwenyewe. Haibadilishwi."""

    def __init__(self, html):
        self.maudhui = html

    def html(self, muktadha=None):
        return str(self.maudhui)


class _Chombo(Kipengele):
    """Kipengele chenye vipengele vingine ndani yake."""

    def __init__(self, *vipengele):
        self.vipengele = list(vipengele)

    def ongeza(self, *vipengele):
        self.vipengele.extend(vipengele)
        return self

    def _ndani(self, muktadha):
        return "".join(_chora(k, muktadha) for k in self.vipengele)


class Kichwa(Kipengele):
    def __init__(self, maandishi, ngazi=1):
        self.maandishi, self.ngazi = maandishi, min(max(int(ngazi), 1), 6)

    def html(self, muktadha=None):
        return f"<h{self.ngazi}>{_chora(self.maandishi, muktadha)}</h{self.ngazi}>"


class Aya(_Chombo):
    def html(self, muktadha=None):
        return "<p>" + " ".join(_chora(k, muktadha) for k in self.vipengele) + "</p>"


class Kiungo(Kipengele):
    def __init__(self, maandishi, anwani):
        self.maandishi, self.anwani = maandishi, anwani

    def html(self, muktadha=None):
        return f'<a href="{_safi(self.anwani)}">{_chora(self.maandishi, muktadha)}</a>'


class Picha(Kipengele):
    def __init__(self, anwani, maelezo=""):
        self.anwani, self.maelezo = anwani, maelezo

    def html(self, muktadha=None):
        return f'<img src="{_safi(self.anwani)}" alt="{_safi(self.maelezo)}">'


class Orodha(Kipengele):
    def __init__(self, vitu, namba=False):
        self.vitu, self.namba = list(vitu), namba

    def html(self, muktadha=None):
        alama = "ol" if self.namba else "ul"
        vitu = "".join(f"<li>{_chora(k, muktadha)}</li>" for k in self.vitu)
        return f"<{alama}>{vitu}</{alama}>"


class Jedwali(Kipengele):
    def __init__(self, vichwa, safu):
        self.vichwa, self.safu = list(vichwa), [list(s) for s in safu]

    def html(self, muktadha=None):
        vichwa = "".join(f"<th>{_chora(k, muktadha)}</th>" for k in self.vichwa)
        safu = "".join(
            "<tr>" + "".join(f"<td>{_chora(k, muktadha)}</td>" for k in mstari) + "</tr>"
            for mstari in self.safu)
        return (f'<div class="jedwali"><table><thead><tr>{vichwa}</tr></thead>'
                f"<tbody>{safu}</tbody></table></div>")


class Kitufe(Kipengele):
    """Kitufe. Kikipewa `anwani` humpeleka mtumiaji huko; bila hiyo hutuma fomu."""

    def __init__(self, maandishi, anwani=None):
        self.maandishi, self.anwani = maandishi, anwani

    def html(self, muktadha=None):
        maandishi = _chora(self.maandishi, muktadha)
        if self.anwani is None:
            return f'<button class="kitufe" type="submit">{maandishi}</button>'
        return f'<a class="kitufe" href="{_safi(self.anwani)}">{maandishi}</a>'


class Kadi(_Chombo):
    def __init__(self, kichwa, *vipengele):
        super().__init__(*vipengele)
        self.kichwa = kichwa

    def html(self, muktadha=None):
        kichwa = f"<h3>{_chora(self.kichwa, muktadha)}</h3>" if self.kichwa else ""
        return f'<div class="kadi">{kichwa}{self._ndani(muktadha)}</div>'


class Safu(_Chombo):
    """Huweka vipengele kando kwa kando; kwenye simu hushuka chini."""

    def html(self, muktadha=None):
        return f'<div class="safu">{self._ndani(muktadha)}</div>'


class Sehemu(_Chombo):
    def html(self, muktadha=None):
        return f"<section>{self._ndani(muktadha)}</section>"


class Mstari(Kipengele):
    def html(self, muktadha=None):
        return "<hr>"


class Tahadhari(Kipengele):
    """Ujumbe wenye rangi. Aina: "taarifa", "mafanikio", "onyo" au "kosa"."""

    def __init__(self, maandishi, aina="taarifa"):
        if aina not in _AINA_ZA_TAHADHARI:
            raise ValueError(f"aina ya tahadhari '{aina}' haijulikani; chagua: "
                             + ", ".join(sorted(_AINA_ZA_TAHADHARI)))
        self.maandishi, self.aina = maandishi, aina

    def html(self, muktadha=None):
        return (f'<div class="tahadhari {self.aina}" role="status">'
                f"{_chora(self.maandishi, muktadha)}</div>")


class Ingizo(Kipengele):
    """Sehemu ya kuandika. Aina: "maandishi", "namba", "nywila", "barua_pepe", ..."""

    def __init__(self, jina, lebo=None, aina="maandishi", thamani="", inahitajika=True):
        if aina not in _AINA_ZA_INGIZO:
            raise ValueError(f"aina ya ingizo '{aina}' haijulikani; chagua: "
                             + ", ".join(sorted(_AINA_ZA_INGIZO)))
        self.jina, self.lebo, self.aina = jina, lebo, aina
        self.thamani, self.inahitajika = thamani, inahitajika

    def html(self, muktadha=None):
        lazima = " required" if self.inahitajika else ""
        ingizo = (f'<input type="{_AINA_ZA_INGIZO[self.aina]}" id="{_safi(self.jina)}" '
                  f'name="{_safi(self.jina)}" value="{_safi(self.thamani)}"{lazima}>')
        if self.aina == "iliyofichwa":
            return ingizo
        lebo = self.jina if self.lebo is None else self.lebo
        return f'<div><label for="{_safi(self.jina)}">{_safi(lebo)}</label>{ingizo}</div>'


class EneoLaMaandishi(Kipengele):
    def __init__(self, jina, lebo=None, thamani="", mistari=4, inahitajika=True):
        self.jina, self.lebo, self.thamani = jina, lebo, thamani
        self.mistari, self.inahitajika = mistari, inahitajika

    def html(self, muktadha=None):
        lazima = " required" if self.inahitajika else ""
        lebo = self.jina if self.lebo is None else self.lebo
        return (f'<div><label for="{_safi(self.jina)}">{_safi(lebo)}</label>'
                f'<textarea id="{_safi(self.jina)}" name="{_safi(self.jina)}" '
                f'rows="{int(self.mistari)}"{lazima}>{_safi(self.thamani)}</textarea></div>')


class Chaguo(Kipengele):
    """Orodha ya kuchagua kimoja. `chaguo` ni orodha ya thamani au ya (thamani, lebo)."""

    def __init__(self, jina, lebo=None, chaguo=(), thamani=None):
        self.jina, self.lebo, self.thamani = jina, lebo, thamani
        self.chaguo = [k if isinstance(k, (list, tuple)) else (k, k) for k in chaguo]

    def html(self, muktadha=None):
        vitu = "".join(
            f'<option value="{_safi(thamani)}"'
            f'{" selected" if thamani == self.thamani else ""}>{_safi(lebo)}</option>'
            for thamani, lebo in self.chaguo)
        lebo = self.jina if self.lebo is None else self.lebo
        return (f'<div><label for="{_safi(self.jina)}">{_safi(lebo)}</label>'
                f'<select id="{_safi(self.jina)}" name="{_safi(self.jina)}">{vitu}</select></div>')


class Tiki(Kipengele):
    def __init__(self, jina, lebo=None, imewekwa=False):
        self.jina, self.lebo, self.imewekwa = jina, lebo, imewekwa

    def html(self, muktadha=None):
        lebo = self.jina if self.lebo is None else self.lebo
        return (f'<div class="tiki"><input type="checkbox" id="{_safi(self.jina)}" '
                f'name="{_safi(self.jina)}"{" checked" if self.imewekwa else ""}>'
                f'<label for="{_safi(self.jina)}">{_safi(lebo)}</label></div>')


class FomuYaTovuti(Kipengele):
    """Huonyesha nyuga za fomu ya tovuti (`tovuti.fomu`) ndani ya `Fomu`."""

    def __init__(self, fomu):
        self.fomu = fomu

    def html(self, muktadha=None):
        return str(self.fomu.as_div())


class Fomu(_Chombo):
    """Fomu ya kutuma data. Mbinu: "tuma" (kawaida) au "pata" (kutafuta)."""

    def __init__(self, *vipengele, kitufe="Tuma", mbinu="tuma", anwani="", faili=False):
        if mbinu not in _MBINU:
            raise ValueError("mbinu ya fomu ni \"tuma\" au \"pata\"")
        super().__init__(*vipengele)
        self.kitufe, self.mbinu, self.anwani, self.faili = kitufe, mbinu, anwani, faili

    def html(self, muktadha=None):
        ombi = (muktadha or {}).get("ombi")
        tokeni = ""
        if ombi is not None and self.mbinu == "tuma":
            from django.middleware.csrf import get_token

            tokeni = (f'<input type="hidden" name="csrfmiddlewaretoken" '
                      f'value="{get_token(ombi)}">')
        usimbaji = ' enctype="multipart/form-data"' if self.faili else ""
        kitufe = Kitufe(self.kitufe).html(muktadha) if self.kitufe else ""
        return (f'<form method="{_MBINU[self.mbinu]}" action="{_safi(self.anwani)}"'
                f"{usimbaji}>{tokeni}{self._ndani(muktadha)}{kitufe}</form>")


class Ukurasa(_Chombo):
    """Ukurasa mzima wa tovuti, wenye mwonekano wa kisasa uliokwisha andaliwa."""

    def __init__(self, kichwa, *vipengele, rangi="kijani", menyu=()):
        super().__init__(*vipengele)
        self.kichwa, self.viungo_vya_menyu = kichwa, list(menyu)
        self.rangi = RANGI.get(rangi, rangi)

    def menyu(self, viungo):
        """Weka viungo vya juu ya ukurasa: [("Nyumbani", "/"), ("Vitabu", "/vitabu/")]."""
        self.viungo_vya_menyu = list(viungo)
        return self

    def html(self, muktadha=None):
        juu = ""
        if self.viungo_vya_menyu:
            viungo = "".join(f'<a href="{_safi(anwani)}">{_safi(jina)}</a>'
                             for jina, anwani in self.viungo_vya_menyu)
            juu = (f'<nav class="juu"><div><strong>{_safi(self.kichwa)}</strong>'
                   f"{viungo}</div></nav>")
        return (
            '<!doctype html>\n<html lang="sw"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f"<title>{_safi(self.kichwa)}</title>"
            f"<style>{_MTINDO % {'rangi': _safi(self.rangi)}}</style></head>"
            f"<body>{juu}<main>{self._ndani(muktadha)}</main></body></html>\n"
        )

    def jibu(self, ombi=None, hali=200):
        """Rudisha ukurasa kama jibu la mtazamo wa tovuti."""
        from django.http import HttpResponse

        return HttpResponse(self.html({"ombi": ombi}), status=hali)

    def hifadhi(self, njia):
        """Hifadhi ukurasa kwenye faili la HTML."""
        with open(njia, "w", encoding="utf-8") as faili:
            faili.write(self.html({}))
        return njia

    def fungua(self):
        """Hifadhi ukurasa kwenye faili la muda na ulifungue kwenye kivinjari."""
        kitambulisho, njia = _tempfile.mkstemp(suffix=".html", prefix="ukurasa-")
        _os.close(kitambulisho)
        self.hifadhi(njia)
        _webbrowser.open("file://" + njia)
        return njia
