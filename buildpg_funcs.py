"""مولّد تلقائياً — مكتبة buildpg لـ APL.

مكتبة buildpg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية buildpg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUILDPG_FUNCS = {
    "بويلدبج_فونكس_AND": "buildpg.funcs.AND",
    "بويلدبج_فونكس_NOT": "buildpg.funcs.NOT",
    "بويلدبج_فونكس_OR": "buildpg.funcs.OR",
    "بويلدبج_فونكس_أي": "buildpg.funcs.any",
    "بويلدبج_فونكس_إلى_تسفيكتور": "buildpg.funcs.to_tsvector",
    "بويلدبج_فونكس_إلى_تسكويري": "buildpg.funcs.to_tsquery",
    "بويلدبج_فونكس_ابس": "buildpg.funcs.abs",
    "بويلدبج_فونكس_بوسيتيون": "buildpg.funcs.position",
    "بويلدبج_فونكس_سقرت": "buildpg.funcs.sqrt",
    "بويلدبج_فونكس_سوبسترينج": "buildpg.funcs.substring",
    "بويلدبج_فونكس_طول": "buildpg.funcs.length",
    "بويلدبج_فونكس_عدد": "buildpg.funcs.count",
    "بويلدبج_فونكس_فاصلة_سيب": "buildpg.funcs.comma_sep",
    "بويلدبج_فونكس_فاكتوريال": "buildpg.funcs.factorial",
    "بويلدبج_فونكس_كاست": "buildpg.funcs.cast",
    "بويلدبج_فونكس_لوير": "buildpg.funcs.lower",
    "بويلدبج_فونكس_نو": "buildpg.funcs.now",
    "بويلدبج_فونكس_وبير": "buildpg.funcs.upper",
    "بويلدبج_فونكس_يسار": "buildpg.funcs.left",
    "بويلدبج_فونكس_يكستراكت": "buildpg.funcs.extract",
    "بويلدبج_فونكس_يمين": "buildpg.funcs.right",
    "بويلدبج_كلاوسيس_اربط": "buildpg.clauses.Join",
    "بويلدبج_كلاوسيس_حد": "buildpg.clauses.Limit",
    "بويلدبج_كلاوسيس_سيليكت": "buildpg.clauses.Select",
    "بويلدبج_كلاوسيس_فاصلة_كلاوس": "buildpg.clauses.CommaClause",
    "بويلدبج_كلاوسيس_فروم": "buildpg.clauses.From",
    "بويلدبج_كلاوسيس_فول_اربط": "buildpg.clauses.FullJoin",
    "بويلدبج_كلاوسيس_كروس_اربط": "buildpg.clauses.CrossJoin",
    "بويلدبج_كلاوسيس_كلاوس": "buildpg.clauses.Clause",
    "بويلدبج_كلاوسيس_كلاوس_ريندير": "buildpg.clauses.Clause.render",
    "بويلدبج_كلاوسيس_كلاوسيس": "buildpg.clauses.Clauses",
    "بويلدبج_كلاوسيس_كلاوسيس_ريندير": "buildpg.clauses.Clauses.render",
    "بويلدبج_كلاوسيس_كومبونينت_ور_فار": "buildpg.clauses.component_or_var",
    "بويلدبج_كلاوسيس_وردير_حسب": "buildpg.clauses.OrderBy",
    "بويلدبج_كلاوسيس_وفسيت": "buildpg.clauses.Offset",
    "بويلدبج_كلاوسيس_وهير": "buildpg.clauses.Where",
    "بويلدبج_كلاوسيس_يسار_اربط": "buildpg.clauses.LeftJoin",
    "بويلدبج_كلاوسيس_يمين_اربط": "buildpg.clauses.RightJoin",
    "بويلدبج_كومبونينتس_اربط_كومبونينت": "buildpg.components.JoinComponent",
    "بويلدبج_كومبونينتس_اربط_كومبونينت_ريندير": "buildpg.components.JoinComponent.render",
    "بويلدبج_كومبونينتس_بويلد_خطأ": "buildpg.components.BuildError",
    "بويلدبج_كومبونينتس_تشيك_كلمة": "buildpg.components.check_word",
    "بويلدبج_كومبونينتس_تشيك_كلمة_كثير": "buildpg.components.check_word_many",
    "بويلدبج_كومبونينتس_راو_دانجيراوس": "buildpg.components.RawDangerous",
    "بويلدبج_كومبونينتس_ضبط_قيم": "buildpg.components.SetValues",
    "بويلدبج_كومبونينتس_ضبط_قيم_ريندير": "buildpg.components.SetValues.render",
    "بويلدبج_كومبونينتس_فار_ليتيرال": "buildpg.components.VarLiteral",
    "بويلدبج_كومبونينتس_قيم": "buildpg.components.Values",
    "بويلدبج_كومبونينتس_قيم_ريندير": "buildpg.components.Values.render",
    "بويلدبج_كومبونينتس_قيم_ريندير_ناميس": "buildpg.components.Values.render_names",
    "بويلدبج_كومبونينتس_كومبونينت": "buildpg.components.Component",
    "بويلدبج_كومبونينتس_كومبونينت_خطأ": "buildpg.components.ComponentError",
    "بويلدبج_كومبونينتس_كومبونينت_ريندير": "buildpg.components.Component.render",
    "بويلدبج_كومبونينتس_مولتيبل_قيم": "buildpg.components.MultipleValues",
    "بويلدبج_كومبونينتس_مولتيبل_قيم_ريندير": "buildpg.components.MultipleValues.render",
    "بويلدبج_كومبونينتس_ونساف_خطأ": "buildpg.components.UnsafeError",
    "بويلدبج_كومبونينتس_يلد_سيب": "buildpg.components.yield_sep",
    "بويلدبج_لوجيك_اس_سقل_بلوك": "buildpg.logic.as_sql_block",
    "بويلدبج_لوجيك_اس_فار": "buildpg.logic.as_var",
    "بويلدبج_لوجيك_سقل_بلوك": "buildpg.logic.SqlBlock",
    "بويلدبج_لوجيك_سقل_بلوك_ابس": "buildpg.logic.SqlBlock.abs",
    "بويلدبج_لوجيك_سقل_بلوك_اس": "buildpg.logic.SqlBlock.as_",
    "بويلدبج_لوجيك_سقل_بلوك_اسك": "buildpg.logic.SqlBlock.asc",
    "بويلدبج_لوجيك_سقل_بلوك_ديسك": "buildpg.logic.SqlBlock.desc",
    "بويلدبج_لوجيك_سقل_بلوك_ريندير": "buildpg.logic.SqlBlock.render",
    "بويلدبج_لوجيك_سقل_بلوك_سقرت": "buildpg.logic.SqlBlock.sqrt",
    "بويلدبج_لوجيك_سقل_بلوك_عند": "buildpg.logic.SqlBlock.on",
    "بويلدبج_لوجيك_سقل_بلوك_عند_وقت_زون": "buildpg.logic.SqlBlock.at_time_zone",
    "بويلدبج_لوجيك_سقل_بلوك_فاصلة": "buildpg.logic.SqlBlock.comma",
    "بويلدبج_لوجيك_سقل_بلوك_فاكتوريال": "buildpg.logic.SqlBlock.factorial",
    "بويلدبج_لوجيك_سقل_بلوك_فروم": "buildpg.logic.SqlBlock.from_",
    "بويلدبج_لوجيك_سقل_بلوك_فور": "buildpg.logic.SqlBlock.for_",
    "بويلدبج_لوجيك_سقل_بلوك_كات": "buildpg.logic.SqlBlock.cat",
    "بويلدبج_لوجيك_سقل_بلوك_كاست": "buildpg.logic.SqlBlock.cast",
    "بويلدبج_لوجيك_سقل_بلوك_كونتينيد_حسب": "buildpg.logic.SqlBlock.contained_by",
    "بويلدبج_لوجيك_سقل_بلوك_ليك": "buildpg.logic.SqlBlock.like",
    "بويلدبج_لوجيك_سقل_بلوك_مطابقات": "buildpg.logic.SqlBlock.matches",
    "بويلدبج_لوجيك_سقل_بلوك_نولس_آخر": "buildpg.logic.SqlBlock.nulls_last",
    "بويلدبج_لوجيك_سقل_بلوك_نولس_أول": "buildpg.logic.SqlBlock.nulls_first",
    "بويلدبج_لوجيك_سقل_بلوك_هل": "buildpg.logic.SqlBlock.is_",
    "بويلدبج_لوجيك_سقل_بلوك_هل_نوت": "buildpg.logic.SqlBlock.is_not",
    "بويلدبج_لوجيك_سقل_بلوك_وبيرات": "buildpg.logic.SqlBlock.operate",
    "بويلدبج_لوجيك_سقل_بلوك_وفيرلاب": "buildpg.logic.SqlBlock.overlap",
    "بويلدبج_لوجيك_سقل_بلوك_يحتوي": "buildpg.logic.SqlBlock.contains",
    "بويلدبج_لوجيك_سقل_بلوك_يليك": "buildpg.logic.SqlBlock.ilike",
    "بويلدبج_لوجيك_سقل_بلوك_ين": "buildpg.logic.SqlBlock.in_",
    "بويلدبج_لوجيك_سيليكت_فيلدس": "buildpg.logic.select_fields",
    "بويلدبج_لوجيك_فار": "buildpg.logic.Var",
    "بويلدبج_لوجيك_فونك": "buildpg.logic.Func",
    "بويلدبج_لوجيك_فونك_ريندير": "buildpg.logic.Func.render",
    "بويلدبج_لوجيك_فونك_وبيرات": "buildpg.logic.Func.operate",
    "بويلدبج_لوجيك_لوجيك_خطأ": "buildpg.logic.LogicError",
    "بويلدبج_لوجيك_نوت": "buildpg.logic.Not",
    "بويلدبج_لوجيك_وبيراتور": "buildpg.logic.Operator",
    "بويلدبج_لوجيك_يسار_وب": "buildpg.logic.LeftOp",
    "بويلدبج_لوجيك_يسار_وب_ريندير": "buildpg.logic.LeftOp.render",
    "بويلدبج_لوجيك_يسار_وبيراتور": "buildpg.logic.LeftOperator",
    "بويلدبج_لوجيك_يمبتي": "buildpg.logic.Empty",
    "بويلدبج_مين_رينديرير": "buildpg.main.Renderer",
    "بويلدبج_مين_رينديرير_أضف_مقطع": "buildpg.main.Renderer.add_chunk",
    "بويلدبج_مين_رينديرير_جلب_بارامس": "buildpg.main.Renderer.get_params",
    "بويلدبج_مين_رينديرير_ريبلاك": "buildpg.main.Renderer.replace",
}

BUILDPG_CONSTS = {
    "بويلدبج_فيرسيون": "buildpg.VERSION",
    "بويلدبج_فيرسيون_فيرسيون": "buildpg.version.VERSION",
}

IMPORT_MODULES = ['buildpg', 'buildpg.clauses', 'buildpg.components', 'buildpg.funcs', 'buildpg.logic', 'buildpg.main', 'buildpg.version']
IMPORT_CHECK = r"(?<![\w.])(?:buildpg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUILDPG_HELP = [
    "# buildpg - مكتبة buildpg للغة APL",
]

_BUILDPG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _buildpg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUILDPG_CONSTS:
        return BUILDPG_CONSTS[word]
    if word in BUILDPG_FUNCS:
        return BUILDPG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUILDPG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUILDPG_TOKEN.sub(_buildpg_replace, text)
