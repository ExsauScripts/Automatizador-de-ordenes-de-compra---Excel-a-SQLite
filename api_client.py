import requests


def send_order(order):
    url = "https://jsonplaceholder.typicode.com/posts"  # API falsa

    response = requests.post(url, json=order)

    if response.status_code != 201:
        raise Exception("Error enviando pedido")

    return response.json()
