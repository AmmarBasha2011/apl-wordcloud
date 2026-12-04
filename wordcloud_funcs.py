"""مولّد تلقائياً — مكتبة wordcloud لـ APL.

مكتبة wordcloud للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wordcloud، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WORDCLOUD_FUNCS = {
    "وردكلاود_توكينيزاتيون_بروسيس_توكينس": "wordcloud.tokenization.process_tokens",
    "وردكلاود_توكينيزاتيون_بيرويس": "wordcloud.tokenization.pairwise",
    "وردكلاود_توكينيزاتيون_سكور": "wordcloud.tokenization.score",
    "وردكلاود_توكينيزاتيون_ل": "wordcloud.tokenization.l",
    "وردكلاود_توكينيزاتيون_ونيجرامس_اند_بيجرامس": "wordcloud.tokenization.unigrams_and_bigrams",
    "وردكلاود_كولور_فروم_يماج_يماج_كولور_جينيراتور": "wordcloud.color_from_image.ImageColorGenerator",
    "وردكلاود_وردكلاود_جلب_سينجل_كولور_فونك": "wordcloud.wordcloud.get_single_color_func",
    "وردكلاود_وردكلاود_عشوائي_كولور_فونك": "wordcloud.wordcloud.random_color_func",
    "وردكلاود_وردكلاود_كلمة_كلاود": "wordcloud.wordcloud.WordCloud",
    "وردكلاود_وردكلاود_كلمة_كلاود_إلى_اري": "wordcloud.wordcloud.WordCloud.to_array",
    "وردكلاود_وردكلاود_كلمة_كلاود_إلى_سفج": "wordcloud.wordcloud.WordCloud.to_svg",
    "وردكلاود_وردكلاود_كلمة_كلاود_إلى_ملف": "wordcloud.wordcloud.WordCloud.to_file",
    "وردكلاود_وردكلاود_كلمة_كلاود_إلى_يماج": "wordcloud.wordcloud.WordCloud.to_image",
    "وردكلاود_وردكلاود_كلمة_كلاود_بروسيس_نص": "wordcloud.wordcloud.WordCloud.process_text",
    "وردكلاود_وردكلاود_كلمة_كلاود_جينيرات": "wordcloud.wordcloud.WordCloud.generate",
    "وردكلاود_وردكلاود_كلمة_كلاود_جينيرات_فروم_فريكوينسيس": "wordcloud.wordcloud.WordCloud.generate_from_frequencies",
    "وردكلاود_وردكلاود_كلمة_كلاود_جينيرات_فروم_نص": "wordcloud.wordcloud.WordCloud.generate_from_text",
    "وردكلاود_وردكلاود_كلمة_كلاود_ريكولور": "wordcloud.wordcloud.WordCloud.recolor",
    "وردكلاود_وردكلاود_كلمة_كلاود_فيت_كلمات": "wordcloud.wordcloud.WordCloud.fit_words",
    "وردكلاود_وردكلاود_كلي_بارس_ارجس": "wordcloud.wordcloud_cli.parse_args",
    "وردكلاود_وردكلاود_كلي_ريج_يكسب_اكتيون": "wordcloud.wordcloud_cli.RegExpAction",
    "وردكلاود_وردكلاود_كلي_ماك_بارسير": "wordcloud.wordcloud_cli.make_parser",
    "وردكلاود_وردكلاود_كلي_ملف_نوع": "wordcloud.wordcloud_cli.FileType",
    "وردكلاود_وردكلاود_كلي_مين": "wordcloud.wordcloud_cli.main",
    "وردكلاود_وردكلاود_كولورماب_كولور_فونك": "wordcloud.wordcloud.colormap_color_func",
    "وردكلاود_وردكلاود_ينتيجرال_وكوبانسي_طبّق": "wordcloud.wordcloud.IntegralOccupancyMap",
    "وردكلاود_وردكلاود_ينتيجرال_وكوبانسي_طبّق_حدّث": "wordcloud.wordcloud.IntegralOccupancyMap.update",
    "وردكلاود_وردكلاود_ينتيجرال_وكوبانسي_طبّق_عينة_بوسيتيون": "wordcloud.wordcloud.IntegralOccupancyMap.sample_position",
}

WORDCLOUD_CONSTS = {
    "وردكلاود_وردكلاود_FILE": "wordcloud.wordcloud.FILE",
    "وردكلاود_وردكلاود_FONT_PATH": "wordcloud.wordcloud.FONT_PATH",
}

IMPORT_MODULES = ['wordcloud', 'wordcloud.color_from_image', 'wordcloud.tokenization', 'wordcloud.wordcloud', 'wordcloud.wordcloud_cli']
IMPORT_CHECK = r"(?<![\w.])(?:wordcloud)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WORDCLOUD_HELP = [
    "# wordcloud - مكتبة wordcloud للغة APL",
]

_WORDCLOUD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wordcloud_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WORDCLOUD_CONSTS:
        return WORDCLOUD_CONSTS[word]
    if word in WORDCLOUD_FUNCS:
        return WORDCLOUD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WORDCLOUD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WORDCLOUD_TOKEN.sub(_wordcloud_replace, text)
