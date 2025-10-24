#!/bin/bash
echo "Setting up virtual environment..."
cd stock1app || { echo "Failed to enter stock1app directory"; exit 1; }
python3 -m venv venv || { echo "Failed to create virtual environment"; exit 1; }
source venv/bin/activate || { echo "Failed to activate virtual environment"; exit 1; }

echo "Installing dependencies..."
pip install --upgrade pip
pip install flask pandas yfinance || { echo "Failed to install packages"; exit 1; }

echo "Starting Flask server..."
python app.py