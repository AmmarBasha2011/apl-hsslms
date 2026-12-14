"""مولّد تلقائياً — مكتبة hsslms لـ APL.

مكتبة hsslms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hsslms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HSSLMS_FUNCS = {
    "هسلمس_بيرشس_بيرس_HSS_بريف": "hsslms.pershss.PersHSS_Priv",
    "هسلمس_بيرشس_بيرس_HSS_بريف_ساف": "hsslms.pershss.PersHSS_Priv.save",
    "هسلمس_بيرشس_بيرس_HSS_بريف_سيجن": "hsslms.pershss.PersHSS_Priv.sign",
    "هسلمس_بيرشس_بيرس_HSS_بريف_فروم_ملف": "hsslms.pershss.PersHSS_Priv.from_file",
    "هسلمس_بيرشس_كدف": "hsslms.pershss.kdf",
    "هسلمس_ريستريكتيد_ونبيكلير_ريستريكتيد_لودس": "hsslms.restricted_unpickler.restricted_loads",
    "هسلمس_ريستريكتيد_ونبيكلير_ريستريكتيد_ونبيكلير": "hsslms.restricted_unpickler.RestrictedUnpickler",
    "هسلمس_ريستريكتيد_ونبيكلير_ريستريكتيد_ونبيكلير_جد_كلاس": "hsslms.restricted_unpickler.RestrictedUnpickler.find_class",
    "هسلمس_لمس_LMS_بريف": "hsslms.lms.LMS_Priv",
    "هسلمس_لمس_LMS_بريف_جلب_افيل_سيجناتوريس": "hsslms.lms.LMS_Priv.get_avail_signatures",
    "هسلمس_لمس_LMS_بريف_جين_بوب": "hsslms.lms.LMS_Priv.gen_pub",
    "هسلمس_لمس_LMS_بريف_سيجن": "hsslms.lms.LMS_Priv.sign",
    "هسلمس_لمس_LMS_بوب": "hsslms.lms.LMS_Pub",
    "هسلمس_لمس_LMS_بوب_جلب_بوبكي": "hsslms.lms.LMS_Pub.get_pubkey",
    "هسلمس_لمس_LMS_بوب_فيريفي": "hsslms.lms.LMS_Pub.verify",
    "هسلمس_لمس_LMS_بوب_معلومات": "hsslms.lms.LMS_Pub.info",
    "هسلمس_لمسورابير_LMS_غلاف_بريف": "hsslms.lmswrapper.LMS_Wrapper_Priv",
    "هسلمس_لمسورابير_LMS_غلاف_بريف_ساف": "hsslms.lmswrapper.LMS_Wrapper_Priv.save",
    "هسلمس_لمسورابير_LMS_غلاف_بريف_سيجن": "hsslms.lmswrapper.LMS_Wrapper_Priv.sign",
    "هسلمس_لمسورابير_LMS_غلاف_بريف_فروم_ملف": "hsslms.lmswrapper.LMS_Wrapper_Priv.from_file",
    "هسلمس_لمسورابير_LMS_غلاف_بريف_فيريفي": "hsslms.lmswrapper.LMS_Wrapper_Priv.verify",
    "هسلمس_لمسورابير_كدف": "hsslms.lmswrapper.kdf",
    "هسلمس_لموتس_LM_OTS_بريف": "hsslms.lmots.LM_OTS_Priv",
    "هسلمس_لموتس_LM_OTS_بريف_جين_بوب": "hsslms.lmots.LM_OTS_Priv.gen_pub",
    "هسلمس_لموتس_LM_OTS_بريف_جين_بوب_K": "hsslms.lmots.LM_OTS_Priv.gen_pub_K",
    "هسلمس_لموتس_LM_OTS_بريف_سيجن": "hsslms.lmots.LM_OTS_Priv.sign",
    "هسلمس_لموتس_LM_OTS_بوب": "hsslms.lmots.LM_OTS_Pub",
    "هسلمس_لموتس_LM_OTS_بوب_فيريفي": "hsslms.lmots.LM_OTS_Pub.verify",
    "هسلمس_هس_HSS_بريف": "hsslms.hss.HSS_Priv",
    "هسلمس_هس_HSS_بريف_جلب_افيل_سيجناتوريس": "hsslms.hss.HSS_Priv.get_avail_signatures",
    "هسلمس_هس_HSS_بريف_جين_بوب": "hsslms.hss.HSS_Priv.gen_pub",
    "هسلمس_هس_HSS_بريف_سيجن": "hsslms.hss.HSS_Priv.sign",
    "هسلمس_هس_HSS_بريف_معلومات": "hsslms.hss.HSS_Priv.info",
    "هسلمس_هس_HSS_بوب": "hsslms.hss.HSS_Pub",
    "هسلمس_هس_HSS_بوب_جلب_بوبكي": "hsslms.hss.HSS_Pub.get_pubkey",
    "هسلمس_هس_HSS_بوب_فيريفي": "hsslms.hss.HSS_Pub.verify",
    "هسلمس_هس_HSS_بوب_معلومات": "hsslms.hss.HSS_Pub.info",
    "هسلمس_وتيلس_LMOTS_الجوريثم_TYPE": "hsslms.utils.LMOTS_ALGORITHM_TYPE",
    "هسلمس_وتيلس_LMS_الجوريثم_TYPE": "hsslms.utils.LMS_ALGORITHM_TYPE",
    "هسلمس_وتيلس_فيلور": "hsslms.utils.FAILURE",
    "هسلمس_وتيلس_كسم": "hsslms.utils.cksm",
    "هسلمس_وتيلس_كويف": "hsslms.utils.coef",
    "هسلمس_وتيلس_نص_تاو_32": "hsslms.utils.strTou32",
    "هسلمس_وتيلس_و_16_نص": "hsslms.utils.u16str",
    "هسلمس_وتيلس_و_32_نص": "hsslms.utils.u32str",
    "هسلمس_وتيلس_و_8_نص": "hsslms.utils.u8str",
    "هسلمس_وتيلس_ينفاليد": "hsslms.utils.INVALID",
}

HSSLMS_CONSTS = {
    "هسلمس_بيرشس_بيرس_HSS_بريف_فيليهيدير": "hsslms.pershss.PersHSS_Priv.FILEHEADER",
    "هسلمس_لمس_D_INTR": "hsslms.lms.D_INTR",
    "هسلمس_لمس_D_LEAF": "hsslms.lms.D_LEAF",
    "هسلمس_لمسورابير_LMS_غلاف_بريف_فيليهيدير": "hsslms.lmswrapper.LMS_Wrapper_Priv.FILEHEADER",
    "هسلمس_لموتس_D_MESG": "hsslms.lmots.D_MESG",
    "هسلمس_لموتس_D_PBLC": "hsslms.lmots.D_PBLC",
    "هسلمس_وتيلس_D_INTR": "hsslms.utils.D_INTR",
    "هسلمس_وتيلس_D_LEAF": "hsslms.utils.D_LEAF",
    "هسلمس_وتيلس_D_MESG": "hsslms.utils.D_MESG",
    "هسلمس_وتيلس_D_PBLC": "hsslms.utils.D_PBLC",
}

IMPORT_MODULES = ['hsslms', 'hsslms.hss', 'hsslms.lmots', 'hsslms.lms', 'hsslms.lmswrapper', 'hsslms.pershss', 'hsslms.restricted_unpickler', 'hsslms.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hsslms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HSSLMS_HELP = [
    "# hsslms - مكتبة hsslms للغة APL",
]

_HSSLMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hsslms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HSSLMS_CONSTS:
        return HSSLMS_CONSTS[word]
    if word in HSSLMS_FUNCS:
        return HSSLMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HSSLMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HSSLMS_TOKEN.sub(_hsslms_replace, text)
