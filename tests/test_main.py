from unittest.mock import patch

from codeseeker import Query
from codeseeker.__main__ import main, parse_args, show


def test_parse_args():
    args = parse_args(["fibonacci"])
    assert args.keyword == "fibonacci"
    assert args.open is False
    assert args.save is False
    assert args.links is False
    assert args.get is False


def test_parse_args_all_options():
    args = parse_args(
        [
            "fibonacci",
            "-o",
            "-s",
            "-z",
            "-g",
            "-r",
            "owner/repo",
            "-l",
            "rust",
            "-t",
            "name",
        ]
    )
    assert args.keyword == "fibonacci"
    assert args.open is True
    assert args.save is True
    assert args.links is True
    assert args.get is True
    assert args.repo == "owner/repo"
    assert args.lang == "rust"
    assert args.tag == "name"


@patch("builtins.print")
def test_show(mock_print, search_data):
    show(search_data)
    assert mock_print.call_count == 3


@patch("codeseeker.__main__.download_files")
@patch("codeseeker.__main__.print_links")
@patch("codeseeker.__main__.save_links_txt")
@patch("codeseeker.__main__.open_urls")
@patch("codeseeker.__main__.Client")
@patch("codeseeker.__main__.setup_logging")
@patch("codeseeker.__main__.load_dotenv")
def test_main_executes_requested_actions(
    mock_dotenv,
    mock_logging,
    mock_client,
    mock_open,
    mock_save,
    mock_links,
    mock_download,
):
    instance = mock_client.return_value
    instance.query = Query()
    instance.search.return_value = [{"path": "example.py"}]
    main(["example", "-o", "-s", "-z", "-g"])
    instance.search.assert_called_once_with("example")
    mock_open.assert_called_once()
    mock_save.assert_called_once()
    mock_links.assert_called_once()
    mock_download.assert_called_once()


@patch("codeseeker.__main__.Client")
@patch("codeseeker.__main__.setup_logging")
@patch("codeseeker.__main__.load_dotenv")
def test_main_without_results(mock_dotenv, mock_logging, mock_client):
    mock_client.return_value.search.return_value = None
    main(["example"])
