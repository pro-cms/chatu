"""Chatu: lugha ya Python kwa Kiswahili."""

import sys

__version__ = "0.2.0"

if sys.version_info < (3, 12):
    sys.exit(
        "Chatu inahitaji Python 3.12 au mpya zaidi. "
        "Python hii ni %d.%d." % sys.version_info[:2]
    )
