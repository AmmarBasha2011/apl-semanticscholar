"""مولّد تلقائياً — مكتبة semanticscholar لـ APL.

مكتبة semanticscholar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semanticscholar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMANTICSCHOLAR_FUNCS = {
    "سيمانتيكستشولار_أساس_ريفيرينك_أساس_ريفيرينك": "semanticscholar.BaseReference.BaseReference",
    "سيمانتيكستشولار_ابي_ريكويستير_ابي_ريكويستير": "semanticscholar.ApiRequester.ApiRequester",
    "سيمانتيكستشولار_ابي_ريكويستير_ابي_ريكويستير_جلب_بيانات": "semanticscholar.ApiRequester.ApiRequester.get_data",
    "سيمانتيكستشولار_ابي_ريكويستير_ابي_ريكويستير_جلب_بيانات_اسينك": "semanticscholar.ApiRequester.ApiRequester.get_data_async",
    "سيمانتيكستشولار_اوتوكومبليت_اوتوكومبليت": "semanticscholar.Autocomplete.Autocomplete",
    "سيمانتيكستشولار_اوثور_اوثور": "semanticscholar.Author.Author",
    "سيمانتيكستشولار_بابير_بابير": "semanticscholar.Paper.Paper",
    "سيمانتيكستشولار_باجيناتيد_ريسولتس_باجيناتيد_ريسولتس": "semanticscholar.PaginatedResults.PaginatedResults",
    "سيمانتيكستشولار_باجيناتيد_ريسولتس_باجيناتيد_ريسولتس_إنشاء": "semanticscholar.PaginatedResults.PaginatedResults.create",
    "سيمانتيكستشولار_باجيناتيد_ريسولتس_باجيناتيد_ريسولتس_اسينك_التالي_باج": "semanticscholar.PaginatedResults.PaginatedResults.async_next_page",
    "سيمانتيكستشولار_باجيناتيد_ريسولتس_باجيناتيد_ريسولتس_التالي_باج": "semanticscholar.PaginatedResults.PaginatedResults.next_page",
    "سيمانتيكستشولار_بوبليكاتيون_فينوي_بوبليكاتيون_فينوي": "semanticscholar.PublicationVenue.PublicationVenue",
    "سيمانتيكستشولار_تلدر_تلدر": "semanticscholar.Tldr.Tldr",
    "سيمانتيكستشولار_جاورنال_جاورنال": "semanticscholar.Journal.Journal",
    "سيمانتيكستشولار_داتاسيت_ديف_داتاسيت_ديف": "semanticscholar.DatasetDiff.DatasetDiff",
    "سيمانتيكستشولار_داتاسيت_ديف_ينكريمينتال_حدّث": "semanticscholar.DatasetDiff.IncrementalUpdate",
    "سيمانتيكستشولار_ريفيرينك_ريفيرينك": "semanticscholar.Reference.Reference",
    "سيمانتيكستشولار_سنيبيت_سنيبيت": "semanticscholar.Snippet.Snippet",
    "سيمانتيكستشولار_سنيبيت_سنيبيت_بابير": "semanticscholar.Snippet.SnippetPaper",
    "سيمانتيكستشولار_سنيبيت_سنيبيت_نص": "semanticscholar.Snippet.SnippetText",
    "سيمانتيكستشولار_سيتاتيون_سيتاتيون": "semanticscholar.Citation.Citation",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_باد_كويري_باراميتيرس_استثناء": "semanticscholar.SemanticScholarException.BadQueryParametersException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_جاتيوي_مهلة_استثناء": "semanticscholar.SemanticScholarException.GatewayTimeoutException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_سيرفير_خطأ_استثناء": "semanticscholar.SemanticScholarException.ServerErrorException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_سيمانتيك_ستشولار_استثناء": "semanticscholar.SemanticScholarException.SemanticScholarException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_نو_مور_باجيس_استثناء": "semanticscholar.SemanticScholarException.NoMorePagesException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_وبجيكت_نوت_فاوند_استثناء": "semanticscholar.SemanticScholarException.ObjectNotFoundException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_استثناء_ينتيرنال_سيرفير_خطأ_استثناء": "semanticscholar.SemanticScholarException.InternalServerErrorException",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_وبجيكت_سيمانتيك_ستشولار_وبجيكت": "semanticscholar.SemanticScholarObject.SemanticScholarObject",
    "سيمانتيكستشولار_سيمانتيك_ستشولار_وبجيكت_سيمانتيك_ستشولار_وبجيكت_مفاتيح": "semanticscholar.SemanticScholarObject.SemanticScholarObject.keys",
}

SEMANTICSCHOLAR_CONSTS = {
}

IMPORT_MODULES = ['semanticscholar', 'semanticscholar.ApiRequester', 'semanticscholar.AsyncSemanticScholar', 'semanticscholar.Author', 'semanticscholar.Autocomplete', 'semanticscholar.BaseReference', 'semanticscholar.Citation', 'semanticscholar.Dataset', 'semanticscholar.DatasetDiff', 'semanticscholar.Journal', 'semanticscholar.PaginatedResults', 'semanticscholar.Paper', 'semanticscholar.PublicationVenue', 'semanticscholar.Reference', 'semanticscholar.Release', 'semanticscholar.SemanticScholar', 'semanticscholar.SemanticScholarException', 'semanticscholar.SemanticScholarObject', 'semanticscholar.Snippet', 'semanticscholar.Tldr']
IMPORT_CHECK = r"(?<![\w.])(?:semanticscholar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMANTICSCHOLAR_HELP = [
    "# semanticscholar - مكتبة semanticscholar للغة APL",
]

_SEMANTICSCHOLAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semanticscholar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMANTICSCHOLAR_CONSTS:
        return SEMANTICSCHOLAR_CONSTS[word]
    if word in SEMANTICSCHOLAR_FUNCS:
        return SEMANTICSCHOLAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMANTICSCHOLAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMANTICSCHOLAR_TOKEN.sub(_semanticscholar_replace, text)
