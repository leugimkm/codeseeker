from unittest.mock import Mock, patch

import pytest
import requests

from codeseeker.client import Client, Query
from codeseeker.validators import ValidationException


def test_query_defaults(query):
    assert query.repo == "AyudaEnPython/Soluciones"
    assert query.lang == "python"
    assert query.branch == "main"
    assert query.path_key == "path"


def test_build_search_url(query):
    url = query.build_search_url("fibonacci")
    assert "fibonacci" in url
    assert "language:python" in url
    assert "repo:AyudaEnPython/Soluciones" in url


def test_build_blob_url(query):
    assert query.build_blob_url("src/example.py") == (
        "https://github.com/AyudaEnPython/Soluciones/blob/main/src/example.py"
    )


def test_build_blob_url_strips_leading_slash(query):
    assert query.build_blob_url("/src/example.py").endswith("/src/example.py")


def test_build_raw_url(query):
    assert query.build_raw_url("src/example.py") == (
        "https://raw.githubusercontent.com/AyudaEnPython/Soluciones/main/src/example.py"
    )


def test_client_uses_explicit_token():
    client = Client(token="explicit-token")
    assert client.token == "explicit-token"


def test_client_uses_environment_token(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", "environment-token")
    client = Client()
    assert client.token == "environment-token"


def test_explicit_token_has_priority(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", "environment-token")
    client = Client(token="explicit-token")
    assert client.token == "explicit-token"


def test_missing_token_raises_error(monkeypatch):
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    client = Client()
    with pytest.raises(ValueError, match="GitHub token is required"):
        _ = client.headers


def test_headers(client):
    headers = client.headers
    assert headers["Authorization"] == "Bearer test-token"
    assert headers["Accept"] == "application/vnd.github+json"
    assert headers["X-GitHub-Api-Version"] == "2022-11-28"


def test_custom_timeout():
    client = Client(token="token", timeout=30)
    assert client.timeout == 30


def test_custom_query():
    query = Query(repo="owner/repo", lang="rust")
    client = Client(token="token", query=query)
    assert client.query.repo == "owner/repo"
    assert client.query.lang == "rust"


@patch("codeseeker.client.requests.get")
def test_search_success(mock_get, client):
    response = Mock()
    response.status_code = 200
    response.json.return_value = {"items": [{"path": "example.py"}]}
    mock_get.return_value = response
    result = client.search("example")
    assert result == [{"path": "example.py"}]
    mock_get.assert_called_once()


@patch("codeseeker.client.requests.get")
def test_search_with_repository_and_language(mock_get, client):
    response = Mock()
    response.status_code = 200
    response.json.return_value = {"items": []}
    mock_get.return_value = response
    client.search("example", repo="owner/repo", lang="rust")
    assert client.query.repo == "owner/repo"
    assert client.query.lang == "rust"


@patch("codeseeker.client.requests.get")
def test_search_invalid_keyword(mock_get, client):
    result = client.search("")
    assert result is None
    mock_get.assert_not_called()


@patch("codeseeker.client.requests.get")
def test_search_invalid_response(mock_get, client):
    response = Mock()
    response.status_code = 401
    mock_get.return_value = response
    assert client.search("example") is None


@patch("codeseeker.client.requests.get")
def test_search_invalid_payload(mock_get, client):
    response = Mock()
    response.status_code = 200
    response.json.return_value = {"invalid": []}
    mock_get.return_value = response
    assert client.search("example") is None


@patch("codeseeker.client.requests.get")
def test_search_custom_items_key(mock_get, client):
    response = Mock()
    response.status_code = 200
    response.json.return_value = {"results": [{"path": "example.py"}]}
    mock_get.return_value = response
    assert client.search("example", items_key="results") == [{"path": "example.py"}]


@patch("codeseeker.client.requests.get")
def test_search_request_exception(mock_get, client):
    mock_get.side_effect = requests.RequestException("Network error")
    assert client.search("example") is None


@patch("codeseeker.client.requests.get")
def test_fetch_raw_content(mock_get, client):
    response = Mock()
    response.status_code = 200
    response.text = "print('hello')"
    mock_get.return_value = response
    result = client.fetch_raw_content("example.py")
    assert result == "print('hello')"


@patch("codeseeker.client.requests.get")
def test_fetch_raw_content_http_error(mock_get, client):
    response = Mock()
    response.status_code = 404
    mock_get.return_value = response
    with pytest.raises(ValidationException):
        client.fetch_raw_content("missing.py")
