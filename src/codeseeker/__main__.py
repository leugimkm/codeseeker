import logging
import textwrap
from argparse import ArgumentParser, Namespace

from dotenv import load_dotenv

from .actions import download_files, open_urls, print_links, save_links_txt
from .client import Client, Query
from .utils import setup_logging

logger = logging.getLogger(__name__)
_DESCRIPTION = textwrap.dedent(
    """\
    CodeSeeker
    ----------

        A CLI tool that allows you to search for source code across GitHub
        repositories.

        Usage example:
            > python -m codeseeker cube
            1 file(s) found(s).

            repository/path/to/file.py

            > python -m codeseeker cube -o
            1 file(s) found(s).

            repository/path/to/file.py

            Opening in a web browser...

        For more information, see:
        https://leugimkm.github.io/codeseeker/
    """
)
_ACTIONS: tuple[tuple[str, str, str, str], ...] = (
    ("-o", "--open", "store_true", "Open the results in a web browser"),
    ("-t", "--tag", "store", "Tag to be used to open the results."),
    ("-s", "--save", "store_true", "Save the results in a text file."),
    ("-r", "--repo", "store", "Sets the repository to search."),
    ("-l", "--lang", "store", "Sets the language to search."),
    ("-z", "--links", "store_true", "Show the links of the results."),
    ("-g", "--get", "store_true", "Download the file(s) of the result(s)."),
)


def show(data: list[dict[str, str]], path_key: str = "path") -> None:
    """Display matched file paths and the total number of results.

    Each file path is retrieved using the specified dictionary key.
    The total number of matched files is printed after the paths.

    Args:
        data (list[dict[str, str]]): List of dictionaries containing
            GitHub search results.
        path_key (str): Dictionary key used to retrieve each file path.
            Defaults to "path".

    Returns:
        None

    Raises:
        KeyError: If an item does not contain the specified path_key.
    """
    for item in data:
        print(item[path_key])
    print(f"\n{len(data)} file(s) found(s).")


def parse_args(argv: list[str] | None = None) -> Namespace:
    """Parse command-line arguments.

    Creates an argument parser and registers the keyword positional
    argument along with all supported optional arguments.

    Args:
        argv (list[str] | None): List of command-line arguments to parse.
            If None, arguments are read from sys.argv.

    Returns:
        Namespace: Namespace containing the parsed command-line arguments.

    Raises:
        SystemExit: If the supplied arguments are invalid or the help
            option is requested.
    """
    parser = ArgumentParser(prog="codeseeker", description=_DESCRIPTION, epilog="")
    parser.add_argument("keyword", help="Keyword to be searched.")
    for short, long, action, help in _ACTIONS:
        parser.add_argument(short, long, action=action, help=help)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    """Execute the CodeSeeker command-line application.

    Loads environment variables, configures logging, parses command-line
    arguments, initializes the GitHub client, and executes the requested
    operations on the search results.

    Supported operations include opening GitHub URLs in a browser,
    saving result URLs to a text file, displaying result links, and
    downloading matched files.

    Args:
        argv (list[str] | None): Optional list of command-line arguments.
            If None, arguments are read from sys.argv.

    Returns:
        None

    Raises:
        SystemExit: If command-line argument parsing fails.
        ValueError: If client configuration or search validation raises
            an uncaught ValueError.
        Exception: Other exceptions propagated by the underlying
            operations.
    """
    load_dotenv()
    setup_logging()
    args = parse_args(argv)
    query = Query(
        repo=args.repo or Query.repo,
        lang=args.lang or Query.lang,
        path_key=args.tag or Query.path_key,
    )
    client = Client(query=query)
    data = client.search(args.keyword)
    if data is None:
        logger.warning("No results found.")
        return
    show(data, path_key=client.query.path_key)
    if args.open:
        open_urls(client, data)
    if args.save:
        save_links_txt(client, data)
    if args.links:
        print_links(client, data)
    if args.get:
        download_files(client, data)


if __name__ == "__main__":
    main()
