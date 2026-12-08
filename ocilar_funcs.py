"""مولّد تلقائياً — مكتبة ocilar لـ APL.

مكتبة ocilar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ocilar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OCILAR_FUNCS = {
    "وسيلار_كلينت_سولف_نتيجة": "ocilar.client.SolveResult",
    "وسيلار_كلينت_وسيلار_خطأ": "ocilar.client.OcilarError",
    "وسيلار_كلينت_وسيلار_كلينت": "ocilar.client.OcilarClient",
    "وسيلار_كلينت_وسيلار_كلينت_جلب_بالانك": "ocilar.client.OcilarClient.get_balance",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_اوديو": "ocilar.client.OcilarClient.solve_audio",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_ريكابتشا_ف_2": "ocilar.client.OcilarClient.solve_recaptcha_v2",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_ريكابتشا_ف_3": "ocilar.client.OcilarClient.solve_recaptcha_v3",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_سات": "ocilar.client.OcilarClient.solve_sat",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_كلاودفلار": "ocilar.client.OcilarClient.solve_cloudflare",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_هكابتشا": "ocilar.client.OcilarClient.solve_hcaptcha",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_يماج": "ocilar.client.OcilarClient.solve_image",
    "وسيلار_كلينت_وسيلار_كلينت_سولف_يمس": "ocilar.client.OcilarClient.solve_imss",
    "وسيلار_كلينت_وسيلار_كلينت_هيلو": "ocilar.client.OcilarClient.hello",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_جينيريك": "ocilar.client.OcilarClient.extract_generic",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_دوميسيليو": "ocilar.client.OcilarClient.extract_domicilio",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_كسف": "ocilar.client.OcilarClient.extract_csf",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_كفدي": "ocilar.client.OcilarClient.extract_cfdi",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_كورب": "ocilar.client.OcilarClient.extract_curp",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_نومينا": "ocilar.client.OcilarClient.extract_nomina",
    "وسيلار_كلينت_وسيلار_كلينت_يكستراكت_ين": "ocilar.client.OcilarClient.extract_ine",
    "وسيلار_كلينت_يكستراكت_نتيجة": "ocilar.client.ExtractResult",
}

OCILAR_CONSTS = {
}

IMPORT_MODULES = ['ocilar', 'ocilar.client']
IMPORT_CHECK = r"(?<![\w.])(?:ocilar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OCILAR_HELP = [
    "# ocilar - مكتبة ocilar للغة APL",
]

_OCILAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ocilar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OCILAR_CONSTS:
        return OCILAR_CONSTS[word]
    if word in OCILAR_FUNCS:
        return OCILAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OCILAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OCILAR_TOKEN.sub(_ocilar_replace, text)
