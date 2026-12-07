"""مولّد تلقائياً — مكتبة fb_idb لـ APL.

مكتبة Benchmarks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية Benchmarks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FB_IDB_FUNCS = {
    "بينتشماركس_فلور_تيستس_فلور_تيست": "Benchmarks.floor_tests.FloorTest",
    "بينتشماركس_فلور_تيستس_فلور_تيست_تيست_ا_فيليد_شغّل_فيلس_ث_تشيك": "Benchmarks.floor_tests.FloorTest.test_a_failed_run_fails_the_check",
    "بينتشماركس_فلور_تيستس_فلور_تيست_تيست_ا_كاس_ابوف_ث_فلور_باسيس": "Benchmarks.floor_tests.FloorTest.test_a_case_above_the_floor_passes",
    "بينتشماركس_فلور_تيستس_فلور_تيست_تيست_ا_كاس_وهوس_وسيط_هل_وندير_ث_فلور_فيلس": "Benchmarks.floor_tests.FloorTest.test_a_case_whose_median_is_under_the_floor_fails",
    "بينتشماركس_فلور_فيلوريس": "Benchmarks.floor.failures",
    "بينتشماركس_فلور_مين": "Benchmarks.floor.main",
    "بينتشماركس_ينستال_بينتش_RSS_سامبلير": "Benchmarks.install_bench.RSSSampler",
    "بينتشماركس_ينستال_بينتش_RSS_سامبلير_إيقاف": "Benchmarks.install_bench.RSSSampler.stop",
    "بينتشماركس_ينستال_بينتش_RSS_سامبلير_بدء": "Benchmarks.install_bench.RSSSampler.start",
    "بينتشماركس_ينستال_بينتش_اكتب_تار": "Benchmarks.install_bench.write_tar",
    "بينتشماركس_ينستال_بينتش_اكتب_يبا": "Benchmarks.install_bench.write_ipa",
    "بينتشماركس_ينستال_بينتش_باتيرن": "Benchmarks.install_bench.Pattern",
    "بينتشماركس_ينستال_بينتش_بروجريس": "Benchmarks.install_bench.progress",
    "بينتشماركس_ينستال_بينتش_بوسيتيف_صحيح": "Benchmarks.install_bench.positive_int",
    "بينتشماركس_ينستال_بينتش_بويلد_فيكستور": "Benchmarks.install_bench.build_fixture",
    "بينتشماركس_ينستال_بينتش_بيرسينتيل": "Benchmarks.install_bench.percentile",
    "بينتشماركس_ينستال_بينتش_بينتش": "Benchmarks.install_bench.Bench",
    "بينتشماركس_ينستال_بينتش_بينتش_ينستال": "Benchmarks.install_bench.Bench.install",
    "بينتشماركس_ينستال_بينتش_بينتش_ينستاليد_ميسماتش": "Benchmarks.install_bench.Bench.installed_mismatch",
    "بينتشماركس_ينستال_بينتش_تري_بايتات": "Benchmarks.install_bench.tree_bytes",
    "بينتشماركس_ينستال_بينتش_تيستس_RSS_تيستس": "Benchmarks.install_bench_tests.RSSTests",
    "بينتشماركس_ينستال_بينتش_تيستس_RSS_تيستس_تيست_ا_بروسيس_ريدس_اس_نوثينج_وهير_بس_هل_فوربيدين": "Benchmarks.install_bench_tests.RSSTests.test_a_process_reads_as_nothing_where_ps_is_forbidden",
    "بينتشماركس_ينستال_بينتش_تيستس_RSS_تيستس_تيست_ا_سامبلير_ثات_أبداً_ريدس_ريبورتس_نو_بيك": "Benchmarks.install_bench_tests.RSSTests.test_a_sampler_that_never_reads_reports_no_peak",
    "بينتشماركس_ينستال_بينتش_تيستس_RSS_تيستس_تيست_ا_سامبلير_كيبس_ث_هيغيست_ريدينج": "Benchmarks.install_bench_tests.RSSTests.test_a_sampler_keeps_the_highest_reading",
    "بينتشماركس_ينستال_بينتش_تيستس_RSS_تيستس_تيست_ريدس_ا_رونينج_بروسيس_اند_نوثينج_ونك_يت_يملك_جون": "Benchmarks.install_bench_tests.RSSTests.test_reads_a_running_process_and_nothing_once_it_has_gone",
    "بينتشماركس_ينستال_بينتش_تيستس_ارجومينت_تيستس": "Benchmarks.install_bench_tests.ArgumentTests",
    "بينتشماركس_ينستال_بينتش_تيستس_ارجومينت_تيستس_تيست_سيزيس_موست_بي_بوسيتيف": "Benchmarks.install_bench_tests.ArgumentTests.test_sizes_must_be_positive",
    "بينتشماركس_ينستال_بينتش_تيستس_سوماري_تيستس": "Benchmarks.install_bench_tests.SummaryTests",
    "بينتشماركس_ينستال_بينتش_تيستس_سوماري_تيستس_تيست_أسطر_ويثاوت_كولومنس_بارس_إلى_نوثينج": "Benchmarks.install_bench_tests.SummaryTests.test_lines_without_columns_parse_to_nothing",
    "بينتشماركس_ينستال_بينتش_تيستس_سوماري_تيستس_تيست_بارسيس_كومبليتيون_كولومنس": "Benchmarks.install_bench_tests.SummaryTests.test_parses_completion_columns",
    "بينتشماركس_ينستال_بينتش_تيستس_سوماري_تيستس_تيست_بيرسينتيل_ينتيربولاتيس": "Benchmarks.install_bench_tests.SummaryTests.test_percentile_interpolates",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس": "Benchmarks.install_bench_tests.ShapedProxyTests",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس_اسينك_تير_دون": "Benchmarks.install_bench_tests.ShapedProxyTests.asyncTearDown",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس_اسينك_ضبط_وب": "Benchmarks.install_bench_tests.ShapedProxyTests.asyncSetUp",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس_تيست_ادس_ث_راوند_تريب_وقت": "Benchmarks.install_bench_tests.ShapedProxyTests.test_adds_the_round_trip_time",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس_تيست_كابس_باندويدث": "Benchmarks.install_bench_tests.ShapedProxyTests.test_caps_bandwidth",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس_تيست_نافذة_باوندس_ثراوغبوت_إلى_نافذة_بير_راوند_تريب": "Benchmarks.install_bench_tests.ShapedProxyTests.test_window_bounds_throughput_to_window_per_round_trip",
    "بينتشماركس_ينستال_بينتش_تيستس_شابيد_بروكسي_تيستس_راوند_تريب": "Benchmarks.install_bench_tests.ShapedProxyTests.round_trip",
    "بينتشماركس_ينستال_بينتش_تيستس_فيكستور_تيستس": "Benchmarks.install_bench_tests.FixtureTests",
    "بينتشماركس_ينستال_بينتش_تيستس_فيكستور_تيستس_تيست_بادينج_ريتشيس_ث_حجم_ين_فيليس_من_ث_جيفين_حجم": "Benchmarks.install_bench_tests.FixtureTests.test_padding_reaches_the_size_in_files_of_the_given_size",
    "بينتشماركس_ينستال_بينتش_تيستس_فيكستور_تيستس_تيست_يبا_يملك_بيلود_لياوت_ويث_موديس_اند_سيملينكس": "Benchmarks.install_bench_tests.FixtureTests.test_ipa_has_payload_layout_with_modes_and_symlinks",
    "بينتشماركس_ينستال_بينتش_تيستس_فيكستور_تيستس_ضبط_وب": "Benchmarks.install_bench_tests.FixtureTests.setUp",
    "بينتشماركس_ينستال_بينتش_تيستس_كورل_راوت_تيستس": "Benchmarks.install_bench_tests.CurlRouteTests",
    "بينتشماركس_ينستال_بينتش_تيستس_كورل_راوت_تيستس_تيست_ا_فيليد_دونلود_فيلس_ث_ينستال": "Benchmarks.install_bench_tests.CurlRouteTests.test_a_failed_download_fails_the_install",
    "بينتشماركس_ينستال_بينتش_تيستس_كورل_راوت_تيستس_تيست_بيبيس_ث_دونلود_إلى_ث_كلينت_ريدينج_ستدين": "Benchmarks.install_bench_tests.CurlRouteTests.test_pipes_the_download_to_the_client_reading_stdin",
    "بينتشماركس_ينستال_بينتش_تيستس_كورل_راوت_تيستس_شغّل_كورل": "Benchmarks.install_bench_tests.CurlRouteTests.run_curl",
    "بينتشماركس_ينستال_بينتش_تيستس_كورل_راوت_تيستس_ضبط_وب": "Benchmarks.install_bench_tests.CurlRouteTests.setUp",
    "بينتشماركس_ينستال_بينتش_تيستس_كومبانيون_تيستس": "Benchmarks.install_bench_tests.CompanionTests",
    "بينتشماركس_ينستال_بينتش_تيستس_كومبانيون_تيستس_تيست_سيرفيس_عند_ث_بورت_ث_كومبانيون_ريبورتس": "Benchmarks.install_bench_tests.CompanionTests.test_serves_on_the_port_the_companion_reports",
    "بينتشماركس_ينستال_بينتش_تيستس_كومبانيون_تيستس_ضبط_وب": "Benchmarks.install_bench_tests.CompanionTests.setUp",
    "بينتشماركس_ينستال_بينتش_تيستس_يكسكلوسيف_تيستس": "Benchmarks.install_bench_tests.ExclusiveTests",
    "بينتشماركس_ينستال_بينتش_تيستس_يكسكلوسيف_تيستس_تيست_ا_ثانية_شغّل_عند_ث_سام_سيمولاتور_هل_ريفوسيد": "Benchmarks.install_bench_tests.ExclusiveTests.test_a_second_run_on_the_same_simulator_is_refused",
    "بينتشماركس_ينستال_بينتش_تيستس_يكسكلوسيف_تيستس_تيست_ث_سيمولاتور_هل_فري_ونك_ا_شغّل_نهاية": "Benchmarks.install_bench_tests.ExclusiveTests.test_the_simulator_is_free_once_a_run_ends",
    "بينتشماركس_ينستال_بينتش_حشو_بوندل": "Benchmarks.install_bench.pad_bundle",
    "بينتشماركس_ينستال_بينتش_رس_كب": "Benchmarks.install_bench.rss_kb",
    "بينتشماركس_ينستال_بينتش_زستد_بيناري": "Benchmarks.install_bench.zstd_binary",
    "بينتشماركس_ينستال_بينتش_سوماريز": "Benchmarks.install_bench.summarize",
    "بينتشماركس_ينستال_بينتش_سيمكتل": "Benchmarks.install_bench.simctl",
    "بينتشماركس_ينستال_بينتش_سيمولاتور": "Benchmarks.install_bench.simulator",
    "بينتشماركس_ينستال_بينتش_شابيد_بروكسي": "Benchmarks.install_bench.ShapedProxy",
    "بينتشماركس_ينستال_بينتش_شابيد_بروكسي_إيقاف": "Benchmarks.install_bench.ShapedProxy.stop",
    "بينتشماركس_ينستال_بينتش_شابيد_بروكسي_بدء": "Benchmarks.install_bench.ShapedProxy.start",
    "بينتشماركس_ينستال_بينتش_شغّل_ماتريكس": "Benchmarks.install_bench.run_matrix",
    "بينتشماركس_ينستال_بينتش_فيكستور": "Benchmarks.install_bench.Fixture",
    "بينتشماركس_ينستال_بينتش_كسف": "Benchmarks.install_bench.csv",
    "بينتشماركس_ينستال_بينتش_كومبانيون": "Benchmarks.install_bench.Companion",
    "بينتشماركس_ينستال_بينتش_كومبانيون_إيقاف": "Benchmarks.install_bench.Companion.stop",
    "بينتشماركس_ينستال_بينتش_كومبانيون_بيك_رس": "Benchmarks.install_bench.Companion.peak_rss",
    "بينتشماركس_ينستال_بينتش_كومبانيون_سجل_يكسيربت": "Benchmarks.install_bench.Companion.log_excerpt",
    "بينتشماركس_ينستال_بينتش_كومبانيون_كومبليتيون_أسطر": "Benchmarks.install_bench.Companion.completion_lines",
    "بينتشماركس_ينستال_بينتش_كومبليتيون_كولومنس": "Benchmarks.install_bench.completion_columns",
    "بينتشماركس_ينستال_بينتش_لينك": "Benchmarks.install_bench.Link",
    "بينتشماركس_ينستال_بينتش_مين": "Benchmarks.install_bench.main",
    "بينتشماركس_ينستال_بينتش_نهاية_إلى_نهاية_ينستال_بينتش_نهاية_إلى_نهاية_تيستس": "Benchmarks.install_bench_end_to_end.InstallBenchEndToEndTests",
    "بينتشماركس_ينستال_بينتش_نهاية_إلى_نهاية_ينستال_بينتش_نهاية_إلى_نهاية_تيستس_تيست_يفيري_باتيرن_ينستالس": "Benchmarks.install_bench_end_to_end.InstallBenchEndToEndTests.test_every_pattern_installs",
    "بينتشماركس_ينستال_بينتش_هتب_سيرفير": "Benchmarks.install_bench.http_server",
    "بينتشماركس_ينستال_بينتش_يكسكلوسيف": "Benchmarks.install_bench.exclusive",
    "بينتشماركس_ينستال_بينتش_ينستال_ارجف": "Benchmarks.install_bench.install_argv",
}

FB_IDB_CONSTS = {
    "بينتشماركس_فلور_FLOOR_MB_PER_ثانية": "Benchmarks.floor.FLOOR_MB_PER_SECOND",
    "بينتشماركس_ينستال_بينتش_MIB": "Benchmarks.install_bench.MIB",
    "بينتشماركس_ينستال_بينتش_PROXY_READ_BYTES": "Benchmarks.install_bench.PROXY_READ_BYTES",
    "بينتشماركس_ينستال_بينتش_RSS_عينة_ينتيرفال_S": "Benchmarks.install_bench.RSS_SAMPLE_INTERVAL_S",
    "بينتشماركس_ينستال_بينتش_بوندل_ID": "Benchmarks.install_bench.BUNDLE_ID",
    "بينتشماركس_ينستال_بينتش_كومبانيون_READY_مهلة_S": "Benchmarks.install_bench.COMPANION_READY_TIMEOUT_S",
    "بينتشماركس_ينستال_بينتش_كومبليتيون_LINE_WAIT_S": "Benchmarks.install_bench.COMPLETION_LINE_WAIT_S",
}

IMPORT_MODULES = ['Benchmarks', 'Benchmarks.floor', 'Benchmarks.floor_tests', 'Benchmarks.install_bench', 'Benchmarks.install_bench_end_to_end', 'Benchmarks.install_bench_tests']
IMPORT_CHECK = r"(?<![\w.])(?:Benchmarks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FB_IDB_HELP = [
    "# fb_idb - مكتبة Benchmarks للغة APL",
]

_FB_IDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fb_idb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FB_IDB_CONSTS:
        return FB_IDB_CONSTS[word]
    if word in FB_IDB_FUNCS:
        return FB_IDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FB_IDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FB_IDB_TOKEN.sub(_fb_idb_replace, text)
