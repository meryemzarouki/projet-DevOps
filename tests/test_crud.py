def test_index(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.get_json()["message"] == "Flask API is running"


def test_get_users(client):
    r = client.get("/users")
    assert r.status_code == 200
    assert len(r.get_json()) == 2


def test_get_user_found(client):
    r = client.get("/users/1")
    assert r.status_code == 200
    assert r.get_json()["name"] == "Noam"


def test_get_user_not_found(client):
    r = client.get("/users/999")
    assert r.status_code == 404


def test_add_user(client):
    r = client.post("/users", json={"name": "Ahmed"})
    assert r.status_code == 201
    assert r.get_json() == {"id": 3, "name": "Ahmed"}
    assert len(client.get("/users").get_json()) == 3


def test_update_user(client):
    r = client.put("/users/1", json={"name": "Noam Cohen"})
    assert r.status_code == 200
    assert r.get_json()["name"] == "Noam Cohen"
    assert client.get("/users/1").get_json()["name"] == "Noam Cohen"


def test_update_user_not_found(client):
    r = client.put("/users/999", json={"name": "X"})
    assert r.status_code == 404


def test_delete_user(client):
    r = client.delete("/users/1")
    assert r.status_code == 200
    assert client.get("/users/1").status_code == 404
    assert len(client.get("/users").get_json()) == 1


def test_delete_user_not_found(client):
    r = client.delete("/users/999")
    assert r.status_code == 404
