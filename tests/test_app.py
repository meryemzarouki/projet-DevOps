from app import app


def test_accueil():
    reponse = app.test_client().get("/")
    assert reponse.status_code == 200


def test_crud():
    client = app.test_client()

    reponse = client.post("/users", json={"name": "Wiam"})
    assert reponse.status_code == 201
    user_id = reponse.get_json()["id"]

    assert client.get(f"/users/{user_id}").get_json()["name"] == "Wiam"

    reponse = client.put(f"/users/{user_id}", json={"name": "Sara"})
    assert reponse.get_json()["name"] == "Sara"

    assert client.delete(f"/users/{user_id}").status_code == 200
    assert client.get(f"/users/{user_id}").status_code == 404
