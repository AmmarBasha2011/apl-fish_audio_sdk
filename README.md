Last updated: 2026-12-06

# مكتبة fish_audio_sdk للغة APL

مكتبة fish_audio_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fish_audio_sdk`.

## التثبيت

```
عمار مكتبة تحميل fish_audio_sdk
```

أو من داخل مشروعك:

```apl
استورد fish_audio_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fish_audio_sdk`، فلازم تكون متسطبة:

```
pip install fish-audio-sdk
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 48، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيش_اوديو_سدك_ابيس_سيسيون` | `fish_audio_sdk.apis.Session` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_إنشاء_موديل` | `fish_audio_sdk.apis.Session.create_model` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_احذف_موديل` | `fish_audio_sdk.apis.Session.delete_model` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_اسر` | `fish_audio_sdk.apis.Session.asr` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_تس` | `fish_audio_sdk.apis.Session.tts` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_جلب_ابي_كريديت` | `fish_audio_sdk.apis.Session.get_api_credit` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_جلب_باكاج` | `fish_audio_sdk.apis.Session.get_package` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_جلب_موديل` | `fish_audio_sdk.apis.Session.get_model` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_حدّث_موديل` | `fish_audio_sdk.apis.Session.update_model` | دالة |
| `فيش_اوديو_سدك_ابيس_سيسيون_قائمة_موديلس` | `fish_audio_sdk.apis.Session.list_models` | دالة |
| `فيش_اوديو_سدك_ابيس_صفّي_لاشيء` | `fish_audio_sdk.apis.filter_none` | دالة |
| `فيش_اوديو_سدك_ستشيماس_API_كريديت_ينتيتي` | `fish_audio_sdk.schemas.APICreditEntity` | دالة |
| `فيش_اوديو_سدك_ستشيماس_API_كريديت_ينتيتي_موديل_بوست_ينيت` | `fish_audio_sdk.schemas.APICreditEntity.model_post_init` | دالة |
| `فيش_اوديو_سدك_ستشيماس_ASR_ريسبونس` | `fish_audio_sdk.schemas.ASRResponse` | دالة |
| `فيش_اوديو_سدك_ستشيماس_ASR_ريكويست` | `fish_audio_sdk.schemas.ASRRequest` | دالة |
| `فيش_اوديو_سدك_ستشيماس_ASR_سيجمينت` | `fish_audio_sdk.schemas.ASRSegment` | دالة |
| `فيش_اوديو_سدك_ستشيماس_TTS_ريكويست` | `fish_audio_sdk.schemas.TTSRequest` | دالة |
| `فيش_اوديو_سدك_ستشيماس_أغلق_يفينت` | `fish_audio_sdk.schemas.CloseEvent` | دالة |
| `فيش_اوديو_سدك_ستشيماس_اوثور_ينتيتي` | `fish_audio_sdk.schemas.AuthorEntity` | دالة |
| `فيش_اوديو_سدك_ستشيماس_باجيناتيد_ريسبونس` | `fish_audio_sdk.schemas.PaginatedResponse` | دالة |
| `فيش_اوديو_سدك_ستشيماس_باكاج_ينتيتي` | `fish_audio_sdk.schemas.PackageEntity` | دالة |
| `فيش_اوديو_سدك_ستشيماس_باكاج_ينتيتي_موديل_بوست_ينيت` | `fish_audio_sdk.schemas.PackageEntity.model_post_init` | دالة |
| `فيش_اوديو_سدك_ستشيماس_بدء_يفينت` | `fish_audio_sdk.schemas.StartEvent` | دالة |
| `فيش_اوديو_سدك_ستشيماس_بروسودي` | `fish_audio_sdk.schemas.Prosody` | دالة |
| `فيش_اوديو_سدك_ستشيماس_ريفيرينك_اوديو` | `fish_audio_sdk.schemas.ReferenceAudio` | دالة |
| `فيش_اوديو_سدك_ستشيماس_عينة_ينتيتي` | `fish_audio_sdk.schemas.SampleEntity` | دالة |
| `فيش_اوديو_سدك_ستشيماس_موديل_ينتيتي` | `fish_audio_sdk.schemas.ModelEntity` | دالة |
| `فيش_اوديو_سدك_ستشيماس_نص_يفينت` | `fish_audio_sdk.schemas.TextEvent` | دالة |
| `فيش_اوديو_سدك_ويبسوكيت_اسينك_ويب_سوكيت_سيسيون` | `fish_audio_sdk.websocket.AsyncWebSocketSession` | دالة |
| `فيش_اوديو_سدك_ويبسوكيت_اسينك_ويب_سوكيت_سيسيون_أغلق` | `fish_audio_sdk.websocket.AsyncWebSocketSession.close` | دالة |
| `فيش_اوديو_سدك_ويبسوكيت_اسينك_ويب_سوكيت_سيسيون_تس` | `fish_audio_sdk.websocket.AsyncWebSocketSession.tts` | دالة |
| `فيش_اوديو_سدك_ويبسوكيت_ويب_سوكيت_سيسيون` | `fish_audio_sdk.websocket.WebSocketSession` | دالة |
| `فيش_اوديو_سدك_ويبسوكيت_ويب_سوكيت_سيسيون_أغلق` | `fish_audio_sdk.websocket.WebSocketSession.close` | دالة |
| `فيش_اوديو_سدك_ويبسوكيت_ويب_سوكيت_سيسيون_تس` | `fish_audio_sdk.websocket.WebSocketSession.tts` | دالة |
| `فيش_اوديو_سدك_يكسيبتيونس_هتب_كود_ير` | `fish_audio_sdk.exceptions.HttpCodeErr` | دالة |
| `فيش_اوديو_سدك_يكسيبتيونس_ويب_سوكيت_ير` | `fish_audio_sdk.exceptions.WebSocketErr` | دالة |
| `فيش_اوديو_سدك_يو_IO_استدعاء` | `fish_audio_sdk.io.IOCall` | دالة |
| `فيش_اوديو_سدك_يو_IO_استدعاء_اويتابل` | `fish_audio_sdk.io.IOCall.awaitable` | دالة |
| `فيش_اوديو_سدك_يو_IO_استدعاء_ديسكريبتور` | `fish_audio_sdk.io.IOCallDescriptor` | دالة |
| `فيش_اوديو_سدك_يو_تدفق_IO_استدعاء` | `fish_audio_sdk.io.StreamIOCall` | دالة |
| `فيش_اوديو_سدك_يو_تدفق_IO_استدعاء_اويتابل` | `fish_audio_sdk.io.StreamIOCall.awaitable` | دالة |
| `فيش_اوديو_سدك_يو_تدفق_IO_استدعاء_ديسكريبتور` | `fish_audio_sdk.io.StreamIOCallDescriptor` | دالة |
| `فيش_اوديو_سدك_يو_ريكويست` | `fish_audio_sdk.io.Request` | دالة |
| `فيش_اوديو_سدك_يو_ريموت_استدعاء` | `fish_audio_sdk.io.RemoteCall` | دالة |
| `فيش_اوديو_سدك_يو_ريموت_استدعاء_ينيت_اسينك_كلينت` | `fish_audio_sdk.io.RemoteCall.init_async_client` | دالة |
| `فيش_اوديو_سدك_يو_ريموت_استدعاء_ينيت_تزامن_كلينت` | `fish_audio_sdk.io.RemoteCall.init_sync_client` | دالة |
| `فيش_اوديو_سدك_يو_كونفيرت` | `fish_audio_sdk.io.convert` | دالة |
| `فيش_اوديو_سدك_يو_كونفيرت_تدفق` | `fish_audio_sdk.io.convert_stream` | دالة |
| `فيش_اوديو_سدك_ابيس_TYPE_تشيكينج` | `fish_audio_sdk.apis.TYPE_CHECKING` | ثابت |
| `فيش_اوديو_سدك_ويبسوكيت_ليجاسي_USER_AGENT` | `fish_audio_sdk.websocket.LEGACY_USER_AGENT` | ثابت |
| `فيش_اوديو_سدك_يو_USER_AGENT` | `fish_audio_sdk.io.USER_AGENT` | ثابت |
| `فيش_اوديو_سدك_يو_ليجاسي_USER_AGENT` | `fish_audio_sdk.io.LEGACY_USER_AGENT` | ثابت |
