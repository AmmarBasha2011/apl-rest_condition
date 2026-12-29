Last updated: 2026-12-07

# مكتبة rest_condition للغة APL

مكتبة rest_condition للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rest_condition`.

## التثبيت

```
عمار مكتبة تحميل rest_condition
```

أو من داخل مشروعك:

```apl
استورد rest_condition
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rest_condition`، فلازم تكون متسطبة:

```
pip install rest_condition
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 11، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريست_شرط_بيرميسيونس_شرط` | `rest_condition.permissions.Condition` | دالة |
| `ريست_شرط_بيرميسيونس_شرط_اند` | `rest_condition.permissions.Condition.And` | دالة |
| `ريست_شرط_بيرميسيونس_شرط_نوت` | `rest_condition.permissions.Condition.Not` | دالة |
| `ريست_شرط_بيرميسيونس_شرط_ور` | `rest_condition.permissions.Condition.Or` | دالة |
| `ريست_شرط_بيرميسيونس_شرط_يفالوات_بيرميسيونس` | `rest_condition.permissions.Condition.evaluate_permissions` | دالة |
| `ريست_شرط_بيرميسيونس_شرط_يملك_بيرميسيون` | `rest_condition.permissions.Condition.has_permission` | دالة |
| `ريست_شرط_بيرميسيونس_شرط_يملك_وبجيكت_بيرميسيون` | `rest_condition.permissions.Condition.has_object_permission` | دالة |
| `ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون` | `rest_condition.permissions.ConditionalPermission` | دالة |
| `ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون_جلب_بيرميسيون_شرط` | `rest_condition.permissions.ConditionalPermission.get_permission_condition` | دالة |
| `ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون_يملك_بيرميسيون` | `rest_condition.permissions.ConditionalPermission.has_permission` | دالة |
| `ريست_شرط_بيرميسيونس_كونديتيونال_بيرميسيون_يملك_وبجيكت_بيرميسيون` | `rest_condition.permissions.ConditionalPermission.has_object_permission` | دالة |
