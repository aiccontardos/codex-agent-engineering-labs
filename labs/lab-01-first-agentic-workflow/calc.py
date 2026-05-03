def calculate_total(items):
    if items is None:
        raise ValueError("items is required")

    total = 0

    try:
        iterator = iter(items)
    except TypeError as exc:
        raise TypeError("items must be an iterable of dictionaries") from exc

    for index, item in enumerate(iterator):
        if not isinstance(item, dict):
            raise TypeError(f"item at index {index} must be a dictionary")

        if "price" not in item:
            raise ValueError(f"item at index {index} is missing 'price'")
        if "qty" not in item:
            raise ValueError(f"item at index {index} is missing 'qty'")

        price = item["price"]
        qty = item["qty"]

        if not isinstance(price, (int, float)) or isinstance(price, bool):
            raise TypeError(f"price at index {index} must be a number")
        if not isinstance(qty, (int, float)) or isinstance(qty, bool):
            raise TypeError(f"qty at index {index} must be a number")

        if price < 0:
            raise ValueError(f"price at index {index} cannot be negative")
        if qty < 0:
            raise ValueError(f"qty at index {index} cannot be negative")

        total += price * qty

    return total
