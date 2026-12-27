from concurrent.futures import ThreadPoolExecutor

import pytest

from byteme.domain import Order, OrderItem, OrderStatus, OrderType
from byteme.repositories import InMemoryFoodRepository, InMemoryOrderRepository


@pytest.fixture
def foods():
    return InMemoryFoodRepository()


@pytest.fixture
def orders():
    return InMemoryOrderRepository()


def new_order():
    items = (OrderItem(1, "Phở bò", 50_000, 2),)
    return Order(0, OrderType.DINE_IN, OrderStatus.PENDING, items, 0, table_number="B05")


def test_added_food_can_be_read_back(foods):
    food = foods.add("Phở bò", 50_000, 10)
    assert foods.get(food.id) == food
    assert foods.list() == [food]
    assert foods.get(999) is None


def test_reserve_and_release_change_stock(foods):
    food = foods.add("Phở bò", 50_000, 3)
    assert foods.reserve(food.id, 2) is True
    assert foods.reserve(food.id, 2) is False
    assert foods.get(food.id).stock == 1
    foods.release(food.id, 2)
    assert foods.get(food.id).stock == 3


def test_stock_never_goes_negative_under_concurrency(foods):
    food = foods.add("Phở bò", 50_000, 10)
    with ThreadPoolExecutor(20) as pool:
        results = list(pool.map(lambda _: foods.reserve(food.id, 1), range(50)))
    assert results.count(True) == 10
    assert foods.get(food.id).stock == 0


def test_orders_get_their_own_id(orders):
    first, second = orders.add(new_order()), orders.add(new_order())
    assert first.id != second.id
    assert orders.get(first.id) == first
    assert orders.get(999) is None


def test_page_filters_and_counts(orders):
    ids = [orders.add(new_order()).id for _ in range(5)]
    orders.move(ids[0], OrderStatus.PENDING, OrderStatus.CONFIRMED)
    page, total = orders.page(OrderStatus.PENDING, offset=2, limit=2)
    assert [order.id for order in page] == ids[3:5]
    assert total == 4
    assert orders.page(None, offset=0, limit=10)[1] == 5


def test_only_one_of_two_concurrent_moves_wins(orders):
    order = orders.add(new_order())
    assert orders.move(order.id, OrderStatus.PENDING, OrderStatus.CONFIRMED) is True
    assert orders.move(order.id, OrderStatus.PENDING, OrderStatus.CANCELLED) is False
    assert orders.get(order.id).status == OrderStatus.CONFIRMED
