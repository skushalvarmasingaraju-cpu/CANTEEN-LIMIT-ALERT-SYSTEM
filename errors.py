# Custom exception for the Canteen Limit Alert System

class LimitExceededError(Exception):
    """Raised when an item has reached its daily stock limit."""
    pass