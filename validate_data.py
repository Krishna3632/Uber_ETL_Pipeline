"""
Data Validation Script for Uber ETL Pipeline
This script validates the data at each stage of the pipeline
"""

import pandas as pd
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'mage-files'))


def validate_raw_data(df):
    """Validate the raw extracted data"""
    print("\n" + "=" * 60)
    print("Validating Raw Data")
    print("=" * 60)
    
    required_columns = [
        'VendorID', 'tpep_pickup_datetime', 'tpep_dropoff_datetime',
        'passenger_count', 'trip_distance', 'pickup_longitude', 'pickup_latitude',
        'RatecodeID', 'store_and_fwd_flag', 'dropoff_longitude', 'dropoff_latitude',
        'payment_type', 'fare_amount', 'extra', 'mta_tax', 'tip_amount',
        'tolls_amount', 'improvement_surcharge', 'total_amount'
    ]
    
    # Check for required columns
    missing_cols = set(required_columns) - set(df.columns)
    if missing_cols:
        print(f"✗ Missing columns: {missing_cols}")
        return False
    else:
        print(f"✓ All required columns present")
    
    # Check for null values
    null_counts = df.isnull().sum()
    if null_counts.sum() > 0:
        print(f"⚠️  Warning: Found {null_counts.sum()} null values")
        print(null_counts[null_counts > 0])
    else:
        print("✓ No null values found")
    
    # Check data types
    print(f"\n✓ Total records: {len(df)}")
    print(f"✓ Date range: {df['tpep_pickup_datetime'].min()} to {df['tpep_pickup_datetime'].max()}")
    
    # Validate numeric ranges
    if (df['passenger_count'] < 0).any():
        print("✗ Invalid passenger counts (negative values)")
        return False
    
    if (df['trip_distance'] < 0).any():
        print("✗ Invalid trip distances (negative values)")
        return False
    
    if (df['fare_amount'] < 0).any():
        print("✗ Invalid fare amounts (negative values)")
        return False
    
    print("✓ All numeric values in valid ranges")
    return True


def validate_transformed_data(data_dict):
    """Validate the transformed dimension and fact tables"""
    print("\n" + "=" * 60)
    print("Validating Transformed Data")
    print("=" * 60)
    
    required_tables = [
        'datetime_dim', 'passenger_count_dim', 'trip_distance_dim',
        'rate_code_dim', 'pickup_location_dim', 'dropoff_location_dim',
        'payment_type_dim', 'fact_table'
    ]
    
    # Check all required tables exist
    missing_tables = set(required_tables) - set(data_dict.keys())
    if missing_tables:
        print(f"✗ Missing tables: {missing_tables}")
        return False
    else:
        print(f"✓ All {len(required_tables)} tables created")
    
    # Validate each table
    print("\nTable Statistics:")
    for table_name, table_data in data_dict.items():
        df = pd.DataFrame(table_data)
        print(f"\n  {table_name}:")
        print(f"    - Records: {len(df)}")
        print(f"    - Columns: {list(df.columns)}")
        
        # Check for primary keys in dimension tables
        if table_name != 'fact_table':
            id_col = table_name.replace('_dim', '_id')
            if id_col in df.columns:
                if df[id_col].duplicated().any():
                    print(f"    ✗ Duplicate IDs found in {id_col}")
                    return False
                else:
                    print(f"    ✓ Unique IDs in {id_col}")
    
    # Validate fact table has trip_id
    fact_df = pd.DataFrame(data_dict['fact_table'])
    if 'trip_id' not in fact_df.columns:
        print("\n✗ Fact table missing trip_id column")
        return False
    else:
        print("\n✓ Fact table has trip_id column")
    
    print("\n✓ All validation checks passed")
    return True


def main():
    """Run data validation"""
    print("=" * 60)
    print("Uber ETL Pipeline - Data Validation")
    print("=" * 60)
    
    try:
        # Import ETL modules
        from extract import load_data_from_api
        from transform import transform
        
        # Extract and validate raw data
        print("\nStep 1: Extracting data...")
        raw_data = load_data_from_api()
        
        if not validate_raw_data(raw_data):
            print("\n✗ Raw data validation failed!")
            return
        
        # Transform and validate
        print("\nStep 2: Transforming data...")
        transformed_data = transform(raw_data)
        
        if not validate_transformed_data(transformed_data):
            print("\n✗ Transformed data validation failed!")
            return
        
        print("\n" + "=" * 60)
        print("✓ All validation checks passed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Error during validation: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
