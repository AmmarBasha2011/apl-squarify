"""مولّد تلقائياً — مكتبة squarify لـ APL.

مكتبة squarify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية squarify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQUARIFY_FUNCS = {
    "سكواريفي_باديد_سكواريفي": "squarify.padded_squarify",
    "سكواريفي_بلوت": "squarify.plot",
    "سكواريفي_حشو_ريكتانجل": "squarify.pad_rectangle",
    "سكواريفي_سكواريفي": "squarify.squarify",
    "سكواريفي_لياوت": "squarify.layout",
    "سكواريفي_لياوترو": "squarify.layoutrow",
    "سكواريفي_لياوتكول": "squarify.layoutcol",
    "سكواريفي_ليفتوفير": "squarify.leftover",
    "سكواريفي_ليفتوفيركول": "squarify.leftovercol",
    "سكواريفي_ليفتوفيرو": "squarify.leftoverrow",
    "سكواريفي_نورماليز_سيزيس": "squarify.normalize_sizes",
    "سكواريفي_ورست_راتيو": "squarify.worst_ratio",
}

SQUARIFY_CONSTS = {
}

IMPORT_MODULES = ['squarify']
IMPORT_CHECK = r"(?<![\w.])(?:squarify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQUARIFY_HELP = [
    "# squarify - مكتبة squarify للغة APL",
]

_SQUARIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _squarify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQUARIFY_CONSTS:
        return SQUARIFY_CONSTS[word]
    if word in SQUARIFY_FUNCS:
        return SQUARIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQUARIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQUARIFY_TOKEN.sub(_squarify_replace, text)
