Last updated: 2026-12-04

# مكتبة timeago للغة APL

مكتبة timeago للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `timeago`.

## التثبيت

```
عمار مكتبة تحميل timeago
```

أو من داخل مشروعك:

```apl
استورد timeago
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `timeago`، فلازم تكون متسطبة:

```
pip install timeago
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 16، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيميجو_إجمالي_ثوانٍ` | `timeago.total_seconds` | دالة |
| `تيميجو_بارسير_بارس` | `timeago.parser.parse` | دالة |
| `تيميجو_بارسير_تاريخ_إلى_تاريخ_ووقت` | `timeago.parser.date_to_datetime` | دالة |
| `تيميجو_بارسير_تيميستامب_إلى_تاريخ_ووقت` | `timeago.parser.timestamp_to_datetime` | دالة |
| `تيميجو_بارسير_نص_إلى_بيانات_وقت` | `timeago.parser.string_to_data_time` | دالة |
| `تيميجو_بارسير_وقت_إلى_تاريخ_ووقت` | `timeago.parser.time_to_datetime` | دالة |
| `تيميجو_فورمات` | `timeago.format` | دالة |
| `تيميجو_لوكاليس_ار_جينيرات` | `timeago.locales.ar.generate` | دالة |
| `تيميجو_لوكاليس_بل_جينيرات` | `timeago.locales.pl.generate` | دالة |
| `تيميجو_لوكاليس_تيميجو_تيمبلات` | `timeago.locales.timeago_template` | دالة |
| `تيميجو_لوكاليس_رو_جينيرات` | `timeago.locales.ru.generate` | دالة |
| `تيميجو_لوكاليس_سك_جينيرات` | `timeago.locales.sk.generate` | دالة |
| `تيميجو_لوكاليس_لت_جينيرات` | `timeago.locales.lt.generate` | دالة |
| `تيميجو_لوكاليس_لغة_مودول` | `timeago.locales.locale_module` | دالة |
| `تيميجو_لوكاليس_وك_جينيرات` | `timeago.locales.uk.generate` | دالة |
| `تيميجو_يكسيبتس_باراميتير_ونفاليد` | `timeago.excepts.ParameterUnvalid` | دالة |
| `تيميجو_SEC_ARRAY_LEN` | `timeago.SEC_ARRAY_LEN` | ثابت |
| `تيميجو_افتراضي_لغة` | `timeago.DEFAULT_LOCALE` | ثابت |
| `تيميجو_سيتينج_افتراضي_لغة` | `timeago.setting.DEFAULT_LOCALE` | ثابت |
