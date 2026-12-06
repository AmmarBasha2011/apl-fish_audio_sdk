"""مولّد تلقائياً — مكتبة fish_audio_sdk لـ APL.

مكتبة fish_audio_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fish_audio_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FISH_AUDIO_SDK_FUNCS = {
    "فيش_اوديو_سدك_ابيس_سيسيون": "fish_audio_sdk.apis.Session",
    "فيش_اوديو_سدك_ابيس_سيسيون_إنشاء_موديل": "fish_audio_sdk.apis.Session.create_model",
    "فيش_اوديو_سدك_ابيس_سيسيون_احذف_موديل": "fish_audio_sdk.apis.Session.delete_model",
    "فيش_اوديو_سدك_ابيس_سيسيون_اسر": "fish_audio_sdk.apis.Session.asr",
    "فيش_اوديو_سدك_ابيس_سيسيون_تس": "fish_audio_sdk.apis.Session.tts",
    "فيش_اوديو_سدك_ابيس_سيسيون_جلب_ابي_كريديت": "fish_audio_sdk.apis.Session.get_api_credit",
    "فيش_اوديو_سدك_ابيس_سيسيون_جلب_باكاج": "fish_audio_sdk.apis.Session.get_package",
    "فيش_اوديو_سدك_ابيس_سيسيون_جلب_موديل": "fish_audio_sdk.apis.Session.get_model",
    "فيش_اوديو_سدك_ابيس_سيسيون_حدّث_موديل": "fish_audio_sdk.apis.Session.update_model",
    "فيش_اوديو_سدك_ابيس_سيسيون_قائمة_موديلس": "fish_audio_sdk.apis.Session.list_models",
    "فيش_اوديو_سدك_ابيس_صفّي_لاشيء": "fish_audio_sdk.apis.filter_none",
    "فيش_اوديو_سدك_ستشيماس_API_كريديت_ينتيتي": "fish_audio_sdk.schemas.APICreditEntity",
    "فيش_اوديو_سدك_ستشيماس_API_كريديت_ينتيتي_موديل_بوست_ينيت": "fish_audio_sdk.schemas.APICreditEntity.model_post_init",
    "فيش_اوديو_سدك_ستشيماس_ASR_ريسبونس": "fish_audio_sdk.schemas.ASRResponse",
    "فيش_اوديو_سدك_ستشيماس_ASR_ريكويست": "fish_audio_sdk.schemas.ASRRequest",
    "فيش_اوديو_سدك_ستشيماس_ASR_سيجمينت": "fish_audio_sdk.schemas.ASRSegment",
    "فيش_اوديو_سدك_ستشيماس_TTS_ريكويست": "fish_audio_sdk.schemas.TTSRequest",
    "فيش_اوديو_سدك_ستشيماس_أغلق_يفينت": "fish_audio_sdk.schemas.CloseEvent",
    "فيش_اوديو_سدك_ستشيماس_اوثور_ينتيتي": "fish_audio_sdk.schemas.AuthorEntity",
    "فيش_اوديو_سدك_ستشيماس_باجيناتيد_ريسبونس": "fish_audio_sdk.schemas.PaginatedResponse",
    "فيش_اوديو_سدك_ستشيماس_باكاج_ينتيتي": "fish_audio_sdk.schemas.PackageEntity",
    "فيش_اوديو_سدك_ستشيماس_باكاج_ينتيتي_موديل_بوست_ينيت": "fish_audio_sdk.schemas.PackageEntity.model_post_init",
    "فيش_اوديو_سدك_ستشيماس_بدء_يفينت": "fish_audio_sdk.schemas.StartEvent",
    "فيش_اوديو_سدك_ستشيماس_بروسودي": "fish_audio_sdk.schemas.Prosody",
    "فيش_اوديو_سدك_ستشيماس_ريفيرينك_اوديو": "fish_audio_sdk.schemas.ReferenceAudio",
    "فيش_اوديو_سدك_ستشيماس_عينة_ينتيتي": "fish_audio_sdk.schemas.SampleEntity",
    "فيش_اوديو_سدك_ستشيماس_موديل_ينتيتي": "fish_audio_sdk.schemas.ModelEntity",
    "فيش_اوديو_سدك_ستشيماس_نص_يفينت": "fish_audio_sdk.schemas.TextEvent",
    "فيش_اوديو_سدك_ويبسوكيت_اسينك_ويب_سوكيت_سيسيون": "fish_audio_sdk.websocket.AsyncWebSocketSession",
    "فيش_اوديو_سدك_ويبسوكيت_اسينك_ويب_سوكيت_سيسيون_أغلق": "fish_audio_sdk.websocket.AsyncWebSocketSession.close",
    "فيش_اوديو_سدك_ويبسوكيت_اسينك_ويب_سوكيت_سيسيون_تس": "fish_audio_sdk.websocket.AsyncWebSocketSession.tts",
    "فيش_اوديو_سدك_ويبسوكيت_ويب_سوكيت_سيسيون": "fish_audio_sdk.websocket.WebSocketSession",
    "فيش_اوديو_سدك_ويبسوكيت_ويب_سوكيت_سيسيون_أغلق": "fish_audio_sdk.websocket.WebSocketSession.close",
    "فيش_اوديو_سدك_ويبسوكيت_ويب_سوكيت_سيسيون_تس": "fish_audio_sdk.websocket.WebSocketSession.tts",
    "فيش_اوديو_سدك_يكسيبتيونس_هتب_كود_ير": "fish_audio_sdk.exceptions.HttpCodeErr",
    "فيش_اوديو_سدك_يكسيبتيونس_ويب_سوكيت_ير": "fish_audio_sdk.exceptions.WebSocketErr",
    "فيش_اوديو_سدك_يو_IO_استدعاء": "fish_audio_sdk.io.IOCall",
    "فيش_اوديو_سدك_يو_IO_استدعاء_اويتابل": "fish_audio_sdk.io.IOCall.awaitable",
    "فيش_اوديو_سدك_يو_IO_استدعاء_ديسكريبتور": "fish_audio_sdk.io.IOCallDescriptor",
    "فيش_اوديو_سدك_يو_تدفق_IO_استدعاء": "fish_audio_sdk.io.StreamIOCall",
    "فيش_اوديو_سدك_يو_تدفق_IO_استدعاء_اويتابل": "fish_audio_sdk.io.StreamIOCall.awaitable",
    "فيش_اوديو_سدك_يو_تدفق_IO_استدعاء_ديسكريبتور": "fish_audio_sdk.io.StreamIOCallDescriptor",
    "فيش_اوديو_سدك_يو_ريكويست": "fish_audio_sdk.io.Request",
    "فيش_اوديو_سدك_يو_ريموت_استدعاء": "fish_audio_sdk.io.RemoteCall",
    "فيش_اوديو_سدك_يو_ريموت_استدعاء_ينيت_اسينك_كلينت": "fish_audio_sdk.io.RemoteCall.init_async_client",
    "فيش_اوديو_سدك_يو_ريموت_استدعاء_ينيت_تزامن_كلينت": "fish_audio_sdk.io.RemoteCall.init_sync_client",
    "فيش_اوديو_سدك_يو_كونفيرت": "fish_audio_sdk.io.convert",
    "فيش_اوديو_سدك_يو_كونفيرت_تدفق": "fish_audio_sdk.io.convert_stream",
}

FISH_AUDIO_SDK_CONSTS = {
    "فيش_اوديو_سدك_ابيس_TYPE_تشيكينج": "fish_audio_sdk.apis.TYPE_CHECKING",
    "فيش_اوديو_سدك_ويبسوكيت_ليجاسي_USER_AGENT": "fish_audio_sdk.websocket.LEGACY_USER_AGENT",
    "فيش_اوديو_سدك_يو_USER_AGENT": "fish_audio_sdk.io.USER_AGENT",
    "فيش_اوديو_سدك_يو_ليجاسي_USER_AGENT": "fish_audio_sdk.io.LEGACY_USER_AGENT",
}

IMPORT_MODULES = ['fish_audio_sdk', 'fish_audio_sdk.apis', 'fish_audio_sdk.exceptions', 'fish_audio_sdk.io', 'fish_audio_sdk.schemas', 'fish_audio_sdk.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:fish_audio_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FISH_AUDIO_SDK_HELP = [
    "# fish_audio_sdk - مكتبة fish_audio_sdk للغة APL",
]

_FISH_AUDIO_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fish_audio_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FISH_AUDIO_SDK_CONSTS:
        return FISH_AUDIO_SDK_CONSTS[word]
    if word in FISH_AUDIO_SDK_FUNCS:
        return FISH_AUDIO_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FISH_AUDIO_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FISH_AUDIO_SDK_TOKEN.sub(_fish_audio_sdk_replace, text)
