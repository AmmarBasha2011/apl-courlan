Last updated: 2026-12-10

# مكتبة courlan للغة APL

مكتبة courlan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `courlan`.

## التثبيت

```
عمار مكتبة تحميل courlan
```

أو من داخل مشروعك:

```apl
استورد courlan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `courlan`، فلازم تكون متسطبة:

```
pip install courlan
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 78، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاورلان_سامبلينج_عينة_ورلس` | `courlan.sampling.sample_urls` | دالة |
| `كاورلان_فيلتيرس_باسيك_صفّي` | `courlan.filters.basic_filter` | دالة |
| `كاورلان_فيلتيرس_دومين_صفّي` | `courlan.filters.domain_filter` | دالة |
| `كاورلان_فيلتيرس_فاليدات_ورل` | `courlan.filters.validate_url` | دالة |
| `كاورلان_فيلتيرس_لانج_صفّي` | `courlan.filters.lang_filter` | دالة |
| `كاورلان_فيلتيرس_مسار_صفّي` | `courlan.filters.path_filter` | دالة |
| `كاورلان_فيلتيرس_نوع_صفّي` | `courlan.filters.type_filter` | دالة |
| `كاورلان_فيلتيرس_هل_فاليد_ورل` | `courlan.filters.is_valid_url` | دالة |
| `كاورلان_فيلتيرس_هل_نافيجاتيون_باج` | `courlan.filters.is_navigation_page` | دالة |
| `كاورلان_فيلتيرس_هل_نوت_كراولابل` | `courlan.filters.is_not_crawlable` | دالة |
| `كاورلان_فيلتيرس_يكستينسيون_صفّي` | `courlan.filters.extension_filter` | دالة |
| `كاورلان_كلي_بارس_ارجس` | `courlan.cli.parse_args` | دالة |
| `كاورلان_كلي_بروسيس_ارجس` | `courlan.cli.process_args` | دالة |
| `كاورلان_كلي_مين` | `courlan.cli.main` | دالة |
| `كاورلان_كلين_ديكود_بونيكود` | `courlan.clean.decode_punycode` | دالة |
| `كاورلان_كلين_ريبويلد_ورل` | `courlan.clean.rebuild_url` | دالة |
| `كاورلان_كلين_سكروب_ورل` | `courlan.clean.scrub_url` | دالة |
| `كاورلان_كلين_كلين_كويري` | `courlan.clean.clean_query` | دالة |
| `كاورلان_كلين_كلين_ورل` | `courlan.clean.clean_url` | دالة |
| `كاورلان_كلين_نورماليز_اند_قسّم` | `courlan.clean.normalize_and_split` | دالة |
| `كاورلان_كلين_نورماليز_جزء` | `courlan.clean.normalize_part` | دالة |
| `كاورلان_كلين_نورماليز_فراجمينت` | `courlan.clean.normalize_fragment` | دالة |
| `كاورلان_كلين_نورماليز_مسار` | `courlan.clean.normalize_path` | دالة |
| `كاورلان_كلين_نورماليز_نيتلوك_أجزاء` | `courlan.clean.normalize_netloc_parts` | دالة |
| `كاورلان_كلين_نورماليز_ورل` | `courlan.clean.normalize_url` | دالة |
| `كاورلان_كور_تشيك_ورل` | `courlan.core.check_url` | دالة |
| `كاورلان_كور_صفّي_لينكس` | `courlan.core.filter_links` | دالة |
| `كاورلان_كور_يكستراكت_لينكس` | `courlan.core.extract_links` | دالة |
| `كاورلان_لانجكوديس_لانجكوديس_سكور` | `courlan.langcodes.langcodes_score` | دالة |
| `كاورلان_ميتا_امسح_كاتشيس` | `courlan.meta.clear_caches` | دالة |
| `كاورلان_نيتورك_ريديريكتيون_تيست` | `courlan.network.redirection_test` | دالة |
| `كاورلان_ورلستور_حالة` | `courlan.urlstore.State` | دالة |
| `كاورلان_ورلستور_حمّل_ستور` | `courlan.urlstore.load_store` | دالة |
| `كاورلان_ورلستور_دومين_ينتري` | `courlan.urlstore.DomainEntry` | دالة |
| `كاورلان_ورلستور_كومبريسور` | `courlan.urlstore.Compressor` | دالة |
| `كاورلان_ورلستور_كومبريسور_ديكومبريس` | `courlan.urlstore.Compressor.decompress` | دالة |
| `كاورلان_ورلستور_كومبريسور_كومبريس` | `courlan.urlstore.Compressor.compress` | دالة |
| `كاورلان_ورلستور_ورل_ستور` | `courlan.urlstore.UrlStore` | دالة |
| `كاورلان_ورلستور_ورل_ستور_أضف_فروم_هتمل` | `courlan.urlstore.UrlStore.add_from_html` | دالة |
| `كاورلان_ورلستور_ورل_ستور_أضف_ورلس` | `courlan.urlstore.UrlStore.add_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_إجمالي_ورل_رقم` | `courlan.urlstore.UrlStore.total_url_number` | دالة |
| `كاورلان_ورلستور_ورل_ستور_اكتب` | `courlan.urlstore.UrlStore.write` | دالة |
| `كاورلان_ورلستور_ورل_ستور_برينت_ورلس` | `courlan.urlstore.UrlStore.print_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_برينت_ونفيسيتيد_ورلس` | `courlan.urlstore.UrlStore.print_unvisited_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_تجاهل` | `courlan.urlstore.UrlStore.discard` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جد_كنون_ورلس` | `courlan.urlstore.UrlStore.find_known_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جد_ونفيسيتيد_ورلس` | `courlan.urlstore.UrlStore.find_unvisited_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_دونلود_ورلس` | `courlan.urlstore.UrlStore.get_download_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_روليس` | `courlan.urlstore.UrlStore.get_rules` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_كراول_تأخير` | `courlan.urlstore.UrlStore.get_crawl_delay` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_كل_كاونتس` | `courlan.urlstore.UrlStore.get_all_counts` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_كنون_دومينس` | `courlan.urlstore.UrlStore.get_known_domains` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_ورل` | `courlan.urlstore.UrlStore.get_url` | دالة |
| `كاورلان_ورلستور_ورل_ستور_جلب_ونفيسيتيد_دومينس` | `courlan.urlstore.UrlStore.get_unvisited_domains` | دالة |
| `كاورلان_ورلستور_ورل_ستور_دونلود_ثريشولد_ريتشيد` | `courlan.urlstore.UrlStore.download_threshold_reached` | دالة |
| `كاورلان_ورلستور_ورل_ستور_ريسيت` | `courlan.urlstore.UrlStore.reset` | دالة |
| `كاورلان_ورلستور_ورل_ستور_ستور_روليس` | `courlan.urlstore.UrlStore.store_rules` | دالة |
| `كاورلان_ورلستور_ورل_ستور_صفّي_ونفيسيتيد_ورلس` | `courlan.urlstore.UrlStore.filter_unvisited_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_صفّي_ونكنون_ورلس` | `courlan.urlstore.UrlStore.filter_unknown_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_فرّغ_ورلس` | `courlan.urlstore.UrlStore.dump_urls` | دالة |
| `كاورلان_ورلستور_ورل_ستور_هل_كنون` | `courlan.urlstore.UrlStore.is_known` | دالة |
| `كاورلان_ورلستور_ورل_ستور_هل_كنون_دومين` | `courlan.urlstore.UrlStore.is_known_domain` | دالة |
| `كاورلان_ورلستور_ورل_ستور_هل_يكسهاوستيد_دومين` | `courlan.urlstore.UrlStore.is_exhausted_domain` | دالة |
| `كاورلان_ورلستور_ورل_ستور_ونفيسيتيد_ويبسيتيس_رقم` | `courlan.urlstore.UrlStore.unvisited_websites_number` | دالة |
| `كاورلان_ورلستور_ورل_ستور_يستابليش_دونلود_ستشيدول` | `courlan.urlstore.UrlStore.establish_download_schedule` | دالة |
| `كاورلان_ورلستور_ورل_ستور_يملك_بين_فيسيتيد` | `courlan.urlstore.UrlStore.has_been_visited` | دالة |
| `كاورلان_ورلستور_ورل_مسار_صف` | `courlan.urlstore.UrlPathTuple` | دالة |
| `كاورلان_ورلستور_ورل_مسار_صف_مسار` | `courlan.urlstore.UrlPathTuple.path` | دالة |
| `كاورلان_ورلوتيلس_جلب_أساس_ورل` | `courlan.urlutils.get_base_url` | دالة |
| `كاورلان_ورلوتيلس_جلب_اسي_ورل` | `courlan.urlutils.get_ascii_url` | دالة |
| `كاورلان_ورلوتيلس_جلب_تلدينفو` | `courlan.urlutils.get_tldinfo` | دالة |
| `كاورلان_ورلوتيلس_جلب_هوست_اند_مسار` | `courlan.urlutils.get_host_and_path` | دالة |
| `كاورلان_ورلوتيلس_جلب_هوستينفو` | `courlan.urlutils.get_hostinfo` | دالة |
| `كاورلان_ورلوتيلس_صفّي_ورلس` | `courlan.urlutils.filter_urls` | دالة |
| `كاورلان_ورلوتيلس_فيكس_ريلاتيف_ورلس` | `courlan.urlutils.fix_relative_urls` | دالة |
| `كاورلان_ورلوتيلس_هل_كنون_لينك` | `courlan.urlutils.is_known_link` | دالة |
| `كاورلان_ورلوتيلس_هل_يكستيرنال` | `courlan.urlutils.is_external` | دالة |
| `كاورلان_ورلوتيلس_يكستراكت_دومين` | `courlan.urlutils.extract_domain` | دالة |
| `كاورلان_كلين_كونترول_CHARS` | `courlan.clean.CONTROL_CHARS` | ثابت |
| `كاورلان_ورلستور_HAS_BZ2` | `courlan.urlstore.HAS_BZ2` | ثابت |
| `كاورلان_ورلستور_HAS_ZLIB` | `courlan.urlstore.HAS_ZLIB` | ثابت |
