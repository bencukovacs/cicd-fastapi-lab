import pytest


@pytest.mark.parametrize("number, expected", [(0, 0), (7, 49), (100, 10000)])
def test_square(client, number, expected):
    response = client.get(f"/square/{number}")

    assert response.status_code == 200
    assert response.json() == {"result": expected}


@pytest.mark.parametrize(
    "number, error_type",
    [("abc", "int_parsing"), (-1, "greater_than_equal"), (101, "less_than_equal")],
)
def test_square_invalid_input(client, number, error_type):
    response = client.get(f"/square/{number}")

    assert response.status_code == 422
    error = response.json()["detail"][0]
    assert error["loc"] == ["path", "number"]
    assert error["type"] == error_type
