from flask import Flask, request, jsonify
import time

app = Flask(__name__)

def simple_trading_strategy(price):
    # Simple moving average crossover strategy
    short_window = 5
    long_window = 20

    short_price = price[-short_window:]
    long_price = price[-long_window:]

    short_avg = sum(short_price) / short_window
    long_avg = sum(long_price) / long_window

    if short_avg > long_avg and short_avg > long_avg:
        return 'buy'
    elif short_avg < long_avg and short_avg < long_avg:
        return 'sell'
    else:
        return 'hold'

@app.route('/trade', methods=['POST']) 

def trade():
    data = request.get_json()
    price = data.get('price')
    if price is None:
        return jsonify({'error': 'Price data is required'}), 400

    action = simple_trading_strategy(price)
    return jsonify({'action': action})

if __name__ == '__main__':
    app.run(debug=True)
