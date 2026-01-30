#!/bin/bash

# Array of stock tickers (Add any you want!)
TICKERS=("TATASTEEL.NS" "RELIANCE.NS" "WIPRO.NS" "AAPL" "TSLA")

echo "------------------------------------------"
echo "Starting Stock Moat Analysis Batch..."
echo "------------------------------------------"

# Loop through each ticker and run the python script
for ticker in "${TICKERS[@]}"
do
    echo "Analyzing: $ticker"
    # Points directly to the python in your venv
    ./venv/bin/python3 moat_analyzer.py "$ticker"
    echo "------------------------------------------"
done

echo "Batch Processing Complete!"
