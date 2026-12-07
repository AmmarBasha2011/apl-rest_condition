"""مولّد تلقائياً — مكتبة rest_condition لـ APL.

مكتبة rest_condition للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rest_condition، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REST_CONDITION_FUNCS = {
    "ريست_شرط_بيرميسيونس_شرط": "rest_condition.permissions.Condition",
    "ريست_شرط_بيرميسيونس_شرط_اند": "rest_condition.permissions.Condition.And",
    "ريست_شرط_بيرميسيونس_شرط_نوت": "rest_condition.permissions.Condition.Not",
    "ريست_شرط_بيرميسيونس_شرط_ور": "rest_condition.permissions.Condition.Or",
    "ريست_شرط_بيرميسيونس_شرط_يفالوات_بيرميسيونس": "rest_condition.permissions.Condition.evaluate_permissions",
    "ريست_شرط_بيرميسيونس_شرط_يملك_بيرميسيون": "rest_condition.permissions.Condition.has_permission",
    "ريست_شرط_بيرميسيونس_شرط_يملك_وبجيكت_بيرميسيون": "rest_condition.permissions.Condition.has_object_permission",
    "ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون": "rest_condition.permissions.ConditionalPermission",
    "ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون_جلب_بيرميسيون_شرط": "rest_condition.permissions.ConditionalPermission.get_permission_condition",
    "ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون_يملك_بيرميسيون": "rest_condition.permissions.ConditionalPermission.has_permission",
    "ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون_يملك_وبجيكت_بيرميسيون": "rest_condition.permissions.ConditionalPermission.has_object_permission",
}

REST_CONDITION_CONSTS = {
}

IMPORT_MODULES = ['rest_condition', 'rest_condition.permissions']
IMPORT_CHECK = r"(?<![\w.])(?:rest_condition)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REST_CONDITION_HELP = [
    "# rest_condition - مكتبة rest_condition للغة APL",
]

_REST_CONDITION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rest_condition_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REST_CONDITION_CONSTS:
        return REST_CONDITION_CONSTS[word]
    if word in REST_CONDITION_FUNCS:
        return REST_CONDITION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REST_CONDITION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REST_CONDITION_TOKEN.sub(_rest_condition_replace, text)
