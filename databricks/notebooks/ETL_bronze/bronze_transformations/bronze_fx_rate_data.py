from pyspark import pipelines as dp
from pyspark.sql import functions as sf
from pyspark.sql import DataFrame


@dp.table(
    name='digital_banking.bronze.bronze_fx_rates',
    comment='Incrementally load raw FX rate data from new JSON files in the landing layer',
)
def bronze_fx_rates() -> DataFrame:
    schema = 'base STRING, timestamp TIMESTAMP, rates MAP<STRING, DOUBLE>'
    source_path = '/Volumes/digital_banking/landing/source_data/api/'

    # Return a streaming DataFrame so SDP manages the table, flow, checkpoints,
    # and Auto Loader schema location. Do not call start/awaitTermination here.
    landing_fx_rate_data_df = (
        spark.readStream.format('cloudFiles')
        .option('cloudFiles.format', 'json')
        .schema(schema)
        .load(source_path)
    )

    bronze_fx_rate_data_df = (
        landing_fx_rate_data_df
        .select('*', sf.explode('rates').alias('currency_type', 'currency_rate'))
        .withColumns({
            'bronze_ingestion_timestamp': sf.current_timestamp(),
            'bronze_source_api': sf.lit('digital_banking.landing.volume.api_fx_rate_data'),
        })
    )

    return bronze_fx_rate_data_df

