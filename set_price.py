import requests
from querys import getProductIds , query ,IDS


def getPrice(productId = ""):
    url = "https://api.shopper.ipsy.com/api/v2/products/by_ipsy_product_uuid/" + productId

    payload = "price_label"
    response = requests.request("GET", url, data=payload).json()
    price = response.get("current_price")
    print( "get this ")
    print(price)
    return price
def run():
    rows = getProductIds()
    for id in rows:
        print(id)
        price = getPrice(id)
        if price is not None:
            update_query = f'UPDATE `{IDS.products}` SET price = {price} WHERE id = "{id}"'
            query(update_query)
            print("and updat this price " )
            print(price)
run()