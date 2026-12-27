# Dự án nhỏ: Mini ByteMe

Phần 1: Nền tảng Ops · Làm sau [phần lõi của Ngày 1](3-practice.md)

Bạn viết lại phần đặt món của [ByteMe](https://github.com/24020196/BTL-KTPM) bằng Python, theo sáu chặng: REST viết tay, nghiệp vụ và các design pattern, rồi FastAPI. Bạn đã biết nghiệp vụ nên chỉ phải học cái mới.

Bỏ bớt so với bài tập lớn: đăng nhập, giỏ hàng, MySQL, Redis, cổng Gatekeeper. Tổng thời gian khoảng 8 giờ, theo ước lượng, nên chia hai buổi và dời lịch các ngày sau một ngày nếu cần.

| Chặng | Viết | Học được | Giờ |
|---|---|---|---|
| [1](#chặng-1-rest-viết-tay) | API không dùng framework | REST thật sự gồm những gì | 1 |
| [2](#chặng-2-domain-và-repository) | Domain, nơi lưu dữ liệu | Repository | 1,5 |
| [3](#chặng-3-luật-của-từng-loại-đơn) | Luật và vòng đời đơn | Strategy, State | 1 |
| [4](#chặng-4-service-và-sự-kiện) | Quy trình đặt món | Service, Observer, Dependency Injection | 1,5 |
| [5](#chặng-5-fastapi) | Tầng HTTP | FastAPI, Pydantic, `Depends` | 1,5 |
| [6](#chặng-6-đổi-sang-sqlite-và-thêm-cache) | SQLite, cache | Adapter, Decorator, Factory | 1,5 |

## Cách làm mỗi chặng

1. Đọc **Cần làm** và mở file test của chặng. Test là đề bài chính xác nhất.
2. Tự viết 20 đến 30 phút. Kẹt thì đọc **Gợi ý**.
3. Chạy test. Xong rồi mới mở **Code mẫu** để so sánh. Khác cách viết mà test xanh là đúng.
4. Trả lời câu hỏi cuối chặng, rồi commit.

Chuẩn bị:

```bash
cd ~/AI-OPS-LAB
git switch main && git pull
git switch -c mini-byteme
cd labs/mini-byteme
uv sync --locked
```

Test đã có sẵn trong `tests/`. Mọi file bạn viết nằm trong `src/byteme/`.

## Bạn đã dùng những pattern này rồi

Mỗi pattern dưới đây đều có trong bài Java của bạn. Mở file Java ra đọc lại trước khi viết bản Python.

| Pattern | Giải quyết việc gì | Trong ByteMe (Java) | Trong bài này (Python) |
|---|---|---|---|
| Repository | Nghiệp vụ không phụ thuộc cách lưu dữ liệu | [`OrderRepository`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/repository/OrderRepository.java) | `repositories.py` |
| Adapter | Nhiều cách cài đặt sau cùng một giao diện | [`MenuCachePort`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/service/MenuCachePort.java) với bản Redis và bản NoOp | `sqlite_repositories.py` |
| Strategy | Mỗi loại đơn có luật riêng | `applyOrderTypeRules` trong [`OrderService`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/service/OrderService.java), đang viết bằng `if` | `policies.py` |
| State | Quy định trạng thái nào được sang trạng thái nào | `canMove` trong [`OrderService`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/service/OrderService.java), đang viết bằng `switch` | `states.py` |
| Observer | Báo sự kiện mà không cần biết ai nghe | `events.publishEvent(...)` và [`MenuCacheInvalidationListener`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/platform/cache/MenuCacheInvalidationListener.java) | `events.py` |
| Decorator | Thêm khả năng mà không sửa class gốc | [`BulkheadPasswordHasher`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/platform/security/BulkheadPasswordHasher.java) | `cache.py` |
| Factory | Một nơi quyết định dùng class cụ thể nào | [`AdapterConfiguration`](https://github.com/24020196/BTL-KTPM/blob/main/src/main/java/org/example/platform/config/AdapterConfiguration.java) | `main.py` |

`Protocol` trong Python đóng vai trò của `interface` trong Java. Điểm khác là class không cần khai báo `implements`, chỉ cần có đủ các hàm.

## API cần đạt

| Method | URL | Thành công | Lỗi có thể gặp |
|---|---|---|---|
| GET | `/foods` | 200 | |
| GET | `/foods/{id}` | 200 | 404 |
| POST | `/foods` | 201, `Location` | 422 |
| POST | `/orders` | 201, `Location` | 404 món lạ, 409 hết hàng, 422 dữ liệu sai |
| GET | `/orders?status=&page=&size=` | 200 | 422 |
| GET | `/orders/{id}` | 200 | 404 |
| PUT | `/orders/{id}/status` | 200 | 404, 409 sai vòng đời |
| DELETE | `/orders/{id}` | 200, đơn thành `CANCELLED` | 404, 409 nếu không còn `PENDING` |
| GET | `/stats` | 200 | |

## Chặng 1: REST viết tay

**Cần làm:** file `rest_by_hand.py` với `GET /foods`, `GET /foods/{id}`, `POST /foods`, chỉ dùng thư viện chuẩn. Trả đúng 200, 201, 400, 404, 422.

Làm chặng này để thấy framework không có phép thuật: một API chỉ là đọc method, đường dẫn, body, rồi viết ra mã trạng thái, header, body.

**Gợi ý:**

- Tạo class con của `BaseHTTPRequestHandler`, viết hàm `do_GET` và `do_POST`.
- Đọc body bằng `self.rfile.read(n)`, với `n` lấy từ header `Content-Length`.
- 400 là JSON hỏng, không đọc được. 422 là đọc được nhưng giá trị sai.
- Khi tạo xong, trả 201 kèm header `Location`.

```bash
uv run pytest tests/test_1_by_hand.py
```

Đạt khi có `10 passed`.

<details>
<summary>Code mẫu: src/byteme/rest_by_hand.py</summary>

```python
"""API món ăn viết bằng thư viện chuẩn, để thấy framework làm hộ những gì."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

FOODS = {1: {"id": 1, "name": "Phở bò", "price": 50000}}


class Handler(BaseHTTPRequestHandler):
    def reply(self, status: int, body: object, headers: dict[str, str] | None = None) -> None:
        data = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        match self.path.strip("/").split("/"):
            case ["foods"]:
                self.reply(200, list(FOODS.values()))
            case ["foods", food_id] if food_id.isdecimal() and int(food_id) in FOODS:
                self.reply(200, FOODS[int(food_id)])
            case _:
                self.reply(404, {"code": "NOT_FOUND"})

    def do_POST(self) -> None:
        raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path != "/foods":
            return self.reply(404, {"code": "NOT_FOUND"})
        try:
            body = json.loads(raw)
        except ValueError:
            return self.reply(400, {"code": "BAD_JSON"})
        if not is_valid_food(body):
            return self.reply(422, {"code": "INVALID_FOOD"})
        food = {"id": max(FOODS) + 1, "name": body["name"], "price": body["price"]}
        FOODS[food["id"]] = food
        self.reply(201, food, {"Location": f"/foods/{food['id']}"})


def is_valid_food(body: object) -> bool:
    return (
        isinstance(body, dict)
        and isinstance(body.get("name"), str)
        and body["name"].strip() != ""
        and type(body.get("price")) is int
        and body["price"] > 0
    )


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
```

</details>

Chạy thật và thử phá:

```bash
uv run python -m byteme.rest_by_hand
```

```bash
curl -i http://localhost:8001/foods
curl -i -X POST http://localhost:8001/foods -d '{"name": "Bún chả", "price": 45000}'
curl -i -X PUT http://localhost:8001/foods/1
curl -i "http://localhost:8001/foods?x=1"
```

<details>
<summary>Hai lệnh cuối cho thấy điều gì?</summary>

- `PUT` nhận 501, vì server không có hàm `do_PUT`. Đúng chuẩn thì phải là 405 kèm header `Allow`.
- `/foods?x=1` nhận 404, vì `self.path` gồm cả phần query và code không tách ra.

Bạn còn thiếu cả tài liệu `/docs`, thông báo lỗi chỉ rõ trường nào sai, và phân trang. Ở chặng 5, FastAPI lo hết những việc này.

</details>

## Chặng 2: Domain và Repository

**Cần làm:** `domain.py` mô tả món ăn, đơn hàng, lỗi nghiệp vụ. `repositories.py` định nghĩa giao diện lưu trữ và bản lưu trong bộ nhớ.

**Gợi ý:**

- Dùng `@dataclass(frozen=True)`. Đối tượng không sửa được thì không ai lỡ tay sửa dữ liệu trong kho. Muốn đổi thì tạo bản mới bằng `dataclasses.replace`.
- Tiền là số nguyên, đơn vị đồng. Không dùng `float` cho tiền.
- `reserve` phải kiểm tra và trừ kho trong **cùng một** lần giữ khóa. Đây là bài toán TN1 của bạn, thu nhỏ lại.
- `move(order_id, current, target)` chỉ đổi khi đơn vẫn đang ở `current`. Hai người cùng bấm thì chỉ một người thành công.

```bash
uv run pytest tests/test_2_repositories.py
```

Đạt khi có `6 passed`.

<details>
<summary>Code mẫu: src/byteme/domain.py</summary>

```python
"""Khái niệm nghiệp vụ. File này không biết gì về HTTP hay database."""

from dataclasses import dataclass
from enum import StrEnum


class OrderType(StrEnum):
    DINE_IN = "DINE_IN"
    DELIVERY = "DELIVERY"


class OrderStatus(StrEnum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    PROCESSING = "PROCESSING"
    SHIPPING = "SHIPPING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


@dataclass(frozen=True)
class Food:
    id: int
    name: str
    price: int
    stock: int


@dataclass(frozen=True)
class OrderItem:
    food_id: int
    name: str
    unit_price: int
    quantity: int


@dataclass(frozen=True)
class OrderDraft:
    """Điều khách yêu cầu, chưa có giá và chưa được chấp nhận."""

    order_type: OrderType
    quantities: dict[int, int]
    table_number: str | None = None
    address: str | None = None


@dataclass(frozen=True)
class Order:
    id: int
    order_type: OrderType
    status: OrderStatus
    items: tuple[OrderItem, ...]
    shipping_fee: int
    table_number: str | None = None
    address: str | None = None

    @property
    def total(self) -> int:
        return sum(item.unit_price * item.quantity for item in self.items) + self.shipping_fee


class DomainError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


class NotFound(DomainError):
    pass


class Conflict(DomainError):
    pass


class InvalidOrder(DomainError):
    pass
```

</details>

<details>
<summary>Code mẫu: src/byteme/repositories.py</summary>

```python
"""Repository: service hỏi dữ liệu qua đây, không cần biết dữ liệu nằm ở đâu."""

from dataclasses import replace
from threading import Lock
from typing import Protocol

from byteme.domain import Food, Order, OrderStatus


class FoodRepository(Protocol):
    def list(self) -> list[Food]: ...
    def get(self, food_id: int) -> Food | None: ...
    def add(self, name: str, price: int, stock: int) -> Food: ...
    def reserve(self, food_id: int, quantity: int) -> bool:
        """Trừ kho nếu còn đủ. Kiểm tra và trừ phải là một bước không thể chen ngang."""
        ...

    def release(self, food_id: int, quantity: int) -> None: ...


class OrderRepository(Protocol):
    def add(self, order: Order) -> Order: ...
    def get(self, order_id: int) -> Order | None: ...
    def page(self, status: OrderStatus | None, offset: int, limit: int) -> tuple[list[Order], int]:
        """Trả về các đơn của một trang và tổng số đơn khớp."""
        ...

    def move(self, order_id: int, current: OrderStatus, target: OrderStatus) -> bool:
        """Đổi trạng thái chỉ khi đơn vẫn đang ở `current`."""
        ...


class InMemoryFoodRepository:
    def __init__(self) -> None:
        self._foods: dict[int, Food] = {}
        self._lock = Lock()

    def list(self) -> list[Food]:
        with self._lock:
            return list(self._foods.values())

    def get(self, food_id: int) -> Food | None:
        return self._foods.get(food_id)

    def add(self, name: str, price: int, stock: int) -> Food:
        with self._lock:
            food = Food(len(self._foods) + 1, name, price, stock)
            self._foods[food.id] = food
            return food

    def reserve(self, food_id: int, quantity: int) -> bool:
        with self._lock:
            food = self._foods.get(food_id)
            if food is None or food.stock < quantity:
                return False
            self._foods[food_id] = replace(food, stock=food.stock - quantity)
            return True

    def release(self, food_id: int, quantity: int) -> None:
        with self._lock:
            food = self._foods[food_id]
            self._foods[food_id] = replace(food, stock=food.stock + quantity)


class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._orders: dict[int, Order] = {}
        self._lock = Lock()

    def add(self, order: Order) -> Order:
        with self._lock:
            saved = replace(order, id=len(self._orders) + 1)
            self._orders[saved.id] = saved
            return saved

    def get(self, order_id: int) -> Order | None:
        return self._orders.get(order_id)

    def page(self, status: OrderStatus | None, offset: int, limit: int) -> tuple[list[Order], int]:
        with self._lock:
            found = [o for o in self._orders.values() if status in (None, o.status)]
        return found[offset : offset + limit], len(found)

    def move(self, order_id: int, current: OrderStatus, target: OrderStatus) -> bool:
        with self._lock:
            order = self._orders[order_id]
            if order.status != current:
                return False
            self._orders[order_id] = replace(order, status=target)
            return True
```

</details>

**Phá:** trong `reserve`, thay `with self._lock:` bằng `if True:` và thêm `time.sleep(0.001)` ngay trước dòng trừ kho (nhớ `import time`). Chạy lại test. `test_stock_never_goes_negative_under_concurrency` sẽ đỏ, vì nhiều luồng cùng đọc thấy còn hàng. Trả code về như cũ.

<details>
<summary>Hỏi: bản Java dùng SELECT ... FOR UPDATE. Khác gì với cách ở đây?</summary>

Khóa trong Python chỉ có tác dụng trong một tiến trình. Chạy hai bản API thì hai khóa không biết nhau và vẫn bán lố. Khóa của database có tác dụng với mọi bản API dùng chung database đó.

</details>

## Chặng 3: Luật của từng loại đơn

**Cần làm:** `policies.py` chứa luật riêng của ăn tại chỗ và giao hàng. `states.py` chứa bảng chuyển trạng thái.

| | `DINE_IN` | `DELIVERY` |
|---|---|---|
| Bắt buộc | `table_number` | `address` |
| Không nhận | `address` | `table_number` |
| Phí giao | 0 | 15.000, miễn phí từ 200.000 |
| Sau `PROCESSING` | `COMPLETED` | `SHIPPING`, rồi `COMPLETED` |

**Gợi ý:**

- **Strategy:** mỗi loại đơn là một class có cùng hai hàm `check` và `shipping_fee`. Một `dict` nối loại đơn với class tương ứng.
- **State:** viết bảng `trạng thái hiện tại -> các trạng thái được phép`. Trạng thái không có trong bảng thì không đi đâu được.

```bash
uv run pytest tests/test_3_rules.py
```

Đạt khi có `8 passed`.

<details>
<summary>Code mẫu: src/byteme/policies.py</summary>

```python
"""Strategy: mỗi loại đơn có luật riêng, nằm trong một class riêng."""

from typing import Protocol

from byteme.domain import InvalidOrder, OrderDraft, OrderType


class OrderPolicy(Protocol):
    def check(self, draft: OrderDraft) -> None: ...
    def shipping_fee(self, subtotal: int) -> int: ...


class DineInPolicy:
    def check(self, draft: OrderDraft) -> None:
        if not draft.table_number:
            raise InvalidOrder("TABLE_REQUIRED", "Ăn tại chỗ cần số bàn.")
        if draft.address:
            raise InvalidOrder("ADDRESS_NOT_ALLOWED", "Ăn tại chỗ không nhận địa chỉ giao.")

    def shipping_fee(self, subtotal: int) -> int:
        return 0


class DeliveryPolicy:
    FEE = 15_000
    FREE_FROM = 200_000

    def check(self, draft: OrderDraft) -> None:
        if not draft.address:
            raise InvalidOrder("ADDRESS_REQUIRED", "Giao hàng cần địa chỉ.")
        if draft.table_number:
            raise InvalidOrder("TABLE_NOT_ALLOWED", "Giao hàng không nhận số bàn.")

    def shipping_fee(self, subtotal: int) -> int:
        return 0 if subtotal >= self.FREE_FROM else self.FEE


POLICIES: dict[OrderType, OrderPolicy] = {
    OrderType.DINE_IN: DineInPolicy(),
    OrderType.DELIVERY: DeliveryPolicy(),
}
```

</details>

<details>
<summary>Code mẫu: src/byteme/states.py</summary>

```python
"""State: vòng đời của đơn được viết thành bảng, không rải if/else khắp nơi."""

from byteme.domain import OrderStatus as S
from byteme.domain import OrderType

COMMON = {
    S.PENDING: {S.CONFIRMED, S.CANCELLED},
    S.CONFIRMED: {S.PROCESSING, S.CANCELLED},
    S.SHIPPING: {S.COMPLETED},
}

TRANSITIONS: dict[OrderType, dict[S, set[S]]] = {
    OrderType.DINE_IN: COMMON | {S.PROCESSING: {S.COMPLETED, S.CANCELLED}},
    OrderType.DELIVERY: COMMON | {S.PROCESSING: {S.SHIPPING, S.CANCELLED}},
}


def can_move(order_type: OrderType, current: S, target: S) -> bool:
    return target in TRANSITIONS[order_type].get(current, set())
```

</details>

Bản State này là dạng gọn, dùng bảng dữ liệu. Dạng đầy đủ có một class cho mỗi trạng thái, chỉ đáng dùng khi mỗi trạng thái có hành vi riêng phức tạp.

<details>
<summary>Hỏi: thêm loại đơn mang đi (TAKEAWAY) thì phải sửa những chỗ nào?</summary>

Thêm một giá trị trong `OrderType`, một class trong `policies.py` và một dòng trong `states.py`. Service và API không đổi. Đó là lợi ích của Strategy so với `if` nằm trong service.

</details>

## Chặng 4: Service và sự kiện

**Cần làm:** `events.py` cho phép đăng ký nghe sự kiện. `service.py` ghép mọi thứ thành quy trình đặt món, đổi trạng thái và hủy đơn.

Quy trình đặt món:

1. Chọn policy theo loại đơn và kiểm tra.
2. Giữ kho từng món. Giá lấy từ kho dữ liệu, không lấy từ khách.
3. Tính tiền, lưu đơn ở trạng thái `PENDING`.
4. Bước nào lỗi thì trả lại toàn bộ kho đã giữ.
5. Báo sự kiện.

**Gợi ý:**

- `OrderService` nhận repository và event bus qua `__init__`, không tự tạo. Đó là **Dependency Injection**, nhờ vậy test đưa bản trong bộ nhớ vào được.
- Bước 4 dùng `try/except Exception`, trả kho rồi `raise` lại.
- Khi hủy đơn, chỉ trả kho **sau khi** `move` thành công. Làm ngược lại thì bấm hủy hai lần sẽ trả kho hai lần.
- Listener lỗi thì ghi log và bỏ qua, vì đơn đã lưu xong rồi.

```bash
uv run pytest tests/test_4_service.py
```

Đạt khi có `7 passed`.

<details>
<summary>Code mẫu: src/byteme/events.py</summary>

```python
"""Observer: service báo "có chuyện vừa xảy ra", ai quan tâm thì tự đăng ký nghe."""

import logging
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass

from byteme.domain import OrderStatus

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class OrderStatusChanged:
    order_id: int
    status: OrderStatus


Listener = Callable[[OrderStatusChanged], None]


class EventBus:
    def __init__(self) -> None:
        self._listeners: list[Listener] = []

    def subscribe(self, listener: Listener) -> None:
        self._listeners.append(listener)

    def publish(self, event: OrderStatusChanged) -> None:
        for listener in self._listeners:
            try:
                listener(event)
            except Exception:
                # Đơn đã lưu xong, listener hỏng không được làm hỏng request.
                logger.exception("Listener lỗi với %s", event)


class OrderStats:
    """Một listener: đếm số lần đơn chuyển sang từng trạng thái."""

    def __init__(self) -> None:
        self.counts: Counter[str] = Counter()

    def __call__(self, event: OrderStatusChanged) -> None:
        self.counts[event.status.value] += 1
```

</details>

<details>
<summary>Code mẫu: src/byteme/service.py</summary>

```python
"""Các bước đặt món. Không import FastAPI, không import database."""

from byteme.domain import (
    Conflict,
    NotFound,
    Order,
    OrderDraft,
    OrderItem,
    OrderStatus,
)
from byteme.events import EventBus, OrderStatusChanged
from byteme.policies import POLICIES
from byteme.repositories import FoodRepository, OrderRepository
from byteme.states import can_move


class OrderService:
    def __init__(self, foods: FoodRepository, orders: OrderRepository, events: EventBus) -> None:
        self._foods = foods
        self._orders = orders
        self._events = events

    def place(self, draft: OrderDraft) -> Order:
        policy = POLICIES[draft.order_type]
        policy.check(draft)
        items: list[OrderItem] = []
        try:
            for food_id, quantity in draft.quantities.items():
                items.append(self._reserve(food_id, quantity))
            subtotal = sum(item.unit_price * item.quantity for item in items)
            order = self._orders.add(
                Order(
                    id=0,  # repository cấp id thật
                    order_type=draft.order_type,
                    status=OrderStatus.PENDING,
                    items=tuple(items),
                    shipping_fee=policy.shipping_fee(subtotal),
                    table_number=draft.table_number,
                    address=draft.address,
                )
            )
        except Exception:
            self._release(items)
            raise
        self._events.publish(OrderStatusChanged(order.id, order.status))
        return order

    def get(self, order_id: int) -> Order:
        order = self._orders.get(order_id)
        if order is None:
            raise NotFound("ORDER_NOT_FOUND", f"Không có đơn {order_id}.")
        return order

    def page(self, status: OrderStatus | None, page: int, size: int) -> tuple[list[Order], int]:
        return self._orders.page(status, offset=(page - 1) * size, limit=size)

    def move(self, order_id: int, target: OrderStatus) -> Order:
        order = self.get(order_id)
        if not can_move(order.order_type, order.status, target):
            raise Conflict("INVALID_TRANSITION", f"Không thể chuyển {order.status} sang {target}.")
        if not self._orders.move(order_id, order.status, target):
            raise Conflict("CONCURRENT_UPDATE", "Đơn vừa được người khác cập nhật.")
        if target == OrderStatus.CANCELLED:
            self._release(order.items)
        self._events.publish(OrderStatusChanged(order_id, target))
        return self.get(order_id)

    def cancel_by_customer(self, order_id: int) -> Order:
        if self.get(order_id).status != OrderStatus.PENDING:
            raise Conflict("INVALID_TRANSITION", "Khách chỉ hủy được đơn PENDING.")
        return self.move(order_id, OrderStatus.CANCELLED)

    def _reserve(self, food_id: int, quantity: int) -> OrderItem:
        food = self._foods.get(food_id)
        if food is None:
            raise NotFound("FOOD_NOT_FOUND", f"Không có món {food_id}.")
        if not self._foods.reserve(food_id, quantity):
            raise Conflict("OUT_OF_STOCK", f"{food.name} không đủ {quantity} phần.")
        return OrderItem(food_id, food.name, food.price, quantity)

    def _release(self, items: list[OrderItem] | tuple[OrderItem, ...]) -> None:
        for item in items:
            self._foods.release(item.food_id, item.quantity)
```

</details>

<details>
<summary>Hỏi: nếu máy sập ngay sau khi giữ kho, trước khi lưu đơn thì sao?</summary>

Kho bị trừ mà không có đơn nào. Đây là chỗ bản này yếu hơn bản Java: `@Transactional` gói cả hai việc vào một transaction, nên database tự hoàn tác. Xem thử thách số 4 ở cuối bài.

</details>

## Chặng 5: FastAPI

**Cần làm:** `schemas.py` mô tả JSON vào và ra. `api.py` nối HTTP với service.

So với bản Java:

| Spring Boot | FastAPI |
|---|---|
| `@RestController`, `@RequestMapping` | `APIRouter` |
| `@PostMapping`, `@PathVariable`, `@RequestParam` | `@router.post`, tham số trong đường dẫn, tham số hàm |
| Request DTO và `@Valid` | Class `BaseModel` với `Field(...)` |
| Constructor injection | `Depends(...)` |
| `@RestControllerAdvice` | `app.add_exception_handler(...)` |
| `ResponseEntity.created(uri)` | `status_code=201` và header `Location` |

**Gợi ý:**

- Mỗi hàm trong `api.py` chỉ dài vài dòng. Nếu có `if` về nghiệp vụ thì nó đang nằm sai chỗ.
- Service ném `NotFound`, `Conflict`, `InvalidOrder`. Chỉ tầng HTTP biết chúng là 404, 409, 422.
- `create_app(...)` nhận repository làm tham số, nên mỗi test có một app sạch.
- Tách `FoodIn` và `FoodOut`: khách không được tự gửi `id`.

```bash
uv run pytest tests/test_5_api.py
```

Đạt khi có `12 passed`.

<details>
<summary>Code mẫu: src/byteme/schemas.py</summary>

```python
"""Hình dạng JSON đi vào và đi ra. Tách khỏi domain để đổi API không phải đổi nghiệp vụ."""

from pydantic import BaseModel, ConfigDict, Field

from byteme.domain import OrderDraft, OrderStatus, OrderType


class FoodIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: int = Field(gt=0, description="Đồng")
    stock: int = Field(ge=0)


class FoodOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price: int
    stock: int


class OrderLineIn(BaseModel):
    food_id: int
    quantity: int = Field(ge=1, le=50)


class OrderIn(BaseModel):
    order_type: OrderType
    items: list[OrderLineIn] = Field(min_length=1)
    table_number: str | None = None
    address: str | None = None

    def to_draft(self) -> OrderDraft:
        quantities: dict[int, int] = {}
        for line in self.items:
            quantities[line.food_id] = quantities.get(line.food_id, 0) + line.quantity
        return OrderDraft(self.order_type, quantities, self.table_number, self.address)


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    food_id: int
    name: str
    unit_price: int
    quantity: int


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_type: OrderType
    status: OrderStatus
    items: list[OrderItemOut]
    shipping_fee: int
    total: int
    table_number: str | None
    address: str | None


class OrderPageOut(BaseModel):
    items: list[OrderOut]
    page: int
    size: int
    total: int


class StatusIn(BaseModel):
    status: OrderStatus
```

</details>

<details>
<summary>Code mẫu: src/byteme/api.py</summary>

```python
"""Tầng HTTP: đổi request thành lời gọi service, đổi kết quả thành response."""

from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Query, Request, Response
from fastapi.responses import JSONResponse

from byteme.domain import Conflict, DomainError, InvalidOrder, NotFound, OrderStatus
from byteme.events import EventBus, OrderStats
from byteme.repositories import (
    FoodRepository,
    InMemoryFoodRepository,
    InMemoryOrderRepository,
    OrderRepository,
)
from byteme.schemas import FoodIn, FoodOut, OrderIn, OrderOut, OrderPageOut, StatusIn
from byteme.service import OrderService

STATUS_CODES = {NotFound: 404, Conflict: 409, InvalidOrder: 422}

router = APIRouter()


def get_foods(request: Request) -> FoodRepository:
    return request.app.state.foods


def get_service(request: Request) -> OrderService:
    return request.app.state.service


Foods = Annotated[FoodRepository, Depends(get_foods)]
Service = Annotated[OrderService, Depends(get_service)]


@router.get("/foods")
def list_foods(foods: Foods) -> list[FoodOut]:
    return foods.list()


@router.get("/foods/{food_id}")
def get_food(food_id: int, foods: Foods) -> FoodOut:
    food = foods.get(food_id)
    if food is None:
        raise NotFound("FOOD_NOT_FOUND", f"Không có món {food_id}.")
    return food


@router.post("/foods", status_code=201)
def add_food(body: FoodIn, foods: Foods, response: Response) -> FoodOut:
    food = foods.add(body.name, body.price, body.stock)
    response.headers["Location"] = f"/foods/{food.id}"
    return food


@router.post("/orders", status_code=201)
def place_order(body: OrderIn, service: Service, response: Response) -> OrderOut:
    order = service.place(body.to_draft())
    response.headers["Location"] = f"/orders/{order.id}"
    return order


@router.get("/orders")
def list_orders(
    service: Service,
    status: OrderStatus | None = None,
    page: Annotated[int, Query(ge=1)] = 1,
    size: Annotated[int, Query(ge=1, le=100)] = 20,
) -> OrderPageOut:
    orders, total = service.page(status, page, size)
    items = [OrderOut.model_validate(order) for order in orders]
    return OrderPageOut(items=items, page=page, size=size, total=total)


@router.get("/orders/{order_id}")
def get_order(order_id: int, service: Service) -> OrderOut:
    return service.get(order_id)


@router.put("/orders/{order_id}/status")
def change_status(order_id: int, body: StatusIn, service: Service) -> OrderOut:
    return service.move(order_id, body.status)


@router.delete("/orders/{order_id}")
def cancel_order(order_id: int, service: Service) -> OrderOut:
    return service.cancel_by_customer(order_id)


@router.get("/stats")
def stats(request: Request) -> dict[str, int]:
    return dict(request.app.state.stats.counts)


def handle_domain_error(request: Request, error: DomainError) -> JSONResponse:
    body = {"code": error.code, "message": str(error)}
    return JSONResponse(body, status_code=STATUS_CODES[type(error)])


def create_app(
    foods: FoodRepository | None = None, orders: OrderRepository | None = None
) -> FastAPI:
    app = FastAPI(title="Mini ByteMe")
    events = EventBus()
    app.state.stats = OrderStats()
    events.subscribe(app.state.stats)
    app.state.foods = foods or InMemoryFoodRepository()
    app.state.service = OrderService(app.state.foods, orders or InMemoryOrderRepository(), events)
    app.add_exception_handler(DomainError, handle_domain_error)
    app.include_router(router)
    return app
```

</details>

Chạy thật rồi mở http://localhost:8002/docs:

```bash
uv run uvicorn --factory byteme.api:create_app --port 8002 --reload
```

```bash
curl -i http://localhost:8002/foods -H "Content-Type: application/json" \
  -d '{"name": "Phở bò", "price": 50000, "stock": 10}'
curl -i http://localhost:8002/orders -H "Content-Type: application/json" \
  -d '{"order_type": "DELIVERY", "address": "Hà Nội", "items": [{"food_id": 1, "quantity": 2}]}'
curl -i -X PUT http://localhost:8002/orders/1/status -H "Content-Type: application/json" \
  -d '{"status": "SHIPPING"}'
curl -i -X DELETE http://localhost:8002/orders/1
curl http://localhost:8002/foods/1
```

Kết quả lần lượt: 201; 201 với `total` là 115000; 409 vì chưa qua `CONFIRMED`; 200 và đơn thành `CANCELLED`; kho trở lại 10.

<details>
<summary>Hỏi: khách gửi thêm "unit_price": 1 trong đơn thì sao?</summary>

Bị bỏ qua, vì `OrderLineIn` không có trường đó và giá luôn lấy từ kho dữ liệu. Không bao giờ tin giá do client gửi.

</details>

## Chặng 6: Đổi sang SQLite và thêm cache

**Cần làm:** `sqlite_repositories.py`, `cache.py`, `main.py`. **Không được sửa** `service.py` và `api.py`. Nếu phải sửa thì ranh giới ở các chặng trước đang bị rò.

**Gợi ý:**

- **Adapter:** class SQLite có đúng các hàm của `FoodRepository` và `OrderRepository`. File test này chạy lại nguyên bộ test của chặng 2 với SQLite, nên bạn biết hai bản hành xử giống nhau.
- **Trừ kho an toàn:** đặt điều kiện ngay trong câu lệnh, `UPDATE foods SET stock = stock - ? WHERE id = ? AND stock >= ?`, rồi xem có sửa được dòng nào không.
- Luôn truyền giá trị bằng dấu `?`, không ghép chuỗi, để tránh SQL injection.
- **Decorator:** `CachedFoodRepository` vừa *là* một `FoodRepository`, vừa *chứa* một `FoodRepository`. Có thay đổi thì xóa cache.
- **Factory:** chỉ `main.py` biết class cụ thể nào đang được dùng.

```bash
uv run pytest
```

Đạt khi có `51 passed`.

<details>
<summary>Code mẫu: src/byteme/sqlite_repositories.py</summary>

```python
"""Cùng giao diện với bản trong bộ nhớ, dữ liệu nằm trong file SQLite."""

import json
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import asdict, replace

from byteme.domain import Food, Order, OrderItem, OrderStatus, OrderType

SCHEMA = """
CREATE TABLE IF NOT EXISTS foods (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL,
    stock INTEGER NOT NULL CHECK (stock >= 0)
);
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY, order_type TEXT NOT NULL, status TEXT NOT NULL,
    items TEXT NOT NULL, shipping_fee INTEGER NOT NULL, table_number TEXT, address TEXT
);
"""


class Database:
    def __init__(self, path: str) -> None:
        self._path = path
        with self.connect() as db:
            db.executescript(SCHEMA)

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        """Mỗi thao tác một kết nối và một transaction: xong thì commit, lỗi thì rollback."""
        db = sqlite3.connect(self._path, timeout=10)
        try:
            with db:
                yield db
        finally:
            db.close()


class SqliteFoodRepository:
    def __init__(self, database: Database) -> None:
        self._database = database

    def list(self) -> list[Food]:
        with self._database.connect() as db:
            return [Food(*row) for row in db.execute("SELECT id, name, price, stock FROM foods")]

    def get(self, food_id: int) -> Food | None:
        query = "SELECT id, name, price, stock FROM foods WHERE id = ?"
        with self._database.connect() as db:
            row = db.execute(query, (food_id,)).fetchone()
        return Food(*row) if row else None

    def add(self, name: str, price: int, stock: int) -> Food:
        query = "INSERT INTO foods (name, price, stock) VALUES (?, ?, ?)"
        with self._database.connect() as db:
            food_id = db.execute(query, (name, price, stock)).lastrowid
        return Food(food_id, name, price, stock)

    def reserve(self, food_id: int, quantity: int) -> bool:
        # Điều kiện nằm ngay trong UPDATE nên không request nào chen vào giữa được.
        query = "UPDATE foods SET stock = stock - ? WHERE id = ? AND stock >= ?"
        with self._database.connect() as db:
            return db.execute(query, (quantity, food_id, quantity)).rowcount == 1

    def release(self, food_id: int, quantity: int) -> None:
        with self._database.connect() as db:
            db.execute("UPDATE foods SET stock = stock + ? WHERE id = ?", (quantity, food_id))


class SqliteOrderRepository:
    COLUMNS = "id, order_type, status, items, shipping_fee, table_number, address"

    def __init__(self, database: Database) -> None:
        self._database = database

    def add(self, order: Order) -> Order:
        items = json.dumps([asdict(item) for item in order.items], ensure_ascii=False)
        query = (
            "INSERT INTO orders (order_type, status, items, shipping_fee, table_number, address)"
            " VALUES (?, ?, ?, ?, ?, ?)"
        )
        values = (
            order.order_type,
            order.status,
            items,
            order.shipping_fee,
            order.table_number,
            order.address,
        )
        with self._database.connect() as db:
            return replace(order, id=db.execute(query, values).lastrowid)

    def get(self, order_id: int) -> Order | None:
        query = f"SELECT {self.COLUMNS} FROM orders WHERE id = ?"
        with self._database.connect() as db:
            row = db.execute(query, (order_id,)).fetchone()
        return self._to_order(row) if row else None

    def page(self, status: OrderStatus | None, offset: int, limit: int) -> tuple[list[Order], int]:
        where = "WHERE (:status IS NULL OR status = :status)"
        query = f"SELECT {self.COLUMNS} FROM orders {where} ORDER BY id LIMIT :limit OFFSET :offset"
        values = {"status": status, "limit": limit, "offset": offset}
        with self._database.connect() as db:
            orders = [self._to_order(row) for row in db.execute(query, values)]
            count = f"SELECT count(*) FROM orders {where}"
            total = db.execute(count, {"status": status}).fetchone()[0]
        return orders, total

    def move(self, order_id: int, current: OrderStatus, target: OrderStatus) -> bool:
        query = "UPDATE orders SET status = ? WHERE id = ? AND status = ?"
        with self._database.connect() as db:
            return db.execute(query, (target, order_id, current)).rowcount == 1

    @staticmethod
    def _to_order(row: tuple) -> Order:
        order_id, order_type, status, items, shipping_fee, table_number, address = row
        return Order(
            id=order_id,
            order_type=OrderType(order_type),
            status=OrderStatus(status),
            items=tuple(OrderItem(**item) for item in json.loads(items)),
            shipping_fee=shipping_fee,
            table_number=table_number,
            address=address,
        )
```

</details>

<details>
<summary>Code mẫu: src/byteme/cache.py</summary>

```python
"""Decorator: bọc quanh một repository để thêm cache, giữ nguyên giao diện."""

import time
from collections.abc import Callable

from byteme.domain import Food
from byteme.repositories import FoodRepository


class CachedFoodRepository:
    def __init__(
        self, inner: FoodRepository, ttl: float = 3, clock: Callable[[], float] = time.monotonic
    ) -> None:
        self._inner = inner
        self._ttl = ttl
        self._clock = clock
        self._cached: tuple[float, list[Food]] | None = None

    def list(self) -> list[Food]:
        cached = self._cached
        if cached and self._clock() < cached[0]:
            return cached[1]
        foods = self._inner.list()
        self._cached = (self._clock() + self._ttl, foods)
        return foods

    def get(self, food_id: int) -> Food | None:
        return self._inner.get(food_id)

    def add(self, name: str, price: int, stock: int) -> Food:
        food = self._inner.add(name, price, stock)
        self._cached = None
        return food

    def reserve(self, food_id: int, quantity: int) -> bool:
        reserved = self._inner.reserve(food_id, quantity)
        self._cached = None
        return reserved

    def release(self, food_id: int, quantity: int) -> None:
        self._inner.release(food_id, quantity)
        self._cached = None
```

</details>

<details>
<summary>Code mẫu: src/byteme/main.py</summary>

```python
"""Factory: nơi duy nhất quyết định dùng class cụ thể nào."""

import os

from fastapi import FastAPI

from byteme.api import create_app
from byteme.cache import CachedFoodRepository
from byteme.sqlite_repositories import Database, SqliteFoodRepository, SqliteOrderRepository


def build_app() -> FastAPI:
    path = os.environ.get("BYTEME_DB")
    if not path:
        return create_app()
    database = Database(path)
    foods = CachedFoodRepository(SqliteFoodRepository(database))
    return create_app(foods, SqliteOrderRepository(database))
```

</details>

Chạy với SQLite, tạo một món, tắt đi bật lại và kiểm tra món vẫn còn:

```bash
BYTEME_DB=/tmp/byteme.db uv run uvicorn --factory byteme.main:build_app --port 8002
```

<details>
<summary>Hỏi: chạy hai bản API cùng dùng một file SQLite, cache này sai ở đâu?</summary>

Cache nằm trong bộ nhớ của từng tiến trình. Bản A bán hàng thì chỉ xóa cache của A, còn B vẫn hiện số cũ tối đa 3 giây. Đơn hàng vẫn đúng, vì `reserve` luôn hỏi database. Đó là lý do ByteMe dùng Redis chung.

</details>

## Hoàn thành

Thêm lab vào `Makefile` ở thư mục gốc để CI kiểm tra luôn. Thêm biến ở đầu file:

```makefile
MINI := labs/mini-byteme
```

Rồi thêm một dòng vào cuối từng mục, bắt đầu bằng phím Tab:

| Mục | Dòng thêm |
|---|---|
| `setup` | `cd $(MINI) && uv sync --locked` |
| `lint` | `cd $(MINI) && uv run ruff check . && uv run ruff format --check .` |
| `format` | `cd $(MINI) && uv run ruff check --fix . && uv run ruff format .` |
| `test` | `cd $(MINI) && uv run pytest` |

```bash
cd ~/AI-OPS-LAB
make format
make check
git add -A
git commit -m "feat: mini ByteMe với FastAPI và design pattern"
git push -u origin mini-byteme
gh pr create --web
```

**Tự đánh giá, không nhìn code:**

- [ ] Vẽ được đường đi của `POST /orders` qua các file.
- [ ] Nói được mỗi pattern giải quyết việc gì, và bỏ nó đi thì khó ở đâu.
- [ ] Giải thích được vì sao `service.py` không import FastAPI.
- [ ] Chỉ ra được hai chỗ chống xung đột khi nhiều người cùng thao tác.

## Khi nào không nên dùng pattern

Pattern có giá: thêm file, thêm lớp trung gian, khó lần theo code hơn. API `/predict` của lab taxi chỉ có một model và một cách chạy, nên không cần Repository hay Strategy. Chỉ thêm khi đã thấy vấn đề thật: có hai cách cài đặt, luật thay đổi theo loại, hoặc cần thay phần phụ thuộc khi test.

## Thử thách thêm

1. **Nối với Ngày 1:** đưa `observability.py` của bạn sang đây, có `/metrics` và log JSON cho API đặt món.
2. **Loại đơn mới:** thêm `TAKEAWAY`. Đếm xem phải sửa bao nhiêu file.
3. **Gửi lại an toàn:** cho `POST /orders` nhận header `Idempotency-Key`. Gửi hai lần cùng mã thì chỉ có một đơn.
4. **Transaction:** gói việc trừ kho và lưu đơn vào một transaction SQLite. Tìm hiểu pattern Unit of Work.
5. **Phân quyền:** chỉ `EMPLOYEE` đổi được trạng thái, dùng `Depends`. So với `SecurityConfiguration` bên Java.

---

[← Thực hành](3-practice.md) · [Ngày 1](README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 2 →](../day-02/README.md)
