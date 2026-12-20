#!/bin/sh
# Husakinisha Chatu kwenye macOS au Linux, ndani ya ~/.chatu.
set -e

CHANZO="${CHATU_CHANZO:-chatu[tovuti] @ git+https://github.com/pro-cms/chatu}"
MAHALI="$HOME/.chatu"

PYTHON=""
for jina in python3.14 python3.13 python3.12 python3; do
    if command -v "$jina" >/dev/null 2>&1 &&
        "$jina" -c 'import sys; sys.exit(sys.version_info < (3, 12))' 2>/dev/null; then
        PYTHON="$jina"
        break
    fi
done
if [ -z "$PYTHON" ]; then
    echo "Chatu inahitaji Python 3.12 au mpya zaidi. Isakinishe kutoka https://www.python.org/downloads/ kisha jaribu tena."
    exit 1
fi

echo "Inasakinisha Chatu ndani ya $MAHALI ..."
"$PYTHON" -m venv "$MAHALI"
"$MAHALI/bin/python" -m pip install --quiet --upgrade pip
"$MAHALI/bin/python" -m pip install --quiet "$CHANZO"

mkdir -p "$HOME/.local/bin"
ln -sf "$MAHALI/bin/chatu" "$HOME/.local/bin/chatu"

echo "Chatu imesakinishwa: $("$MAHALI/bin/chatu" onyesha toleo)"
case ":$PATH:" in
    *":$HOME/.local/bin:"*) echo "Anza kwa kuandika: chatu" ;;
    *) echo "Ongeza mstari huu kwenye faili la ~/.zshrc au ~/.bashrc, kisha fungua dirisha jipya:"
       echo '  export PATH="$HOME/.local/bin:$PATH"' ;;
esac
