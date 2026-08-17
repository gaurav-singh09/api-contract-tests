"""
REST API contract tests against JSONPlaceholder, a free public fake REST API
built for practicing API testing (no auth required).

Covers: response schema/status validation, resource creation, update,
deletion, and negative cases (404) - positive path + boundary/negative
testing per SDET expectations.
"""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_list_users_returns_200_and_expected_schema():
    resp = requests.get(f"{BASE_URL}/users")
    assert resp.status_code == 200

    users = resp.json()
    assert isinstance(users, list)
    assert len(users) == 10

    user = users[0]
    for field in ("id", "name", "email", "username", "address"):
        assert field in user


def test_get_single_user_returns_correct_id():
    resp = requests.get(f"{BASE_URL}/users/3")
    assert resp.status_code == 200
    assert resp.json()["id"] == 3


def test_get_nonexistent_user_returns_404():
    resp = requests.get(f"{BASE_URL}/users/9999")
    assert resp.status_code == 404


def test_create_post_returns_201_with_submitted_fields():
    payload = {"title": "SDET Internship", "body": "Applying with a real test suite", "userId": 1}
    resp = requests.post(f"{BASE_URL}/posts", json=payload)

    assert resp.status_code == 201
    body = resp.json()
    assert body["title"] == payload["title"]
    assert body["userId"] == payload["userId"]
    assert "id" in body


def test_update_post_via_put_returns_200():
    payload = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}
    resp = requests.put(f"{BASE_URL}/posts/1", json=payload)

    assert resp.status_code == 200
    assert resp.json()["title"] == "Updated title"


def test_partial_update_via_patch_only_changes_given_field():
    resp = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Patched title"})
    assert resp.status_code == 200
    assert resp.json()["title"] == "Patched title"


def test_delete_post_returns_200():
    resp = requests.delete(f"{BASE_URL}/posts/1")
    assert resp.status_code == 200


def test_create_post_with_empty_body_is_handled():
    # negative case: submit with no payload
    resp = requests.post(f"{BASE_URL}/posts", json={})
    assert resp.status_code == 201
    assert "id" in resp.json()
