# مكتبة aiotools للغة APL

مكتبة aiotools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiotools`.

## التثبيت

```
عمار مكتبة تحميل aiotools
```

أو من داخل مشروعك:

```apl
استورد aiotools
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiotools`، فلازم تكون متسطبة:

```
pip install aiotools
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوتولس_أنواع_اسينك_كلوسابل` | `aiotools.types.AsyncClosable` | دالة |
| `يوتولس_أنواع_اسينك_كلوسابل_أغلق` | `aiotools.types.AsyncClosable.close` | دالة |
| `يوتولس_تاسكجراوب_أساس_تاسك_جمّع` | `aiotools.taskgroup.base.TaskGroup` | دالة |
| `يوتولس_تاسكجراوب_أساس_تاسك_جمّع_جلب_اسم` | `aiotools.taskgroup.base.TaskGroup.get_name` | دالة |
| `يوتولس_تاسكجراوب_أنواع_اسينك_استثناء_هاندلير` | `aiotools.taskgroup.types.AsyncExceptionHandler` | دالة |
| `يوتولس_تاسكجراوب_أنواع_تاسك_جمّع_خطأ` | `aiotools.taskgroup.types.TaskGroupError` | دالة |
| `يوتولس_تاسكجراوب_أنواع_مولتي_خطأ` | `aiotools.taskgroup.types.MultiError` | دالة |
| `يوتولس_تاسكجراوب_أنواع_مولتي_خطأ_جلب_خطأ_أنواع` | `aiotools.taskgroup.types.MultiError.get_error_types` | دالة |
| `يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع` | `aiotools.taskgroup.persistent.PersistentTaskGroup` | دالة |
| `يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_إنشاء_تاسك` | `aiotools.taskgroup.persistent.PersistentTaskGroup.create_task` | دالة |
| `يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_جلب_اسم` | `aiotools.taskgroup.persistent.PersistentTaskGroup.get_name` | دالة |
| `يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_شوتدون` | `aiotools.taskgroup.persistent.PersistentTaskGroup.shutdown` | دالة |
| `يوتولس_تاسكجراوب_بيرسيستينت_بيرسيستينت_تاسك_جمّع_كل_بتاسكجراوبس` | `aiotools.taskgroup.persistent.PersistentTaskGroup.all_ptaskgroups` | دالة |
| `يوتولس_تاسكجراوب_كومون_إنشاء_تاسك_ويث_اسم` | `aiotools.taskgroup.common.create_task_with_name` | دالة |
| `يوتولس_تاسكسكوب_تاسك_سكوب` | `aiotools.taskscope.TaskScope` | دالة |
| `يوتولس_تاسكسكوب_تاسك_سكوب_إنشاء_تاسك` | `aiotools.taskscope.TaskScope.create_task` | دالة |
| `يوتولس_تاسكسكوب_تاسك_سكوب_ابورت` | `aiotools.taskscope.TaskScope.abort` | دالة |
| `يوتولس_تاسكسكوب_تاسك_سكوب_اكلوس` | `aiotools.taskscope.TaskScope.aclose` | دالة |
| `يوتولس_تاسكسكوب_شيلد_سكوب` | `aiotools.taskscope.ShieldScope` | دالة |
| `يوتولس_تاسكسكوب_شيلد_سكوب_إنشاء_تاسك` | `aiotools.taskscope.ShieldScope.create_task` | دالة |
| `يوتولس_تاسكسكوب_موف_عند_بعد` | `aiotools.taskscope.move_on_after` | دالة |
| `يوتولس_تاسكونتيكست_تاسك_كونتيكست` | `aiotools.taskcontext.TaskContext` | دالة |
| `يوتولس_تاسكونتيكست_تاسك_كونتيكست_إنشاء_تاسك` | `aiotools.taskcontext.TaskContext.create_task` | دالة |
| `يوتولس_تاسكونتيكست_تاسك_كونتيكست_اكلوس` | `aiotools.taskcontext.TaskContext.aclose` | دالة |
| `يوتولس_تاسكونتيكست_خطأ_ارج` | `aiotools.taskcontext.ErrorArg` | دالة |
| `يوتولس_تاسكونتيكست_لوب_استثناء_هاندلير` | `aiotools.taskcontext.LoopExceptionHandler` | دالة |
| `يوتولس_تكرار_يتير` | `aiotools.iter.aiter` | دالة |
| `يوتولس_تيمياوتس_مهلة` | `aiotools.timeouts.Timeout` | دالة |
| `يوتولس_تيمياوتس_مهلة_2` | `aiotools.timeouts.timeout` | دالة |
| `يوتولس_تيمياوتس_مهلة_ريستشيدول` | `aiotools.timeouts.Timeout.reschedule` | دالة |
| `يوتولس_تيمياوتس_مهلة_عند` | `aiotools.timeouts.timeout_at` | دالة |
| `يوتولس_تيمياوتس_مهلة_منتهي` | `aiotools.timeouts.Timeout.expired` | دالة |
| `يوتولس_تيمياوتس_مهلة_وهين` | `aiotools.timeouts.Timeout.when` | دالة |
| `يوتولس_تيمير_إنشاء_تيمير` | `aiotools.timer.create_timer` | دالة |
| `يوتولس_تيمير_تيمير_تأخير_بوليسي` | `aiotools.timer.TimerDelayPolicy` | دالة |
| `يوتولس_تيمير_فيرتوال_كلوك` | `aiotools.timer.VirtualClock` | دالة |
| `يوتولس_تيمير_فيرتوال_كلوك_باتش_لوب` | `aiotools.timer.VirtualClock.patch_loop` | دالة |
| `يوتولس_تيمير_فيرتوال_كلوك_فيرتوال_وقت` | `aiotools.timer.VirtualClock.virtual_time` | دالة |
| `يوتولس_سوبيرفيسور_سوبيرفيسور` | `aiotools.supervisor.Supervisor` | دالة |
| `يوتولس_سيرفير_اسينك_سيرفير_كونتيكست_ماناجير` | `aiotools.server.AsyncServerContextManager` | دالة |
| `يوتولس_سيرفير_بدء_سيرفير` | `aiotools.server.start_server` | دالة |
| `يوتولس_سيرفير_سيرفير_كونتيكست` | `aiotools.server.server_context` | دالة |
| `يوتولس_سيرفير_سيرفير_مين_كونتيكست_ماناجير` | `aiotools.server.ServerMainContextManager` | دالة |
| `يوتولس_سيرفير_مين_كونتيكست` | `aiotools.server.main_context` | دالة |
| `يوتولس_سيرفير_ينتيروبتيد_حسب_سيجنال` | `aiotools.server.InterruptedBySignal` | دالة |
| `يوتولس_فورك_افورك` | `aiotools.fork.afork` | دالة |
| `يوتولس_فورك_بوسيكس_تشيلد_بروسيس` | `aiotools.fork.PosixChildProcess` | دالة |
| `يوتولس_فورك_بوسيكس_تشيلد_بروسيس_انتظار` | `aiotools.fork.PosixChildProcess.wait` | دالة |
| `يوتولس_فورك_بوسيكس_تشيلد_بروسيس_سيند_سيجنال` | `aiotools.fork.PosixChildProcess.send_signal` | دالة |
| `يوتولس_فورك_بيدفد_تشيلد_بروسيس` | `aiotools.fork.PidfdChildProcess` | دالة |
| `يوتولس_فورك_بيدفد_تشيلد_بروسيس_انتظار` | `aiotools.fork.PidfdChildProcess.wait` | دالة |
| `يوتولس_فورك_بيدفد_تشيلد_بروسيس_سيند_سيجنال` | `aiotools.fork.PidfdChildProcess.send_signal` | دالة |
| `يوتولس_فورك_مجرد_تشيلد_بروسيس` | `aiotools.fork.AbstractChildProcess` | دالة |
| `يوتولس_فورك_مجرد_تشيلد_بروسيس_انتظار` | `aiotools.fork.AbstractChildProcess.wait` | دالة |
| `يوتولس_فورك_مجرد_تشيلد_بروسيس_سيند_سيجنال` | `aiotools.fork.AbstractChildProcess.send_signal` | دالة |
| `يوتولس_فونك_الأقل_حديثاً_ذاكرة_مؤقتة` | `aiotools.func.lru_cache` | دالة |
| `يوتولس_كانسيل_كانسيل_اند_انتظار` | `aiotools.cancel.cancel_and_wait` | دالة |
| `يوتولس_كومبات_ضبط_تاسك_اسم` | `aiotools.compat.set_task_name` | دالة |
| `يوتولس_كومبات_كورينت_تاسك` | `aiotools.compat.current_task` | دالة |
| `يوتولس_كونتيكست_اسينك_كونتيكست_جمّع` | `aiotools.context.AsyncContextGroup` | دالة |
| `يوتولس_كونتيكست_اسينك_كونتيكست_جمّع_أضف` | `aiotools.context.AsyncContextGroup.add` | دالة |
| `يوتولس_كونتيكست_اسينك_كونتيكست_جمّع_يكسيت_ستاتيس` | `aiotools.context.AsyncContextGroup.exit_states` | دالة |
| `يوتولس_كونتيكست_ريسيتينج` | `aiotools.context.resetting` | دالة |
| `يوتولس_كونتيكست_كلوسينج_اسينك` | `aiotools.context.closing_async` | دالة |
| `يوتولس_وتيلس_اس_كومبليتيد_ساف` | `aiotools.utils.as_completed_safe` | دالة |
| `يوتولس_وتيلس_جاثير_ساف` | `aiotools.utils.gather_safe` | دالة |
| `يوتولس_وتيلس_راك` | `aiotools.utils.race` | دالة |
