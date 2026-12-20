"""Hujenga kiendelezi cha VS Code cha Chatu: sarufi ya rangi, maelezo na faili la .vsix.

Sarufi hutengenezwa kutoka kwenye kamusi, ili rangi zilingane na lugha kila mara.
"""

import builtins
import json
import os
import sys
import zipfile

MZIZI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, MZIZI)

from chatu import __version__ as __toleo__, kamusi, maelezo  # noqa: E402
from chatu.kamusi import msingi, tovuti  # noqa: E402

KIENDELEZI = os.path.join(MZIZI, "kihariri", "vscode")
JINA = r"[[:alpha:]_][[:alnum:]_]*"

_KUNDI = {
    "keyword.control.flow.chatu": "if elif else for while break continue pass return yield "
                                  "try except finally raise with assert await",
    "keyword.control.import.chatu": "import from as",
    "keyword.operator.logical.chatu": "and or not in is",
    "storage.type.function.chatu": "def lambda",
    "storage.type.class.chatu": "class",
    "storage.modifier.async.chatu": "async",
    "storage.modifier.declaration.chatu": "global nonlocal",
    "keyword.other.del.chatu": "del",
    "constant.language.chatu": "True False None",
}


def _au(maneno):
    return "|".join(sorted(maneno, key=lambda n: (-len(n), n)))


def _maneno_ya(python):
    kinyume = kamusi.MANENO_MSINGI_KINYUME
    return [kinyume[neno] for neno in python.split()]


def _maandishi():
    """Kanuni za maandishi: aina tano, kila moja kwa alama nne za nukuu."""
    kutoroka = {
        "name": "constant.character.escape.chatu",
        "match": r"\\(x[0-9A-Fa-f]{2}|u[0-9A-Fa-f]{4}|U[0-9A-Fa-f]{8}|N\{[\w\s-]+\}"
                 r"|[0-7]{1,3}|[\\'\"abfnrtv]|$)",
    }
    nafasi_ya_umbizo = {
        "name": "constant.character.format.placeholder.chatu",
        "match": r"\{\{|\}\}|\{[\w.\[\]]*(![rsa])?(:[^{}]*)?\}"
                 r"|%(\([\w\s]*\))?[-+ #0]*(\d+|\*)?(\.(\d+|\*))?[sdifrxXoeEgGc%]",
    }
    aina = [
        ("fr", r"[fF][rR]|[rR][fF]", "string.interpolated", True, False),
        ("f", r"[fF]", "string.interpolated", True, True),
        ("b", r"[bB][rR]|[rR][bB]|[bB]", "string.quoted.binary", False, True),
        ("r", r"[rR]", "string.quoted.raw", False, False),
        ("", r"[uU]?", "string.quoted", False, True),
    ]
    kanuni = [{
        "name": "string.quoted.docstring.multi.chatu",
        "begin": r"^(\s*)([rRuU]?)(\"\"\"|''')",
        "beginCaptures": {"2": {"name": "storage.type.string.chatu"},
                          "3": {"name": "punctuation.definition.string.begin.chatu"}},
        "end": r"(\3)",
        "endCaptures": {"1": {"name": "punctuation.definition.string.end.chatu"}},
        "patterns": [kutoroka, {"name": "keyword.codetag.notation.chatu",
                                "match": r"\b(KUMBUKA|FANYA|REKEBISHA|ONYO)\b"}],
    }]
    for _jina, kiambishi, wigo, ni_f, ina_kutoroka in aina:
        for nukuu in ('"""', "'''", '"', "'"):
            mistari_mingi = len(nukuu) == 3
            ndani = []
            if ina_kutoroka:
                ndani.append(kutoroka)
            if ni_f:
                ndani.append({"name": "constant.character.escape.chatu", "match": r"\{\{|\}\}"})
                ndani.append({
                    "name": "meta.interpolation.chatu",
                    "begin": r"\{",
                    "beginCaptures": {"0": {"name": "punctuation.section.interpolation.begin.chatu"}},
                    "end": r"\}" if mistari_mingi else r"\}|(?=\n)",
                    "endCaptures": {"0": {"name": "punctuation.section.interpolation.end.chatu"}},
                    "contentName": "source.chatu.embedded",
                    "patterns": [
                        {"match": r"(=)?(![rsa])(?=[:}])",
                         "captures": {"1": {"name": "keyword.operator.assignment.chatu"},
                                      "2": {"name": "storage.type.format.chatu"}}},
                        {"begin": r":(?!=)", "end": r"(?=\})",
                         "name": "storage.type.format.chatu",
                         "patterns": [{"begin": r"\{", "end": r"\}",
                                       "patterns": [{"include": "#usemi"}]}]},
                        {"include": "#usemi"},
                    ],
                })
            elif "binary" not in wigo:
                ndani.append(nafasi_ya_umbizo)
            nukuu_re = nukuu.replace('"', r'\"')
            kanuni.append({
                "name": wigo + (".multi.chatu" if mistari_mingi else ".single.chatu"),
                "begin": rf"(?<![[:alnum:]_])({kiambishi})({nukuu_re})",
                "beginCaptures": {"1": {"name": "storage.type.string.chatu"},
                                  "2": {"name": "punctuation.definition.string.begin.chatu"}},
                "end": rf"({nukuu_re})" if mistari_mingi else rf"({nukuu_re})|((?<!\\)\n)",
                "endCaptures": {"1": {"name": "punctuation.definition.string.end.chatu"},
                                "2": {"name": "invalid.illegal.newline.chatu"}},
                "patterns": ndani,
            })
    return kanuni


def sarufi():
    maneno_yote = list(kamusi.MANENO_MSINGI)
    aina_za_msingi = sorted(
        chatu for chatu, python in msingi.VIJENGWA.items()
        if isinstance(getattr(builtins, python, None), type))
    thamani = ["Kadhalika", "Haijatekelezwa"]
    kazi = sorted(set(msingi.VIJENGWA) - set(aina_za_msingi) - set(thamani))
    makosa = sorted(msingi.MAKOSA)
    maalum = sorted(jina.strip("_") for jina in kamusi.MAJINA_MAALUM)
    moduli = sorted({jina.partition(".")[0] for jina in kamusi.MODULI})

    maneno = [{"name": "keyword.control.flow.chatu",
               "match": rf"\b({kamusi.MANENO_MSINGI_KINYUME['except']})\*"}]
    for wigo, python in _KUNDI.items():
        maneno.append({"name": wigo, "match": rf"(?<!\.)\b({_au(_maneno_ya(python))})\b"})

    majina_ya_msingi = [
        {"name": "variable.language.special.self.chatu", "match": r"(?<!\.)\b(binafsi)\b"},
        {"name": "constant.language.chatu", "match": rf"(?<!\.)\b({_au(thamani)})\b"},
        {"name": "support.type.exception.chatu", "match": rf"(?<!\.)\b({_au(makosa)})\b"},
        {"name": "support.type.chatu", "match": rf"(?<!\.)\b({_au(aina_za_msingi)})\b"},
        {"name": "support.function.builtin.chatu", "match": rf"(?<!\.)\b({_au(kazi)})\b"},
        {"name": "support.function.magic.chatu", "match": rf"\b__({_au(maalum)})__\b"},
    ]
    si_wito = _au(maneno_yote)
    hoja_ya_wito = {
        "match": rf"\b({JINA})\s*(=)(?!=)",
        "captures": {"1": {"name": "variable.parameter.function-call.chatu"},
                     "2": {"name": "keyword.operator.assignment.chatu"}},
    }
    wito = {
        "name": "meta.function-call.chatu",
        "begin": rf"(?<!\.)\b(?!(?:{si_wito})\b)({JINA})\s*(\()",
        "beginCaptures": {
            "1": {"patterns": [
                {"include": "#majina_ya_msingi"},
                {"name": "entity.name.type.class.chatu", "match": r"\b[A-Z][[:alnum:]_]*"},
                {"name": "entity.name.function.call.chatu", "match": JINA},
            ]},
            "2": {"name": "punctuation.definition.arguments.begin.chatu"}},
        "end": r"\)",
        "endCaptures": {"0": {"name": "punctuation.definition.arguments.end.chatu"}},
        "patterns": [hoja_ya_wito, {"include": "#usemi"}],
    }
    wito_wa_njia = {
        "name": "meta.function-call.method.chatu",
        "begin": rf"(\.)\s*({JINA})\s*(\()",
        "beginCaptures": {
            "1": {"name": "punctuation.accessor.chatu"},
            "2": {"patterns": [
                {"name": "support.function.magic.chatu", "match": r"__[[:alnum:]_]+__"},
                {"name": "entity.name.type.class.chatu", "match": r"\b[A-Z][[:alnum:]_]*"},
                {"name": "entity.name.function.member.chatu", "match": JINA},
            ]},
            "3": {"name": "punctuation.definition.arguments.begin.chatu"}},
        "end": r"\)",
        "endCaptures": {"0": {"name": "punctuation.definition.arguments.end.chatu"}},
        "patterns": [hoja_ya_wito, {"include": "#usemi"}],
    }
    hoja_za_kazi = [
        {"include": "#maoni"},
        {"name": "variable.parameter.function.language.special.self.chatu",
         "match": r"\b(binafsi)\b"},
        {"name": "keyword.operator.unpacking.parameter.chatu", "match": r"\*\*|\*"},
        {"name": "punctuation.separator.parameters.chatu", "match": r",|/"},
        {"begin": r":", "end": r"(?=[,)=]|$)",
         "beginCaptures": {"0": {"name": "punctuation.separator.annotation.chatu"}},
         "patterns": [{"include": "#usemi"}]},
        {"begin": r"=", "end": r"(?=[,)]|$)",
         "beginCaptures": {"0": {"name": "keyword.operator.assignment.chatu"}},
         "patterns": [{"include": "#usemi"}]},
        {"name": "variable.parameter.function.chatu", "match": JINA},
    ]
    fafanua = kamusi.MANENO_MSINGI_KINYUME["def"]
    darasa = kamusi.MANENO_MSINGI_KINYUME["class"]
    sambamba = kamusi.MANENO_MSINGI_KINYUME["async"]
    leta = kamusi.MANENO_MSINGI_KINYUME["import"]
    kutoka = kamusi.MANENO_MSINGI_KINYUME["from"]
    iwe = kamusi.MANENO_MSINGI_KINYUME["as"]
    lamda = kamusi.MANENO_MSINGI_KINYUME["lambda"]
    jina_la_moduli = {
        "match": rf"{JINA}(\.{JINA})*",
        "captures": {"0": {"patterns": [
            {"name": "support.module.chatu", "match": rf"\b({_au(moduli)})\b"},
            {"name": "punctuation.separator.period.chatu", "match": r"\."},
            {"name": "entity.name.namespace.chatu", "match": JINA},
        ]}},
    }
    hazina = {
        "kauli": {"patterns": [
            {"include": "#maoni"}, {"include": "#kuleta"}, {"include": "#darasa"},
            {"include": "#kazi"}, {"include": "#kipambo"}, {"include": "#linganisha"},
            {"include": "#usemi"},
        ]},
        "usemi": {"patterns": [
            {"include": "#maoni"}, {"include": "#maandishi"}, {"include": "#namba"},
            {"include": "#lamda"}, {"include": "#maneno"}, {"include": "#wito_wa_njia"},
            {"include": "#wito"}, {"include": "#majina_ya_msingi"}, {"include": "#sifa"},
            {"include": "#viendeshaji"}, {"include": "#mabano"}, {"include": "#majina"},
        ]},
        "maoni": {"patterns": [{
            "name": "comment.line.number-sign.chatu",
            "begin": r"#", "end": r"$",
            "beginCaptures": {"0": {"name": "punctuation.definition.comment.chatu"}},
            "patterns": [{"name": "keyword.codetag.notation.chatu",
                          "match": r"\b(KUMBUKA|FANYA|REKEBISHA|ONYO)\b"}],
        }]},
        "maandishi": {"patterns": _maandishi()},
        "namba": {"patterns": [
            {"name": "constant.numeric.hex.chatu", "match": r"(?<![\w.])0[xX](_?[0-9a-fA-F])+\b"},
            {"name": "constant.numeric.bin.chatu", "match": r"(?<![\w.])0[bB](_?[01])+\b"},
            {"name": "constant.numeric.oct.chatu", "match": r"(?<![\w.])0[oO](_?[0-7])+\b"},
            {"name": "constant.numeric.float.chatu",
             "match": r"(?<![\w.])(\d(_?\d)*)?\.\d(_?\d)*([eE][+-]?\d(_?\d)*)?[jJ]?\b"
                      r"|(?<![\w.])\d(_?\d)*[eE][+-]?\d(_?\d)*[jJ]?\b"
                      r"|(?<![\w.])\d(_?\d)*\.(?![\w.])"},
            {"name": "constant.numeric.dec.chatu", "match": r"(?<![\w.])\d(_?\d)*[jJ]?\b"},
        ]},
        "maneno": {"patterns": maneno},
        "majina_ya_msingi": {"patterns": majina_ya_msingi},
        "wito": {"patterns": [wito]},
        "wito_wa_njia": {"patterns": [wito_wa_njia]},
        "sifa": {"patterns": [{
            "match": rf"(\.)\s*({JINA})",
            "captures": {"1": {"name": "punctuation.accessor.chatu"},
                         "2": {"patterns": [
                             {"name": "support.function.magic.chatu", "match": r"__[[:alnum:]_]+__"},
                             {"name": "constant.other.caps.chatu", "match": r"\b[A-Z][A-Z0-9_]+\b"},
                             {"name": "entity.name.type.class.chatu", "match": r"\b[A-Z][[:alnum:]_]*"},
                             {"name": "variable.other.property.chatu", "match": JINA}]}},
        }]},
        "lamda": {"patterns": [{
            "name": "meta.lambda-function.chatu",
            "begin": rf"\b({lamda})\b",
            "beginCaptures": {"1": {"name": "storage.type.function.lambda.chatu"}},
            "end": r"(:)|(?=\n)",
            "endCaptures": {"1": {"name": "punctuation.section.function.lambda.begin.chatu"}},
            "patterns": hoja_za_kazi,
        }]},
        "viendeshaji": {"patterns": [
            {"name": "keyword.operator.annotation.result.chatu", "match": r"->"},
            {"name": "keyword.operator.assignment.walrus.chatu", "match": r":="},
            {"name": "keyword.operator.assignment.augmented.chatu",
             "match": r"\*\*=|//=|<<=|>>=|[-+*/%@&|^]="},
            {"name": "keyword.operator.comparison.chatu", "match": r"==|!=|<=|>=|<|>"},
            {"name": "keyword.operator.assignment.chatu", "match": r"="},
            {"name": "keyword.operator.arithmetic.chatu", "match": r"\*\*|//|[-+*/%@]"},
            {"name": "keyword.operator.bitwise.chatu", "match": r"<<|>>|[&|^~]"},
            {"name": "punctuation.separator.chatu", "match": r"[,:;]"},
        ]},
        "mabano": {"patterns": [
            {"begin": r"\(", "end": r"\)", "name": "meta.parens.chatu",
             "beginCaptures": {"0": {"name": "punctuation.parenthesis.begin.chatu"}},
             "endCaptures": {"0": {"name": "punctuation.parenthesis.end.chatu"}},
             "patterns": [{"include": "#usemi"}]},
            {"begin": r"\[", "end": r"\]", "name": "meta.brackets.chatu",
             "beginCaptures": {"0": {"name": "punctuation.definition.list.begin.chatu"}},
             "endCaptures": {"0": {"name": "punctuation.definition.list.end.chatu"}},
             "patterns": [{"include": "#usemi"}]},
            {"begin": r"\{", "end": r"\}", "name": "meta.braces.chatu",
             "beginCaptures": {"0": {"name": "punctuation.definition.dict.begin.chatu"}},
             "endCaptures": {"0": {"name": "punctuation.definition.dict.end.chatu"}},
             "patterns": [{"include": "#usemi"}]},
        ]},
        "majina": {"patterns": [
            {"name": "constant.other.caps.chatu", "match": r"\b[A-Z][A-Z0-9_]+\b"},
            {"name": "entity.name.type.class.chatu", "match": r"\b[A-Z][[:alnum:]_]*[a-z][[:alnum:]_]*\b"},
            {"name": "variable.other.chatu", "match": JINA},
        ]},
        "kuleta": {"patterns": [
            {"name": "meta.import.chatu",
             "begin": rf"^\s*({kutoka})\b", "end": rf"\b({leta})\b|$",
             "beginCaptures": {"1": {"name": "keyword.control.import.chatu"}},
             "endCaptures": {"1": {"name": "keyword.control.import.chatu"}},
             "patterns": [{"name": "punctuation.separator.period.chatu", "match": r"\.+(?=\s|$)"},
                          jina_la_moduli]},
            {"name": "meta.import.chatu",
             "begin": rf"^\s*({leta})\b", "end": r"$",
             "beginCaptures": {"1": {"name": "keyword.control.import.chatu"}},
             "patterns": [{"include": "#maoni"},
                          {"name": "keyword.control.import.chatu", "match": rf"\b{iwe}\b"},
                          {"name": "punctuation.separator.chatu", "match": r","},
                          jina_la_moduli]},
        ]},
        "darasa": {"patterns": [{
            "name": "meta.class.chatu",
            "begin": rf"^\s*({darasa})\s+({JINA})\s*(\()?",
            "beginCaptures": {"1": {"name": "storage.type.class.chatu"},
                              "2": {"name": "entity.name.type.class.chatu"},
                              "3": {"name": "punctuation.definition.inheritance.begin.chatu"}},
            "end": r"(\))|(?=:)|$",
            "endCaptures": {"1": {"name": "punctuation.definition.inheritance.end.chatu"}},
            "patterns": [
                hoja_ya_wito,
                {"include": "#maoni"}, {"include": "#maandishi"}, {"include": "#mabano"},
                {"include": "#majina_ya_msingi"},
                {"name": "punctuation.separator.chatu", "match": r"[,.]"},
                {"name": "entity.other.inherited-class.chatu", "match": JINA},
            ],
        }]},
        "kazi": {"patterns": [{
            "name": "meta.function.chatu",
            "begin": rf"^\s*(?:({sambamba})\s+)?({fafanua})\s+({JINA})\s*(\()",
            "beginCaptures": {
                "1": {"name": "storage.modifier.async.chatu"},
                "2": {"name": "storage.type.function.chatu"},
                "3": {"patterns": [
                    {"name": "support.function.magic.chatu", "match": rf"\b__({_au(maalum)})__\b"},
                    {"name": "entity.name.function.chatu", "match": JINA}]},
                "4": {"name": "punctuation.definition.parameters.begin.chatu"}},
            "end": r"\)",
            "endCaptures": {"0": {"name": "punctuation.definition.parameters.end.chatu"}},
            "patterns": hoja_za_kazi,
        }]},
        "kipambo": {"patterns": [{
            "name": "meta.function.decorator.chatu",
            "match": rf"^\s*(@)\s*({JINA}(?:\.{JINA})*)",
            "captures": {"1": {"name": "punctuation.definition.decorator.chatu"},
                         "2": {"patterns": [
                             {"name": "support.type.chatu",
                              "match": r"\b(sifa|njia_tuli|njia_ya_darasa)\b(?!\.)"},
                             {"name": "entity.name.function.decorator.chatu", "match": r".+"}]}},
        }]},
        "linganisha": {"patterns": [{
            "match": rf"^\s*({_au(kamusi.MANENO_YA_MUKTADHA)})\b(?=.*:\s*(#.*)?$)",
            "captures": {"1": {"name": "keyword.control.flow.chatu"}},
        }]},
    }
    return {
        "$schema": "https://raw.githubusercontent.com/martinring/tmlanguage/master/tmlanguage.json",
        "name": "Chatu", "scopeName": "source.chatu",
        "patterns": [{"include": "#kauli"}],
        "repository": hazina,
    }


def sarufi_ya_violezo():
    """Rangi za vitambulisho vya Chatu ndani ya faili za HTML za violezo."""
    vitambulisho = _au(set(tovuti.VITAMBULISHO) | set(tovuti.MANENO_YA_VIOLEZO))
    vichujio = _au(tovuti.VICHUJIO)
    ndani = [
        {"name": "string.quoted.chatu", "match": r"\"[^\"]*\"|'[^']*'"},
        {"name": "constant.numeric.dec.chatu", "match": r"\b\d+(\.\d+)?\b"},
        {"match": rf"(\|)\s*({vichujio})\b",
         "captures": {"1": {"name": "keyword.operator.filter.chatu"},
                      "2": {"name": "support.function.builtin.chatu"}}},
        {"name": "constant.language.chatu", "match": r"\b(Kweli|Uongo|Hakuna)\b"},
        {"name": "keyword.operator.chatu", "match": r"==|!=|<=|>=|<|>|\||:"},
        {"name": "variable.other.chatu", "match": r"[[:alpha:]_][[:alnum:]_.]*"},
    ]
    return {
        "scopeName": "chatu.violezo.injection",
        "injectionSelector": "L:text.html -comment",
        "patterns": [
            {"name": "comment.block.chatu", "begin": r"\{#", "end": r"#\}"},
            {"name": "meta.tag.template.chatu", "begin": r"\{%-?", "end": r"-?%\}",
             "beginCaptures": {"0": {"name": "punctuation.section.embedded.begin.chatu"}},
             "endCaptures": {"0": {"name": "punctuation.section.embedded.end.chatu"}},
             "patterns": [{"name": "keyword.control.flow.chatu",
                           "match": rf"\b({vitambulisho})\b"}] + ndani},
            {"name": "meta.tag.template.value.chatu", "begin": r"\{\{", "end": r"\}\}",
             "beginCaptures": {"0": {"name": "punctuation.section.embedded.begin.chatu"}},
             "endCaptures": {"0": {"name": "punctuation.section.embedded.end.chatu"}},
             "patterns": ndani},
        ],
    }


def data_ya_maelezo():
    """Maelezo yote katika umbo ambalo kiendelezi husoma kwa ajili ya vidokezo."""
    from chatu.maelezo import zana

    njia = {}
    for ufunguo, maneno in maelezo.NJIA.items():
        for neno, elezo in maneno.items():
            njia.setdefault(neno, {})[maelezo.AINA[ufunguo][0]] = elezo
    for ufunguo, maneno in maelezo.MADARASA.items():
        for neno, elezo in maneno.items():
            njia.setdefault(neno, {}).setdefault(zana.jina_la_darasa(ufunguo), elezo)
    moduli = {}
    for chatu, python in kamusi.MODULI.items():
        majina = dict(maelezo.MAJINA.get(python, {}))
        moduli[chatu] = {"maelezo": maelezo.MODULI.get(chatu, ""), "majina": majina}
    return {
        "maneno": {n: e._asdict() for n, e in maelezo.MANENO.items()},
        "vijengwa": {n: e._asdict() for n, e in maelezo.VIJENGWA.items()},
        "makosa": {n: e._asdict() for n, e in maelezo.MAKOSA.items()},
        "maalum": maelezo.MAJINA_MAALUM,
        "moduli": moduli,
        "njia": njia,
    }


def _andika_json(njia, data):
    with open(os.path.join(KIENDELEZI, njia), "w", encoding="utf-8") as faili:
        json.dump(data, faili, ensure_ascii=False, indent=1)
        faili.write("\n")


def jenga_vsix(lengo):
    """Faili la .vsix ni zipu yenye orodha ya yaliyomo na saraka ya `extension`."""
    with open(os.path.join(KIENDELEZI, "package.json"), encoding="utf-8") as faili:
        kifurushi = json.load(faili)
    kitambulisho = f'{kifurushi["publisher"]}.{kifurushi["name"]}'
    orodha = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="{kifurushi["name"]}" Version="{kifurushi["version"]}" Publisher="{kifurushi["publisher"]}"/>
    <DisplayName>{kifurushi["displayName"]}</DisplayName>
    <Description xml:space="preserve">{kifurushi["description"]}</Description>
    <Tags>chatu,kiswahili,swahili,python</Tags>
    <Categories>Programming Languages,Snippets</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{kifurushi["engines"]["vscode"]}"/>
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="workspace"/>
    </Properties>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Dependencies/>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true"/>
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/picha/chatu.png" Addressable="true"/>
  </Assets>
</PackageManifest>
"""
    aina = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension=".json" ContentType="application/json"/><Default Extension=".vsixmanifest" ContentType="text/xml"/><Default Extension=".md" ContentType="text/markdown"/><Default Extension=".js" ContentType="application/javascript"/><Default Extension=".png" ContentType="image/png"/><Default Extension=".svg" ContentType="image/svg+xml"/><Default Extension=".txt" ContentType="text/plain"/></Types>
"""
    os.makedirs(os.path.dirname(lengo), exist_ok=True)
    with zipfile.ZipFile(lengo, "w", zipfile.ZIP_DEFLATED) as zipu:
        zipu.writestr("[Content_Types].xml", aina)
        zipu.writestr("extension.vsixmanifest", orodha)
        for saraka, _, faili_zake in sorted(os.walk(KIENDELEZI)):
            for jina in sorted(faili_zake):
                if jina.startswith(".") or jina.endswith(".vsix"):
                    continue
                njia = os.path.join(saraka, jina)
                zipu.write(njia, "extension/" + os.path.relpath(njia, KIENDELEZI).replace(os.sep, "/"))
    return kitambulisho


def kuu():
    with open(os.path.join(KIENDELEZI, "package.json"), encoding="utf-8") as faili:
        kifurushi = json.load(faili)
    kifurushi["version"] = __toleo__
    _andika_json("package.json", kifurushi)
    _andika_json("syntaxes/chatu.tmLanguage.json", sarufi())
    _andika_json("syntaxes/violezo.injection.json", sarufi_ya_violezo())
    _andika_json("data/maelezo.json", data_ya_maelezo())
    for lengo in (os.path.join(MZIZI, "chatu", "kihariri", "chatu.vsix"),
                  os.path.join(MZIZI, "docs", "chatu.vsix")):
        jenga_vsix(lengo)
    print("Kiendelezi cha VS Code kimejengwa:", os.path.join(MZIZI, "chatu", "kihariri", "chatu.vsix"))


if __name__ == "__main__":
    kuu()
