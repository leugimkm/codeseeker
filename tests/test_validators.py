from unittest.mock import Mock

import pytest

from codeseeker.validators import (
    WILDCARDS,
    CodeSeekerException,
    NoLinkFoundException,
    ValidationException,
    validate_data_links,
    validate_keyword,
    validate_response,
)


def test_wildcards_is_frozenset():
    assert isinstance(WILDCARDS, frozenset)


@pytest.mark.parametrize("keyword", ["cube", "fibonacci", "hello world"])
def test_valid_keyword(keyword):
    validate_keyword(keyword)


@pytest.mark.parametrize("keyword", ["", "a" * 101])
def test_invalid_keyword_length(keyword):
    with pytest.raises(ValidationException):
        validate_keyword(keyword)


@pytest.mark.parametrize("wildcard", list(WILDCARDS))
def test_invalid_keyword_wildcards(wildcard):
    with pytest.raises(ValidationException):
        validate_keyword(f"test{wildcard}")


def test_keyword_maximum_length():
    validate_keyword("a" * 100)


def test_validate_response_success():
    response = Mock()
    response.status_code = 200
    validate_response(response)


@pytest.mark.parametrize("status_code", [201, 400, 401, 403, 404, 500])
def test_validate_response_failure(status_code):
    response = Mock()
    response.status_code = status_code
    with pytest.raises(ValidationException, match=f"Error: {status_code}"):
        validate_response(response)


def test_validate_data_links_success(search_data):
    validate_data_links(search_data)


def test_validate_data_links_empty():
    with pytest.raises(NoLinkFoundException):
        validate_data_links([])


def test_exception_inheritance():
    assert issubclass(ValidationException, CodeSeekerException)
    assert issubclass(NoLinkFoundException, CodeSeekerException)
