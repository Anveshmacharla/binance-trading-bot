import logging

def adjust_to_tick_size(price, tick_size=0.1):
    adjusted = round(price / tick_size) * tick_size
    return float(f"{adjusted:.1f}")  # ✅ force correct precision

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        if order_type == "LIMIT" and not price:
            mark_price = client.client.futures_mark_price(symbol=symbol)
            current_price = float(mark_price["markPrice"])

            if side == "BUY":
                price = current_price * 0.99
            else:
                price = current_price * 1.01

            # ✅ Adjust to tick size
            price = adjust_to_tick_size(price)

            print(f"Using price: {price}")

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        response = client.create_order(**params)
        return response, price

    except Exception as e:
        raise