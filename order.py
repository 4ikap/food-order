import re

PHONE_RE = re.compile(r"^\+380\d{9}$")


def can_checkout(cart_items):
    """Кнопка «Оформити замовлення» активна лише якщо в кошику є страви."""
    if not isinstance(cart_items, (list, tuple)):
        raise ValueError("кошик має бути списком")
    return len(cart_items) > 0


def normalize_phone(phone):
    """Приводить номер до формату +380XXXXXXXXX або повертає None."""
    if not isinstance(phone, str):
        return None
    digits = re.sub(r"[\s\-()]", "", phone)
    if digits.startswith("+380"):
        result = digits
    elif digits.startswith("380"):
        result = "+" + digits
    elif digits.startswith("0"):
        result = "+38" + digits
    else:
        return None
    return result if PHONE_RE.match(result) else None


def validate_phone(phone):
    return normalize_phone(phone) is not None


def validate_address(address):
    """Адреса: рядок від 5 символів, з літерами та хоча б однією цифрою (номер будинку)."""
    if not isinstance(address, str):
        return False
    address = address.strip()
    if len(address) < 5:
        return False
    has_letter = any(ch.isalpha() for ch in address)
    has_digit = any(ch.isdigit() for ch in address)
    return has_letter and has_digit


def create_order(cart_items, address, phone, orders):
    """Створює замовлення, зберігає його в orders і повертає (з номером)."""
    if not can_checkout(cart_items):
        raise ValueError("кошик порожній")
    if not validate_address(address):
        raise ValueError(f"некоректна адреса: {address!r}")
    if not validate_phone(phone):
        raise ValueError(f"некоректний телефон: {phone!r}")
    number = max((o["number"] for o in orders), default=0) + 1
    order = {
        "number": number,
        "items": list(cart_items),
        "address": address.strip(),
        "phone": normalize_phone(phone),
    }
    orders.append(order)
    return order
