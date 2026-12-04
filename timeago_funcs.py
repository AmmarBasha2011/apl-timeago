"""مولّد تلقائياً — مكتبة timeago لـ APL.

مكتبة timeago للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timeago، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMEAGO_FUNCS = {
    "تيميجو_إجمالي_ثوانٍ": "timeago.total_seconds",
    "تيميجو_بارسير_بارس": "timeago.parser.parse",
    "تيميجو_بارسير_تاريخ_إلى_تاريخ_ووقت": "timeago.parser.date_to_datetime",
    "تيميجو_بارسير_تيميستامب_إلى_تاريخ_ووقت": "timeago.parser.timestamp_to_datetime",
    "تيميجو_بارسير_نص_إلى_بيانات_وقت": "timeago.parser.string_to_data_time",
    "تيميجو_بارسير_وقت_إلى_تاريخ_ووقت": "timeago.parser.time_to_datetime",
    "تيميجو_فورمات": "timeago.format",
    "تيميجو_لوكاليس_ار_جينيرات": "timeago.locales.ar.generate",
    "تيميجو_لوكاليس_بل_جينيرات": "timeago.locales.pl.generate",
    "تيميجو_لوكاليس_تيميجو_تيمبلات": "timeago.locales.timeago_template",
    "تيميجو_لوكاليس_رو_جينيرات": "timeago.locales.ru.generate",
    "تيميجو_لوكاليس_سك_جينيرات": "timeago.locales.sk.generate",
    "تيميجو_لوكاليس_لت_جينيرات": "timeago.locales.lt.generate",
    "تيميجو_لوكاليس_لغة_مودول": "timeago.locales.locale_module",
    "تيميجو_لوكاليس_وك_جينيرات": "timeago.locales.uk.generate",
    "تيميجو_يكسيبتس_باراميتير_ونفاليد": "timeago.excepts.ParameterUnvalid",
}

TIMEAGO_CONSTS = {
    "تيميجو_SEC_ARRAY_LEN": "timeago.SEC_ARRAY_LEN",
    "تيميجو_افتراضي_لغة": "timeago.DEFAULT_LOCALE",
    "تيميجو_سيتينج_افتراضي_لغة": "timeago.setting.DEFAULT_LOCALE",
}

IMPORT_MODULES = ['timeago', 'timeago.excepts', 'timeago.locales', 'timeago.locales.ar', 'timeago.locales.lt', 'timeago.locales.pl', 'timeago.locales.ru', 'timeago.locales.sk', 'timeago.locales.uk', 'timeago.parser', 'timeago.setting']
IMPORT_CHECK = r"(?<![\w.])(?:timeago)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMEAGO_HELP = [
    "# timeago - مكتبة timeago للغة APL",
]

_TIMEAGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timeago_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMEAGO_CONSTS:
        return TIMEAGO_CONSTS[word]
    if word in TIMEAGO_FUNCS:
        return TIMEAGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMEAGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMEAGO_TOKEN.sub(_timeago_replace, text)
