"""Zana ndogo za kuandika kamusi kwa ufupi."""


def m(maandishi):
    """Geuza "neno=name neno2=name2" kuwa kamusi {neno: name}.

    Alama ya `?` mwishoni mwa jina la Python humaanisha jina hilo halipo kwenye
    kila toleo la Python, au ni sifa ya kitu (si ya darasa), kwa hiyo jaribio
    la kamusi halilikagui.
    """
    return dict(jozi.split("=", 1) for jozi in maandishi.split())
