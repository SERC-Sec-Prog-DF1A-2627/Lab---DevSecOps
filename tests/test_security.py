import pytest

import database
from conftest import login, post_form, ticket_count


def test_valid_login_establishes_session(client):
    response = login(client)
    assert response.status_code == 302
    assert response.headers["Location"] == "/tickets"
    assert client.get("/tickets").status_code == 200


def test_invalid_login_does_not_authenticate(client):
    response = login(client, password="wrong-for-fixture")
    assert response.status_code == 401
    assert "Invalid username or password." in response.get_data(as_text=True)
    private = client.get("/tickets")
    assert private.status_code == 302
    assert private.headers["Location"] == "/login"


@pytest.mark.parametrize("path", ["/tickets", "/tickets/1", "/tickets/new"])
def test_anonymous_private_request_redirects_to_login(client, path):
    response = client.get(path, follow_redirects=False)
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"


def test_owner_can_open_ticket(client):
    assert login(client).status_code == 302
    response = client.get("/tickets/1")
    assert response.status_code == 200
    assert "Laptop battery" in response.get_data(as_text=True)


def test_non_owner_is_denied(client):
    assert login(client).status_code == 302
    response = client.get("/tickets/3")
    assert response.status_code == 403
    assert "Laptop loan" not in response.get_data(as_text=True)


def test_bob_can_open_his_ticket(client):
    assert login(client, "bob").status_code == 302
    response = client.get("/tickets/3")
    assert response.status_code == 200
    assert "Laptop loan" in response.get_data(as_text=True)


def test_missing_ticket_returns_generic_404(client):
    assert login(client).status_code == 302
    response = client.get("/tickets/999")
    assert response.status_code == 404
    assert "Page not found." in response.get_data(as_text=True)


def test_listing_and_search_remain_owner_scoped(client):
    assert login(client).status_code == 302
    for url, query in [("/tickets", {}), ("/tickets", {"q": "Laptop"})]:
        response = client.get(url, query_string=query)
        assert response.status_code == 200
        html = response.get_data(as_text=True)
        assert "Laptop battery" in html
        assert "Laptop loan" not in html


@pytest.mark.parametrize("title", ["   ", "x" * 61])
def test_invalid_title_does_not_write(app, client, title):
    assert login(client).status_code == 302
    before = ticket_count(app)
    response = post_form(
        client, "/tickets/new", {"title": title, "description": "Valid details."}
    )
    assert response.status_code == 400
    assert "Enter a title" in response.get_data(as_text=True)
    assert ticket_count(app) == before


def test_invalid_description_does_not_write(app, client):
    assert login(client).status_code == 302
    before = ticket_count(app)
    response = post_form(
        client, "/tickets/new", {"title": "Valid title", "description": "x" * 501}
    )
    assert response.status_code == 400
    assert "Enter a title" in response.get_data(as_text=True)
    assert ticket_count(app) == before


def test_valid_submission_uses_session_owner_and_escapes_text(app, client):
    assert login(client).status_code == 302
    before = ticket_count(app)
    response = post_form(client, "/tickets/new", {
        "title": "  Spare adapter  ",
        "description": "Show <em>this text</em>.",
        "owner_id": "2",  # This extra form field has no authority over ownership.
    })
    assert response.status_code == 303
    assert response.headers["Location"] == "/tickets/4"
    assert ticket_count(app) == before + 1
    stored = database.get_ticket(app.config["DATABASE"], 4)
    assert stored["owner_id"] == 1
    assert stored["title"] == "Spare adapter"
    html = client.get("/tickets/4").get_data(as_text=True)
    assert "&lt;em&gt;this text&lt;/em&gt;" in html
    assert "<em>this text</em>" not in html


@pytest.mark.parametrize("token", [None, "invalid-demo-token"])
def test_ticket_creation_requires_valid_csrf(app, client, token):
    assert login(client).status_code == 302
    before = ticket_count(app)
    fields = {"title": "Valid title", "description": "Valid details."}
    if token is not None:
        fields["csrf_token"] = token
    response = client.post("/tickets/new", data=fields)
    assert response.status_code == 400
    assert "Form verification failed." in response.get_data(as_text=True)
    assert ticket_count(app) == before


def test_login_and_logout_require_csrf(client):
    assert client.post("/login").status_code == 400
    assert login(client).status_code == 302
    assert client.post("/logout").status_code == 400
    assert client.get("/tickets").status_code == 200


def test_logout_clears_session(client):
    assert login(client).status_code == 302
    response = post_form(client, "/logout", {}, token_page="/tickets")
    assert response.status_code == 302
    assert response.headers["Location"] == "/login"
    assert client.get("/tickets").headers["Location"] == "/login"


def test_internal_error_has_generic_response(client, monkeypatch):
    assert login(client).status_code == 302

    def simulated_failure(*_args):
        raise RuntimeError("SIMULATED_DB_MARKER")

    monkeypatch.setattr(database, "search_tickets", simulated_failure)
    response = client.get("/tickets")
    html = response.get_data(as_text=True)
    assert response.status_code == 500
    assert "Something went wrong." in html
    assert "SIMULATED_DB_MARKER" not in html
    assert "Traceback" not in html
