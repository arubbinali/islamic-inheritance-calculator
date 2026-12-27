"""Runs the original Inheritance.py, unchanged, for a family, and hands back what it worked out.

Only what it shows is replaced: waiting, printing, tree, table and chart do nothing here. It is read
from where it lies and never written to. In the repository that is november-2021, and anywhere else
INHERITANCE_ORIGINAL says where.
"""
import builtins
import os
import sys
import types
from pathlib import Path

PLACE = os.environ.get("INHERITANCE_ORIGINAL") or Path(__file__).resolve().parents[2] / "november-2021" / "Inheritance.py"
# The names of the original, in the order in which it asks.
NAMES = {
    "husband": ("h", "hs"), "wives": ("w", "ws"), "father": ("f", "fs"), "mother": ("m", "ms"), "daughters": ("d", "ds"), "sons": ("s", "ss"),
    "brothers": ("b", "bs"), "sisters": ("si", "sis"), "paternal_grandfather": ("pgf", "pgfs"), "paternal_grandmother": ("pgm", "pgms"),
    "maternal_grandmother": ("mgm", "mgms"), "grandsons": ("gs", "gss"), "granddaughters": ("gd", "gds"),
}


class Anything:
    def __init__(self, *_, **__): pass
    def __call__(self, *_, **__): return self
    def __getattr__(self, _): return self


class Table:
    """As the one of rich, which refuses anything that is not text."""
    refused = False
    def __init__(self, *_, **__): pass
    def add_column(self, *_, **__): pass
    def add_row(self, *cells):
        if any(not isinstance(one, str) for one in cells):
            Table.refused = True


def _module(name, **things):
    one = types.ModuleType(name)
    vars(one).update(things)
    return one


_quiet = lambda *_, **__: None
STAND_INS = {
    "time": _module("time", sleep=_quiet), "art": _module("art", tprint=_quiet),
    "matplotlib": _module("matplotlib"), "matplotlib.pyplot": _module("matplotlib.pyplot", pie=_quiet, show=_quiet),
    "rich": _module("rich", print=_quiet), "rich.tree": _module("rich.tree", Tree=Anything), "rich.console": _module("rich.console", Console=Anything),
    "rich.table": _module("rich.table", Table=Table), "rich.progress": _module("rich.progress", track=lambda *_, **__: ()),
}
STAND_INS["matplotlib"].pyplot = STAND_INS["matplotlib.pyplot"]


class Original:
    def __init__(self, place=PLACE):
        self.code = compile(Path(place).read_text(encoding="utf-8"), "Inheritance.py", "exec", dont_inherit=True)

    def __call__(self, family, wealth, zakat=0, mehr=0, loan=0, will=0):
        answers = iter([family.get(who, 0) for who in NAMES] + [wealth, zakat, mehr, loan, will])
        names = {"__name__": "__main__", "__builtins__": {**vars(builtins), "input": lambda *_: str(next(answers))}}
        before = {name: sys.modules.get(name) for name in STAND_INS}
        sys.modules.update(STAND_INS)
        Table.refused = False
        try:
            exec(self.code, names)
        finally:
            for name, one in before.items():
                if one is None: sys.modules.pop(name, None)
                else: sys.modules[name] = one
        return {"amount": names["amount"], "shares": {who: names[share] for who, (_, share) in NAMES.items()}, "crashes": Table.refused}
