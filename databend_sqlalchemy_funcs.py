"""مولّد تلقائياً — مكتبة databend_sqlalchemy لـ APL.

مكتبة databend_sqlalchemy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية databend_sqlalchemy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATABEND_SQLALCHEMY_FUNCS = {
    "داتابيند_سقلالتشيمي_أنواع_FLOAT": "databend_sqlalchemy.types.FLOAT",
    "داتابيند_سقلالتشيمي_أنواع_بيتماب": "databend_sqlalchemy.types.BITMAP",
    "داتابيند_سقلالتشيمي_أنواع_بيتماب_بروسيس_نتيجة_قيمة": "databend_sqlalchemy.types.BITMAP.process_result_value",
    "داتابيند_سقلالتشيمي_أنواع_بيتماب_بيند_بروسيسور": "databend_sqlalchemy.types.BITMAP.bind_processor",
    "داتابيند_سقلالتشيمي_أنواع_بيتماب_بيند_يكسبريسيون": "databend_sqlalchemy.types.BITMAP.bind_expression",
    "داتابيند_سقلالتشيمي_أنواع_بيتماب_كولومن_يكسبريسيون": "databend_sqlalchemy.types.BITMAP.column_expression",
    "داتابيند_سقلالتشيمي_أنواع_بيتماب_نتيجة_بروسيسور": "databend_sqlalchemy.types.BITMAP.result_processor",
    "داتابيند_سقلالتشيمي_أنواع_تينينت": "databend_sqlalchemy.types.TINYINT",
    "داتابيند_سقلالتشيمي_أنواع_جيوجرافي": "databend_sqlalchemy.types.GEOGRAPHY",
    "داتابيند_سقلالتشيمي_أنواع_جيوميتري": "databend_sqlalchemy.types.GEOMETRY",
    "داتابيند_سقلالتشيمي_أنواع_داوبل": "databend_sqlalchemy.types.DOUBLE",
    "داتابيند_سقلالتشيمي_أنواع_ينتيرفال": "databend_sqlalchemy.types.INTERVAL",
    "داتابيند_سقلالتشيمي_أنواع_ينتيرفال_ادابت_يمولاتيد_إلى_ناتيف": "databend_sqlalchemy.types.INTERVAL.adapt_emulated_to_native",
    "داتابيند_سقلالتشيمي_أنواع_ينتيرفال_اس_جينيريك": "databend_sqlalchemy.types.INTERVAL.as_generic",
    "داتابيند_سقلالتشيمي_أنواع_ينتيرفال_ليتيرال_بروسيسور": "databend_sqlalchemy.types.INTERVAL.literal_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_ARRAY": "databend_sqlalchemy.databend_dialect.ARRAY",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_MAP": "databend_sqlalchemy.databend_dialect.MAP",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_جلب_هل_نولابل": "databend_sqlalchemy.databend_dialect.get_is_nullable",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_إنشاء_تابل_كونسترينتس": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.create_table_constraints",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_بوست_إنشاء_تابل": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.post_create_table",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_جلب_كولومن_سبيسيفيكاتيون": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.get_column_specification",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_أسقط_تابل_كومينت": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_drop_table_comment",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_أسقط_ستشيما": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_drop_schema",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_أسقط_فهرس": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_drop_index",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_إنشاء_تابل": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_create_table",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_إنشاء_فهرس": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_create_index",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_بريماري_مفتاح_كونسترينت": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_primary_key_constraint",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_ضبط_تابل_كومينت": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_set_table_comment",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_ضبط_كولومن_كومينت": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_set_column_comment",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_DDL_كومبيلير_فيسيت_فوريجن_مفتاح_كونسترينت": "databend_sqlalchemy.databend_dialect.DatabendDDLCompiler.visit_foreign_key_constraint",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_بيتماب": "databend_sqlalchemy.databend_dialect.DatabendBitmap",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_تاريخ": "databend_sqlalchemy.databend_dialect.DatabendDate",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_تاريخ_نتيجة_بروسيسور": "databend_sqlalchemy.databend_dialect.DatabendDate.result_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_تاريخ_وقت": "databend_sqlalchemy.databend_dialect.DatabendDateTime",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_تاريخ_وقت_ليتيرال_بروسيسور": "databend_sqlalchemy.databend_dialect.DatabendDateTime.literal_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_تاريخ_وقت_نتيجة_بروسيسور": "databend_sqlalchemy.databend_dialect.DatabendDateTime.result_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_تيني_صحيح": "databend_sqlalchemy.databend_dialect.DatabendTinyInt",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_جيوجرافي": "databend_sqlalchemy.databend_dialect.DatabendGeography",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_جيوميتري": "databend_sqlalchemy.databend_dialect.DatabendGeometry",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت": "databend_sqlalchemy.databend_dialect.DatabendDialect",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_إنشاء_سيرفير_سيد_كورسور": "databend_sqlalchemy.databend_dialect.DatabendDialect.create_server_side_cursor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_إنشاء_كونيكت_ارجس": "databend_sqlalchemy.databend_dialect.DatabendDialect.create_connect_args",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_بك_كونسترينت": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_pk_constraint",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_تابل_خيارات": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_table_options",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_تابل_كومينت": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_table_comment",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_تابل_ناميس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_table_names",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_تسلسل_ناميس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_sequence_names",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_تيمب_تابل_ناميس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_temp_table_names",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_ستشيما_ناميس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_schema_names",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_عرض_ديفينيتيون": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_view_definition",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_عرض_ناميس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_view_names",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_فوريجن_مفاتيح": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_foreign_keys",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_كولومنس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_columns",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_مولتي_تابل_كومينت": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_multi_table_comment",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_جلب_ينديكسيس": "databend_sqlalchemy.databend_dialect.DatabendDialect.get_indexes",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_دبابي": "databend_sqlalchemy.databend_dialect.DatabendDialect.dbapi",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_دو_رولباك": "databend_sqlalchemy.databend_dialect.DatabendDialect.do_rollback",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_كونيكت": "databend_sqlalchemy.databend_dialect.DatabendDialect.connect",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_يمبورت_دبابي": "databend_sqlalchemy.databend_dialect.DatabendDialect.import_dbapi",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_يملك_تابل": "databend_sqlalchemy.databend_dialect.DatabendDialect.has_table",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_دياليكت_يملك_تسلسل": "databend_sqlalchemy.databend_dialect.DatabendDialect.has_sequence",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير": "databend_sqlalchemy.databend_dialect.DatabendCompiler",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_جلب_سيليكت_بريكولومنس": "databend_sqlalchemy.databend_dialect.DatabendCompiler.get_select_precolumns",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_حد_كلاوس": "databend_sqlalchemy.databend_dialect.DatabendCompiler.limit_clause",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_ريندير_ليتيرال_قيمة": "databend_sqlalchemy.databend_dialect.DatabendCompiler.render_literal_value",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فور_حدّث_كلاوس": "databend_sqlalchemy.databend_dialect.DatabendCompiler.for_update_clause",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_ازور_بلوب_ستوراج": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_azure_blob_storage",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_امازون_س_3": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_amazon_s3",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_انسخ_فورمات": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_copy_format",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_انسخ_ينتو": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_copy_into",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_انسخ_ينتو_خيارات": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_copy_into_options",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_جوجل_كلاود_ستوراج": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_google_cloud_storage",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_ستاج": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_stage",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_سوبسترينج_فونك": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_substring_func",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_عدد_فونك": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_count_func",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_عشوائي_فونك": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_random_func",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_كاست": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_cast",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_كورينت_تاريخ_فونك": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_current_date_func",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_كونكات_وب_بيناري": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_concat_op_binary",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_ليك_وب_بيناري": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_like_op_binary",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_ملف_كولومن": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_file_column",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_ميرج": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_merge",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_نو_فونك": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_now_func",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_نوت_ليك_وب_بيناري": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_not_like_op_binary",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_وهين_ميرج_ماتشيد_احذف": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_when_merge_matched_delete",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_وهين_ميرج_ماتشيد_حدّث": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_when_merge_matched_update",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_كومبيلير_فيسيت_وهين_ميرج_ونماتشيد": "databend_sqlalchemy.databend_dialect.DatabendCompiler.visit_when_merge_unmatched",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_ARRAY": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_ARRAY",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_FLOAT": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_FLOAT",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_JSON": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_JSON",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_MAP": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.Visit_MAP",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_TIME": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_TIME",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_بيتماب": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_BITMAP",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_تينينت": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_TINYINT",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_جيوجرافي": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_GEOGRAPHY",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_جيوميتري": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_GEOMETRY",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_داوبل": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_DOUBLE",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_نفارتشار": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_NVARCHAR",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_نوميريك": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_NUMERIC",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوع_كومبيلير_فيسيت_ينتيرفال": "databend_sqlalchemy.databend_dialect.DatabendTypeCompiler.visit_INTERVAL",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوميريك": "databend_sqlalchemy.databend_dialect.DatabendNumeric",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_نوميريك_نتيجة_بروسيسور": "databend_sqlalchemy.databend_dialect.DatabendNumeric.result_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_وقت": "databend_sqlalchemy.databend_dialect.DatabendTime",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_وقت_ليتيرال_بروسيسور": "databend_sqlalchemy.databend_dialect.DatabendTime.literal_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_وقت_نتيجة_بروسيسور": "databend_sqlalchemy.databend_dialect.DatabendTime.result_processor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يدينتيفير_بريبارير": "databend_sqlalchemy.databend_dialect.DatabendIdentifierPreparer",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يدينتيفير_بريبارير_فورمات_تسلسل": "databend_sqlalchemy.databend_dialect.DatabendIdentifierPreparer.format_sequence",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_إنشاء_افتراضي_كورسور": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.create_default_cursor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_إنشاء_سيرفير_سيد_كورسور": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.create_server_side_cursor",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_انسخ_ينتو_تابل_ريسولتس": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.copy_into_table_results",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_انسخ_ينتو_لوكاتيون_ريسولتس": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.copy_into_location_results",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_بوست_يكسيك": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.post_exec",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_شاولد_اوتوكوميت": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.should_autocommit",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_يكسيكوتيون_كونتيكست_فير_تسلسل": "databend_sqlalchemy.databend_dialect.DatabendExecutionContext.fire_sequence",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_داتابيند_ينتيرفال": "databend_sqlalchemy.databend_dialect.DatabendInterval",
    "داتابيند_سقلالتشيمي_داتابيند_دياليكت_يكستراكت_نولابل_نص": "databend_sqlalchemy.databend_dialect.extract_nullable_string",
    "داتابيند_سقلالتشيمي_دمل_AVRO_فورمات": "databend_sqlalchemy.dml.AVROFormat",
    "داتابيند_سقلالتشيمي_دمل_CSV_فورمات": "databend_sqlalchemy.dml.CSVFormat",
    "داتابيند_سقلالتشيمي_دمل_ORC_فورمات": "databend_sqlalchemy.dml.ORCFormat",
    "داتابيند_سقلالتشيمي_دمل_TSV_فورمات": "databend_sqlalchemy.dml.TSVFormat",
    "داتابيند_سقلالتشيمي_دمل_ازور_بلوب_ستوراج": "databend_sqlalchemy.dml.AzureBlobStorage",
    "داتابيند_سقلالتشيمي_دمل_امازون_S_3": "databend_sqlalchemy.dml.AmazonS3",
    "داتابيند_سقلالتشيمي_دمل_انسخ_فورمات": "databend_sqlalchemy.dml.CopyFormat",
    "داتابيند_سقلالتشيمي_دمل_انسخ_ينتو_تابل": "databend_sqlalchemy.dml.CopyIntoTable",
    "داتابيند_سقلالتشيمي_دمل_انسخ_ينتو_تابل_خيارات": "databend_sqlalchemy.dml.CopyIntoTableOptions",
    "داتابيند_سقلالتشيمي_دمل_انسخ_ينتو_لوكاتيون": "databend_sqlalchemy.dml.CopyIntoLocation",
    "داتابيند_سقلالتشيمي_دمل_انسخ_ينتو_لوكاتيون_خيارات": "databend_sqlalchemy.dml.CopyIntoLocationOptions",
    "داتابيند_سقلالتشيمي_دمل_باركويت_فورمات": "databend_sqlalchemy.dml.ParquetFormat",
    "داتابيند_سقلالتشيمي_دمل_جوجل_كلاود_ستوراج": "databend_sqlalchemy.dml.GoogleCloudStorage",
    "داتابيند_سقلالتشيمي_دمل_ستاج_كلاوس": "databend_sqlalchemy.dml.StageClause",
    "داتابيند_سقلالتشيمي_دمل_كومبريسيون": "databend_sqlalchemy.dml.Compression",
    "داتابيند_سقلالتشيمي_دمل_ملف_كولومن_كلاوس": "databend_sqlalchemy.dml.FileColumnClause",
    "داتابيند_سقلالتشيمي_دمل_ميرج": "databend_sqlalchemy.dml.Merge",
    "داتابيند_سقلالتشيمي_دمل_ميرج_وهين_ماتشيد_ثين_احذف": "databend_sqlalchemy.dml.Merge.when_matched_then_delete",
    "داتابيند_سقلالتشيمي_دمل_ميرج_وهين_ماتشيد_ثين_حدّث": "databend_sqlalchemy.dml.Merge.when_matched_then_update",
    "داتابيند_سقلالتشيمي_دمل_ميرج_وهين_نوت_ماتشيد_ثين_أدرج": "databend_sqlalchemy.dml.Merge.when_not_matched_then_insert",
    "داتابيند_سقلالتشيمي_دمل_ندجسون_فورمات": "databend_sqlalchemy.dml.NDJSONFormat",
    "داتابيند_سقلالتشيمي_دمل_وهين_ميرج_ماتشيد_احذف_كلاوس": "databend_sqlalchemy.dml.WhenMergeMatchedDeleteClause",
    "داتابيند_سقلالتشيمي_دمل_وهين_ميرج_ماتشيد_حدّث_كلاوس": "databend_sqlalchemy.dml.WhenMergeMatchedUpdateClause",
    "داتابيند_سقلالتشيمي_دمل_وهين_ميرج_ون_ماتشيد_كلاوس": "databend_sqlalchemy.dml.WhenMergeUnMatchedClause",
    "داتابيند_سقلالتشيمي_ريكويريمينتس_ريكويريمينتس": "databend_sqlalchemy.requirements.Requirements",
    "داتابيند_سقلالتشيمي_كونيكتور_بارام_يسكابير": "databend_sqlalchemy.connector.ParamEscaper",
    "داتابيند_سقلالتشيمي_كونيكتور_بارام_يسكابير_يسكاب_ارجس": "databend_sqlalchemy.connector.ParamEscaper.escape_args",
    "داتابيند_سقلالتشيمي_كونيكتور_بارام_يسكابير_يسكاب_رقم": "databend_sqlalchemy.connector.ParamEscaper.escape_number",
    "داتابيند_سقلالتشيمي_كونيكتور_بارام_يسكابير_يسكاب_عنصر": "databend_sqlalchemy.connector.ParamEscaper.escape_item",
    "داتابيند_سقلالتشيمي_كونيكتور_بارام_يسكابير_يسكاب_نص": "databend_sqlalchemy.connector.ParamEscaper.escape_string",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور": "databend_sqlalchemy.connector.Cursor",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_أغلق": "databend_sqlalchemy.connector.Cursor.close",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_التالي": "databend_sqlalchemy.connector.Cursor.next",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_فيتشال": "databend_sqlalchemy.connector.Cursor.fetchall",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_فيتشماني": "databend_sqlalchemy.connector.Cursor.fetchmany",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_فيتشون": "databend_sqlalchemy.connector.Cursor.fetchone",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_موجريفي": "databend_sqlalchemy.connector.Cursor.mogrify",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_يكسيكوت": "databend_sqlalchemy.connector.Cursor.execute",
    "داتابيند_سقلالتشيمي_كونيكتور_كورسور_يكسيكوتيماني": "databend_sqlalchemy.connector.Cursor.executemany",
    "داتابيند_سقلالتشيمي_كونيكتور_كونيكت": "databend_sqlalchemy.connector.connect",
    "داتابيند_سقلالتشيمي_كونيكتور_كونيكتيون": "databend_sqlalchemy.connector.Connection",
    "داتابيند_سقلالتشيمي_كونيكتور_كونيكتيون_أغلق": "databend_sqlalchemy.connector.Connection.close",
    "داتابيند_سقلالتشيمي_كونيكتور_كونيكتيون_رولباك": "databend_sqlalchemy.connector.Connection.rollback",
    "داتابيند_سقلالتشيمي_كونيكتور_كونيكتيون_كورسور": "databend_sqlalchemy.connector.Connection.cursor",
    "داتابيند_سقلالتشيمي_كونيكتور_كونيكتيون_كوميت": "databend_sqlalchemy.connector.Connection.commit",
    "داتابيند_سقلالتشيمي_يرورس_خطأ": "databend_sqlalchemy.errors.Error",
    "داتابيند_سقلالتشيمي_يرورس_سيرفير_استثناء": "databend_sqlalchemy.errors.ServerException",
    "داتابيند_سقلالتشيمي_يرورس_نوت_سوبورتيد_خطأ": "databend_sqlalchemy.errors.NotSupportedError",
}

DATABEND_SQLALCHEMY_CONSTS = {
}

IMPORT_MODULES = ['databend_sqlalchemy', 'databend_sqlalchemy.connector', 'databend_sqlalchemy.databend_dialect', 'databend_sqlalchemy.dml', 'databend_sqlalchemy.errors', 'databend_sqlalchemy.requirements', 'databend_sqlalchemy.types']
IMPORT_CHECK = r"(?<![\w.])(?:databend_sqlalchemy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATABEND_SQLALCHEMY_HELP = [
    "# databend_sqlalchemy - مكتبة databend_sqlalchemy للغة APL",
]

_DATABEND_SQLALCHEMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _databend_sqlalchemy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATABEND_SQLALCHEMY_CONSTS:
        return DATABEND_SQLALCHEMY_CONSTS[word]
    if word in DATABEND_SQLALCHEMY_FUNCS:
        return DATABEND_SQLALCHEMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATABEND_SQLALCHEMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATABEND_SQLALCHEMY_TOKEN.sub(_databend_sqlalchemy_replace, text)
