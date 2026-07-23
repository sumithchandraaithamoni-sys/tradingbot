import argparse
from bot.logging_config import setup_logging
from bot.client import get_binance_client
from bot.validators import validate_inputs
from bot.orders import place_order

def main():
    setup_logging()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)
        client = get_binance_client()
        
        print("\n--- ORDER REQUEST SUMMARY ---")
        print(f"Symbol: {args.symbol} | Side: {args.side} | Type: {args.type} | Qty: {args.quantity} | Price: {args.price}\n")

        response = place_order(client, args.symbol, args.side, args.type, args.quantity, args.price)

        print("--- ORDER RESPONSE DETAILS ---")
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Status:       {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price:    {response.get('avgPrice', 'N/A')}")
        print("\nSUCCESS: Order placed successfully.")

    except Exception as e:
        print(f"\nFAILURE: Could not place order. Details: {e}")

if __name__ == "__main__":
    main()