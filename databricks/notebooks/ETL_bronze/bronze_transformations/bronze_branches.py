from pyspark import pipelines as dp
from pyspark.sql import functions as sf
from pyspark.sql import DataFrame


@dp.table(
    name='digital_banking.bronze.bronze_branches',
    comment='Batch load of raw branches data from the landing layer into bronze',
)

def bronze_branches() -> DataFrame:
    landing_branches_df = spark.read.table('digital_banking.landing.landing_branches')

    bronze_branches_df = landing_branches_df.withColumns({
        'bronze_ingestion_timestamp': sf.current_timestamp(),
        'bronze_source_table': sf.lit('digital_banking.landing.landing_branches')
    })

    return bronze_branches_df