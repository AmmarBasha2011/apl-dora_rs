# مكتبة dora_rs للغة APL

مكتبة dora للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dora`.

## التثبيت

```
عمار مكتبة تحميل dora_rs
```

أو من داخل مشروعك:

```apl
استورد dora
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dora`، فلازم تكون متسطبة:

```
pip install dora-rs
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 20، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دورا_بويلدير_اوتبوت` | `dora.builder.Output` | دالة |
| `دورا_بويلدير_داتافلو_بويلدير` | `dora.builder.DataflowBuilder` | دالة |
| `دورا_بويلدير_داتافلو_بويلدير_أضف_نود` | `dora.builder.DataflowBuilder.add_node` | دالة |
| `دورا_بويلدير_داتافلو_بويلدير_إلى_يامل` | `dora.builder.DataflowBuilder.to_yaml` | دالة |
| `دورا_بويلدير_نود` | `dora.builder.Node` | دالة |
| `دورا_بويلدير_نود_أضف_اوتبوت` | `dora.builder.Node.add_output` | دالة |
| `دورا_بويلدير_نود_أضف_وبيراتور` | `dora.builder.Node.add_operator` | دالة |
| `دورا_بويلدير_نود_أضف_ينبوت` | `dora.builder.Node.add_input` | دالة |
| `دورا_بويلدير_نود_إلى_قاموس` | `dora.builder.Node.to_dict` | دالة |
| `دورا_بويلدير_نود_ارجس` | `dora.builder.Node.args` | دالة |
| `دورا_بويلدير_نود_بويلد` | `dora.builder.Node.build` | دالة |
| `دورا_بويلدير_نود_جيت` | `dora.builder.Node.git` | دالة |
| `دورا_بويلدير_نود_مسار` | `dora.builder.Node.path` | دالة |
| `دورا_بويلدير_نود_ينف` | `dora.builder.Node.env` | دالة |
| `دورا_بويلدير_وبيراتور` | `dora.builder.Operator` | دالة |
| `دورا_بويلدير_وبيراتور_إلى_قاموس` | `dora.builder.Operator.to_dict` | دالة |
| `دورا_دورا_بدء_رونتيم` | `dora.dora.start_runtime` | دالة |
| `دورا_دورا_بويلد` | `dora.dora.build` | دالة |
| `دورا_دورا_ستاتوس` | `dora.DoraStatus` | دالة |
| `دورا_دورا_شغّل` | `dora.dora.run` | دالة |
