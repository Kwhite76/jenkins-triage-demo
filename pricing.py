"""Prices for a tiny shop."""


def total(cart):
    """Add up a cart.

    Args:
        cart: a dict with "items", a list of (price, quantity) pairs

    Returns:
        The total price.
    """
    if cart["items"] is None:
        return 0
    return sum(price * quantity for price, quantity in cart["items"])
