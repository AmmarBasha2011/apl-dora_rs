"""مولّد تلقائياً — مكتبة dora_rs لـ APL.

مكتبة dora للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dora، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DORA_RS_FUNCS = {
    "دورا_بويلدير_اوتبوت": "dora.builder.Output",
    "دورا_بويلدير_داتافلو_بويلدير": "dora.builder.DataflowBuilder",
    "دورا_بويلدير_داتافلو_بويلدير_أضف_نود": "dora.builder.DataflowBuilder.add_node",
    "دورا_بويلدير_داتافلو_بويلدير_إلى_يامل": "dora.builder.DataflowBuilder.to_yaml",
    "دورا_بويلدير_نود": "dora.builder.Node",
    "دورا_بويلدير_نود_أضف_اوتبوت": "dora.builder.Node.add_output",
    "دورا_بويلدير_نود_أضف_وبيراتور": "dora.builder.Node.add_operator",
    "دورا_بويلدير_نود_أضف_ينبوت": "dora.builder.Node.add_input",
    "دورا_بويلدير_نود_إلى_قاموس": "dora.builder.Node.to_dict",
    "دورا_بويلدير_نود_ارجس": "dora.builder.Node.args",
    "دورا_بويلدير_نود_بويلد": "dora.builder.Node.build",
    "دورا_بويلدير_نود_جيت": "dora.builder.Node.git",
    "دورا_بويلدير_نود_مسار": "dora.builder.Node.path",
    "دورا_بويلدير_نود_ينف": "dora.builder.Node.env",
    "دورا_بويلدير_وبيراتور": "dora.builder.Operator",
    "دورا_بويلدير_وبيراتور_إلى_قاموس": "dora.builder.Operator.to_dict",
    "دورا_دورا_بدء_رونتيم": "dora.dora.start_runtime",
    "دورا_دورا_بويلد": "dora.dora.build",
    "دورا_دورا_ستاتوس": "dora.DoraStatus",
    "دورا_دورا_شغّل": "dora.dora.run",
}

DORA_RS_CONSTS = {
}

IMPORT_MODULES = ['dora', 'dora.builder', 'dora.dora']
IMPORT_CHECK = r"(?<![\w.])(?:dora)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DORA_RS_HELP = [
    "# dora_rs - مكتبة dora للغة APL",
]

_DORA_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dora_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DORA_RS_CONSTS:
        return DORA_RS_CONSTS[word]
    if word in DORA_RS_FUNCS:
        return DORA_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DORA_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DORA_RS_TOKEN.sub(_dora_rs_replace, text)
