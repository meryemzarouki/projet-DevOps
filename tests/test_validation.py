# A ajouter SEULEMENT apres avoir applique les ameliorations de app.py
# (validation, id unique, /health). Sinon ces tests echouent.


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_add_user_without_name(client):
    r = client.post("/users", json={})
    assert r.status_code == 400


def test_add_user_without_body(client):
    r = client.post("/users")
    assert r.status_code == 400


def test_add_user_empty_name(client):
    r = client.post("/users", json={"name": "   "})
    assert r.status_code == 400


def test_ids_stay_unique_after_delete(client):
    client.delete("/users/1")
    client.post("/users", json={"name": "Test"})
    ids = [u["id"] for u in client.get("/users").get_json()]
    assert len(ids) == len(set(ids))


def test_update_user_without_body(client):
    r = client.put("/users/1")
    assert r.status_code == 400
