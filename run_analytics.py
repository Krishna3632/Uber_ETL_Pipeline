"""
Run Analytics Query on BigQuery
This script executes the analytics query to create the final analytics table
"""

import os
from google.cloud import bigquery
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def run_analytics_query():
    """
    Execute the analytics query on BigQuery
    """
    # Get configuration from environment
    project_id = os.getenv('GCP_PROJECT_ID', 'your-gcp-project-id')
    dataset = os.getenv('BIGQUERY_DATASET', 'uber_data_engineering')
    
    # Check if configuration is set
    if project_id == 'your-gcp-project-id':
        print("Error: GCP_PROJECT_ID not configured in .env file")
        print("Please update the .env file with your GCP project details")
        return
    
    print("=" * 60)
    print("Running Analytics Query on BigQuery")
    print("=" * 60)
    print()
    print(f"Project ID: {project_id}")
    print(f"Dataset: {dataset}")
    print()
    
    # Read the SQL query
    with open('analytics_query.sql', 'r') as f:
        query = f.read()
    
    # Replace placeholders
    query = query.replace('{project_id}', project_id)
    query = query.replace('{dataset}', dataset)
    
    print("Executing query...")
    print()
    
    try:
        # Initialize BigQuery client
        client = bigquery.Client(project=project_id)
        
        # Run the query
        query_job = client.query(query)
        
        # Wait for the job to complete
        query_job.result()
        
        print("✓ Analytics table created successfully!")
        print()
        print(f"Table: {project_id}.{dataset}.tbl_analytics")
        print()
        
        # Get table info
        table_ref = client.dataset(dataset).table('tbl_analytics')
        table = client.get_table(table_ref)
        
        print(f"Total rows: {table.num_rows}")
        print(f"Total size: {table.num_bytes / (1024*1024):.2f} MB")
        print()
        
        print("=" * 60)
        print("Analytics query completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"✗ Error executing query: {e}")
        print()
        print("Make sure:")
        print("1. You have run the ETL pipeline first (run_pipeline.py)")
        print("2. All dimension tables and fact table exist in BigQuery")
        print("3. Your GCP credentials are properly configured")
        print("4. The service account has BigQuery job execution permissions")


if __name__ == "__main__":
    run_analytics_query()
