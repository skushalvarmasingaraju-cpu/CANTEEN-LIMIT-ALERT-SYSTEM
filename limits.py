# Stock-limit operations for the Canteen Limit Alert System
from errors import LimitExceededError

WARNING_PERCENT = 0.80

def check_order(item, quantity):
    """Validate quantity and stock before an order is accepted."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    remaining = item["limit"] - item["sold"]

    # If the item is already at its daily limit, reject further orders.
    if item["sold"] >= item["limit"]:
        raise LimitExceededError(
            f"{item['name']} has reached its daily limit of {item['limit']}."
        )

    projected = item["sold"] + quantity
    if projected > item["limit"]:
        raise LimitExceededError(
            f"Order blocked. Only {remaining} {item['name']}(s) are available."
        )

    warning = projected >= item["limit"] * WARNING_PERCENT
    return warning, projected >= item["limit"]

def update_stock(item, quantity):
    """Update sold quantity after validation."""
    warning, limit_reached = check_order(item, quantity)
    item["sold"] += quantity
    return warning, limit_reached

