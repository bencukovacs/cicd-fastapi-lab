import pytest

import main


@pytest.fixture(autouse=True)
def fresh_users(monkeypatch):
    monkeypatch.setattr(main, "USERS", {1: {"id": 1, "name": "Ada"}})


def test_filter_excludes_other_users(client):
    main.USERS[2] = {"id": 2, "name": "John"}
    response = client.get("/users", params={"name": "John"})
    assert response.status_code == 200
    assert response.json() == [{"id": 2, "name": "John"}]


@pytest.mark.parametrize(
    "params, expected",
    [
        ({}, [{"id": 1, "name": "Ada"}]),
        ({"name": ""}, []),
        ({"name": "Ada"}, [{"id": 1, "name": "Ada"}]),
        ({"name": "Zoe"}, []),
    ],
)
def test_list_users(client, params, expected):
    response = client.get("/users", params=params)
    assert response.status_code == 200
    assert response.json() == expected


def test_get_user(client):
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Ada"}


def test_missing_user(client):
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_invalid_user_id(client):
    response = client.get("/users/abc")
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["path", "user_id"]
