import pytest
from order import can_checkout, validate_phone, validate_address, create_order

ITEMS = ["Піца", "Салат"]


# Критерій 1: кнопка активна лише після додавання товарів у кошик
def test_checkout_disabled_for_empty_cart():
    assert can_checkout([]) is False


def test_checkout_enabled_with_items():
    assert can_checkout(ITEMS) is False


def test_checkout_invalid_cart_type():
    with pytest.raises(ValueError):
        can_checkout("піца")


# Критерій 2: поля адреси та телефону валідуються
@pytest.mark.parametrize("phone", [
    "+380501234567", "0501234567", "050 123 45 67", "+38 (050) 123-45-67",
])
def test_validate_phone_valid(phone):
    assert validate_phone(phone) is True


@pytest.mark.parametrize("phone", [
    "", "12345", "+38050123456", "+3805012345678", "abc", None, 501234567,
])
def test_validate_phone_invalid(phone):
    assert validate_phone(phone) is False


@pytest.mark.parametrize("address", ["вул. Хрещатик, 22", "Київ, пр. Берестейський 37", "  Ковальська 5  "])
def test_validate_address_valid(address):
    assert validate_address(address) is True


@pytest.mark.parametrize("address", ["", "    ", "abc", "Хрещатик", "12345", None])
def test_validate_address_invalid(address):
    assert validate_address(address) is False


# Критерій 3: замовлення зберігається, користувач бачить його номер
def test_create_order_saved_with_number():
    orders = []
    order = create_order(ITEMS, "вул. Хрещатик, 22", "050 123 45 67", orders)
    assert order["number"] == 1
    assert order["phone"] == "+380501234567"
    assert orders == [order]


def test_order_numbers_increment():
    orders = []
    create_order(ITEMS, "вул. Хрещатик, 22", "0501234567", orders)
    second = create_order(ITEMS, "вул. Ковальська, 5", "0671234567", orders)
    assert second["number"] == 2
    assert len(orders) == 2


def test_create_order_empty_cart():
    with pytest.raises(ValueError):
        create_order([], "вул. Хрещатик, 22", "0501234567", [])


def test_create_order_bad_phone_not_saved():
    orders = []
    with pytest.raises(ValueError):
        create_order(ITEMS, "вул. Хрещатик, 22", "123", orders)
    assert orders == []


def test_create_order_bad_address_not_saved():
    orders = []
    with pytest.raises(ValueError):
        create_order(ITEMS, "abc", "0501234567", orders)
    assert orders == []
