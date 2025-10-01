# Uber Data Analytics | Modern Data Engineering GCP Project

## Introduction

The goal of this project is to perform data analytics on Uber data using various tools and technologies, including GCP Storage, Python, Compute Instance, Mage Data Pipeline Tool, BigQuery, and Looker Studio.

This project implements a complete ETL (Extract, Transform, Load) pipeline that:
- Extracts NYC Taxi trip data
- Transforms it into a star schema with dimension and fact tables
- Loads the data into Google BigQuery
- Creates analytics tables for visualization

## Architecture 
<img src="architecture.jpg">

## Technology Used
- **Programming Language**: Python 3.8+
- **Data Pipeline Tool**: [Mage AI](https://www.mage.ai/)

**Google Cloud Platform:**
1. Google Cloud Storage
2. Compute Instance 
3. BigQuery
4. Looker Studio

Contribute to the Mage AI open source project: https://github.com/mage-ai/mage-ai

## Dataset Used
TLC Trip Record Data - Yellow and green taxi trip records include fields capturing pick-up and drop-off dates/times, pick-up and drop-off locations, trip distances, itemized fares, rate types, payment types, and driver-reported passenger counts. 

Dataset used: https://github.com/darshilparmar/uber-etl-pipeline-data-engineering-project/blob/main/data/uber_data.csv

More info about dataset:
1. Website: https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
2. Data Dictionary: https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf

## Data Model
<img src="data_model.jpeg">

The data model follows a star schema with:
- **Fact Table**: Contains trip metrics and foreign keys to dimensions
- **Dimension Tables**:
  - `datetime_dim`: Pickup and dropoff timestamps with extracted components
  - `passenger_count_dim`: Passenger count information
  - `trip_distance_dim`: Trip distance information
  - `rate_code_dim`: Rate code types
  - `pickup_location_dim`: Pickup location coordinates
  - `dropoff_location_dim`: Dropoff location coordinates
  - `payment_type_dim`: Payment type information

## Project Structure

```
uber-etl-pipeline/
├── data/                       # Data directory
│   └── uber_data.csv          # Raw data file
├── mage-files/                # ETL pipeline modules
│   ├── extract.py             # Data extraction from API
│   ├── transform.py           # Data transformation logic
│   └── load.py                # Load data to BigQuery
├── analytics_query.sql        # SQL query for analytics table
├── config.env                 # Configuration template
├── io_config.yaml            # BigQuery connection config
├── requirements.txt          # Python dependencies
├── setup.sh                  # Setup script
├── run_pipeline.py           # Standalone pipeline runner
├── run_analytics.py          # Analytics query runner
└── README.md                 # This file
```

## Setup Instructions

### Prerequisites

1. **Python 3.8+** installed on your system
2. **Google Cloud Platform Account** with:
   - BigQuery API enabled
   - Service account with BigQuery permissions
   - Service account JSON key downloaded

### Step 1: Clone the Repository

```bash
git clone <your-repo-url>
cd uber-etl-pipeline-data-engineering-project
```

### Step 2: Run Setup Script

```bash
chmod +x setup.sh
./setup.sh
```

This will:
- Create a virtual environment (optional)
- Install all required Python packages
- Create a `.env` file from the template

### Step 3: Configure GCP Credentials

1. **Update `.env` file** with your GCP project details:
```bash
GCP_PROJECT_ID=your-actual-project-id
BIGQUERY_DATASET=uber_data_engineering
BIGQUERY_LOCATION=US
```

2. **Update `io_config.yaml`** with your service account key path:
```yaml
default:
  GOOGLE_SERVICE_ACC_KEY_FILEPATH: "/path/to/your/service_account_key.json"
  GOOGLE_LOCATION: US
```

### Step 4: Create BigQuery Dataset

```bash
# Using gcloud CLI
gcloud config set project your-project-id
bq mk --dataset --location=US uber_data_engineering
```

Or create it through the GCP Console.

## Running the Pipeline

### Option 1: Run Standalone Pipeline

```bash
python run_pipeline.py
```

This will:
1. Extract data from the Uber data CSV
2. Transform it into dimension and fact tables
3. Load all tables to BigQuery

### Option 2: Use Mage AI

```bash
# Initialize Mage project
mage init uber_etl_pipeline

# Copy mage-files to the Mage project
cp mage-files/* uber_etl_pipeline/data_loaders/

# Start Mage
mage start uber_etl_pipeline
```

Then access the Mage UI at http://localhost:6789

### Step 5: Create Analytics Table

After the ETL pipeline completes, run the analytics query:

```bash
python run_analytics.py
```

This creates the `tbl_analytics` table in BigQuery by joining all dimensions with the fact table.

## Querying the Data

Once the analytics table is created, you can query it in BigQuery:

```sql
SELECT 
    rate_code_name,
    AVG(fare_amount) as avg_fare,
    AVG(trip_distance) as avg_distance,
    COUNT(*) as trip_count
FROM `your-project-id.uber_data_engineering.tbl_analytics`
GROUP BY rate_code_name
ORDER BY trip_count DESC;
```

## Visualization with Looker Studio

1. Go to [Looker Studio](https://lookerstudio.google.com/)
2. Create a new data source
3. Select BigQuery
4. Choose your project and the `tbl_analytics` table
5. Create visualizations and dashboards

## Pipeline Details

### Extract (`extract.py`)
- Fetches data from Google Cloud Storage
- Returns pandas DataFrame with raw trip data

### Transform (`transform.py`)
- Creates dimension tables by extracting unique values
- Generates surrogate keys
- Creates fact table by joining dimensions
- Implements star schema design pattern

### Load (`load.py`)
- Exports all tables to BigQuery
- Uses Mage AI BigQuery connector
- Handles table creation/replacement

## Troubleshooting

### Common Issues

1. **Authentication Error**
   - Ensure service account key path is correct in `io_config.yaml`
   - Verify the service account has BigQuery Data Editor and Job User roles

2. **Module Import Error**
   - Make sure all packages are installed: `pip install -r requirements.txt`
   - Activate your virtual environment if using one

3. **BigQuery Permission Error**
   - Grant the service account these roles:
     - BigQuery Data Editor
     - BigQuery Job User
     - BigQuery User

4. **Dataset Not Found**
   - Create the dataset first using `bq mk` command or GCP Console
   - Ensure dataset name matches the one in `.env` file

## GCP Free Tier Notes

This project can run on GCP's free tier:
- BigQuery: 10 GB storage free per month
- BigQuery: 1 TB query processing free per month
- The dataset is ~100KB, well within free limits

## Complete Video Tutorial 
Video Link: https://youtu.be/WpQECq5Hx9g

## Contributing

Feel free to fork this project and submit pull requests for improvements!

## License

This project is open source and available for educational purposes.
