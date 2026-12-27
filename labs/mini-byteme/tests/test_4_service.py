import pytest

from byteme.domain import Conflict, NotFound, OrderDraft, OrderStatus, OrderType
from byteme.events import EventBus, OrderStats
from byteme.repositories import InMemoryFoodRepository, InMemoryOrderRepository
from byteme.service import OrderService


@pytest.fixture
def foods():
    foods = InMemoryFoodRepository()
    foods.add("Phở bò", 50_000, 10)
    foods.add("Trà đá", 5_000, 1)
    return foods


@pytest.fixture
def events():
    return EventBus()


@pytest.fixture
def service(foods, events):
    return OrderService(foods, InMemoryOrderRepository(), events)


def dine_in(quantities):
    return OrderDraft(OrderType.DINE_IN, quantities, table_number="B05")


def test_place_order_prices_items_and_takes_stock(service, foods):
    order = service.place(OrderDraft(OrderType.DELIVERY, {1: 2}, address="Hà Nội"))
    assert order.status == OrderStatus.PENDING
    assert order.total == 2 * 50_000 + 15_000
    assert foods.get(1).stock == 8


def test_failed_order_gives_back_all_stock(service, foods):
    with pytest.raises(Conflict) as error:
        service.place(dine_in({1: 3, 2: 5}))
    assert error.value.code == "OUT_OF_STOCK"
    assert [food.stock for food in foods.list()] == [10, 1]


def test_unknown_food(service):
    with pytest.raises(NotFound):
        service.place(dine_in({999: 1}))


def test_cancel_gives_back_stock_only_once(service, foods):
    order = service.place(dine_in({1: 3}))
    service.cancel_by_customer(order.id)
    with pytest.raises(Conflict):
        service.cancel_by_customer(order.id)
    assert foods.get(1).stock == 10


def test_customer_cannot_cancel_after_confirmation(service):
    order = service.place(dine_in({1: 1}))
    service.move(order.id, OrderStatus.CONFIRMED)
    with pytest.raises(Conflict):
        service.cancel_by_customer(order.id)


def test_listeners_hear_every_change(service, events):
    stats = OrderStats()
    events.subscribe(stats)
    order = service.place(dine_in({1: 1}))
    service.move(order.id, OrderStatus.CONFIRMED)
    assert stats.counts == {"PENDING": 1, "CONFIRMED": 1}


def test_broken_listener_does_not_break_the_order(service, events):
    def broken(event):
        raise RuntimeError("email server sập")

    events.subscribe(broken)
    assert service.place(dine_in({1: 1})).id == 1
