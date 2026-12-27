import json
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from threading import Thread

import pytest

from byteme.rest_by_hand import Handler


@pytest.fixture
def call():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    Thread(target=server.serve_forever, daemon=True).start()

    def call(method, path, body=None):
        connection = HTTPConnection(*server.server_address, timeout=5)
        connection.request(method, path, body)
        response = connection.getresponse()
        result = response.status, json.loads(response.read()), response.headers
        connection.close()
        return result

    yield call
    server.shutdown()
    server.server_close()


def test_read_foods(call):
    assert call("GET", "/foods")[0] == 200
    assert call("GET", "/foods/1")[1]["name"] == "Phở bò"


@pytest.mark.parametrize("path", ["/foods/999", "/foods/abc", "/khong-co"])
def test_unknown_urls_are_404(call, path):
    assert call("GET", path)[0] == 404


def test_create_food(call):
    status, food, headers = call("POST", "/foods", '{"name": "Bún chả", "price": 45000}'.encode())
    assert status == 201
    assert headers["Location"] == f"/foods/{food['id']}"
    assert call("GET", headers["Location"])[1] == food


def test_bad_json_is_400(call):
    assert call("POST", "/foods", "{hỏng".encode())[0] == 400


@pytest.mark.parametrize("body", ["[]", "{}", '{"name": "", "price": 1}', '{"name": "A"}'])
def test_invalid_food_is_422(call, body):
    assert call("POST", "/foods", body)[0] == 422
