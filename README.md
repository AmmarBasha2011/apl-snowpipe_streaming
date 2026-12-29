Last updated: 2026-12-11

# مكتبة snowpipe_streaming للغة APL

مكتبة snowflake للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `snowflake`.

## التثبيت

```
عمار مكتبة تحميل snowpipe_streaming
```

أو من داخل مشروعك:

```apl
استورد snowflake
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `snowflake`، فلازم تكون متسطبة:

```
pip install snowpipe-streaming
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 41، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سنوفلاك_ينجيست_ستريمينج_اوث_توكين_اوث_توكين` | `snowflake.ingest.streaming.auth_token.AuthToken` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_اوث_توكين_اوث_توكين_ويث_سبكس_سيرفيك_توكين` | `snowflake.ingest.streaming.auth_token.AuthToken.with_spcs_service_token` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_تشانيل_ستاتوس_تشانيل_ستاتوس` | `snowflake.ingest.streaming.channel_status.ChannelStatus` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_تشانيل_ستاتوس_تشانيل_ستاتوس_فروم_بي_ستاتوس` | `snowflake.ingest.streaming.channel_status.ChannelStatus.from_py_status` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_خطأ_ديتيل_خطأ_ديتيل` | `snowflake.ingest.streaming.error_detail.ErrorDetail` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_أغلق` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.close` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_ألحق_رو` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.append_row` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_ألحق_روس` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.append_rows` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_انتظار_فور_فلوش` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.wait_for_flush` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_انتظار_فور_كوميت` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.wait_for_commit` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_جلب_تشانيل_ستاتوس` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.get_channel_status` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_جلب_لاتيست_كوميتيد_وفسيت_توكين` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.get_latest_committed_offset_token` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_هل_كلوسيد` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.is_closed` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_ستريمينج_ينجيست_تشانيل_ينيتيات_فلوش` | `snowflake.ingest.streaming.streaming_ingest_channel.StreamingIngestChannel.initiate_flush` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_خطأ_ستريمينج_ينجيست_خطأ` | `snowflake.ingest.streaming.streaming_ingest_error.StreamingIngestError` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_خطأ_ستريمينج_ينجيست_خطأ_كود` | `snowflake.ingest.streaming.streaming_ingest_error.StreamingIngestErrorCode` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_خطأ_ستريمينج_ينجيست_خطأ_كود_فروم_نص` | `snowflake.ingest.streaming.streaming_ingest_error.StreamingIngestErrorCode.from_string` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_أسقط_تشانيل` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.drop_channel` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_أغلق` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.close` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_افتح_تشانيل` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.open_channel` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_انتظار_فور_فلوش` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.wait_for_flush` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_جلب_تشانيل_ستاتوسيس` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.get_channel_statuses` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_جلب_لاتيست_كوميتيد_وفسيت_توكينس` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.get_latest_committed_offset_tokens` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_جلب_يلاستيك_تشانيل` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.get_elastic_channel` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_فروم_تابل` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.from_table` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_هل_كلوسيد` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.is_closed` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_كلينت_ستريمينج_ينجيست_كلينت_ينيتيات_فلوش` | `snowflake.ingest.streaming.streaming_ingest_client.StreamingIngestClient.initiate_flush` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_رو` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_row` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_رو_ويث_انتظار` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_row_with_wait` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_روس` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_rows` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ألحق_روس_ويث_انتظار` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.append_rows_with_wait` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_انتظار_فور_فلوش` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.wait_for_flush` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_جلب_تشانيل_ستاتوس` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.get_channel_status` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ضبط_خطأ_هاندلير` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.set_error_handler` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ضبط_سوكسيس_هاندلير` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.set_success_handler` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_هل_كلوسيد` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.is_closed` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_يلاستيك_تشانيل_ستريمينج_ينجيست_يلاستيك_تشانيل_ينيتيات_فلوش` | `snowflake.ingest.streaming.streaming_ingest_elastic_channel.StreamingIngestElasticChannel.initiate_flush` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_سوكسيس_ديتيل_سوكسيس_ديتيل` | `snowflake.ingest.streaming.success_detail.SuccessDetail` | دالة |
| `سنوفلاك_ينجيست_ستريمينج_ستريمينج_ينجيست_تشانيل_WAIT_FOR_كوميت_CHECK_ينتيرفال_ثوانٍ` | `snowflake.ingest.streaming.streaming_ingest_channel.WAIT_FOR_COMMIT_CHECK_INTERVAL_SECONDS` | ثابت |
