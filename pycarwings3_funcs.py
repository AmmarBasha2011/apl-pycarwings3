"""مولّد تلقائياً — مكتبة pycarwings3 لـ APL.

مكتبة pycarwings3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycarwings3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCARWINGS3_FUNCS = {
    "بيكاروينجس_3_بيكاروينجس_3_سيسيون": "pycarwings3.pycarwings3.Session",
    "بيكاروينجس_3_بيكاروينجس_3_سيسيون_جلب_ليف": "pycarwings3.pycarwings3.Session.get_leaf",
    "بيكاروينجس_3_بيكاروينجس_3_سيسيون_كونيكت": "pycarwings3.pycarwings3.Session.connect",
    "بيكاروينجس_3_بيكاروينجس_3_كاروينجس_خطأ": "pycarwings3.pycarwings3.CarwingsError",
    "بيكاروينجس_3_بيكاروينجس_3_ليف": "pycarwings3.pycarwings3.Leaf",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_إيقاف_كليمات_كونترول": "pycarwings3.pycarwings3.Leaf.stop_climate_control",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_بدء_تشارجينج": "pycarwings3.pycarwings3.Leaf.start_charging",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_بدء_كليمات_كونترول": "pycarwings3.pycarwings3.Leaf.start_climate_control",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_إيقاف_كليمات_كونترول_نتيجة": "pycarwings3.pycarwings3.Leaf.get_stop_climate_control_result",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_بدء_كليمات_كونترول_نتيجة": "pycarwings3.pycarwings3.Leaf.get_start_climate_control_result",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_دريفينج_اناليسيس": "pycarwings3.pycarwings3.Leaf.get_driving_analysis",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_ستاتوس_فروم_حدّث": "pycarwings3.pycarwings3.Leaf.get_status_from_update",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_ستاتوس_فروم_لوكاتيون": "pycarwings3.pycarwings3.Leaf.get_status_from_location",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_كليمات_كونترول_ستشيدول": "pycarwings3.pycarwings3.Leaf.get_climate_control_schedule",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_لاتيست_باتيري_ستاتوس": "pycarwings3.pycarwings3.Leaf.get_latest_battery_status",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_لاتيست_هفاك_ستاتوس": "pycarwings3.pycarwings3.Leaf.get_latest_hvac_status",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_جلب_يليكتريك_معدل_سيمولاتيون": "pycarwings3.pycarwings3.Leaf.get_electric_rate_simulation",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_حدّث_ستشيدوليد_كليمات_كونترول": "pycarwings3.pycarwings3.Leaf.update_scheduled_climate_control",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_ريكويست_حدّث": "pycarwings3.pycarwings3.Leaf.request_update",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_ريكويست_لوكاتيون": "pycarwings3.pycarwings3.Leaf.request_location",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_ستشيدول_كليمات_كونترول": "pycarwings3.pycarwings3.Leaf.schedule_climate_control",
    "بيكاروينجس_3_بيكاروينجس_3_ليف_كانسيل_ستشيدوليد_كليمات_كونترول": "pycarwings3.pycarwings3.Leaf.cancel_scheduled_climate_control",
    "بيكاروينجس_3_بيكاروينجس_3_ينكريبت_ايس_باسورد": "pycarwings3.pycarwings3.encrypt_aes_password",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_إيقاف_كليمات_كونترول_ريسبونس": "pycarwings3.responses.CarwingsStopClimateControlResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_باتيري_ستاتوس_ريسبونس": "pycarwings3.responses.CarwingsBatteryStatusResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_بدء_كليمات_كونترول_ريسبونس": "pycarwings3.responses.CarwingsStartClimateControlResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_دريفينج_اناليسيس_ريسبونس": "pycarwings3.responses.CarwingsDrivingAnalysisResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_ريسبونس": "pycarwings3.responses.CarwingsResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_كليمات_كونترول_ستشيدول_ريسبونس": "pycarwings3.responses.CarwingsClimateControlScheduleResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_لاتيست_باتيري_ستاتوس_ريسبونس": "pycarwings3.responses.CarwingsLatestBatteryStatusResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_لاتيست_كليمات_كونترول_ستاتوس_ريسبونس": "pycarwings3.responses.CarwingsLatestClimateControlStatusResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_لوجين_ريسبونس": "pycarwings3.responses.CarwingsLoginResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_مي_كار_فيندير_ريسبونس": "pycarwings3.responses.CarwingsMyCarFinderResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_يليكتريك_معدل_سيمولاتيون_ريسبونس": "pycarwings3.responses.CarwingsElectricRateSimulationResponse",
    "بيكاروينجس_3_ريسبونسيس_كاروينجس_ينيتيال_اب_ريسبونس": "pycarwings3.responses.CarwingsInitialAppResponse",
    "بيكاروينجس_3_ريسبونسيس_نو_بيانات_خطأ": "pycarwings3.responses.NoDataError",
}

PYCARWINGS3_CONSTS = {
    "بيكاروينجس_3_بيكاروينجس_3_AES_IV": "pycarwings3.pycarwings3.AES_IV",
    "بيكاروينجس_3_بيكاروينجس_3_AES_KEY": "pycarwings3.pycarwings3.AES_KEY",
    "بيكاروينجس_3_بيكاروينجس_3_BASE_URL": "pycarwings3.pycarwings3.BASE_URL",
}

IMPORT_MODULES = ['pycarwings3', 'pycarwings3.pycarwings3', 'pycarwings3.responses']
IMPORT_CHECK = r"(?<![\w.])(?:pycarwings3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCARWINGS3_HELP = [
    "# pycarwings3 - مكتبة pycarwings3 للغة APL",
]

_PYCARWINGS3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycarwings3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCARWINGS3_CONSTS:
        return PYCARWINGS3_CONSTS[word]
    if word in PYCARWINGS3_FUNCS:
        return PYCARWINGS3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCARWINGS3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCARWINGS3_TOKEN.sub(_pycarwings3_replace, text)
