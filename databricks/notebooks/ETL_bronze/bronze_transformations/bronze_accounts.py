from pyspark import pipelines as dp
from pyspark.sql import functions as sf
from pyspark.sql import DataFrame


@dp.table(
    name='digital_banking.bronze.bronze_accounts',
    comment='Batch load of raw accounts data from the landing layer into bronze',
)

def bronze_accounts() -> DataFrame:
    landing_accounts_df = spark.read.table('digital_banking.landing.landing_accounts')

    bronze_accounts_df = landing_accounts_df.withColumns({
        'bronze_ingestion_timestamp': sf.current_timestamp(),
        'bronze_source_table': sf.lit('digital_banking.landing.landing_accounts')
    })

    return bronze_accounts_df
