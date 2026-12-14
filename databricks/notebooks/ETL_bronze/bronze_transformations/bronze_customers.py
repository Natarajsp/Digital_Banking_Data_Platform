from pyspark import pipelines as dp
from pyspark.sql import functions as sf
from pyspark.sql import DataFrame

# Schema evolution: no explicit schema= is set, so this materialized view
# follows landing's schema automatically. New columns added to landing surface
# in bronze on the next pipeline update; type changes are absorbed on
# recompute. Do NOT pin a schema here - it would freeze the table shape.
@dp.table(
    name='digital_banking.bronze.bronze_customers',
    comment='Batch load of raw customer data from the landing layer into bronze',
    cluster_by=['customer_id']
)
# @dp.expect_all({
#     'customer_id is not empty': 'customer_id IS NOT NULL AND length(trim(customer_id)) > 0',
#     'customer_name is populated': 'customer_name IS NOT NULL AND length(trim(customer_name)) > 0',
#     'email format is valid': "email IS NULL OR email RLIKE '^[^@[:space:]]+@[^@[:space:]]+[.][^@[:space:]]+$'",
#     'status is populated': 'status IS NOT NULL AND length(trim(status)) > 0'
# })
def bronze_customers() -> DataFrame:
    landing_customers_df = spark.read.table('digital_banking.landing.landing_customers')

    bronze_customers_df = landing_customers_df.withColumns({
        'bronze_ingestion_timestamp': sf.current_timestamp(),
        'bronze_source_table': sf.lit('digital_banking.landing.landing_customers')
    })

    return bronze_customers_df
