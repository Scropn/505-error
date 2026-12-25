def orders():
    inventory = {
        "laptop": 2,
        "mouse": 5,
        "keyboard": 1,
        "monitor": 0
    }

    orders = [
        {"order_id": "ORD-01", "items": {"laptop": 1, "mouse": 2}},
        {"order_id": "ORD-02", "items": {"laptop": 1, "keyboard": 2}},
        {"order_id": "ORD-03", "items": {"mouse": 3, "webcam": 1}},
        {"order_id": "ORD-04", "items": {"laptop": 1, "keyboard": 1}},
        {"order_id": "ORD-05", "items": {"mouse": 4}}
    ]
    return inventory
print(orders)
print(123)