"""مولّد تلقائياً — مكتبة pytde لـ APL.

مكتبة pytde للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytde، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTDE_FUNCS = {
    "بيتد_بارسير_TDE_بارسير": "pytde.parser.TDEParser",
    "بيتد_بارسير_TDE_بارسير_بارس": "pytde.parser.TDEParser.parse",
    "بيتد_بارسير_TDE_بارسير_جلب_ميتاداتا": "pytde.parser.TDEParser.get_metadata",
    "بيتد_بارسير_TDE_هيدير": "pytde.parser.TDEHeader",
    "بيتد_بارسير_اقرأ_تد": "pytde.parser.read_tde",
    "بيتد_بارسير_اقرأ_تد_ميتاداتا": "pytde.parser.read_tde_metadata",
    "بيتد_بارسير_بلوك_معلومات": "pytde.parser.BlockInfo",
    "بيتد_بارسير_كولومن_ينتري": "pytde.parser.ColumnEntry",
    "بيتد_بارسير_مين": "pytde.parser.main",
    "بيتد_بارسير_يكستراكت_كولومن": "pytde.parser.ExtractColumn",
}

PYTDE_CONSTS = {
    "بيتد_DATA_BLOCK_ماركير": "pytde.DATA_BLOCK_MARKER",
    "بيتد_INDEX_BLOCK_ماركير": "pytde.INDEX_BLOCK_MARKER",
    "بيتد_TDE_MAGIC": "pytde.TDE_MAGIC",
    "بيتد_بارسير_DATA_BLOCK_ماركير": "pytde.parser.DATA_BLOCK_MARKER",
    "بيتد_بارسير_INDEX_BLOCK_ماركير": "pytde.parser.INDEX_BLOCK_MARKER",
    "بيتد_بارسير_TDE_MAGIC": "pytde.parser.TDE_MAGIC",
}

IMPORT_MODULES = ['pytde', 'pytde.parser']
IMPORT_CHECK = r"(?<![\w.])(?:pytde)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTDE_HELP = [
    "# pytde - مكتبة pytde للغة APL",
]

_PYTDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytde_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTDE_CONSTS:
        return PYTDE_CONSTS[word]
    if word in PYTDE_FUNCS:
        return PYTDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTDE_TOKEN.sub(_pytde_replace, text)
