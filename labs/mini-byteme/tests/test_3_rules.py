import pytest

from byteme.domain import InvalidOrder, OrderDraft, OrderStatus, OrderType
from byteme.policies import POLICIES
from byteme.states import can_move

DINE_IN, DELIVERY = OrderType.DINE_IN, OrderType.DELIVERY


@pytest.mark.parametrize(
    ("draft", "code"),
    [
        (OrderDraft(DINE_IN, {1: 1}), "TABLE_REQUIRED"),
        (OrderDraft(DINE_IN, {1: 1}, table_number="B05", address="Hà Nội"), "ADDRESS_NOT_ALLOWED"),
        (OrderDraft(DELIVERY, {1: 1}), "ADDRESS_REQUIRED"),
        (OrderDraft(DELIVERY, {1: 1}, table_number="B05", address="Hà Nội"), "TABLE_NOT_ALLOWED"),
    ],
)
def test_policy_rejects_wrong_fields(draft, code):
    with pytest.raises(InvalidOrder) as error:
        POLICIES[draft.order_type].check(draft)
    assert error.value.code == code


def test_shipping_fee():
    assert POLICIES[DINE_IN].shipping_fee(50_000) == 0
    assert POLICIES[DELIVERY].shipping_fee(199_999) == 15_000
    assert POLICIES[DELIVERY].shipping_fee(200_000) == 0


def test_only_delivery_goes_through_shipping():
    assert can_move(DELIVERY, OrderStatus.PROCESSING, OrderStatus.SHIPPING)
    assert not can_move(DINE_IN, OrderStatus.PROCESSING, OrderStatus.SHIPPING)
    assert can_move(DINE_IN, OrderStatus.PROCESSING, OrderStatus.COMPLETED)
    assert not can_move(DELIVERY, OrderStatus.PROCESSING, OrderStatus.COMPLETED)


@pytest.mark.parametrize("final", [OrderStatus.COMPLETED, OrderStatus.CANCELLED])
def test_finished_orders_never_move(final):
    assert not any(can_move(kind, final, target) for kind in OrderType for target in OrderStatus)
