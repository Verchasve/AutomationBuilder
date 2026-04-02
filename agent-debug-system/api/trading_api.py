# api/trading_api.py

from flask import Flask, request, jsonify
from core.trading_engine.engine import app  # Import the trading engine app

trading_app = Flask(__name__)

@trading_app.route('/trade', methods=['POST'])  # Same route as trading_engine
def trade():
    data = request.get_json()
    price = data.get('price')
    if price is None:
        return jsonify({'error': 'Price data is required'}), 400

    # Get the recommendation from the trading agent
    recommendation = app.analyze_market_data(price)

    # Execute the trade
    trade_successful = app.execute_trade(price, recommendation)

    return jsonify({'action': recommendation, 'trade_successful': trade_successful})

if __name__ == '__main__':
    trading_app.run(debug=True)
