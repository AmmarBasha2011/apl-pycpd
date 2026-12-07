"""مولّد تلقائياً — مكتبة pycpd لـ APL.

مكتبة pycpd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycpd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCPD_FUNCS = {
    "بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون": "pycpd.affine_registration.AffineRegistration",
    "بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_ترانسفورم_بوينت_كلاود": "pycpd.affine_registration.AffineRegistration.transform_point_cloud",
    "بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس": "pycpd.affine_registration.AffineRegistration.get_registration_parameters",
    "بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_حدّث_ترانسفورم": "pycpd.affine_registration.AffineRegistration.update_transform",
    "بيكبد_افين_ريجيستراتيون_افين_ريجيستراتيون_حدّث_فاريانك": "pycpd.affine_registration.AffineRegistration.update_variance",
    "بيكبد_ديفورمابل_ريجيستراتيون_جاوسيان_كيرنيل": "pycpd.deformable_registration.gaussian_kernel",
    "بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون": "pycpd.deformable_registration.DeformableRegistration",
    "بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_ترانسفورم_بوينت_كلاود": "pycpd.deformable_registration.DeformableRegistration.transform_point_cloud",
    "بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس": "pycpd.deformable_registration.DeformableRegistration.get_registration_parameters",
    "بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_حدّث_ترانسفورم": "pycpd.deformable_registration.DeformableRegistration.update_transform",
    "بيكبد_ديفورمابل_ريجيستراتيون_ديفورمابل_ريجيستراتيون_حدّث_فاريانك": "pycpd.deformable_registration.DeformableRegistration.update_variance",
    "بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون": "pycpd.rigid_registration.RigidRegistration",
    "بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_ترانسفورم_بوينت_كلاود": "pycpd.rigid_registration.RigidRegistration.transform_point_cloud",
    "بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس": "pycpd.rigid_registration.RigidRegistration.get_registration_parameters",
    "بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_حدّث_ترانسفورم": "pycpd.rigid_registration.RigidRegistration.update_transform",
    "بيكبد_ريجيد_ريجيستراتيون_ريجيد_ريجيستراتيون_حدّث_فاريانك": "pycpd.rigid_registration.RigidRegistration.update_variance",
    "بيكبد_وتيليتي_هل_بوسيتيف_سيمي_ديفينيت": "pycpd.utility.is_positive_semi_definite",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون": "pycpd.emregistration.EMRegistration",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_ترانسفورم_بوينت_كلاود": "pycpd.emregistration.EMRegistration.transform_point_cloud",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_جلب_ريجيستراتيون_باراميتيرس": "pycpd.emregistration.EMRegistration.get_registration_parameters",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_حدّث_ترانسفورم": "pycpd.emregistration.EMRegistration.update_transform",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_حدّث_فاريانك": "pycpd.emregistration.EMRegistration.update_variance",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_ريجيستير": "pycpd.emregistration.EMRegistration.register",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_كرر": "pycpd.emregistration.EMRegistration.iterate",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_ماكسيميزاتيون": "pycpd.emregistration.EMRegistration.maximization",
    "بيكبد_يمريجيستراتيون_EM_ريجيستراتيون_يكسبيكتاتيون": "pycpd.emregistration.EMRegistration.expectation",
    "بيكبد_يمريجيستراتيون_ينيتياليز_سيجما_2": "pycpd.emregistration.initialize_sigma2",
}

PYCPD_CONSTS = {
}

IMPORT_MODULES = ['pycpd', 'pycpd.affine_registration', 'pycpd.deformable_registration', 'pycpd.emregistration', 'pycpd.rigid_registration', 'pycpd.utility']
IMPORT_CHECK = r"(?<![\w.])(?:pycpd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCPD_HELP = [
    "# pycpd - مكتبة pycpd للغة APL",
]

_PYCPD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycpd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCPD_CONSTS:
        return PYCPD_CONSTS[word]
    if word in PYCPD_FUNCS:
        return PYCPD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCPD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCPD_TOKEN.sub(_pycpd_replace, text)
