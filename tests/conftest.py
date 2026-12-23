from typing import Any

import pytest

from codeseeker.client import Client, Query


@pytest.fixture
def query() -> Query:
    """Provide a default GitHub search query configuration."""
    return Query()


@pytest.fixture
def client() -> Client:
    """Provide a GitHub client with a test token."""
    return Client(token="test-token")


@pytest.fixture
def search_data() -> list[dict[str, Any]]:
    """Provide representative GitHub code search results."""
    return [
        {
            "name": "example.py",
            "path": "src/example.py",
            "sha": "abc123",
            "html_url": "https://github.com/user/repo/blob/main/src/example.py",
            "repository": {
                "full_name": "user/repo",
                "html_url": "https://github.com/user/repo",
            },
        },
        {
            "name": "utils.py",
            "path": "src/utils.py",
            "sha": "def456",
            "html_url": "https://github.com/user/repo/blob/main/src/utils.py",
            "repository": {
                "full_name": "user/repo",
                "html_url": "https://github.com/user/repo",
            },
        },
    ]
