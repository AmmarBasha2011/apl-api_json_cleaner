"""مولّد تلقائياً — مكتبة api_json_cleaner لـ APL.

مكتبة api_json_cleaner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية api_json_cleaner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

API_JSON_CLEANER_FUNCS = {
    "ابي_جسون_كلينير_كلي_مين": "api_json_cleaner.cli.main",
    "ابي_جسون_كلينير_كلينير_بارس": "api_json_cleaner.cleaner.parse",
    "ابي_جسون_كلينير_كلينير_ساف_جسون": "api_json_cleaner.cleaner.save_json",
    "ابي_جسون_كلينير_كلينير_كلين_جسون_نص": "api_json_cleaner.cleaner.clean_json_text",
    "ابي_جسون_كلينير_كلينير_كلين_خيارات": "api_json_cleaner.cleaner.CleanOptions",
    "ابي_جسون_كلينير_كلينير_كلينس_اند_بارس": "api_json_cleaner.cleaner.cleanse_and_parse",
}

API_JSON_CLEANER_CONSTS = {
}

IMPORT_MODULES = ['api_json_cleaner', 'api_json_cleaner.cleaner', 'api_json_cleaner.cli']
IMPORT_CHECK = r"(?<![\w.])(?:api_json_cleaner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

API_JSON_CLEANER_HELP = [
    "# api_json_cleaner - مكتبة api_json_cleaner للغة APL",
]

_API_JSON_CLEANER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _api_json_cleaner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in API_JSON_CLEANER_CONSTS:
        return API_JSON_CLEANER_CONSTS[word]
    if word in API_JSON_CLEANER_FUNCS:
        return API_JSON_CLEANER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def API_JSON_CLEANER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _API_JSON_CLEANER_TOKEN.sub(_api_json_cleaner_replace, text)
