"""مولّد تلقائياً — مكتبة pip_check لـ APL.

مكتبة pip_check للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pip_check، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIP_CHECK_FUNCS = {
    "بيب_تشيك_جلب_باكاج_فيرسيونس": "pip_check.get_package_versions",
    "بيب_تشيك_جلب_بيب_فيرسيون": "pip_check.get_pip_version",
    "بيب_تشيك_شغّل": "pip_check.run",
    "بيب_تشيك_شغّل_بيب": "pip_check.run_pip",
    "بيب_تشيك_قسّم_كوماند": "pip_check.split_command",
    "بيب_تشيك_مين": "pip_check.main",
}

PIP_CHECK_CONSTS = {
}

IMPORT_MODULES = ['pip_check']
IMPORT_CHECK = r"(?<![\w.])(?:pip_check)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIP_CHECK_HELP = [
    "# pip_check - مكتبة pip_check للغة APL",
]

_PIP_CHECK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pip_check_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIP_CHECK_CONSTS:
        return PIP_CHECK_CONSTS[word]
    if word in PIP_CHECK_FUNCS:
        return PIP_CHECK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIP_CHECK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIP_CHECK_TOKEN.sub(_pip_check_replace, text)
