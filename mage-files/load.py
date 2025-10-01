from mage_ai.data_preparation.repo_manager import get_repo_path
from mage_ai.io.bigquery import BigQuery
from mage_ai.io.config import ConfigFileLoader
from pandas import DataFrame
from os import path
import os
from dotenv import load_dotenv

if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter

# Load environment variables
load_dotenv()


@data_exporter
def export_data_to_big_query(data, **kwargs) -> None:
    """
    Export data to BigQuery warehouse.
    Specify your configuration settings in 'io_config.yaml'.

    Docs: https://docs.mage.ai/design/data-loading#bigquery
    """
    # Get config from environment or use defaults
    gcp_project_id = os.getenv('GCP_PROJECT_ID', 'your-gcp-project-id')
    bigquery_dataset = os.getenv('BIGQUERY_DATASET', 'uber_data_engineering')
    
    config_path = path.join(get_repo_path(), 'io_config.yaml')
    config_profile = 'default'

    for key, value in data.items():
        table_id = f'{gcp_project_id}.{bigquery_dataset}.{key}'
        print(f'Loading data to {table_id}...')
        
        BigQuery.with_config(ConfigFileLoader(config_path, config_profile)).export(
            DataFrame(value),
            table_id,
            if_exists='replace',  # Specify resolution policy if table name already exists
        )
        
        print(f'Successfully loaded {key} to BigQuery!')

