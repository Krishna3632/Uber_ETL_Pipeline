"""
Uber ETL Pipeline - Standalone Runner
This script runs the ETL pipeline without Mage AI UI
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add mage-files to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'mage-files'))

# Import ETL modules
from extract import load_data_from_api
from transform import transform
from load import export_data_to_big_query


def main():
    """
    Run the complete ETL pipeline
    """
    print("=" * 60)
    print("Uber ETL Pipeline - Starting")
    print("=" * 60)
    print()
    
    # Step 1: Extract
    print("Step 1: Extracting data...")
    try:
        raw_data = load_data_from_api()
        print(f"✓ Extracted {len(raw_data)} records")
        print(f"✓ Columns: {list(raw_data.columns)}")
    except Exception as e:
        print(f"✗ Error extracting data: {e}")
        return
    print()
    
    # Step 2: Transform
    print("Step 2: Transforming data...")
    try:
        transformed_data = transform(raw_data)
        print("✓ Data transformed successfully")
        print(f"✓ Created {len(transformed_data)} dimension tables and fact table:")
        for table_name, table_data in transformed_data.items():
            print(f"  - {table_name}: {len(table_data)} records")
    except Exception as e:
        print(f"✗ Error transforming data: {e}")
        return
    print()
    
    # Step 3: Load
    print("Step 3: Loading data to BigQuery...")
    try:
        # Check if GCP credentials are configured
        gcp_project_id = os.getenv('GCP_PROJECT_ID')
        if not gcp_project_id or gcp_project_id == 'your-gcp-project-id':
            print("⚠️  Warning: GCP_PROJECT_ID not configured in .env file")
            print("Please update the .env file with your GCP project details")
            print()
            print("Skipping load step...")
        else:
            export_data_to_big_query(transformed_data)
            print("✓ Data loaded to BigQuery successfully")
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        print()
        print("Make sure you have:")
        print("1. Updated io_config.yaml with your service account key path")
        print("2. Set up GCP credentials properly")
        print("3. Given BigQuery permissions to the service account")
        return
    print()
    
    print("=" * 60)
    print("Pipeline completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
