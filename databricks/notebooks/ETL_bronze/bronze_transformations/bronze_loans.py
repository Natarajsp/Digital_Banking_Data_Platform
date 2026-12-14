from pyspark import pipelines as dp
from pyspark.sql import functions as sf
from pyspark.sql import DataFrame


@dp.table(
    name='digital_banking.bronze.bronze_loans',
    comment='Batch load of raw loan data from the landing layer into bronze',
)

def bronze_loans() -> DataFrame:
    landing_loans_df = spark.read.table('digital_banking.landing.landing_loans')

    bronze_loans_df = landing_loans_df.withColumns({
        'bronze_ingestion_timestamp': sf.current_timestamp(),
        'bronze_source_table': sf.lit('digital_banking.landing.landing_loans')
    })

    return bronze_loans_df