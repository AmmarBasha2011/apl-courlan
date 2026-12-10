"""مولّد تلقائياً — مكتبة courlan لـ APL.

مكتبة courlan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية courlan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COURLAN_FUNCS = {
    "كاورلان_سامبلينج_عينة_ورلس": "courlan.sampling.sample_urls",
    "كاورلان_فيلتيرس_باسيك_صفّي": "courlan.filters.basic_filter",
    "كاورلان_فيلتيرس_دومين_صفّي": "courlan.filters.domain_filter",
    "كاورلان_فيلتيرس_فاليدات_ورل": "courlan.filters.validate_url",
    "كاورلان_فيلتيرس_لانج_صفّي": "courlan.filters.lang_filter",
    "كاورلان_فيلتيرس_مسار_صفّي": "courlan.filters.path_filter",
    "كاورلان_فيلتيرس_نوع_صفّي": "courlan.filters.type_filter",
    "كاورلان_فيلتيرس_هل_فاليد_ورل": "courlan.filters.is_valid_url",
    "كاورلان_فيلتيرس_هل_نافيجاتيون_باج": "courlan.filters.is_navigation_page",
    "كاورلان_فيلتيرس_هل_نوت_كراولابل": "courlan.filters.is_not_crawlable",
    "كاورلان_فيلتيرس_يكستينسيون_صفّي": "courlan.filters.extension_filter",
    "كاورلان_كلي_بارس_ارجس": "courlan.cli.parse_args",
    "كاورلان_كلي_بروسيس_ارجس": "courlan.cli.process_args",
    "كاورلان_كلي_مين": "courlan.cli.main",
    "كاورلان_كلين_ديكود_بونيكود": "courlan.clean.decode_punycode",
    "كاورلان_كلين_ريبويلد_ورل": "courlan.clean.rebuild_url",
    "كاورلان_كلين_سكروب_ورل": "courlan.clean.scrub_url",
    "كاورلان_كلين_كلين_كويري": "courlan.clean.clean_query",
    "كاورلان_كلين_كلين_ورل": "courlan.clean.clean_url",
    "كاورلان_كلين_نورماليز_اند_قسّم": "courlan.clean.normalize_and_split",
    "كاورلان_كلين_نورماليز_جزء": "courlan.clean.normalize_part",
    "كاورلان_كلين_نورماليز_فراجمينت": "courlan.clean.normalize_fragment",
    "كاورلان_كلين_نورماليز_مسار": "courlan.clean.normalize_path",
    "كاورلان_كلين_نورماليز_نيتلوك_أجزاء": "courlan.clean.normalize_netloc_parts",
    "كاورلان_كلين_نورماليز_ورل": "courlan.clean.normalize_url",
    "كاورلان_كور_تشيك_ورل": "courlan.core.check_url",
    "كاورلان_كور_صفّي_لينكس": "courlan.core.filter_links",
    "كاورلان_كور_يكستراكت_لينكس": "courlan.core.extract_links",
    "كاورلان_لانجكوديس_لانجكوديس_سكور": "courlan.langcodes.langcodes_score",
    "كاورلان_ميتا_امسح_كاتشيس": "courlan.meta.clear_caches",
    "كاورلان_نيتورك_ريديريكتيون_تيست": "courlan.network.redirection_test",
    "كاورلان_ورلستور_حالة": "courlan.urlstore.State",
    "كاورلان_ورلستور_حمّل_ستور": "courlan.urlstore.load_store",
    "كاورلان_ورلستور_دومين_ينتري": "courlan.urlstore.DomainEntry",
    "كاورلان_ورلستور_كومبريسور": "courlan.urlstore.Compressor",
    "كاورلان_ورلستور_كومبريسور_ديكومبريس": "courlan.urlstore.Compressor.decompress",
    "كاورلان_ورلستور_كومبريسور_كومبريس": "courlan.urlstore.Compressor.compress",
    "كاورلان_ورلستور_ورل_ستور": "courlan.urlstore.UrlStore",
    "كاورلان_ورلستور_ورل_ستور_أضف_فروم_هتمل": "courlan.urlstore.UrlStore.add_from_html",
    "كاورلان_ورلستور_ورل_ستور_أضف_ورلس": "courlan.urlstore.UrlStore.add_urls",
    "كاورلان_ورلستور_ورل_ستور_إجمالي_ورل_رقم": "courlan.urlstore.UrlStore.total_url_number",
    "كاورلان_ورلستور_ورل_ستور_اكتب": "courlan.urlstore.UrlStore.write",
    "كاورلان_ورلستور_ورل_ستور_برينت_ورلس": "courlan.urlstore.UrlStore.print_urls",
    "كاورلان_ورلستور_ورل_ستور_برينت_ونفيسيتيد_ورلس": "courlan.urlstore.UrlStore.print_unvisited_urls",
    "كاورلان_ورلستور_ورل_ستور_تجاهل": "courlan.urlstore.UrlStore.discard",
    "كاورلان_ورلستور_ورل_ستور_جد_كنون_ورلس": "courlan.urlstore.UrlStore.find_known_urls",
    "كاورلان_ورلستور_ورل_ستور_جد_ونفيسيتيد_ورلس": "courlan.urlstore.UrlStore.find_unvisited_urls",
    "كاورلان_ورلستور_ورل_ستور_جلب_دونلود_ورلس": "courlan.urlstore.UrlStore.get_download_urls",
    "كاورلان_ورلستور_ورل_ستور_جلب_روليس": "courlan.urlstore.UrlStore.get_rules",
    "كاورلان_ورلستور_ورل_ستور_جلب_كراول_تأخير": "courlan.urlstore.UrlStore.get_crawl_delay",
    "كاورلان_ورلستور_ورل_ستور_جلب_كل_كاونتس": "courlan.urlstore.UrlStore.get_all_counts",
    "كاورلان_ورلستور_ورل_ستور_جلب_كنون_دومينس": "courlan.urlstore.UrlStore.get_known_domains",
    "كاورلان_ورلستور_ورل_ستور_جلب_ورل": "courlan.urlstore.UrlStore.get_url",
    "كاورلان_ورلستور_ورل_ستور_جلب_ونفيسيتيد_دومينس": "courlan.urlstore.UrlStore.get_unvisited_domains",
    "كاورلان_ورلستور_ورل_ستور_دونلود_ثريشولد_ريتشيد": "courlan.urlstore.UrlStore.download_threshold_reached",
    "كاورلان_ورلستور_ورل_ستور_ريسيت": "courlan.urlstore.UrlStore.reset",
    "كاورلان_ورلستور_ورل_ستور_ستور_روليس": "courlan.urlstore.UrlStore.store_rules",
    "كاورلان_ورلستور_ورل_ستور_صفّي_ونفيسيتيد_ورلس": "courlan.urlstore.UrlStore.filter_unvisited_urls",
    "كاورلان_ورلستور_ورل_ستور_صفّي_ونكنون_ورلس": "courlan.urlstore.UrlStore.filter_unknown_urls",
    "كاورلان_ورلستور_ورل_ستور_فرّغ_ورلس": "courlan.urlstore.UrlStore.dump_urls",
    "كاورلان_ورلستور_ورل_ستور_هل_كنون": "courlan.urlstore.UrlStore.is_known",
    "كاورلان_ورلستور_ورل_ستور_هل_كنون_دومين": "courlan.urlstore.UrlStore.is_known_domain",
    "كاورلان_ورلستور_ورل_ستور_هل_يكسهاوستيد_دومين": "courlan.urlstore.UrlStore.is_exhausted_domain",
    "كاورلان_ورلستور_ورل_ستور_ونفيسيتيد_ويبسيتيس_رقم": "courlan.urlstore.UrlStore.unvisited_websites_number",
    "كاورلان_ورلستور_ورل_ستور_يستابليش_دونلود_ستشيدول": "courlan.urlstore.UrlStore.establish_download_schedule",
    "كاورلان_ورلستور_ورل_ستور_يملك_بين_فيسيتيد": "courlan.urlstore.UrlStore.has_been_visited",
    "كاورلان_ورلستور_ورل_مسار_صف": "courlan.urlstore.UrlPathTuple",
    "كاورلان_ورلستور_ورل_مسار_صف_مسار": "courlan.urlstore.UrlPathTuple.path",
    "كاورلان_ورلوتيلس_جلب_أساس_ورل": "courlan.urlutils.get_base_url",
    "كاورلان_ورلوتيلس_جلب_اسي_ورل": "courlan.urlutils.get_ascii_url",
    "كاورلان_ورلوتيلس_جلب_تلدينفو": "courlan.urlutils.get_tldinfo",
    "كاورلان_ورلوتيلس_جلب_هوست_اند_مسار": "courlan.urlutils.get_host_and_path",
    "كاورلان_ورلوتيلس_جلب_هوستينفو": "courlan.urlutils.get_hostinfo",
    "كاورلان_ورلوتيلس_صفّي_ورلس": "courlan.urlutils.filter_urls",
    "كاورلان_ورلوتيلس_فيكس_ريلاتيف_ورلس": "courlan.urlutils.fix_relative_urls",
    "كاورلان_ورلوتيلس_هل_كنون_لينك": "courlan.urlutils.is_known_link",
    "كاورلان_ورلوتيلس_هل_يكستيرنال": "courlan.urlutils.is_external",
    "كاورلان_ورلوتيلس_يكستراكت_دومين": "courlan.urlutils.extract_domain",
}

COURLAN_CONSTS = {
    "كاورلان_كلين_كونترول_CHARS": "courlan.clean.CONTROL_CHARS",
    "كاورلان_ورلستور_HAS_BZ2": "courlan.urlstore.HAS_BZ2",
    "كاورلان_ورلستور_HAS_ZLIB": "courlan.urlstore.HAS_ZLIB",
}

IMPORT_MODULES = ['courlan', 'courlan.clean', 'courlan.cli', 'courlan.core', 'courlan.filters', 'courlan.langcodes', 'courlan.meta', 'courlan.network', 'courlan.sampling', 'courlan.urlstore', 'courlan.urlutils']
IMPORT_CHECK = r"(?<![\w.])(?:courlan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COURLAN_HELP = [
    "# courlan - مكتبة courlan للغة APL",
]

_COURLAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _courlan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COURLAN_CONSTS:
        return COURLAN_CONSTS[word]
    if word in COURLAN_FUNCS:
        return COURLAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COURLAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COURLAN_TOKEN.sub(_courlan_replace, text)
