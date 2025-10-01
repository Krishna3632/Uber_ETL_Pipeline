#!/bin/bash

# Uber ETL Pipeline Setup Script
# This script sets up the complete environment for the Uber ETL Pipeline

echo "========================================="
echo "Uber ETL Pipeline Setup"
echo "========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment (optional but recommended)
read -p "Do you want to create a virtual environment? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✓ Virtual environment created and activated"
    echo ""
fi

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip
echo ""

# Install requirements
echo "Installing required packages..."
pip install -r requirements.txt
echo "✓ All packages installed successfully"
echo ""

# Create .env file from config.env if not exists
if [ ! -f .env ]; then
    echo "Creating .env file from config.env template..."
    cp config.env .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please update the .env file with your GCP project details"
    echo ""
fi

# Instructions for GCP setup
echo "========================================="
echo "Next Steps:"
echo "========================================="
echo ""
echo "1. Update the .env file with your GCP project details:"
echo "   - GCP_PROJECT_ID"
echo "   - BIGQUERY_DATASET"
echo ""
echo "2. Update io_config.yaml with your GCP service account key path:"
echo "   - GOOGLE_SERVICE_ACC_KEY_FILEPATH"
echo ""
echo "3. Make sure you have a GCP service account key with BigQuery permissions"
echo ""
echo "4. To start Mage AI, run:"
echo "   mage start uber_etl_pipeline"
echo ""
echo "5. Or run the pipeline directly with:"
echo "   python run_pipeline.py"
echo ""
echo "========================================="
echo "Setup Complete!"
echo "========================================="
