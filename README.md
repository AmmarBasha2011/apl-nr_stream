# مكتبة nr_stream للغة APL

مكتبة nr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nr`.

## التثبيت

```
عمار مكتبة تحميل nr_stream
```

أو من داخل مشروعك:

```apl
استورد nr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nr`، فلازم تكون متسطبة:

```
pip install nr-stream
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نر_تاريخ_بارس_تاريخ` | `nr.date.parse_date` | دالة |
| `نر_تاريخ_بارس_تاريخ_ووقت` | `nr.date.parse_datetime` | دالة |
| `نر_تاريخ_بارس_وقت` | `nr.date.parse_time` | دالة |
| `نر_تاريخ_تزلوكال` | `nr.date.tzlocal` | دالة |
| `نر_تاريخ_خيارات_I_فورمات_خيار` | `nr.date.options.IFormatOption` | دالة |
| `نر_تاريخ_خيارات_I_فورمات_خيار_بارس_نص` | `nr.date.options.IFormatOption.parse_string` | دالة |
| `نر_تاريخ_خيارات_I_فورمات_خيار_فورمات_قيمة` | `nr.date.options.IFormatOption.format_value` | دالة |
| `نر_تاريخ_خيارات_تاريخ_ووقت_كومبونينت` | `nr.date.options.DatetimeComponent` | دالة |
| `نر_تاريخ_خيارات_تاريخ_ووقت_كومبونينت_نوع` | `nr.date.options.DatetimeComponentType` | دالة |
| `نر_تاريخ_خيارات_تيميزون_فورمات_خيار` | `nr.date.options.TimezoneFormatOption` | دالة |
| `نر_تاريخ_خيارات_تيميزون_فورمات_خيار_بارس_نص` | `nr.date.options.TimezoneFormatOption.parse_string` | دالة |
| `نر_تاريخ_خيارات_تيميزون_فورمات_خيار_فورمات_قيمة` | `nr.date.options.TimezoneFormatOption.format_value` | دالة |
| `نر_تاريخ_خيارات_فورمات_خيارات` | `nr.date.options.FormatOptions` | دالة |
| `نر_تاريخ_خيارات_فورمات_خيارات_جلب` | `nr.date.options.FormatOptions.get` | دالة |
| `نر_تاريخ_خيارات_نوميريك_فورمات_خيار` | `nr.date.options.NumericFormatOption` | دالة |
| `نر_تاريخ_خيارات_نوميريك_فورمات_خيار_بارس_نص` | `nr.date.options.NumericFormatOption.parse_string` | دالة |
| `نر_تاريخ_خيارات_نوميريك_فورمات_خيار_فورمات_قيمة` | `nr.date.options.NumericFormatOption.format_value` | دالة |
| `نر_تاريخ_ري_طابق_فول` | `nr.date.re.match_full` | دالة |
| `نر_تاريخ_ري_طابق_فول_خطأ` | `nr.date.re.MatchFullError` | دالة |
| `نر_تاريخ_ري_ماتشيتير` | `nr.date.re.matchiter` | دالة |
| `نر_تاريخ_فورمات_تاريخ` | `nr.date.format_date` | دالة |
| `نر_تاريخ_فورمات_تاريخ_فورمات` | `nr.date.format.date_format` | دالة |
| `نر_تاريخ_فورمات_تاريخ_فورمات_إلى_تاريخ_ووقت_فورمات` | `nr.date.format.date_format.to_datetime_format` | دالة |
| `نر_تاريخ_فورمات_تاريخ_فورمات_بارس_تاريخ` | `nr.date.format.date_format.parse_date` | دالة |
| `نر_تاريخ_فورمات_تاريخ_فورمات_فورمات_تاريخ` | `nr.date.format.date_format.format_date` | دالة |
| `نر_تاريخ_فورمات_تاريخ_ووقت` | `nr.date.format_datetime` | دالة |
| `نر_تاريخ_فورمات_تاريخ_ووقت_فورمات` | `nr.date.format.datetime_format` | دالة |
| `نر_تاريخ_فورمات_تاريخ_ووقت_فورمات_بارس_تاريخ_ووقت` | `nr.date.format.datetime_format.parse_datetime` | دالة |
| `نر_تاريخ_فورمات_تاريخ_ووقت_فورمات_فورمات_تاريخ_ووقت` | `nr.date.format.datetime_format.format_datetime` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط` | `nr.date.format_sets.format_set` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط_بارس_تاريخ` | `nr.date.format_sets.format_set.parse_date` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط_بارس_تاريخ_ووقت` | `nr.date.format_sets.format_set.parse_datetime` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط_بارس_وقت` | `nr.date.format_sets.format_set.parse_time` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط_فورمات_تاريخ` | `nr.date.format_sets.format_set.format_date` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط_فورمات_تاريخ_ووقت` | `nr.date.format_sets.format_set.format_datetime` | دالة |
| `نر_تاريخ_فورمات_سيتس_فورمات_ضبط_فورمات_وقت` | `nr.date.format_sets.format_set.format_time` | دالة |
| `نر_تاريخ_فورمات_وقت` | `nr.date.format_time` | دالة |
| `نر_تاريخ_فورمات_وقت_فورمات` | `nr.date.format.time_format` | دالة |
| `نر_تاريخ_فورمات_وقت_فورمات_إلى_تاريخ_ووقت_فورمات` | `nr.date.format.time_format.to_datetime_format` | دالة |
| `نر_تاريخ_فورمات_وقت_فورمات_بارس_وقت` | `nr.date.format.time_format.parse_time` | دالة |
| `نر_تاريخ_فورمات_وقت_فورمات_فورمات_وقت` | `nr.date.format.time_format.format_time` | دالة |
