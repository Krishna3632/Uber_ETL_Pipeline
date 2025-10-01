# Uber ETL Pipeline - Quick Start Guide

## 🚀 Quick Start (5 Minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure GCP
Edit `.env` file:
```bash
GCP_PROJECT_ID=your-project-id-here
BIGQUERY_DATASET=uber_data_engineering
```

Edit `io_config.yaml`:
```yaml
default:
  GOOGLE_SERVICE_ACC_KEY_FILEPATH: "/path/to/your/key.json"
  GOOGLE_LOCATION: US
```

### 3. Create BigQuery Dataset
```bash
bq mk --dataset --location=US your-project-id:uber_data_engineering
```

### 4. Run the Pipeline
```bash
# Validate data first (optional but recommended)
python validate_data.py

# Run the ETL pipeline
python run_pipeline.py

# Create analytics table
python run_analytics.py
```

## 📊 What Gets Created in BigQuery

After running the pipeline, you'll have 9 tables:

**Dimension Tables:**
- `datetime_dim` - Pickup/dropoff timestamps
- `passenger_count_dim` - Passenger counts
- `trip_distance_dim` - Trip distances
- `rate_code_dim` - Rate codes
- `pickup_location_dim` - Pickup coordinates
- `dropoff_location_dim` - Dropoff coordinates
- `payment_type_dim` - Payment types

**Fact & Analytics Tables:**
- `fact_table` - Main fact table with all trip details
- `tbl_analytics` - Denormalized analytics table

## 🔍 Sample Queries

### Top 10 Most Expensive Trips
```sql
SELECT 
    trip_id,
    trip_distance,
    total_amount,
    tpep_pickup_datetime
FROM `your-project.uber_data_engineering.tbl_analytics`
ORDER BY total_amount DESC
LIMIT 10;
```

### Average Fare by Payment Type
```sql
SELECT 
    payment_type_name,
    COUNT(*) as trip_count,
    AVG(fare_amount) as avg_fare,
    AVG(trip_distance) as avg_distance
FROM `your-project.uber_data_engineering.tbl_analytics`
GROUP BY payment_type_name
ORDER BY trip_count DESC;
```

### Trips by Hour of Day
```sql
SELECT 
    EXTRACT(HOUR FROM tpep_pickup_datetime) as hour,
    COUNT(*) as trip_count,
    AVG(total_amount) as avg_fare
FROM `your-project.uber_data_engineering.tbl_analytics`
GROUP BY hour
ORDER BY hour;
```

## 🛠️ Troubleshooting

### "Permission Denied" Error
Grant your service account these IAM roles:
- BigQuery Data Editor
- BigQuery Job User

### "Module Not Found" Error
```bash
pip install -r requirements.txt
```

### "Dataset Not Found" Error
```bash
bq mk --dataset your-project-id:uber_data_engineering
```

## 📚 Next Steps

1. ��onnect Looker Studio to BigQuery
2. Create dashboards and visualizations
3. Explore the data with SQL queries
4. Extend the pipeline with your own transformations

## 🎥 Full Tutorial
Watch the complete tutorial: https://youtu.be/WpQECq5Hx9g
