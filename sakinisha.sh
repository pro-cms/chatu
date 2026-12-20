#!/bin/sh
# Husakinisha Chatu kwenye macOS au Linux.
#
#   curl -fsSL https://pro-cms.github.io/chatu/sakinisha.sh | sh
#
# Chatu huwekwa ndani ya ~/.chatu, na amri ya `chatu` ndani ya ~/.local/bin.
# Kuiondoa: futa saraka ya ~/.chatu na faili la ~/.local/bin/chatu.
set -e

CHANZO="${CHATU_CHANZO:-chatu[tovuti] @ https://github.com/pro-cms/chatu/archive/refs/heads/main.zip}"
MAHALI="${CHATU_MAHALI:-$HOME/.chatu}"
AMRI="$HOME/.local/bin"

sema() { printf '%s\n' "$*"; }

tafuta_python() {
    for jina in python3.14 python3.13 python3.12 python3 python; do
        if command -v "$jina" >/dev/null 2>&1 &&
            "$jina" -c 'import sys; sys.exit(not ((3, 12) <= sys.version_info[:2]))' 2>/dev/null &&
            "$jina" -c 'import venv, ensurepip' 2>/dev/null; then
            echo "$jina"
            return 0
        fi
    done
    return 1
}

tafuta_uv() {
    for jina in uv "$HOME/.local/bin/uv" "$HOME/.cargo/bin/uv"; do
        if command -v "$jina" >/dev/null 2>&1; then
            echo "$jina"
            return 0
        fi
    done
    return 1
}

sema "Inasakinisha Chatu ndani ya $MAHALI ..."
rm -rf "$MAHALI"

if [ -z "$CHATU_TUMIA_UV" ] && PYTHON=$(tafuta_python); then
    "$PYTHON" -m venv "$MAHALI"
    "$MAHALI/bin/python" -m pip install --quiet --disable-pip-version-check --upgrade pip
    "$MAHALI/bin/python" -m pip install --quiet --disable-pip-version-check "$CHANZO"
else
    # Hakuna Python 3.12+ kwenye kompyuta: zana ya uv huileta yenyewe.
    if ! UV=$(tafuta_uv); then
        sema "Python 3.12 haipo; inapakua zana ya uv itakayoileta ..."
        if command -v curl >/dev/null 2>&1; then
            curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null
        elif command -v wget >/dev/null 2>&1; then
            wget -qO- https://astral.sh/uv/install.sh | sh >/dev/null
        else
            sema "Kompyuta hii haina curl wala wget. Sakinisha Python 3.12 au mpya zaidi kutoka"
            sema "https://www.python.org/downloads/ kisha endesha amri hii tena."
            exit 1
        fi
        UV=$(tafuta_uv) || { sema "Zana ya uv haikusakinishwa. Jaribu tena baadaye."; exit 1; }
    fi
    "$UV" venv --quiet --python 3.13 "$MAHALI"
    "$UV" pip install --quiet --python "$MAHALI/bin/python" "$CHANZO"
fi

mkdir -p "$AMRI"
ln -sf "$MAHALI/bin/chatu" "$AMRI/chatu"

# Hakikisha ~/.local/bin iko kwenye PATH ya madirisha mapya ya amri.
case ":$PATH:" in
    *":$AMRI:"*) NJIA_IPO=1 ;;
    *) NJIA_IPO=""
       for faili in "$HOME/.zshrc" "$HOME/.bashrc" "$HOME/.profile"; do
           if [ -f "$faili" ] || [ "$faili" = "$HOME/.profile" ]; then
               if ! grep -q 'Imeongezwa na Chatu' "$faili" 2>/dev/null; then
                   printf '\n# Imeongezwa na Chatu\nexport PATH="$HOME/.local/bin:$PATH"\n' >> "$faili"
               fi
           fi
       done ;;
esac

sema ""
sema "Tayari! $("$MAHALI/bin/chatu" onyesha toleo) imesakinishwa."
if "$MAHALI/bin/chatu" sakinisha kihariri >/dev/null 2>&1; then
    sema "Rangi na msaada wa Chatu vimewekwa kwenye kihariri chako (VS Code)."
fi
sema ""
if [ -z "$NJIA_IPO" ]; then
    sema "Funga dirisha hili la amri, fungua jipya, kisha andika:"
else
    sema "Sasa andika:"
fi
sema "  chatu                    kuanza kuandika na kujaribu"
sema "  chatu onyesha somo 1     kusoma somo la kwanza"
sema "  chatu onyesha msaada     kuona amri zote"
