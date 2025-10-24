# Stock Price Checker

A simple Flask web application to check current stock prices using Yahoo Finance API.

## Features

- Real-time stock price lookup
- Simple web interface
- Error handling for invalid symbols

## Requirements

- Python 3.6+
- Flask
- pandas
- yfinance

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Run the setup script:
```bash
chmod +x run.sh
./run.sh
```

## Usage

1. Start the application using the run.sh script
2. Open your browser and go to `http://localhost:5001`
3. Enter a stock symbol (e.g., AAPL, GOOGL, TSLA)
4. Click "Get Price" to see the current stock price

## Project Structure

```
stock1app/
├── app.py          # Main Flask application
├── run.sh          # Setup and run script
├── templates/      # HTML templates
│   ├── index.html  # Main page
│   ├── result.html # Price result page
│   └── error.html  # Error page
└── README.md       # This file