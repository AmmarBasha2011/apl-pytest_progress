"""مولّد تلقائياً — مكتبة pytest_progress لـ APL.

مكتبة pytest_progress للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_progress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_PROGRESS_FUNCS = {
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير": "pytest_progress.ProgressTerminalReporter",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_باس": "pytest_progress.ProgressTerminalReporter.append_pass",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_خطأ": "pytest_progress.ProgressTerminalReporter.append_error",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_ريرون": "pytest_progress.ProgressTerminalReporter.append_rerun",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_سكيبيد": "pytest_progress.ProgressTerminalReporter.append_skipped",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_ألحق_فيلور": "pytest_progress.ProgressTerminalReporter.append_failure",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_برينت_فيلور": "pytest_progress.ProgressTerminalReporter.print_failure",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_بيتيست_رونتيست_لوجريبورت": "pytest_progress.ProgressTerminalReporter.pytest_runtest_logreport",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_بيتيست_ريبورت_تيستستاتوس": "pytest_progress.ProgressTerminalReporter.pytest_report_teststatus",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_بيتيست_كوليكتريبورت": "pytest_progress.ProgressTerminalReporter.pytest_collectreport",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_سوماري_فيلوريس": "pytest_progress.ProgressTerminalReporter.summary_failures",
    "بيتيست_بروجريس_بروجريس_تيرمينال_ريبورتير_سوماري_يرورس": "pytest_progress.ProgressTerminalReporter.summary_errors",
    "بيتيست_بروجريس_بيتيست_ادوبتيون": "pytest_progress.pytest_addoption",
    "بيتيست_بروجريس_بيتيست_كسديست_نود_كوليكتيون_فينيشيد": "pytest_progress.pytest_xdist_node_collection_finished",
    "بيتيست_بروجريس_بيتيست_كوليكتيون_فينيش": "pytest_progress.pytest_collection_finish",
    "بيتيست_بروجريس_بيتيست_كونفيجور": "pytest_progress.pytest_configure",
}

PYTEST_PROGRESS_CONSTS = {
}

IMPORT_MODULES = ['pytest_progress']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_progress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_PROGRESS_HELP = [
    "# pytest_progress - مكتبة pytest_progress للغة APL",
]

_PYTEST_PROGRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_progress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_PROGRESS_CONSTS:
        return PYTEST_PROGRESS_CONSTS[word]
    if word in PYTEST_PROGRESS_FUNCS:
        return PYTEST_PROGRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_PROGRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_PROGRESS_TOKEN.sub(_pytest_progress_replace, text)
