"""مولّد تلقائياً — مكتبة nr_stream لـ APL.

مكتبة nr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NR_STREAM_FUNCS = {
    "نر_تاريخ_بارس_تاريخ": "nr.date.parse_date",
    "نر_تاريخ_بارس_تاريخ_ووقت": "nr.date.parse_datetime",
    "نر_تاريخ_بارس_وقت": "nr.date.parse_time",
    "نر_تاريخ_تزلوكال": "nr.date.tzlocal",
    "نر_تاريخ_خيارات_I_فورمات_خيار": "nr.date.options.IFormatOption",
    "نر_تاريخ_خيارات_I_فورمات_خيار_بارس_نص": "nr.date.options.IFormatOption.parse_string",
    "نر_تاريخ_خيارات_I_فورمات_خيار_فورمات_قيمة": "nr.date.options.IFormatOption.format_value",
    "نر_تاريخ_خيارات_تاريخ_ووقت_كومبونينت": "nr.date.options.DatetimeComponent",
    "نر_تاريخ_خيارات_تاريخ_ووقت_كومبونينت_نوع": "nr.date.options.DatetimeComponentType",
    "نر_تاريخ_خيارات_تيميزون_فورمات_خيار": "nr.date.options.TimezoneFormatOption",
    "نر_تاريخ_خيارات_تيميزون_فورمات_خيار_بارس_نص": "nr.date.options.TimezoneFormatOption.parse_string",
    "نر_تاريخ_خيارات_تيميزون_فورمات_خيار_فورمات_قيمة": "nr.date.options.TimezoneFormatOption.format_value",
    "نر_تاريخ_خيارات_فورمات_خيارات": "nr.date.options.FormatOptions",
    "نر_تاريخ_خيارات_فورمات_خيارات_جلب": "nr.date.options.FormatOptions.get",
    "نر_تاريخ_خيارات_نوميريك_فورمات_خيار": "nr.date.options.NumericFormatOption",
    "نر_تاريخ_خيارات_نوميريك_فورمات_خيار_بارس_نص": "nr.date.options.NumericFormatOption.parse_string",
    "نر_تاريخ_خيارات_نوميريك_فورمات_خيار_فورمات_قيمة": "nr.date.options.NumericFormatOption.format_value",
    "نر_تاريخ_ري_طابق_فول": "nr.date.re.match_full",
    "نر_تاريخ_ري_طابق_فول_خطأ": "nr.date.re.MatchFullError",
    "نر_تاريخ_ري_ماتشيتير": "nr.date.re.matchiter",
    "نر_تاريخ_فورمات_تاريخ": "nr.date.format_date",
    "نر_تاريخ_فورمات_تاريخ_فورمات": "nr.date.format.date_format",
    "نر_تاريخ_فورمات_تاريخ_فورمات_إلى_تاريخ_ووقت_فورمات": "nr.date.format.date_format.to_datetime_format",
    "نر_تاريخ_فورمات_تاريخ_فورمات_بارس_تاريخ": "nr.date.format.date_format.parse_date",
    "نر_تاريخ_فورمات_تاريخ_فورمات_فورمات_تاريخ": "nr.date.format.date_format.format_date",
    "نر_تاريخ_فورمات_تاريخ_ووقت": "nr.date.format_datetime",
    "نر_تاريخ_فورمات_تاريخ_ووقت_فورمات": "nr.date.format.datetime_format",
    "نر_تاريخ_فورمات_تاريخ_ووقت_فورمات_بارس_تاريخ_ووقت": "nr.date.format.datetime_format.parse_datetime",
    "نر_تاريخ_فورمات_تاريخ_ووقت_فورمات_فورمات_تاريخ_ووقت": "nr.date.format.datetime_format.format_datetime",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط": "nr.date.format_sets.format_set",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط_بارس_تاريخ": "nr.date.format_sets.format_set.parse_date",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط_بارس_تاريخ_ووقت": "nr.date.format_sets.format_set.parse_datetime",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط_بارس_وقت": "nr.date.format_sets.format_set.parse_time",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط_فورمات_تاريخ": "nr.date.format_sets.format_set.format_date",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط_فورمات_تاريخ_ووقت": "nr.date.format_sets.format_set.format_datetime",
    "نر_تاريخ_فورمات_سيتس_فورمات_ضبط_فورمات_وقت": "nr.date.format_sets.format_set.format_time",
    "نر_تاريخ_فورمات_وقت": "nr.date.format_time",
    "نر_تاريخ_فورمات_وقت_فورمات": "nr.date.format.time_format",
    "نر_تاريخ_فورمات_وقت_فورمات_إلى_تاريخ_ووقت_فورمات": "nr.date.format.time_format.to_datetime_format",
    "نر_تاريخ_فورمات_وقت_فورمات_بارس_وقت": "nr.date.format.time_format.parse_time",
    "نر_تاريخ_فورمات_وقت_فورمات_فورمات_وقت": "nr.date.format.time_format.format_time",
}

NR_STREAM_CONSTS = {
}

IMPORT_MODULES = ['nr', 'nr.date', 'nr.date.duration', 'nr.date.format', 'nr.date.format_sets', 'nr.date.options', 'nr.date.re']
IMPORT_CHECK = r"(?<![\w.])(?:nr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NR_STREAM_HELP = [
    "# nr_stream - مكتبة nr للغة APL",
]

_NR_STREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nr_stream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NR_STREAM_CONSTS:
        return NR_STREAM_CONSTS[word]
    if word in NR_STREAM_FUNCS:
        return NR_STREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NR_STREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NR_STREAM_TOKEN.sub(_nr_stream_replace, text)
