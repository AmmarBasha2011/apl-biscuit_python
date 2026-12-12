"""مولّد تلقائياً — مكتبة biscuit_python لـ APL.

مكتبة biscuit_python للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biscuit_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BISCUIT_PYTHON_FUNCS = {
    "بيسكويت_اوث_اوثوريزاتيون_خطأ": "biscuit_auth.AuthorizationError",
    "بيسكويت_اوث_بيانات_سجل_خطأ": "biscuit_auth.DataLogError",
    "بيسكويت_اوث_بيسكويت_بلوك_خطأ": "biscuit_auth.BiscuitBlockError",
    "بيسكويت_اوث_بيسكويت_بويلد_خطأ": "biscuit_auth.BiscuitBuildError",
    "بيسكويت_اوث_بيسكويت_سيرياليزاتيون_خطأ": "biscuit_auth.BiscuitSerializationError",
    "بيسكويت_اوث_بيسكويت_فاليداتيون_خطأ": "biscuit_auth.BiscuitValidationError",
}

BISCUIT_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['biscuit_auth']
IMPORT_CHECK = r"(?<![\w.])(?:biscuit_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BISCUIT_PYTHON_HELP = [
    "# biscuit_python - مكتبة biscuit_python للغة APL",
]

_BISCUIT_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biscuit_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BISCUIT_PYTHON_CONSTS:
        return BISCUIT_PYTHON_CONSTS[word]
    if word in BISCUIT_PYTHON_FUNCS:
        return BISCUIT_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BISCUIT_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BISCUIT_PYTHON_TOKEN.sub(_biscuit_python_replace, text)
