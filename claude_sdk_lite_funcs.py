"""مولّد تلقائياً — مكتبة claude_sdk_lite لـ APL.

مكتبة claude_sdk_lite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية claude_sdk_lite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLAUDE_SDK_LITE_FUNCS = {
    "كلاود_سدك_ليت_أنواع_اسيستانت_ميساج": "claude_sdk_lite.types.AssistantMessage",
    "كلاود_سدك_ليت_أنواع_تدفق_يفينت": "claude_sdk_lite.types.StreamEvent",
    "كلاود_سدك_ليت_أنواع_تول_نتيجة_بلوك": "claude_sdk_lite.types.ToolResultBlock",
    "كلاود_سدك_ليت_أنواع_تول_وس_بلوك": "claude_sdk_lite.types.ToolUseBlock",
    "كلاود_سدك_ليت_أنواع_ثينكينج_بلوك": "claude_sdk_lite.types.ThinkingBlock",
    "كلاود_سدك_ليت_أنواع_سيستيم_ميساج": "claude_sdk_lite.types.SystemMessage",
    "كلاود_سدك_ليت_أنواع_كونترول_ريسبونس_ميساج": "claude_sdk_lite.types.ControlResponseMessage",
    "كلاود_سدك_ليت_أنواع_نتيجة_ميساج": "claude_sdk_lite.types.ResultMessage",
    "كلاود_سدك_ليت_أنواع_نص_بلوك": "claude_sdk_lite.types.TextBlock",
    "كلاود_سدك_ليت_أنواع_وسير_ميساج": "claude_sdk_lite.types.UserMessage",
    "كلاود_سدك_ليت_أنواع_ونكنون_ميساج": "claude_sdk_lite.types.UnknownMessage",
    "كلاود_سدك_ليت_أنواع_ينتيروبت_بلوك": "claude_sdk_lite.types.InterruptBlock",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_إيقاف": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.stop",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_اقرأ_أسطر": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.read_lines",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_اكتب_ريكويست": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.write_request",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_اكتب_ينتيروبت": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.write_interrupt",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_بدء": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.start",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_تشيك_خطأ": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.check_error",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_جلب_ستدير": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.get_stderr",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_اسينك_بيرسيستينت_بروسيس_ماناجير_هل_اليف": "claude_sdk_lite.async_persistent_executor.AsyncPersistentProcessManager.is_alive",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير": "claude_sdk_lite.persistent_executor.PersistentProcessManager",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_إيقاف": "claude_sdk_lite.persistent_executor.PersistentProcessManager.stop",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_اقرأ_أسطر": "claude_sdk_lite.persistent_executor.PersistentProcessManager.read_lines",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_اكتب_ريكويست": "claude_sdk_lite.persistent_executor.PersistentProcessManager.write_request",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_اكتب_ينتيروبت": "claude_sdk_lite.persistent_executor.PersistentProcessManager.write_interrupt",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_بدء": "claude_sdk_lite.persistent_executor.PersistentProcessManager.start",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_تشيك_خطأ": "claude_sdk_lite.persistent_executor.PersistentProcessManager.check_error",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_جلب_ستدير": "claude_sdk_lite.persistent_executor.PersistentProcessManager.get_stderr",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بيرسيستينت_بروسيس_ماناجير_هل_اليف": "claude_sdk_lite.persistent_executor.PersistentProcessManager.is_alive",
    "كلاود_سدك_ليت_خيارات_كلاود_خيارات": "claude_sdk_lite.options.ClaudeOptions",
    "كلاود_سدك_ليت_خيارات_كلاود_خيارات_بويلد_سوبروسيس_كوارجس": "claude_sdk_lite.options.ClaudeOptions.build_subprocess_kwargs",
    "كلاود_سدك_ليت_خيارات_كلاود_خيارات_بويلد_كوماند": "claude_sdk_lite.options.ClaudeOptions.build_command",
    "كلاود_سدك_ليت_خيارات_كلاود_خيارات_فاليدات_اوتبوت_فورمات": "claude_sdk_lite.options.ClaudeOptions.validate_output_format",
    "كلاود_سدك_ليت_خيارات_كلاود_خيارات_فاليدات_بيرميسيون_نمط": "claude_sdk_lite.options.ClaudeOptions.validate_permission_mode",
    "كلاود_سدك_ليت_خيارات_كلاود_خيارات_فاليدات_ينبوت_فورمات": "claude_sdk_lite.options.ClaudeOptions.validate_input_format",
    "كلاود_سدك_ليت_كلينت_اسينك_كلاود_كلينت": "claude_sdk_lite.client.AsyncClaudeClient",
    "كلاود_سدك_ليت_كلينت_اسينك_كلاود_كلينت_جلب_ستدير": "claude_sdk_lite.client.AsyncClaudeClient.get_stderr",
    "كلاود_سدك_ليت_كلينت_اسينك_كلاود_كلينت_ديسكونيكت": "claude_sdk_lite.client.AsyncClaudeClient.disconnect",
    "كلاود_سدك_ليت_كلينت_اسينك_كلاود_كلينت_سيند_ريكويست": "claude_sdk_lite.client.AsyncClaudeClient.send_request",
    "كلاود_سدك_ليت_كلينت_اسينك_كلاود_كلينت_كونيكت": "claude_sdk_lite.client.AsyncClaudeClient.connect",
    "كلاود_سدك_ليت_كلينت_اسينك_كلاود_كلينت_ينتيروبت": "claude_sdk_lite.client.AsyncClaudeClient.interrupt",
    "كلاود_سدك_ليت_كلينت_كلاود_كلينت": "claude_sdk_lite.client.ClaudeClient",
    "كلاود_سدك_ليت_كلينت_كلاود_كلينت_ديسكونيكت": "claude_sdk_lite.client.ClaudeClient.disconnect",
    "كلاود_سدك_ليت_كلينت_كلاود_كلينت_سيند_ريكويست": "claude_sdk_lite.client.ClaudeClient.send_request",
    "كلاود_سدك_ليت_كلينت_كلاود_كلينت_كونيكت": "claude_sdk_lite.client.ClaudeClient.connect",
    "كلاود_سدك_ليت_كلينت_كلاود_كلينت_ينتيروبت": "claude_sdk_lite.client.ClaudeClient.interrupt",
    "كلاود_سدك_ليت_ميساج_بارسير_بارس_ميساج": "claude_sdk_lite.message_parser.parse_message",
    "كلاود_سدك_ليت_ميساج_بارسير_ميساج_بارس_خطأ": "claude_sdk_lite.message_parser.MessageParseError",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير_انتظار_فور_كومبليتيون": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler.wait_for_completion",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير_جلب_ميساجيس": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler.get_messages",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير_عند_كويري_بدء": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler.on_query_start",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير_عند_كويري_كومبليت": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler.on_query_complete",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير_عند_ميساج": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler.on_message",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_افتراضي_ميساج_هاندلير_هل_كومبليت": "claude_sdk_lite.message_handler.AsyncDefaultMessageHandler.is_complete",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_ميساج_يفينت_ليستينير": "claude_sdk_lite.message_handler.AsyncMessageEventListener",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_ميساج_يفينت_ليستينير_عند_خطأ": "claude_sdk_lite.message_handler.AsyncMessageEventListener.on_error",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_ميساج_يفينت_ليستينير_عند_كويري_بدء": "claude_sdk_lite.message_handler.AsyncMessageEventListener.on_query_start",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_ميساج_يفينت_ليستينير_عند_كويري_كومبليت": "claude_sdk_lite.message_handler.AsyncMessageEventListener.on_query_complete",
    "كلاود_سدك_ليت_ميساج_هاندلير_اسينك_ميساج_يفينت_ليستينير_عند_ميساج": "claude_sdk_lite.message_handler.AsyncMessageEventListener.on_message",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير": "claude_sdk_lite.message_handler.DefaultMessageHandler",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير_انتظار_فور_كومبليتيون": "claude_sdk_lite.message_handler.DefaultMessageHandler.wait_for_completion",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير_جلب_ميساجيس": "claude_sdk_lite.message_handler.DefaultMessageHandler.get_messages",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير_عند_كويري_بدء": "claude_sdk_lite.message_handler.DefaultMessageHandler.on_query_start",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير_عند_كويري_كومبليت": "claude_sdk_lite.message_handler.DefaultMessageHandler.on_query_complete",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير_عند_ميساج": "claude_sdk_lite.message_handler.DefaultMessageHandler.on_message",
    "كلاود_سدك_ليت_ميساج_هاندلير_افتراضي_ميساج_هاندلير_هل_كومبليت": "claude_sdk_lite.message_handler.DefaultMessageHandler.is_complete",
    "كلاود_سدك_ليت_ميساج_هاندلير_ميساج_يفينت_ليستينير": "claude_sdk_lite.message_handler.MessageEventListener",
    "كلاود_سدك_ليت_ميساج_هاندلير_ميساج_يفينت_ليستينير_عند_خطأ": "claude_sdk_lite.message_handler.MessageEventListener.on_error",
    "كلاود_سدك_ليت_ميساج_هاندلير_ميساج_يفينت_ليستينير_عند_كويري_بدء": "claude_sdk_lite.message_handler.MessageEventListener.on_query_start",
    "كلاود_سدك_ليت_ميساج_هاندلير_ميساج_يفينت_ليستينير_عند_كويري_كومبليت": "claude_sdk_lite.message_handler.MessageEventListener.on_query_complete",
    "كلاود_سدك_ليت_ميساج_هاندلير_ميساج_يفينت_ليستينير_عند_ميساج": "claude_sdk_lite.message_handler.MessageEventListener.on_message",
    "كلاود_سدك_ليت_وتيلس_جد_تول_ين_سيستيم": "claude_sdk_lite.utils.find_tool_in_system",
    "كلاود_سدك_ليت_وتيلس_جد_تول_ين_سيستيم_تزامن": "claude_sdk_lite.utils.find_tool_in_system_sync",
    "كلاود_سدك_ليت_يكسيبتيونس_CLI_نوت_فاوند_خطأ": "claude_sdk_lite.exceptions.CLINotFoundError",
    "كلاود_سدك_ليت_يكسيبتيونس_CLI_يكسيكوتيون_خطأ": "claude_sdk_lite.exceptions.CLIExecutionError",
    "كلاود_سدك_ليت_يكسيبتيونس_بروسيس_يكسيكوتيون_خطأ": "claude_sdk_lite.exceptions.ProcessExecutionError",
    "كلاود_سدك_ليت_يكسيبتيونس_كلاود_SDK_ليت_خطأ": "claude_sdk_lite.exceptions.ClaudeSDKLiteError",
    "كلاود_سدك_ليت_يكسيبتيونس_كويري_خطأ": "claude_sdk_lite.exceptions.QueryError",
    "كلاود_سدك_ليت_يكسيكوتورس_اسينك_بروسيس_يكسيكوتور": "claude_sdk_lite.executors.AsyncProcessExecutor",
    "كلاود_سدك_ليت_يكسيكوتورس_اسينك_بروسيس_يكسيكوتور_اسينك_يكسيكوت": "claude_sdk_lite.executors.AsyncProcessExecutor.async_execute",
    "كلاود_سدك_ليت_يكسيكوتورس_بروسيس_يكسيكوتور": "claude_sdk_lite.executors.ProcessExecutor",
    "كلاود_سدك_ليت_يكسيكوتورس_بروسيس_يكسيكوتور_يكسيكوت": "claude_sdk_lite.executors.ProcessExecutor.execute",
    "كلاود_سدك_ليت_يكسيكوتورس_تزامن_بروسيس_يكسيكوتور": "claude_sdk_lite.executors.SyncProcessExecutor",
    "كلاود_سدك_ليت_يكسيكوتورس_تزامن_بروسيس_يكسيكوتور_يكسيكوت": "claude_sdk_lite.executors.SyncProcessExecutor.execute",
}

CLAUDE_SDK_LITE_CONSTS = {
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_DRAIN_QUEUE_MAX_ITEMS": "claude_sdk_lite.async_persistent_executor.DRAIN_QUEUE_MAX_ITEMS",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_MAX_QUEUE_SIZE": "claude_sdk_lite.async_persistent_executor.MAX_QUEUE_SIZE",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_MAX_ستدير_LINES": "claude_sdk_lite.async_persistent_executor.MAX_STDERR_LINES",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_MAX_ينيتياليزاتيون_WAIT_TIME": "claude_sdk_lite.async_persistent_executor.MAX_INITIALIZATION_WAIT_TIME",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_TASK_WAIT_مهلة": "claude_sdk_lite.async_persistent_executor.TASK_WAIT_TIMEOUT",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_افتراضي_READ_مهلة": "claude_sdk_lite.async_persistent_executor.DEFAULT_READ_TIMEOUT",
    "كلاود_سدك_ليت_اسينك_بيرسيستينت_يكسيكوتور_بروسيس_WAIT_مهلة": "claude_sdk_lite.async_persistent_executor.PROCESS_WAIT_TIMEOUT",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_DRAIN_QUEUE_MAX_ITEMS": "claude_sdk_lite.persistent_executor.DRAIN_QUEUE_MAX_ITEMS",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_MAX_QUEUE_SIZE": "claude_sdk_lite.persistent_executor.MAX_QUEUE_SIZE",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_MAX_ستدير_LINES": "claude_sdk_lite.persistent_executor.MAX_STDERR_LINES",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_MAX_ينيتياليزاتيون_WAIT_TIME": "claude_sdk_lite.persistent_executor.MAX_INITIALIZATION_WAIT_TIME",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_QUEUE_PUT_مهلة": "claude_sdk_lite.persistent_executor.QUEUE_PUT_TIMEOUT",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_افتراضي_READ_مهلة": "claude_sdk_lite.persistent_executor.DEFAULT_READ_TIMEOUT",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_بروسيس_WAIT_مهلة": "claude_sdk_lite.persistent_executor.PROCESS_WAIT_TIMEOUT",
    "كلاود_سدك_ليت_بيرسيستينت_يكسيكوتور_ثريد_JOIN_مهلة": "claude_sdk_lite.persistent_executor.THREAD_JOIN_TIMEOUT",
}

IMPORT_MODULES = ['claude_sdk_lite', 'claude_sdk_lite.async_persistent_executor', 'claude_sdk_lite.client', 'claude_sdk_lite.exceptions', 'claude_sdk_lite.executors', 'claude_sdk_lite.message_handler', 'claude_sdk_lite.message_parser', 'claude_sdk_lite.options', 'claude_sdk_lite.persistent_executor', 'claude_sdk_lite.query', 'claude_sdk_lite.types', 'claude_sdk_lite.utils']
IMPORT_CHECK = r"(?<![\w.])(?:claude_sdk_lite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLAUDE_SDK_LITE_HELP = [
    "# claude_sdk_lite - مكتبة claude_sdk_lite للغة APL",
]

_CLAUDE_SDK_LITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _claude_sdk_lite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLAUDE_SDK_LITE_CONSTS:
        return CLAUDE_SDK_LITE_CONSTS[word]
    if word in CLAUDE_SDK_LITE_FUNCS:
        return CLAUDE_SDK_LITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLAUDE_SDK_LITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLAUDE_SDK_LITE_TOKEN.sub(_claude_sdk_lite_replace, text)
