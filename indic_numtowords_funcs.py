"""مولّد تلقائياً — مكتبة indic_numtowords لـ APL.

مكتبة indic_numtowords للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية indic_numtowords، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INDIC_NUMTOWORDS_FUNCS = {
    "ينديك_نومتوردس_اسم_كاردينال_كونفيرت": "indic_numtowords.asm.cardinal.convert",
    "ينديك_نومتوردس_اسم_وتيلس_كومبين": "indic_numtowords.asm.utils.combine",
    "ينديك_نومتوردس_بركس_كاردينال_بروسيس_نص": "indic_numtowords.brx.cardinal.process_text",
    "ينديك_نومتوردس_بركس_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.brx.cardinal.convert_to_text",
    "ينديك_نومتوردس_بركس_وتيلس_قسّم_رقم": "indic_numtowords.brx.utils.split_number",
    "ينديك_نومتوردس_بركس_وتيلس_كومبين": "indic_numtowords.brx.utils.combine",
    "ينديك_نومتوردس_بون_كاردينال_كونفيرت": "indic_numtowords.pun.cardinal.convert",
    "ينديك_نومتوردس_بون_وتيلس_كومبين": "indic_numtowords.pun.utils.combine",
    "ينديك_نومتوردس_بين_كاردينال_كونفيرت": "indic_numtowords.ben.cardinal.convert",
    "ينديك_نومتوردس_بين_وتيلس_كومبين": "indic_numtowords.ben.utils.combine",
    "ينديك_نومتوردس_تام_كاردينال_كونفيرت": "indic_numtowords.tam.cardinal.convert",
    "ينديك_نومتوردس_تام_وتيلس_كومبين": "indic_numtowords.tam.utils.combine",
    "ينديك_نومتوردس_تيل_كاردينال_كونفيرت": "indic_numtowords.tel.cardinal.convert",
    "ينديك_نومتوردس_تيل_وتيلس_كومبين": "indic_numtowords.tel.utils.combine",
    "ينديك_نومتوردس_جوج_كاردينال_كونفيرت": "indic_numtowords.guj.cardinal.convert",
    "ينديك_نومتوردس_جوج_وتيلس_كومبين": "indic_numtowords.guj.utils.combine",
    "ينديك_نومتوردس_دوي_كاردينال_بروسيس_نص": "indic_numtowords.doi.cardinal.process_text",
    "ينديك_نومتوردس_دوي_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.doi.cardinal.convert_to_text",
    "ينديك_نومتوردس_دوي_وتيلس_قسّم_رقم": "indic_numtowords.doi.utils.split_number",
    "ينديك_نومتوردس_دوي_وتيلس_كومبين": "indic_numtowords.doi.utils.combine",
    "ينديك_نومتوردس_سات_كاردينال_بروسيس_نص": "indic_numtowords.sat.cardinal.process_text",
    "ينديك_نومتوردس_سات_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.sat.cardinal.convert_to_text",
    "ينديك_نومتوردس_سات_وتيلس_قسّم_رقم": "indic_numtowords.sat.utils.split_number",
    "ينديك_نومتوردس_سات_وتيلس_كومبين": "indic_numtowords.sat.utils.combine",
    "ينديك_نومتوردس_سان_كاردينال_بروسيس_نص": "indic_numtowords.san.cardinal.process_text",
    "ينديك_نومتوردس_سان_كاردينال_كومبين_مورفيميس": "indic_numtowords.san.cardinal.combine_morphemes",
    "ينديك_نومتوردس_سان_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.san.cardinal.convert_to_text",
    "ينديك_نومتوردس_سان_وتيلس_قسّم_رقم": "indic_numtowords.san.utils.split_number",
    "ينديك_نومتوردس_سان_وتيلس_كومبين": "indic_numtowords.san.utils.combine",
    "ينديك_نومتوردس_سين_كاردينال_بروسيس_نص": "indic_numtowords.sin.cardinal.process_text",
    "ينديك_نومتوردس_سين_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.sin.cardinal.convert_to_text",
    "ينديك_نومتوردس_سين_وتيلس_قسّم_رقم": "indic_numtowords.sin.utils.split_number",
    "ينديك_نومتوردس_سين_وتيلس_كومبين": "indic_numtowords.sin.utils.combine",
    "ينديك_نومتوردس_كاس_كاردينال_بروسيس_نص": "indic_numtowords.kas.cardinal.process_text",
    "ينديك_نومتوردس_كاس_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.kas.cardinal.convert_to_text",
    "ينديك_نومتوردس_كاس_وتيلس_قسّم_رقم": "indic_numtowords.kas.utils.split_number",
    "ينديك_نومتوردس_كاس_وتيلس_كومبين": "indic_numtowords.kas.utils.combine",
    "ينديك_نومتوردس_كان_كاردينال_كونفيرت": "indic_numtowords.kan.cardinal.convert",
    "ينديك_نومتوردس_كوك_كاردينال_بروسيس_نص": "indic_numtowords.kok.cardinal.process_text",
    "ينديك_نومتوردس_كوك_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.kok.cardinal.convert_to_text",
    "ينديك_نومتوردس_كوك_وتيلس_قسّم_رقم": "indic_numtowords.kok.utils.split_number",
    "ينديك_نومتوردس_كوك_وتيلس_كومبين": "indic_numtowords.kok.utils.combine",
    "ينديك_نومتوردس_مار_كاردينال_كونفيرت": "indic_numtowords.mar.cardinal.convert",
    "ينديك_نومتوردس_مار_وتيلس_كومبين": "indic_numtowords.mar.utils.combine",
    "ينديك_نومتوردس_مال_كاردينال_كونفيرت": "indic_numtowords.mal.cardinal.convert",
    "ينديك_نومتوردس_مال_وتيلس_كومبين": "indic_numtowords.mal.utils.combine",
    "ينديك_نومتوردس_مني_كاردينال_بروسيس_نص": "indic_numtowords.mni.cardinal.process_text",
    "ينديك_نومتوردس_مني_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.mni.cardinal.convert_to_text",
    "ينديك_نومتوردس_مني_وتيلس_قسّم_رقم": "indic_numtowords.mni.utils.split_number",
    "ينديك_نومتوردس_مني_وتيلس_كومبين": "indic_numtowords.mni.utils.combine",
    "ينديك_نومتوردس_مي_كاردينال_بروسيس_نص": "indic_numtowords.mai.cardinal.process_text",
    "ينديك_نومتوردس_مي_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.mai.cardinal.convert_to_text",
    "ينديك_نومتوردس_مي_وتيلس_قسّم_رقم": "indic_numtowords.mai.utils.split_number",
    "ينديك_نومتوردس_مي_وتيلس_كومبين": "indic_numtowords.mai.utils.combine",
    "ينديك_نومتوردس_نومتوردس_أضف_فارياتيون": "indic_numtowords.numtowords.add_variation",
    "ينديك_نومتوردس_نومتوردس_جلب_فارياتيونس": "indic_numtowords.numtowords.get_variations",
    "ينديك_نومتوردس_نومتوردس_نوم_2_كلمات": "indic_numtowords.numtowords.num2words",
    "ينديك_نومتوردس_نومتوردس_نوم_2_كلمات_يكستينديد": "indic_numtowords.numtowords.num2words_extended",
    "ينديك_نومتوردس_نيب_كاردينال_بروسيس_نص": "indic_numtowords.nep.cardinal.process_text",
    "ينديك_نومتوردس_نيب_كاردينال_كونفيرت_إلى_نص": "indic_numtowords.nep.cardinal.convert_to_text",
    "ينديك_نومتوردس_نيب_وتيلس_قسّم_رقم": "indic_numtowords.nep.utils.split_number",
    "ينديك_نومتوردس_نيب_وتيلس_كومبين": "indic_numtowords.nep.utils.combine",
    "ينديك_نومتوردس_هين_كاردينال_كونفيرت": "indic_numtowords.hin.cardinal.convert",
    "ينديك_نومتوردس_هين_وتيلس_كومبين": "indic_numtowords.hin.utils.combine",
    "ينديك_نومتوردس_ورد_كاردينال_كونفيرت": "indic_numtowords.urd.cardinal.convert",
    "ينديك_نومتوردس_ورد_وتيلس_كومبين": "indic_numtowords.urd.utils.combine",
    "ينديك_نومتوردس_وري_كاردينال_كونفيرت": "indic_numtowords.ori.cardinal.convert",
    "ينديك_نومتوردس_وري_وتيلس_كومبين": "indic_numtowords.ori.utils.combine",
    "ينديك_نومتوردس_ينج_كاردينال_كونفيرت": "indic_numtowords.eng.cardinal.convert",
    "ينديك_نومتوردس_ينج_وتيلس_كومبين": "indic_numtowords.eng.utils.combine",
}

INDIC_NUMTOWORDS_CONSTS = {
}

IMPORT_MODULES = ['indic_numtowords', 'indic_numtowords.asm.cardinal', 'indic_numtowords.asm.utils', 'indic_numtowords.ben.cardinal', 'indic_numtowords.ben.utils', 'indic_numtowords.brx.cardinal', 'indic_numtowords.brx.utils', 'indic_numtowords.doi.cardinal', 'indic_numtowords.doi.utils', 'indic_numtowords.eng.cardinal', 'indic_numtowords.eng.utils', 'indic_numtowords.guj.cardinal', 'indic_numtowords.guj.utils', 'indic_numtowords.hin.cardinal', 'indic_numtowords.hin.utils', 'indic_numtowords.kan.cardinal', 'indic_numtowords.kas.cardinal', 'indic_numtowords.kas.utils', 'indic_numtowords.kok.cardinal', 'indic_numtowords.kok.utils', 'indic_numtowords.mai.cardinal', 'indic_numtowords.mai.utils', 'indic_numtowords.mal.cardinal', 'indic_numtowords.mal.utils', 'indic_numtowords.mar.cardinal', 'indic_numtowords.mar.utils', 'indic_numtowords.mni.cardinal', 'indic_numtowords.mni.utils', 'indic_numtowords.nep.cardinal', 'indic_numtowords.nep.utils', 'indic_numtowords.numtowords', 'indic_numtowords.ori.cardinal', 'indic_numtowords.ori.utils', 'indic_numtowords.pun.cardinal', 'indic_numtowords.pun.utils', 'indic_numtowords.san.cardinal', 'indic_numtowords.san.utils', 'indic_numtowords.sat.cardinal', 'indic_numtowords.sat.utils', 'indic_numtowords.sin.cardinal', 'indic_numtowords.sin.utils', 'indic_numtowords.tam.cardinal', 'indic_numtowords.tam.utils', 'indic_numtowords.tel.cardinal', 'indic_numtowords.tel.utils', 'indic_numtowords.urd.cardinal', 'indic_numtowords.urd.utils']
IMPORT_CHECK = r"(?<![\w.])(?:indic_numtowords)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INDIC_NUMTOWORDS_HELP = [
    "# indic_numtowords - مكتبة indic_numtowords للغة APL",
]

_INDIC_NUMTOWORDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _indic_numtowords_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INDIC_NUMTOWORDS_CONSTS:
        return INDIC_NUMTOWORDS_CONSTS[word]
    if word in INDIC_NUMTOWORDS_FUNCS:
        return INDIC_NUMTOWORDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INDIC_NUMTOWORDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INDIC_NUMTOWORDS_TOKEN.sub(_indic_numtowords_replace, text)
