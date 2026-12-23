import logging
import os
from dataclasses import dataclass
from typing import Any
from urllib.parse import quote

import requests

from .validators import ValidationException, validate_keyword, validate_response

logger = logging.getLogger(__name__)

REPO = "AyudaEnPython/Soluciones"
LANG = "python"
TIMEOUT = 10


@dataclass
class Query:
    """Store configuration and URL builders for GitHub operations.

    This class centralizes repository settings and the base URLs used
    to search code, view files in the GitHub web interface, and retrieve
    raw file contents.

    Attributes:
        repo (str): GitHub repository in ``owner/repository`` format.
        lang (str): Programming language used to filter search results.
        branch: Git branch used to construct file URLs.
        path_key (str): Dictionary key containing the file path in search results.
        api_base (str): Base URL for the GitHub Code Search API.
        web_base (str): Base URL for GitHub repository web pages.
        raw_base (str): Base URL for raw GitHub file contents.
    """

    repo: str = REPO
    lang: str = LANG
    branch: str = "main"
    path_key: str = "path"
    api_base: str = "https://api.github.com/search/code"
    web_base: str = "https://github.com"
    raw_base: str = "https://raw.githubusercontent.com"

    def build_search_url(self, keyword: str) -> str:
        """Build a GitHub Code Search API URL.

        Construct a search query using the provided keyword and the
        configured repository and programming language. The resulting
        query is URL-encoded to ensure that special characters are
        transmitted correctly.

        Args:
            keyword (str): Text or expression to search for in source files.

        Returns:
            A fully qualified GitHub Code Search API URL containing
            the encoded search query.
        """
        q = f"{keyword} in:file language:{self.lang} repo:{self.repo}"
        return f"{self.api_base}?q={quote(q, safe=':+/')}"

    def build_blob_url(self, file_path: str) -> str:
        """Build a GitHub web URL for viewing a repository file.

        Construct a URL pointing to the specified file in the configured
        repository and branch.

        Args:
            file_path (str): Repository-relative path of the file.

        Returns:
            The GitHub web URL pointing to the file's source code.
        """
        clean_path = file_path.lstrip("/")
        return f"{self.web_base}/{self.repo}/blob/{self.branch}/{clean_path}"

    def build_raw_url(self, file_path: str) -> str:
        """Build a raw GitHub URL for downloading a repository file.

        Construct a URL that provides the raw contents of the specified
        file instead of its GitHub web interface.

        Args:
            file_path (str): Repository-relative path of the file.

        Returns:
            The raw GitHub URL pointing to the file's contents.
        """
        clean_path = file_path.lstrip("/")
        return f"{self.raw_base}/{self.repo}/{self.branch}/{clean_path}"


class Client:
    """Provide authenticated access to GitHub Code Search and file contents.

    The client uses GitHub's REST API to search for source code files
    and retrieve their raw contents. Authentication is performed using
    a GitHub Personal Access Token supplied explicitly or through the
    ``GITHUB_TOKEN`` environment variable.

    Attributes:
        token: GitHub Personal Access Token used for authentication.
        query: Query configuration containing repository and URL settings.
        timeout: Maximum duration, in seconds, allowed for HTTP requests.

    Example:
        Create a client using an environment variable:

            client = Client()

        Create a client using an explicit token:

            client = Client(token="github_pat_...")
    """

    def __init__(
        self,
        token: str | None = None,
        query: Query | None = None,
        timeout: int = TIMEOUT,
    ) -> None:
        """Initialize an authenticated GitHub API client.

        Args:
            token (str | None): GitHub Personal Access Token. When omitted or
                empty, the client attempts to retrieve it from ``GITHUB_TOKEN``.
            query (Query | None): Optional query configuration. A default
                ``Query`` instance is created when omitted.
            timeout (int): Maximum HTTP request duration in seconds.
                Defaults to ``TIMEOUT``.

        Raises:
            ValueError: Raised when a request requires authentication
                but no GitHub token is configured.
        """
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.query = query or Query()
        self.timeout = timeout

    @property
    def headers(self) -> dict[str, str]:
        """Return HTTP headers required for authenticated GitHub requests.

        The headers include the bearer token, the expected GitHub REST
        API media type, and the API version.

        Returns:
            A dictionary containing the HTTP authentication and
            content negotiation headers.

        Raises:
            ValueError: If no GitHub Personal Access Token is configured.
        """
        if not self.token:
            raise ValueError(
                "GitHub token is required. Set the GITHUB_TOKEN environment variable."
            )
        return {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }

    def search(
        self,
        keyword: str,
        repo: str | None = None,
        lang: str | None = None,
        items_key: str = "items",
    ) -> list[dict[str, Any]] | None:
        """Search for source code files matching a keyword on GitHub.

        Execute an authenticated request against the GitHub Code Search
        API using the configured repository and programming language.
        Optional repository and language arguments override the current
        query configuration.

        Args:
            keyword (str | None): Search expression to find in source code files.
            repo (str | None): Optional GitHub repository in ``owner/repository``
                format. Overrides the configured repository.
            lang (str | None): Optional programming language filter. Overrides the
                configured language.
            items_key (str): Response dictionary key containing the search
                results. Defaults to ``items``.

        Returns:
            A list of dictionaries representing matching code files.
            Returns ``None`` if the keyword is invalid, the request fails,
            authentication is unsuccessful, or the response does not
            contain a valid results list.

        Raises:
            This method handles ``ValueError``, ``ValidationException``,
            and ``requests.RequestException`` internally and returns
            ``None`` instead of propagating them.

        Note:
            Search results are subject to GitHub Code Search API limits
            and authentication requirements.
        """
        if repo is not None:
            self.query.repo = repo
        if lang is not None:
            self.query.lang = lang
        try:
            validate_keyword(keyword)
            url = self.query.build_search_url(keyword)
            logger.debug("Requesting GitHub search URL: %s", url)
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            validate_response(response)
            payload = response.json()
            items = payload.get(items_key)
            if not isinstance(items, list):
                raise ValidationException(
                    f"Missing or invalid '{items_key}' in response."
                )
            return items
        except (ValueError, ValidationException, requests.RequestException) as exc:
            logger.error("%s", exc)
            return None

    def fetch_raw_content(self, file_path: str) -> str:
        """Retrieve the raw contents of a file from GitHub.

        Send an authenticated HTTP request to the raw GitHub URL
        associated with the specified repository-relative file path.

        Args:
            file_path (str): Repository-relative path of the file to retrieve.

        Returns:
            The complete raw file contents as a string.

        Raises:
            ValueError: If no GitHub Personal Access Token is configured.
            ValidationException: If the HTTP response has an unsuccessful
                status code.
            requests.RequestException: If the HTTP request encounters
                a connection, timeout, or other transport error.

        Note:
            The returned content is decoded by the Requests library
            according to the response encoding.
        """
        url = self.query.build_raw_url(file_path)
        logger.debug("Fetching raw file from: %s", url)
        response = requests.get(url, headers=self.headers, timeout=self.timeout)
        validate_response(response)
        return response.text
