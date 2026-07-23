import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Sending Order: Symbol={symbol}, Side={side}, Type={order_type}, Qty={quantity}, Price={price}")
        
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity,
        }
        
        if order_type.upper() == "LIMIT":
            params['price'] = price
            params['timeInForce'] = 'GTC'

        response = client.futures_create_order(**params)
        logging.info(f"Order Executed: ID={response.get('orderId')}, Status={response.get('status')}")
        return response

    except Exception as e:
        logging.error(f"API Error: {str(e)}")
        raise e