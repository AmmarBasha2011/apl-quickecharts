"""مولّد تلقائياً — مكتبة quickecharts لـ APL.

مكتبة QuickEcharts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية QuickEcharts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QUICKECHARTS_FUNCS = {
    "كويك_يتشارتس_تشارتس_JS_جرادينت_اري_فيل": "QuickEcharts.Charts.JS_GradientAreaFill",
    "كويك_يتشارتس_تشارتس_اري": "QuickEcharts.Charts.Area",
    "كويك_يتشارتس_تشارتس_انيماتيون": "QuickEcharts.Charts.Animation",
    "كويك_يتشارتس_تشارتس_بار": "QuickEcharts.Charts.Bar",
    "كويك_يتشارتس_تشارتس_بار_3_D": "QuickEcharts.Charts.Bar3D",
    "كويك_يتشارتس_تشارتس_باراليل": "QuickEcharts.Charts.Parallel",
    "كويك_يتشارتس_تشارتس_بوكس_بلوت": "QuickEcharts.Charts.BoxPlot",
    "كويك_يتشارتس_تشارتس_بولارس_اجريجاتيون": "QuickEcharts.Charts.PolarsAggregation",
    "كويك_يتشارتس_تشارتس_بي": "QuickEcharts.Charts.Pie",
    "كويك_يتشارتس_تشارتس_جلب_تولبوكس_خيارات": "QuickEcharts.Charts.get_toolbox_options",
    "كويك_يتشارتس_تشارتس_جلب_تيتل_خيارات": "QuickEcharts.Charts.get_title_options",
    "كويك_يتشارتس_تشارتس_جلب_داتازوم_خيارات": "QuickEcharts.Charts.get_datazoom_options",
    "كويك_يتشارتس_تشارتس_دونوت": "QuickEcharts.Charts.Donut",
    "كويك_يتشارتس_تشارتس_ديسبلي_بلوتس_جريد": "QuickEcharts.Charts.display_plots_grid",
    "كويك_يتشارتس_تشارتس_دينسيتي": "QuickEcharts.Charts.Density",
    "كويك_يتشارتس_تشارتس_رادار": "QuickEcharts.Charts.Radar",
    "كويك_يتشارتس_تشارتس_روسيتيب": "QuickEcharts.Charts.Rosetype",
    "كويك_يتشارتس_تشارتس_ريفير": "QuickEcharts.Charts.River",
    "كويك_يتشارتس_تشارتس_ستاكيد_اري": "QuickEcharts.Charts.StackedArea",
    "كويك_يتشارتس_تشارتس_ستاكيد_بار": "QuickEcharts.Charts.StackedBar",
    "كويك_يتشارتس_تشارتس_ستاكيد_ستيب": "QuickEcharts.Charts.StackedStep",
    "كويك_يتشارتس_تشارتس_ستاكيد_سطر": "QuickEcharts.Charts.StackedLine",
    "كويك_يتشارتس_تشارتس_ستيب": "QuickEcharts.Charts.Step",
    "كويك_يتشارتس_تشارتس_سطر": "QuickEcharts.Charts.Line",
    "كويك_يتشارتس_تشارتس_سكاتير": "QuickEcharts.Charts.Scatter",
    "كويك_يتشارتس_تشارتس_سكاتير_3_D": "QuickEcharts.Charts.Scatter3D",
    "كويك_يتشارتس_تشارتس_فاسيت_جريد_قيم": "QuickEcharts.Charts.FacetGridValues",
    "كويك_يتشارتس_تشارتس_فونيل": "QuickEcharts.Charts.Funnel",
    "كويك_يتشارتس_تشارتس_كاب_ريكوردس": "QuickEcharts.Charts.cap_records",
    "كويك_يتشارتس_تشارتس_كلمة_كلاود": "QuickEcharts.Charts.WordCloud",
    "كويك_يتشارتس_تشارتس_كوبولا": "QuickEcharts.Charts.Copula",
    "كويك_يتشارتس_تشارتس_كوبولا_3_D": "QuickEcharts.Charts.Copula3D",
    "كويك_يتشارتس_تشارتس_كونفيجور_جلوبال_تشارت_خيارات": "QuickEcharts.Charts.configure_global_chart_options",
    "كويك_يتشارتس_تشارتس_كونفيجور_ليجيند_خيارات": "QuickEcharts.Charts.configure_legend_options",
    "كويك_يتشارتس_تشارتس_كونفيجور_ماركلينيس": "QuickEcharts.Charts.configure_marklines",
    "كويك_يتشارتس_تشارتس_نوميريك_ترانسفورماتيون": "QuickEcharts.Charts.NumericTransformation",
    "كويك_يتشارتس_تشارتس_هيتماب": "QuickEcharts.Charts.Heatmap",
    "كويك_يتشارتس_تشارتس_هيستوجرام": "QuickEcharts.Charts.Histogram",
    "كويك_يتشارتس_تشارتس_ينيتياليز_خيارات": "QuickEcharts.Charts.initialize_options",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_اري": "QuickEcharts.test_functions.test_Area",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بار": "QuickEcharts.test_functions.test_Bar",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بار_3_D": "QuickEcharts.test_functions.test_Bar3D",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_باراليل": "QuickEcharts.test_functions.test_Parallel",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بوكس_بلوت": "QuickEcharts.test_functions.test_BoxPlot",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_سد": "QuickEcharts.test_functions.test_PolarsAggregation_sd",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_سكيو": "QuickEcharts.test_functions.test_PolarsAggregation_skew",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_كف": "QuickEcharts.test_functions.test_PolarsAggregation_cv",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_كورت": "QuickEcharts.test_functions.test_PolarsAggregation_kurt",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_متوسط": "QuickEcharts.test_functions.test_PolarsAggregation_mean",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_مجموع": "QuickEcharts.test_functions.test_PolarsAggregation_sum",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بولارس_اجريجاتيون_وسيط": "QuickEcharts.test_functions.test_PolarsAggregation_median",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_بي": "QuickEcharts.test_functions.test_Pie",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_دونوت": "QuickEcharts.test_functions.test_Donut",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_دينسيتي": "QuickEcharts.test_functions.test_Density",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_رادار": "QuickEcharts.test_functions.test_Radar",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_روسيتيب": "QuickEcharts.test_functions.test_Rosetype",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_ريفير": "QuickEcharts.test_functions.test_River",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_ستاكيد_اري": "QuickEcharts.test_functions.test_StackedArea",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_ستاكيد_بار": "QuickEcharts.test_functions.test_StackedBar",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_ستاكيد_ستيب": "QuickEcharts.test_functions.test_StackedStep",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_ستاكيد_سطر": "QuickEcharts.test_functions.test_StackedLine",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_ستيب": "QuickEcharts.test_functions.test_Step",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_سطر": "QuickEcharts.test_functions.test_Line",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_سكاتير": "QuickEcharts.test_functions.test_Scatter",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_سكاتير_3_D": "QuickEcharts.test_functions.test_Scatter3D",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_فاسيت_جريد_قيم": "QuickEcharts.test_functions.test_FacetGridValues",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_فونيل": "QuickEcharts.test_functions.test_Funnel",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_كلمة_كلاود": "QuickEcharts.test_functions.test_WordCloud",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_كوبولا": "QuickEcharts.test_functions.test_Copula",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_كوبولا_3_D": "QuickEcharts.test_functions.test_Copula3D",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_نوميريك_ترانسفورماتيون_اسينه": "QuickEcharts.test_functions.test_NumericTransformation_asinh",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_نوميريك_ترانسفورماتيون_بيرك_رانك": "QuickEcharts.test_functions.test_NumericTransformation_perc_rank",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_نوميريك_ترانسفورماتيون_سجل": "QuickEcharts.test_functions.test_NumericTransformation_log",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_نوميريك_ترانسفورماتيون_سقرت": "QuickEcharts.test_functions.test_NumericTransformation_sqrt",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_نوميريك_ترانسفورماتيون_لوجمين": "QuickEcharts.test_functions.test_NumericTransformation_logmin",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_هيتماب": "QuickEcharts.test_functions.test_Heatmap",
    "كويك_يتشارتس_تيست_فونكتيونس_تيست_هيستوجرام": "QuickEcharts.test_functions.test_Histogram",
    "كويك_يتشارتس_شغّل_اب": "QuickEcharts.run_app",
    "كويك_يتشارتس_شيني_اب_اب_سيرفير": "QuickEcharts.shiny_app.app.server",
    "كويك_يتشارتس_شيني_اب_اب_شغّل_اب": "QuickEcharts.shiny_app.app.run_app",
}

QUICKECHARTS_CONSTS = {
}

IMPORT_MODULES = ['QuickEcharts', 'QuickEcharts.Charts', 'QuickEcharts.shiny_app.app', 'QuickEcharts.test_functions']
IMPORT_CHECK = r"(?<![\w.])(?:QuickEcharts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QUICKECHARTS_HELP = [
    "# quickecharts - مكتبة QuickEcharts للغة APL",
]

_QUICKECHARTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _quickecharts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QUICKECHARTS_CONSTS:
        return QUICKECHARTS_CONSTS[word]
    if word in QUICKECHARTS_FUNCS:
        return QUICKECHARTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QUICKECHARTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QUICKECHARTS_TOKEN.sub(_quickecharts_replace, text)
