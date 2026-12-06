"""مولّد تلقائياً — مكتبة mefikit لـ APL.

مكتبة mefikit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mefikit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEFIKIT_FUNCS = {
    "ميفيكيت_بيانات_كميش_3": "mefikit.data.cmesh3",
    "ميفيكيت_بيانات_وميش_2": "mefikit.data.umesh2",
    "ميفيكيت_بيانات_وميش_3": "mefikit.data.umesh3",
    "ميفيكيت_كونفورمانك_تشيكس": "mefikit.ConformanceChecks",
    "ميفيكيت_مبي_ديستريبوتيد": "mefikit.mpi.distributed",
    "ميفيكيت_مبي_ديستريبوتيد_كونسيرفاتيف_P_0": "mefikit.mpi.DistributedConservativeP0",
    "ميفيكيت_مبي_ديستريبوتيد_كونسيرفاتيف_P_0_ابلي_حدّث": "mefikit.mpi.DistributedConservativeP0.apply_update",
    "ميفيكيت_مبي_ديستريبوتيد_كونسيرفاتيف_P_0_يفال": "mefikit.mpi.DistributedConservativeP0.eval",
    "ميفيكيت_ميفيبي_اجريجات": "mefikit.mefipy.aggregate",
    "ميفيكيت_ميفيبي_بويلد_كميش": "mefikit.mefipy.build_cmesh",
    "ميفيكيت_ميفيبي_ستيتش": "mefikit.mefipy.stitch",
    "ميفيكيت_ميفيبي_كونفورميز": "mefikit.mefipy.conformize",
    "ميفيكيت_ميفيبي_كونكات": "mefikit.mefipy.concat",
    "ميفيكيت_ميفيبي_ميد_ستيب_معلومات": "mefikit.mefipy.MedStepInfo",
    "ميفيكيت_ميفيبي_ميد_فيلد_معلومات": "mefikit.mefipy.MedFieldInfo",
    "ميفيكيت_ميفيبي_ميد_ملف": "mefikit.mefipy.MedFile",
    "ميفيكيت_ميفيبي_ميد_ملف_اقرأ": "mefikit.mefipy.MedFile.read",
    "ميفيكيت_ميفيبي_ميد_ملف_اقرأ_ميش": "mefikit.mefipy.MedFile.read_mesh",
    "ميفيكيت_ميفيبي_ميد_ملف_اكتب": "mefikit.mefipy.MedFile.write",
    "ميفيكيت_ميفيبي_ميد_ملف_ستروكتور": "mefikit.mefipy.MedFileStructure",
    "ميفيكيت_ميفيبي_ميد_ملف_عناصر": "mefikit.mefipy.MedFile.items",
    "ميفيكيت_ميفيبي_ميد_ملف_قيم": "mefikit.mefipy.MedFile.values",
    "ميفيكيت_ميفيبي_ميد_ملف_مفاتيح": "mefikit.mefipy.MedFile.keys",
    "ميفيكيت_ميفيبي_ميد_ملف_ينسبيكت": "mefikit.mefipy.MedFile.inspect",
    "ميفيكيت_ميفيبي_ميد_ميش_معلومات": "mefikit.mefipy.MedMeshInfo",
    "ميفيكيت_ميفيبي_هل_كونفورم": "mefikit.mefipy.is_conform",
    "ميفيكيت_يملك": "mefikit.has",
}

MEFIKIT_CONSTS = {
    "ميفيكيت_كونفورمانك_تشيكس_FACE_وفيرلاب": "mefikit.ConformanceChecks.FACE_OVERLAP",
    "ميفيكيت_كونفورمانك_تشيكس_FAST": "mefikit.ConformanceChecks.FAST",
    "ميفيكيت_كونفورمانك_تشيكس_FULL": "mefikit.ConformanceChecks.FULL",
    "ميفيكيت_كونفورمانك_تشيكس_NONE": "mefikit.ConformanceChecks.NONE",
    "ميفيكيت_كونفورمانك_تشيكس_بوتيرفلي": "mefikit.ConformanceChecks.BUTTERFLY",
    "ميفيكيت_كونفورمانك_تشيكس_توبولوجي": "mefikit.ConformanceChecks.TOPOLOGY",
    "ميفيكيت_كونفورمانك_تشيكس_ينتيرسيكتيونس": "mefikit.ConformanceChecks.INTERSECTIONS",
}

IMPORT_MODULES = ['mefikit', 'mefikit.data', 'mefikit.io', 'mefikit.mefipy', 'mefikit.mpi']
IMPORT_CHECK = r"(?<![\w.])(?:mefikit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEFIKIT_HELP = [
    "# mefikit - مكتبة mefikit للغة APL",
]

_MEFIKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mefikit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEFIKIT_CONSTS:
        return MEFIKIT_CONSTS[word]
    if word in MEFIKIT_FUNCS:
        return MEFIKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEFIKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEFIKIT_TOKEN.sub(_mefikit_replace, text)
