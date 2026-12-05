"""مولّد تلقائياً — مكتبة aiotools لـ APL.

مكتبة aiotools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiotools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOTOOLS_FUNCS = {
    "يوتولس_أنواع_اسينك_كلوسابل": "aiotools.types.AsyncClosable",
    "يوتولس_أنواع_اسينك_كلوسابل_أغلق": "aiotools.types.AsyncClosable.close",
    "يوتولس_تاسكجراوب_أساس_تاسك_جمّع": "aiotools.taskgroup.base.TaskGroup",
    "يوتولس_تاسكجراوب_أساس_تاسك_جمّع_جلب_اسم": "aiotools.taskgroup.base.TaskGroup.get_name",
    "يوتولس_تاسكجراوب_أنواع_اسينك_استثناء_هاندلير": "aiotools.taskgroup.types.AsyncExceptionHandler",
    "يوتولس_تاسكجراوب_أنواع_تاسك_جمّع_خطأ": "aiotools.taskgroup.types.TaskGroupError",
    "يوتولس_تاسكجراوب_أنواع_مولتي_خطأ": "aiotools.taskgroup.types.MultiError",
    "يوتولس_تاسكجراوب_أنواع_مولتي_خطأ_جلب_خطأ_أنواع": "aiotools.taskgroup.types.MultiError.get_error_types",
    "يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع": "aiotools.taskgroup.persistent.PersistentTaskGroup",
    "يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_إنشاء_تاسك": "aiotools.taskgroup.persistent.PersistentTaskGroup.create_task",
    "يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_جلب_اسم": "aiotools.taskgroup.persistent.PersistentTaskGroup.get_name",
    "يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_شوتدون": "aiotools.taskgroup.persistent.PersistentTaskGroup.shutdown",
    "يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_كل_بتاسكجراوبس": "aiotools.taskgroup.persistent.PersistentTaskGroup.all_ptaskgroups",
    "يوتولس_تاسكجراوب_كومون_إنشاء_تاسك_ويث_اسم": "aiotools.taskgroup.common.create_task_with_name",
    "يوتولس_تاسكسكوب_تاسك_سكوب": "aiotools.taskscope.TaskScope",
    "يوتولس_تاسكسكوب_تاسك_سكوب_إنشاء_تاسك": "aiotools.taskscope.TaskScope.create_task",
    "يوتولس_تاسكسكوب_تاسك_سكوب_ابورت": "aiotools.taskscope.TaskScope.abort",
    "يوتولس_تاسكسكوب_تاسك_سكوب_اكلوس": "aiotools.taskscope.TaskScope.aclose",
    "يوتولس_تاسكسكوب_شيلد_سكوب": "aiotools.taskscope.ShieldScope",
    "يوتولس_تاسكسكوب_شيلد_سكوب_إنشاء_تاسك": "aiotools.taskscope.ShieldScope.create_task",
    "يوتولس_تاسكسكوب_موف_عند_بعد": "aiotools.taskscope.move_on_after",
    "يوتولس_تاسكونتيكست_تاسك_كونتيكست": "aiotools.taskcontext.TaskContext",
    "يوتولس_تاسكونتيكست_تاسك_كونتيكست_إنشاء_تاسك": "aiotools.taskcontext.TaskContext.create_task",
    "يوتولس_تاسكونتيكست_تاسك_كونتيكست_اكلوس": "aiotools.taskcontext.TaskContext.aclose",
    "يوتولس_تاسكونتيكست_خطأ_ارج": "aiotools.taskcontext.ErrorArg",
    "يوتولس_تاسكونتيكست_لوب_استثناء_هاندلير": "aiotools.taskcontext.LoopExceptionHandler",
    "يوتولس_تكرار_يتير": "aiotools.iter.aiter",
    "يوتولس_تيمياوتس_مهلة": "aiotools.timeouts.Timeout",
    "يوتولس_تيمياوتس_مهلة_2": "aiotools.timeouts.timeout",
    "يوتولس_تيمياوتس_مهلة_ريستشيدول": "aiotools.timeouts.Timeout.reschedule",
    "يوتولس_تيمياوتس_مهلة_عند": "aiotools.timeouts.timeout_at",
    "يوتولس_تيمياوتس_مهلة_منتهي": "aiotools.timeouts.Timeout.expired",
    "يوتولس_تيمياوتس_مهلة_وهين": "aiotools.timeouts.Timeout.when",
    "يوتولس_تيمير_إنشاء_تيمير": "aiotools.timer.create_timer",
    "يوتولس_تيمير_تيمير_تأخير_بوليسي": "aiotools.timer.TimerDelayPolicy",
    "يوتولس_تيمير_فيرتوال_كلوك": "aiotools.timer.VirtualClock",
    "يوتولس_تيمير_فيرتوال_كلوك_باتش_لوب": "aiotools.timer.VirtualClock.patch_loop",
    "يوتولس_تيمير_فيرتوال_كلوك_فيرتوال_وقت": "aiotools.timer.VirtualClock.virtual_time",
    "يوتولس_سوبيرفيسور_سوبيرفيسور": "aiotools.supervisor.Supervisor",
    "يوتولس_سيرفير_اسينك_سيرفير_كونتيكست_ماناجير": "aiotools.server.AsyncServerContextManager",
    "يوتولس_سيرفير_بدء_سيرفير": "aiotools.server.start_server",
    "يوتولس_سيرفير_سيرفير_كونتيكست": "aiotools.server.server_context",
    "يوتولس_سيرفير_سيرفير_مين_كونتيكست_ماناجير": "aiotools.server.ServerMainContextManager",
    "يوتولس_سيرفير_مين_كونتيكست": "aiotools.server.main_context",
    "يوتولس_سيرفير_ينتيروبتيد_حسب_سيجنال": "aiotools.server.InterruptedBySignal",
    "يوتولس_فورك_افورك": "aiotools.fork.afork",
    "يوتولس_فورك_بوسيكس_تشيلد_بروسيس": "aiotools.fork.PosixChildProcess",
    "يوتولس_فورك_بوسيكس_تشيلد_بروسيس_انتظار": "aiotools.fork.PosixChildProcess.wait",
    "يوتولس_فورك_بوسيكس_تشيلد_بروسيس_سيند_سيجنال": "aiotools.fork.PosixChildProcess.send_signal",
    "يوتولس_فورك_بيدفد_تشيلد_بروسيس": "aiotools.fork.PidfdChildProcess",
    "يوتولس_فورك_بيدفد_تشيلد_بروسيس_انتظار": "aiotools.fork.PidfdChildProcess.wait",
    "يوتولس_فورك_بيدفد_تشيلد_بروسيس_سيند_سيجنال": "aiotools.fork.PidfdChildProcess.send_signal",
    "يوتولس_فورك_مجرد_تشيلد_بروسيس": "aiotools.fork.AbstractChildProcess",
    "يوتولس_فورك_مجرد_تشيلد_بروسيس_انتظار": "aiotools.fork.AbstractChildProcess.wait",
    "يوتولس_فورك_مجرد_تشيلد_بروسيس_سيند_سيجنال": "aiotools.fork.AbstractChildProcess.send_signal",
    "يوتولس_فونك_الأقل_حديثاً_ذاكرة_مؤقتة": "aiotools.func.lru_cache",
    "يوتولس_كانسيل_كانسيل_اند_انتظار": "aiotools.cancel.cancel_and_wait",
    "يوتولس_كومبات_ضبط_تاسك_اسم": "aiotools.compat.set_task_name",
    "يوتولس_كومبات_كورينت_تاسك": "aiotools.compat.current_task",
    "يوتولس_كونتيكست_اسينك_كونتيكست_جمّع": "aiotools.context.AsyncContextGroup",
    "يوتولس_كونتيكست_اسينك_كونتيكست_جمّع_أضف": "aiotools.context.AsyncContextGroup.add",
    "يوتولس_كونتيكست_اسينك_كونتيكست_جمّع_يكسيت_ستاتيس": "aiotools.context.AsyncContextGroup.exit_states",
    "يوتولس_كونتيكست_ريسيتينج": "aiotools.context.resetting",
    "يوتولس_كونتيكست_كلوسينج_اسينك": "aiotools.context.closing_async",
    "يوتولس_وتيلس_اس_كومبليتيد_ساف": "aiotools.utils.as_completed_safe",
    "يوتولس_وتيلس_جاثير_ساف": "aiotools.utils.gather_safe",
    "يوتولس_وتيلس_راك": "aiotools.utils.race",
}

AIOTOOLS_CONSTS = {
}

IMPORT_MODULES = ['aiotools', 'aiotools.cancel', 'aiotools.compat', 'aiotools.context', 'aiotools.defer', 'aiotools.fork', 'aiotools.func', 'aiotools.iter', 'aiotools.server', 'aiotools.supervisor', 'aiotools.taskcontext', 'aiotools.taskgroup.base', 'aiotools.taskgroup.common', 'aiotools.taskgroup.persistent', 'aiotools.taskgroup.types', 'aiotools.taskscope', 'aiotools.timeouts', 'aiotools.timer', 'aiotools.types', 'aiotools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiotools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOTOOLS_HELP = [
    "# aiotools - مكتبة aiotools للغة APL",
]

_AIOTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiotools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOTOOLS_CONSTS:
        return AIOTOOLS_CONSTS[word]
    if word in AIOTOOLS_FUNCS:
        return AIOTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOTOOLS_TOKEN.sub(_aiotools_replace, text)
