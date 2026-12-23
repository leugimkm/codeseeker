import logging
import webbrowser
from pathlib import Path
from typing import Any

from requests import RequestException

from .client import Client
from .validators import CodeSeekerException, NoLinkFoundException, validate_data_links

logger = logging.getLogger(__name__)


def _extract_paths(client: Client, data: list[dict[str, Any]]) -> list[str]:
    """Extract file paths from GitHub search results.

    Args:
        client (Client): GitHub client containing the query configuration.
        data (list[dict[str, Any]]): List of dictionaries returned by GitHub
            Code Search API.

    Returns:
        list[str]: List of file paths extracted from the search results.

    Raises:
        NoLinkFoundException: If the search results are empty.
    """
    validate_data_links(data)
    key = client.query.path_key
    return [item[key] for item in data if key in item]


def open_urls(client: Client, data: list[dict[str, Any]]) -> None:
    """Open GitHub search results in the default web browser.

    Each result is converted into a GitHub file URL using the repository,
    branch, and file path configured in the client.

    Args:
        client (Client): GitHub client containing the repository configuration.
        data (list[dict[str, Any]]): List of dictionaries returned by GitHub
            Code Search API.

    Returns:
        None

    Raises:
        NoLinkFoundException: Handled internally when no results are available.
    """
    try:
        paths = _extract_paths(client, data)
    except NoLinkFoundException as exc:
        logger.warning("%s", exc)
        return
    logger.info("Opening %d result(s) in a web browser...", len(paths))
    for path in paths:
        webbrowser.open_new_tab(client.query.build_blob_url(path))


def save_links_txt(
    client: Client, data: list[dict[str, Any]], output_file: Path = Path("results.txt")
) -> None:
    """Save GitHub search result URLs to a text file.

    Each file path is converted into a GitHub URL and written to the
    specified output file, with one URL per line.

    Args:
        client (Client): GitHub client containing the repository configuration.
        data (list[dict[str, Any]]): List of dictionaries returned by GitHub
            Code Search API.
        output_file (Path): Destination file where the URLs will be saved.
            Defaults to Path("results.txt").

    Returns:
        None

    Raises:
        NoLinkFoundException: Handled internally when no results are available.
        OSError: Handled internally if the output file cannot be written.
    """
    try:
        paths = _extract_paths(client, data)
    except NoLinkFoundException as exc:
        logger.warning("%s", exc)
        return
    logger.info("Saving results to %s...", output_file)
    try:
        lines = [f"{client.query.build_blob_url(path)}\n" for path in paths]
        output_file.write_text("".join(lines), encoding="utf-8")
    except OSError as exc:
        logger.error("Could not save %s: %s", output_file, exc)


def print_links(client: Client, data: list[dict[str, Any]]) -> None:
    """Print GitHub search result URLs to standard output.

    Args:
        client (Client): GitHub client containing the repository configuration.
        data (list[dict[str, Any]]): List of dictionaries returned by GitHub
            Code Search API.

    Returns:
        None

    Raises:
        NoLinkFoundException: Handled internally when no results are available.
    """
    try:
        paths = _extract_paths(client, data)
    except NoLinkFoundException as exc:
        logger.warning("%s", exc)
        return
    print("\nShowing results...")
    for path in paths:
        print(client.query.build_blob_url(path))


def download_files(
    client: Client, data: list[dict[str, Any]], output_dir: Path = Path("results")
) -> None:
    """Download GitHub search result files into a local directory.

    Files are retrieved using the GitHub raw content URL and saved using
    their original filenames. The destination directory is created
    automatically if it does not exist.

    Args:
        client (Client): GitHub client responsible for retrieving raw file
            contents and providing repository configuration.
        data (list[dict[str, Any]]): List of dictionaries returned by GitHub
            Code Search API.
        output_dir (Path): Directory where downloaded files will be stored.
            Defaults to Path("results").

    Returns:
        None

    Raises:
        NoLinkFoundException: Handled internally when no results are available.
        CodeSeekerException: Handled internally when an unsafe output path
            is detected.
        RequestException: Handled internally when an HTTP request fails.
        OSError: Handled internally when the output directory or a file
            cannot be created or written.
    """
    try:
        paths = _extract_paths(client, data)
    except NoLinkFoundException as exc:
        logger.warning("%s", exc)
        return
    logger.info("Downloading %d file(s) into '%s'...", len(paths), output_dir)
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        base_resolved = output_dir.resolve()
        for path in paths:
            safe_name = Path(path).name
            target = (output_dir / safe_name).resolve()
            if base_resolved not in target.parents:
                raise CodeSeekerException(f"Unsafe output path skipped: {path}")
            content = client.fetch_raw_content(path)
            target.write_text(content, encoding="utf-8")
        logger.info("Done!")
    except (CodeSeekerException, RequestException, OSError) as exc:
        logger.error("%s", exc)
