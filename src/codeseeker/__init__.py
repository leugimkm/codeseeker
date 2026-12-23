from .actions import download_files, open_urls, print_links, save_links_txt
from .client import Client, Query

__all__ = [
    "Client",
    "Query",
    "download_files",
    "open_urls",
    "print_links",
    "save_links_txt",
]

__version__ = "0.0.2"
