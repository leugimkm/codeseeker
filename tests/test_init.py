import codeseeker


def test_package_version():
    assert codeseeker.__version__ == "0.0.2"


def test_public_exports():
    expected = {
        "Client",
        "Query",
        "download_files",
        "open_urls",
        "print_links",
        "save_links_txt",
    }

    assert set(codeseeker.__all__) == expected


def test_exports_are_available():
    for name in codeseeker.__all__:
        assert hasattr(codeseeker, name)
