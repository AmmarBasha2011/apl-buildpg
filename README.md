# مكتبة buildpg للغة APL

مكتبة buildpg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `buildpg`.

## التثبيت

```
عمار مكتبة تحميل buildpg
```

أو من داخل مشروعك:

```apl
استورد buildpg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `buildpg`، فلازم تكون متسطبة:

```
pip install buildpg
```

## الكلمات اللي بتضيفها

**104 عنصراً عربياً** (الدوال: 102، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بويلدبج_فونكس_AND` | `buildpg.funcs.AND` | دالة |
| `بويلدبج_فونكس_NOT` | `buildpg.funcs.NOT` | دالة |
| `بويلدبج_فونكس_OR` | `buildpg.funcs.OR` | دالة |
| `بويلدبج_فونكس_أي` | `buildpg.funcs.any` | دالة |
| `بويلدبج_فونكس_إلى_تسفيكتور` | `buildpg.funcs.to_tsvector` | دالة |
| `بويلدبج_فونكس_إلى_تسكويري` | `buildpg.funcs.to_tsquery` | دالة |
| `بويلدبج_فونكس_ابس` | `buildpg.funcs.abs` | دالة |
| `بويلدبج_فونكس_بوسيتيون` | `buildpg.funcs.position` | دالة |
| `بويلدبج_فونكس_سقرت` | `buildpg.funcs.sqrt` | دالة |
| `بويلدبج_فونكس_سوبسترينج` | `buildpg.funcs.substring` | دالة |
| `بويلدبج_فونكس_طول` | `buildpg.funcs.length` | دالة |
| `بويلدبج_فونكس_عدد` | `buildpg.funcs.count` | دالة |
| `بويلدبج_فونكس_فاصلة_سيب` | `buildpg.funcs.comma_sep` | دالة |
| `بويلدبج_فونكس_فاكتوريال` | `buildpg.funcs.factorial` | دالة |
| `بويلدبج_فونكس_كاست` | `buildpg.funcs.cast` | دالة |
| `بويلدبج_فونكس_لوير` | `buildpg.funcs.lower` | دالة |
| `بويلدبج_فونكس_نو` | `buildpg.funcs.now` | دالة |
| `بويلدبج_فونكس_وبير` | `buildpg.funcs.upper` | دالة |
| `بويلدبج_فونكس_يسار` | `buildpg.funcs.left` | دالة |
| `بويلدبج_فونكس_يكستراكت` | `buildpg.funcs.extract` | دالة |
| `بويلدبج_فونكس_يمين` | `buildpg.funcs.right` | دالة |
| `بويلدبج_كلاوسيس_اربط` | `buildpg.clauses.Join` | دالة |
| `بويلدبج_كلاوسيس_حد` | `buildpg.clauses.Limit` | دالة |
| `بويلدبج_كلاوسيس_سيليكت` | `buildpg.clauses.Select` | دالة |
| `بويلدبج_كلاوسيس_فاصلة_كلاوس` | `buildpg.clauses.CommaClause` | دالة |
| `بويلدبج_كلاوسيس_فروم` | `buildpg.clauses.From` | دالة |
| `بويلدبج_كلاوسيس_فول_اربط` | `buildpg.clauses.FullJoin` | دالة |
| `بويلدبج_كلاوسيس_كروس_اربط` | `buildpg.clauses.CrossJoin` | دالة |
| `بويلدبج_كلاوسيس_كلاوس` | `buildpg.clauses.Clause` | دالة |
| `بويلدبج_كلاوسيس_كلاوس_ريندير` | `buildpg.clauses.Clause.render` | دالة |
| `بويلدبج_كلاوسيس_كلاوسيس` | `buildpg.clauses.Clauses` | دالة |
| `بويلدبج_كلاوسيس_كلاوسيس_ريندير` | `buildpg.clauses.Clauses.render` | دالة |
| `بويلدبج_كلاوسيس_كومبونينت_ور_فار` | `buildpg.clauses.component_or_var` | دالة |
| `بويلدبج_كلاوسيس_وردير_حسب` | `buildpg.clauses.OrderBy` | دالة |
| `بويلدبج_كلاوسيس_وفسيت` | `buildpg.clauses.Offset` | دالة |
| `بويلدبج_كلاوسيس_وهير` | `buildpg.clauses.Where` | دالة |
| `بويلدبج_كلاوسيس_يسار_اربط` | `buildpg.clauses.LeftJoin` | دالة |
| `بويلدبج_كلاوسيس_يمين_اربط` | `buildpg.clauses.RightJoin` | دالة |
| `بويلدبج_كومبونينتس_اربط_كومبونينت` | `buildpg.components.JoinComponent` | دالة |
| `بويلدبج_كومبونينتس_اربط_كومبونينت_ريندير` | `buildpg.components.JoinComponent.render` | دالة |
| `بويلدبج_كومبونينتس_بويلد_خطأ` | `buildpg.components.BuildError` | دالة |
| `بويلدبج_كومبونينتس_تشيك_كلمة` | `buildpg.components.check_word` | دالة |
| `بويلدبج_كومبونينتس_تشيك_كلمة_كثير` | `buildpg.components.check_word_many` | دالة |
| `بويلدبج_كومبونينتس_راو_دانجيراوس` | `buildpg.components.RawDangerous` | دالة |
| `بويلدبج_كومبونينتس_ضبط_قيم` | `buildpg.components.SetValues` | دالة |
| `بويلدبج_كومبونينتس_ضبط_قيم_ريندير` | `buildpg.components.SetValues.render` | دالة |
| `بويلدبج_كومبونينتس_فار_ليتيرال` | `buildpg.components.VarLiteral` | دالة |
| `بويلدبج_كومبونينتس_قيم` | `buildpg.components.Values` | دالة |
| `بويلدبج_كومبونينتس_قيم_ريندير` | `buildpg.components.Values.render` | دالة |
| `بويلدبج_كومبونينتس_قيم_ريندير_ناميس` | `buildpg.components.Values.render_names` | دالة |
| `بويلدبج_كومبونينتس_كومبونينت` | `buildpg.components.Component` | دالة |
| `بويلدبج_كومبونينتس_كومبونينت_خطأ` | `buildpg.components.ComponentError` | دالة |
| `بويلدبج_كومبونينتس_كومبونينت_ريندير` | `buildpg.components.Component.render` | دالة |
| `بويلدبج_كومبونينتس_مولتيبل_قيم` | `buildpg.components.MultipleValues` | دالة |
| `بويلدبج_كومبونينتس_مولتيبل_قيم_ريندير` | `buildpg.components.MultipleValues.render` | دالة |
| `بويلدبج_كومبونينتس_ونساف_خطأ` | `buildpg.components.UnsafeError` | دالة |
| `بويلدبج_كومبونينتس_يلد_سيب` | `buildpg.components.yield_sep` | دالة |
| `بويلدبج_لوجيك_اس_سقل_بلوك` | `buildpg.logic.as_sql_block` | دالة |
| `بويلدبج_لوجيك_اس_فار` | `buildpg.logic.as_var` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك` | `buildpg.logic.SqlBlock` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_ابس` | `buildpg.logic.SqlBlock.abs` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_اس` | `buildpg.logic.SqlBlock.as_` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_اسك` | `buildpg.logic.SqlBlock.asc` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_ديسك` | `buildpg.logic.SqlBlock.desc` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_ريندير` | `buildpg.logic.SqlBlock.render` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_سقرت` | `buildpg.logic.SqlBlock.sqrt` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_عند` | `buildpg.logic.SqlBlock.on` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_عند_وقت_زون` | `buildpg.logic.SqlBlock.at_time_zone` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_فاصلة` | `buildpg.logic.SqlBlock.comma` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_فاكتوريال` | `buildpg.logic.SqlBlock.factorial` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_فروم` | `buildpg.logic.SqlBlock.from_` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_فور` | `buildpg.logic.SqlBlock.for_` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_كات` | `buildpg.logic.SqlBlock.cat` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_كاست` | `buildpg.logic.SqlBlock.cast` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_كونتينيد_حسب` | `buildpg.logic.SqlBlock.contained_by` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_ليك` | `buildpg.logic.SqlBlock.like` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_مطابقات` | `buildpg.logic.SqlBlock.matches` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_نولس_آخر` | `buildpg.logic.SqlBlock.nulls_last` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_نولس_أول` | `buildpg.logic.SqlBlock.nulls_first` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_هل` | `buildpg.logic.SqlBlock.is_` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_هل_نوت` | `buildpg.logic.SqlBlock.is_not` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_وبيرات` | `buildpg.logic.SqlBlock.operate` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_وفيرلاب` | `buildpg.logic.SqlBlock.overlap` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_يحتوي` | `buildpg.logic.SqlBlock.contains` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_يليك` | `buildpg.logic.SqlBlock.ilike` | دالة |
| `بويلدبج_لوجيك_سقل_بلوك_ين` | `buildpg.logic.SqlBlock.in_` | دالة |
| `بويلدبج_لوجيك_سيليكت_فيلدس` | `buildpg.logic.select_fields` | دالة |
| `بويلدبج_لوجيك_فار` | `buildpg.logic.Var` | دالة |
| `بويلدبج_لوجيك_فونك` | `buildpg.logic.Func` | دالة |
| `بويلدبج_لوجيك_فونك_ريندير` | `buildpg.logic.Func.render` | دالة |
| `بويلدبج_لوجيك_فونك_وبيرات` | `buildpg.logic.Func.operate` | دالة |
| `بويلدبج_لوجيك_لوجيك_خطأ` | `buildpg.logic.LogicError` | دالة |
| `بويلدبج_لوجيك_نوت` | `buildpg.logic.Not` | دالة |
| `بويلدبج_لوجيك_وبيراتور` | `buildpg.logic.Operator` | دالة |
| `بويلدبج_لوجيك_يسار_وب` | `buildpg.logic.LeftOp` | دالة |
| `بويلدبج_لوجيك_يسار_وب_ريندير` | `buildpg.logic.LeftOp.render` | دالة |
| `بويلدبج_لوجيك_يسار_وبيراتور` | `buildpg.logic.LeftOperator` | دالة |
| `بويلدبج_لوجيك_يمبتي` | `buildpg.logic.Empty` | دالة |
| `بويلدبج_مين_رينديرير` | `buildpg.main.Renderer` | دالة |
| `بويلدبج_مين_رينديرير_أضف_مقطع` | `buildpg.main.Renderer.add_chunk` | دالة |
| `بويلدبج_مين_رينديرير_جلب_بارامس` | `buildpg.main.Renderer.get_params` | دالة |
| `بويلدبج_مين_رينديرير_ريبلاك` | `buildpg.main.Renderer.replace` | دالة |
| `بويلدبج_فيرسيون` | `buildpg.VERSION` | ثابت |
| `بويلدبج_فيرسيون_فيرسيون` | `buildpg.version.VERSION` | ثابت |
