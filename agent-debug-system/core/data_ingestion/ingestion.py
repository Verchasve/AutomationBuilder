# core/data_ingestion/ingestion.py

import time

def simulate_data_ingestion():
    # Simulate receiving price data
    price = 100.50  # Example price
    print(f"Simulated price data: {price}")
    return price

if __name__ == '__main__':
    price = simulate_data_ingestion()
    # Pass the price to the trading engine (simulated)
    # In a real implementation, this would send the price to the trading engine
    # print(f"Passing price to trading engine: {price}")
