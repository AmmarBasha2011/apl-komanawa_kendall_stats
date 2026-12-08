"""مولّد تلقائياً — مكتبة komanawa_kendall_stats لـ APL.

مكتبة komanawa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية komanawa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KOMANAWA_KENDALL_STATS_FUNCS = {
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_جلب_كولورس": "komanawa.kendall_stats.mann_kendall.get_colors",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_سيسونال_كيندال": "komanawa.kendall_stats.mann_kendall.SeasonalKendall",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_سيسونال_كيندال_بلوت_بيانات": "komanawa.kendall_stats.mann_kendall.SeasonalKendall.plot_data",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_سيسونال_كيندال_كالك_سينسلوب": "komanawa.kendall_stats.mann_kendall.SeasonalKendall.calc_senslope",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_مان_كيندال": "komanawa.kendall_stats.mann_kendall.MannKendall",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_مان_كيندال_بلوت_بيانات": "komanawa.kendall_stats.mann_kendall.MannKendall.plot_data",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_مان_كيندال_طبّق_تريند": "komanawa.kendall_stats.mann_kendall.MannKendall.map_trend",
    "كوماناوا_كيندال_إحصاءات_مان_كيندال_مان_كيندال_كالك_سينسلوب": "komanawa.kendall_stats.mann_kendall.MannKendall.calc_senslope",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_سيسونال_مولتي_جزء_كيندال": "komanawa.kendall_stats.multi_part_kendall.SeasonalMultiPartKendall",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_سيسونال_مولتي_جزء_كيندال_فروم_ملف": "komanawa.kendall_stats.multi_part_kendall.SeasonalMultiPartKendall.from_file",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_إلى_ملف": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.to_file",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_برينت_مك_ديفس": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.print_mk_diffs",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_بلوت_اكسيبتابل_مطابقات": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.plot_acceptable_matches",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_بلوت_بيانات_فروم_بريكبوينتس": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.plot_data_from_breakpoints",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_جلب_اكسيبتابل_مطابقات": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.get_acceptable_matches",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_جلب_بيانات_فروم_بريكبوينتس": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.get_data_from_breakpoints",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_جلب_كل_مطابقات": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.get_all_matches",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_جلب_ماكسز_بريكبوينتس": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.get_maxz_breakpoints",
    "كوماناوا_كيندال_إحصاءات_مولتي_جزء_كيندال_مولتي_جزء_كيندال_فروم_ملف": "komanawa.kendall_stats.multi_part_kendall.MultiPartKendall.from_file",
    "كوماناوا_كيندال_إحصاءات_وتيلس_يستيمات_رونتيم": "komanawa.kendall_stats.utils.estimate_runtime",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_تشيك_ستيب_نافذة_تيميت_تيست": "komanawa.kendall_stats.time_tests_check_step_window.timeit_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_تشيك_ستيب_نافذة_شغّل_وقت_تيست": "komanawa.kendall_stats.time_tests_check_step_window.run_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_تشيك_ستيب_نافذة_مولتي_جزء_كيندال_2_جزء_وقت_تيست": "komanawa.kendall_stats.time_tests_check_step_window.MultiPartKendall_2part_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_تيست_كل_فونكتيونس": "komanawa.kendall_stats.time_tests.test_all_functions",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_تيميت_تيست": "komanawa.kendall_stats.time_tests.timeit_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_سيسونال_كيندال_وقت_تيست": "komanawa.kendall_stats.time_tests.SeasonalKendall_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_سيسونال_مولتي_جزء_كيندال_2_جزء_وقت_تيست": "komanawa.kendall_stats.time_tests.SeasonalMultiPartKendall_2part_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_سيسونال_مولتي_جزء_كيندال_3_جزء_وقت_تيست": "komanawa.kendall_stats.time_tests.SeasonalMultiPartKendall_3part_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_شغّل_وقت_تيست": "komanawa.kendall_stats.time_tests.run_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_مان_كيندال_وقت_تيست": "komanawa.kendall_stats.time_tests.MannKendall_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_مولتي_جزء_كيندال_2_جزء_وقت_تيست": "komanawa.kendall_stats.time_tests.MultiPartKendall_2part_time_test",
    "كوماناوا_كيندال_إحصاءات_وقت_تيستس_مولتي_جزء_كيندال_3_جزء_وقت_تيست": "komanawa.kendall_stats.time_tests.MultiPartKendall_3part_time_test",
    "كوماناوا_كيندال_إحصاءات_يكسامبل_بيانات_ماك_سيسونال_بيانات": "komanawa.kendall_stats.example_data.make_seasonal_data",
    "كوماناوا_كيندال_إحصاءات_يكسامبل_بيانات_ماك_سيسونال_مولتيبارت_بارابوليك": "komanawa.kendall_stats.example_data.make_seasonal_multipart_parabolic",
    "كوماناوا_كيندال_إحصاءات_يكسامبل_بيانات_ماك_سيسونال_مولتيبارت_شارب_تشانج": "komanawa.kendall_stats.example_data.make_seasonal_multipart_sharp_change",
    "كوماناوا_كيندال_إحصاءات_يكسامبل_بيانات_ماك_مولتيبارت_بارابوليك_بيانات": "komanawa.kendall_stats.example_data.make_multipart_parabolic_data",
    "كوماناوا_كيندال_إحصاءات_يكسامبل_بيانات_ماك_مولتيبارت_شارب_تشانج_بيانات": "komanawa.kendall_stats.example_data.make_multipart_sharp_change_data",
    "كوماناوا_كيندال_إحصاءات_يكسامبل_بيانات_ماك_ينكريسينج_ديكريسينج_بيانات": "komanawa.kendall_stats.example_data.make_increasing_decreasing_data",
}

KOMANAWA_KENDALL_STATS_CONSTS = {
}

IMPORT_MODULES = ['komanawa', 'komanawa.kendall_stats.example_data', 'komanawa.kendall_stats.mann_kendall', 'komanawa.kendall_stats.multi_part_kendall', 'komanawa.kendall_stats.time_tests', 'komanawa.kendall_stats.time_tests_check_step_window', 'komanawa.kendall_stats.utils']
IMPORT_CHECK = r"(?<![\w.])(?:komanawa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KOMANAWA_KENDALL_STATS_HELP = [
    "# komanawa_kendall_stats - مكتبة komanawa للغة APL",
]

_KOMANAWA_KENDALL_STATS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _komanawa_kendall_stats_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KOMANAWA_KENDALL_STATS_CONSTS:
        return KOMANAWA_KENDALL_STATS_CONSTS[word]
    if word in KOMANAWA_KENDALL_STATS_FUNCS:
        return KOMANAWA_KENDALL_STATS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KOMANAWA_KENDALL_STATS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KOMANAWA_KENDALL_STATS_TOKEN.sub(_komanawa_kendall_stats_replace, text)
