from flask import Flask, render_template, request
import yfinance as yf
from datetime import datetime, timedelta
import traceback

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        symbol = request.form['symbol'].upper().strip()
        try:
            # Get data with 10 second timeout
            stock = yf.Ticker(symbol)
            hist = stock.history(period='1d', timeout=10)
            
            if hist.empty:
                return render_template('error.html', 
                                    symbol=symbol,
                                    message="No data available for this symbol")
                
            price = hist['Close'].iloc[-1]
            return render_template('result.html',
                                symbol=symbol,
                                price=f"{price:.2f}")
            
        except Exception as e:
            print(f"Error fetching {symbol}: {str(e)}")
            traceback.print_exc()
            return render_template('error.html',
                                symbol=symbol,
                                message="Error fetching data. Please try again later")
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Using port 5001 to avoid conflicts