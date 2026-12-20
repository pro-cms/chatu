"""Huwezesha `leta` kuleta faili za Chatu (.sw) kama moduli."""

import importlib.abc
import importlib.machinery
import importlib.util
import os
import sys

from .kamusi import FAILI_ZA_PROGRAMU, VIGEU_VYA_MODULI
from .mtafsiri import andaa
from .vijengwa import VIJENGWA_VYA_CHATU

KIAMBISHI = ".sw"
_KWA_PYTHON = FAILI_ZA_PROGRAMU                               # miundo -> models
_KWA_CHATU = {python: chatu for chatu, python in FAILI_ZA_PROGRAMU.items()}
FAILI_LA_KIFURUSHI = "__anzisha__" + KIAMBISHI


class KipakiajiChatu(importlib.machinery.SourceFileLoader):
    def get_code(self, fullname):
        njia = self.get_filename(fullname)
        chanzo = importlib.util.decode_source(self.get_data(njia))
        return andaa(chanzo, njia)

    def exec_module(self, module):
        module.__dict__["__builtins__"] = VIJENGWA_VYA_CHATU
        # `programu.miundo` na `programu.models` ni moduli moja ile ile.
        mzazi, nukta, jina = module.__name__.rpartition(".")
        pacha = _KWA_PYTHON.get(jina) or _KWA_CHATU.get(jina)
        if pacha:
            sys.modules.setdefault(f"{mzazi}{nukta}{pacha}", module)
        super().exec_module(module)
        # Majina ambayo Django huyatafuta kwa Kiingereza (mifumo_ya_anwani, ...).
        for chatu, python in VIGEU_VYA_MODULI.items():
            if chatu in module.__dict__:
                module.__dict__.setdefault(python, module.__dict__[chatu])


class KitafutaChatu(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        jina_la_mwisho = fullname.rpartition(".")[2]
        majina = [jina_la_mwisho]
        if jina_la_mwisho in _KWA_CHATU:
            majina.append(_KWA_CHATU[jina_la_mwisho])
        for saraka in (sys.path if path is None else path):
            saraka = saraka or os.getcwd()
            for jina in majina:
                faili = os.path.join(saraka, jina + KIAMBISHI)
                if os.path.isfile(faili):
                    return importlib.util.spec_from_file_location(
                        fullname, faili, loader=KipakiajiChatu(fullname, faili)
                    )
                kifurushi = os.path.join(saraka, jina, FAILI_LA_KIFURUSHI)
                if os.path.isfile(kifurushi):
                    return importlib.util.spec_from_file_location(
                        fullname,
                        kifurushi,
                        loader=KipakiajiChatu(fullname, kifurushi),
                        submodule_search_locations=[os.path.dirname(kifurushi)],
                    )
        return None


def weka_kiletaji():
    """Ongeza kitafuta cha Chatu, mara moja tu. Moduli za Python hutangulia."""
    if not any(isinstance(k, KitafutaChatu) for k in sys.meta_path):
        sys.meta_path.append(KitafutaChatu())
