"""مولّد تلقائياً — مكتبة snowpipe_streaming لـ APL.

مكتبة snowflake للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snowflake، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNOWPIPE_STREAMING_FUNCS = {
    "سنوفلاك_ينجيست_ستريمينج_اوث_توكين_اوث_توكين": "snowflake.ingest.streaming.auth_token.AuthToken",
    "سنوفلاك_ينجيست_ستريمينج_اوث_توكين_اوث_توكين_ويث_سبكس_سيرفيك_توكين": "snowflake.ingest.streaming.auth_token.AuthToken.with_spcs_service_token",
    "سنوفلاك_ينجيست_ستريمينج_تشانيل_ستاتوس_تشانيل_ستاتوس": "snowflake.ingest.streaming.channel_status.ChannelStatus",
    "سنوفلاك_ينجيست_ستريمينج_تشانيل_ستاتوس_تشانيل_ستاتوس_فروم_بي_ستاتوس": "snowflake.ingest.streaming.channel_status.ChannelStatus.from_py_status",
    "سنوفلاك_ينجيست_ستريمينج_خطأ_ديتيل_خطأ_ديتيل": "snowflake.ingest.streaming.error_detail.ErrorDetail",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_أغلق": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.close",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_ألحق_رو": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.append_row",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_ألحق_روس": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.append_rows",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_انتظار_فور_فلوش": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.wait_for_flush",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_انتظار_فور_كوميت": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.wait_for_commit",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_جلب_تشانيل_ستاتوس": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.get_channel_status",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_جلب_لاتيست_كوميتيد_وفسيت_توكين": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.get_latest_committed_offset_token",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_هل_كلوسيد": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.is_closed",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_ينيتيات_فلوش": "snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.initiate_flush",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_خطأ_ستريمينج_ينجيست_خطأ": "snowflake.ingest.streaming.streaming_ingest_error.StreamingIngestError",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_خطأ_ستريمينج_ينجيست_خطأ_كود": "snowflake.ingest.streaming.streaming_ingest_error.StreamingIngestErrorCode",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_خطأ_ستريمينج_ينجيست_خطأ_كود_فروم_نص": "snowflake.ingest.streaming.streaming_ingest_error.StreamingIngestErrorCode.from_string",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_أسقط_تشانيل": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.drop_channel",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_أغلق": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.close",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_افتح_تشانيل": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.open_channel",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_انتظار_فور_فلوش": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.wait_for_flush",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_جلب_تشانيل_ستاتوسيس": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.get_channel_statuses",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_جلب_لاتيست_كوميتيد_وفسيت_توكينس": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.get_latest_committed_offset_tokens",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_جلب_يلاستيك_تشانيل": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.get_elastic_channel",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_فروم_تابل": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.from_table",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_هل_كلوسيد": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.is_closed",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_ينيتيات_فلوش": "snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.initiate_flush",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_رو": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_row",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_رو_ويث_انتظار": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_row_with_wait",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_روس": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_rows",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_روس_ويث_انتظار": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_rows_with_wait",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_انتظار_فور_فلوش": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.wait_for_flush",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_جلب_تشانيل_ستاتوس": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.get_channel_status",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ضبط_خطأ_هاندلير": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.set_error_handler",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ضبط_سوكسيس_هاندلير": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.set_success_handler",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_هل_كلوسيد": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.is_closed",
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ينيتيات_فلوش": "snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.initiate_flush",
    "سنوفلاك_ينجيست_ستريمينج_سوكسيس_ديتيل_سوكسيس_ديتيل": "snowflake.ingest.streaming.success_detail.SuccessDetail",
}

SNOWPIPE_STREAMING_CONSTS = {
    "سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_WAIT_FOR_كوميت_CHECK_ينتيرفال_ثوانٍ": "snowflake.ingest.streaming.streaming_ingest_channel.WAIT_FOR_COMMIT_CHECK_INTERVAL_SECONDS",
}

IMPORT_MODULES = ['snowflake', 'snowflake.ingest.streaming.auth_token', 'snowflake.ingest.streaming.channel_status', 'snowflake.ingest.streaming.error_detail', 'snowflake.ingest.streaming.streaming_ingest_channel', 'snowflake.ingest.streaming.streaming_ingest_client', 'snowflake.ingest.streaming.streaming_ingest_elastic_channel', 'snowflake.ingest.streaming.streaming_ingest_error', 'snowflake.ingest.streaming.success_detail']
IMPORT_CHECK = r"(?<![\w.])(?:snowflake)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNOWPIPE_STREAMING_HELP = [
    "# snowpipe_streaming - مكتبة snowflake للغة APL",
]

_SNOWPIPE_STREAMING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snowpipe_streaming_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNOWPIPE_STREAMING_CONSTS:
        return SNOWPIPE_STREAMING_CONSTS[word]
    if word in SNOWPIPE_STREAMING_FUNCS:
        return SNOWPIPE_STREAMING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNOWPIPE_STREAMING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNOWPIPE_STREAMING_TOKEN.sub(_snowpipe_streaming_replace, text)
