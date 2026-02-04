import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate
from bot.logging_config import setup_logging

setup_logging()

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--qty", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

validate(args.type, args.price)

client = get_client()

try:
    order = place_order(
        client,
        args.symbol,
        args.side,
        args.type,
        args.qty,
        args.price
    )

    print("\n✅ Order Request Summary")
    print(vars(args))

    print("\n📦 Order Response")
    print("orderId:", order.get("orderId"))
    print("status:", order.get("status"))
    print("executedQty:", order.get("executedQty"))
    print("avgPrice:", order.get("avgPrice"))

except Exception as e:
    print("❌ Order failed:", e)
