# Arquivo: tests/factories.py (CÓDIGO CORRIGIDO)

from decimal import Decimal

def product_data():
    return {
        "name": "Iphone 14 Pro Max",
        "quantity": 10,
        "price": Decimal("8500.00"),
        "status": True,
    }

def products_data():
    return [
        {"name": "Iphone 11 Pro Max", "quantity": 20, "price": Decimal("4500.00"), "status": True},
        {"name": "Iphone 12 Pro Max", "quantity": 15, "price": Decimal("5500.00"), "status": True},
        {"name": "Iphone 13 Pro Max", "quantity": 5, "price": Decimal("6500.00"), "status": True},
        {
            "name": "Iphone 15 Pro Max",
            "quantity": 3,
            "price": Decimal("10500.00"),
            "status": False,
        },
    ]