Last updated: 2026-12-08

# مكتبة pytest_progress للغة APL

مكتبة pytest_progress للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_progress`.

## التثبيت

```
عمار مكتبة تحميل pytest_progress
```

أو من داخل مشروعك:

```apl
استورد pytest_progress
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_progress`، فلازم تكون متسطبة:

```
pip install pytest-progress
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير` | `pytest_progress.ProgressTerminalReporter` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_باس` | `pytest_progress.ProgressTerminalReporter.append_pass` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_خطأ` | `pytest_progress.ProgressTerminalReporter.append_error` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_ريرون` | `pytest_progress.ProgressTerminalReporter.append_rerun` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_سكيبيد` | `pytest_progress.ProgressTerminalReporter.append_skipped` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_فيلور` | `pytest_progress.ProgressTerminalReporter.append_failure` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_برينت_فيلور` | `pytest_progress.ProgressTerminalReporter.print_failure` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجريبورت` | `pytest_progress.ProgressTerminalReporter.pytest_runtest_logreport` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_بيتيست_ريبورت_تيستستاتوس` | `pytest_progress.ProgressTerminalReporter.pytest_report_teststatus` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_بيتيست_كوليكتريبورت` | `pytest_progress.ProgressTerminalReporter.pytest_collectreport` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_سوماري_فيلوريس` | `pytest_progress.ProgressTerminalReporter.summary_failures` | دالة |
| `بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_سوماري_يرورس` | `pytest_progress.ProgressTerminalReporter.summary_errors` | دالة |
| `بيتيست_بروجريس_بيتيست_ادوبتيون` | `pytest_progress.pytest_addoption` | دالة |
| `بيتيست_بروجريس_بيتيست_كسديست_نود_كوليكتيون_فينيشيد` | `pytest_progress.pytest_xdist_node_collection_finished` | دالة |
| `بيتيست_بروجريس_بيتيست_كوليكتيون_فينيش` | `pytest_progress.pytest_collection_finish` | دالة |
| `بيتيست_بروجريس_بيتيست_كونفيجور` | `pytest_progress.pytest_configure` | دالة |
