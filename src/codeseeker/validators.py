import requests

WILDCARDS: frozenset[str] = frozenset(r""".,:;/\`'"=*!?#$&+^|~<>(){}[]@""")


class CodeSeekerException(Exception):
    """Base exception class for all CodeSeeker application exceptions.

    This exception serves as the parent class for custom exceptions
    raised throughout the CodeSeeker application.

    Args:
        *args (object): Positional arguments passed to the base
            Exception class.

    Returns:
        None
    """


class ValidationException(CodeSeekerException):
    """Exception raised when an input or response validation fails.

    This exception is used when a value does not satisfy the
    validation requirements defined by CodeSeeker.

    Args:
        *args (object): Positional arguments passed to the base
            CodeSeekerException class.

    Returns:
        None
    """


class NoLinkFoundException(CodeSeekerException):
    """Exception raised when no valid search results are available.

    This exception indicates that an operation requiring search
    result links cannot proceed because the result collection is empty.

    Args:
        *args (object): Positional arguments passed to the base
            CodeSeekerException class.

    Returns:
        None
    """


def validate_response(response: requests.Response) -> None:
    """Validate an HTTP response status code.

    Checks whether the HTTP response indicates a successful request.
    Only HTTP status code 200 is considered valid.

    Args:
        response (requests.Response): HTTP response object returned
            by the Requests library.

    Returns:
        None

    Raises:
        ValidationException: If the response status code is not 200.
    """
    if response.status_code != 200:
        raise ValidationException(f"Error: {response.status_code}")


def validate_data_links(data: list[dict[str, str]]) -> None:
    """Validate that search results contain at least one item.

    Checks whether the provided collection of search results is empty.
    An empty collection prevents operations that require result links.

    Args:
        data (list[dict[str, str]]): List of dictionaries containing
            GitHub search results.

    Returns:
        None

    Raises:
        NoLinkFoundException: If the provided collection is empty.
    """
    if not data:
        raise NoLinkFoundException(
            "Can't open in a web browser (there are no results)."
        )


def validate_keyword(keyword: str) -> None:
    """Validate a GitHub code search keyword.

    Checks that the keyword is not empty, does not exceed the maximum
    allowed length, and does not contain unsupported wildcard characters.

    Args:
        keyword (str): Search keyword to validate.

    Returns:
        None

    Raises:
        ValidationException: If the keyword is empty.
        ValidationException: If the keyword exceeds 100 characters.
        ValidationException: If the keyword contains unsupported
            wildcard characters.
    """
    if not keyword:
        raise ValidationException("The keyword can't be empty.")
    if len(keyword) > 100:
        raise ValidationException("The keyword can't be longer than 100 characters.")
    if any(char in WILDCARDS for char in keyword):
        raise ValidationException("The keyword can't contain wildcards.")
