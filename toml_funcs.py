"""مولّد تلقائياً — مكتبة toml لـ APL.

ملفات TOML.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOML_FUNCS = {
    "تومل_تز_تومل_تز": "toml.tz.TomlTz",
    "تومل_تز_تومل_تز_تزنام": "toml.tz.TomlTz.tzname",
    "تومل_تز_تومل_تز_دست": "toml.tz.TomlTz.dst",
    "تومل_تز_تومل_تز_وتكوفسيت": "toml.tz.TomlTz.utcoffset",
    "تومل_ديكودير_تومل_بريسيرف_كومينت_ديكودير": "toml.decoder.TomlPreserveCommentDecoder",
    "تومل_ديكودير_تومل_بريسيرف_كومينت_ديكودير_بريسيرف_كومينت": "toml.decoder.TomlPreserveCommentDecoder.preserve_comment",
    "تومل_ديكودير_تومل_بريسيرف_كومينت_ديكودير_يمبيد_كومينتس": "toml.decoder.TomlPreserveCommentDecoder.embed_comments",
    "تومل_ديكودير_تومل_ديكود_خطأ": "toml.decoder.TomlDecodeError",
    "تومل_ديكودير_تومل_ديكودير": "toml.decoder.TomlDecoder",
    "تومل_ديكودير_تومل_ديكودير_باونديد_نص": "toml.decoder.TomlDecoder.bounded_string",
    "تومل_ديكودير_تومل_ديكودير_بريسيرف_كومينت": "toml.decoder.TomlDecoder.preserve_comment",
    "تومل_ديكودير_تومل_ديكودير_جلب_يمبتي_تابل": "toml.decoder.TomlDecoder.get_empty_table",
    "تومل_ديكودير_تومل_ديكودير_جلب_يمبتي_ينلين_تابل": "toml.decoder.TomlDecoder.get_empty_inline_table",
    "تومل_ديكودير_تومل_ديكودير_حمّل_اري": "toml.decoder.TomlDecoder.load_array",
    "تومل_ديكودير_تومل_ديكودير_حمّل_سطر": "toml.decoder.TomlDecoder.load_line",
    "تومل_ديكودير_تومل_ديكودير_حمّل_قيمة": "toml.decoder.TomlDecoder.load_value",
    "تومل_ديكودير_تومل_ديكودير_حمّل_ينلين_وبجيكت": "toml.decoder.TomlDecoder.load_inline_object",
    "تومل_ديكودير_تومل_ديكودير_يمبيد_كومينتس": "toml.decoder.TomlDecoder.embed_comments",
    "تومل_ديكودير_حمّل": "toml.decoder.load",
    "تومل_ديكودير_كومينت_قيمة": "toml.decoder.CommentValue",
    "تومل_ديكودير_كومينت_قيمة_فرّغ": "toml.decoder.CommentValue.dump",
    "تومل_ديكودير_لودس": "toml.decoder.loads",
    "تومل_ديكودير_ينلين_تابل_قاموس": "toml.decoder.InlineTableDict",
    "تومل_ورديريد_تومل_ورديريد_ديكودير": "toml.ordered.TomlOrderedDecoder",
    "تومل_ورديريد_تومل_ورديريد_ينكودير": "toml.ordered.TomlOrderedEncoder",
    "تومل_ينكودير_تومل_اري_سيباراتور_ينكودير": "toml.encoder.TomlArraySeparatorEncoder",
    "تومل_ينكودير_تومل_اري_سيباراتور_ينكودير_فرّغ_قائمة": "toml.encoder.TomlArraySeparatorEncoder.dump_list",
    "تومل_ينكودير_تومل_باثليب_ينكودير": "toml.encoder.TomlPathlibEncoder",
    "تومل_ينكودير_تومل_باثليب_ينكودير_فرّغ_قيمة": "toml.encoder.TomlPathlibEncoder.dump_value",
    "تومل_ينكودير_تومل_بريسيرف_كومينت_ينكودير": "toml.encoder.TomlPreserveCommentEncoder",
    "تومل_ينكودير_تومل_بريسيرف_ينلين_قاموس_ينكودير": "toml.encoder.TomlPreserveInlineDictEncoder",
    "تومل_ينكودير_تومل_نومبي_ينكودير": "toml.encoder.TomlNumpyEncoder",
    "تومل_ينكودير_تومل_ينكودير": "toml.encoder.TomlEncoder",
    "تومل_ينكودير_تومل_ينكودير_جلب_يمبتي_تابل": "toml.encoder.TomlEncoder.get_empty_table",
    "تومل_ينكودير_تومل_ينكودير_فرّغ_سيكتيونس": "toml.encoder.TomlEncoder.dump_sections",
    "تومل_ينكودير_تومل_ينكودير_فرّغ_قائمة": "toml.encoder.TomlEncoder.dump_list",
    "تومل_ينكودير_تومل_ينكودير_فرّغ_قيمة": "toml.encoder.TomlEncoder.dump_value",
    "تومل_ينكودير_تومل_ينكودير_فرّغ_ينلين_تابل": "toml.encoder.TomlEncoder.dump_inline_table",
    "تومل_ينكودير_دومبس": "toml.encoder.dumps",
    "تومل_ينكودير_فرّغ": "toml.encoder.dump",
}

TOML_CONSTS = {
}

IMPORT_MODULES = ['toml', 'toml.decoder', 'toml.encoder', 'toml.ordered', 'toml.tz']
IMPORT_CHECK = r"(?<![\w.])(?:toml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOML_HELP = [
    "# toml - ملفات TOML",
]

_TOML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOML_CONSTS:
        return TOML_CONSTS[word]
    if word in TOML_FUNCS:
        return TOML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOML_TOKEN.sub(_toml_replace, text)
