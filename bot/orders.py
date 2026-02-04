import logging
from binance.enums import *

def place_order(client, symbol, side, order_type, qty, price=None):

    logging.info(f"REQUEST {symbol} {side} {order_type} {qty} {price}")

    if order_type.upper() == "MARKET":
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type=FUTURE_ORDER_TYPE_MARKET,
            quantity=qty
        )

    elif order_type.upper() == "LIMIT":
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type=FUTURE_ORDER_TYPE_LIMIT,
            quantity=qty,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC
        )

    else:
        raise ValueError("Only MARKET and LIMIT supported")

    logging.info(f"RESPONSE {order}")
    return order
