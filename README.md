# CodeSeeker

Search source code across GitHub repositories directly from your terminal.

![GitHub](https://img.shields.io/github/license/leugimkm/codeseeker)
[![Contributor Covenant](https://img.shields.io/badge/Contributor%20Covenant-2.0-4baaaa.svg)](./code_of_conduct.md)
![GitHub languages](https://img.shields.io/github/languages/top/leugimkm/codeseeker)
![GitHub repo size](https://img.shields.io/github/repo-size/leugimkm/codeseeker)
![Github last-commit](https://img.shields.io/github/last-commit/leugimkm/codeseeker)
![maintenance](https://img.shields.io/maintenance/yes/2026)
![GitHub release (latest by date)](https://img.shields.io/github/v/release/leugimkm/codeseeker)
![PyPI - Format](https://img.shields.io/pypi/format/codeseeker)
[![Downloads](https://pepy.tech/badge/codeseeker)](https://pepy.tech/project/codeseeker)

              .                 .
    ,-. ,-. ,-| ,-. ,-. ,-. ,-. | , ,-. ,-.
    |   | | | | |-' `-. |-' |-' |<  |-' |
    `-' `-' `-^ `-' `-' `-' `-' ' ` `-' '

`codeseeker` is a CLI tool that allows you to search for source code across
GitHub repositories.

## Requirements

- Python 3.12 or later.
- A GitHub personal access token with permission to search code.

## Authentication

> [!IMPORTANT]
> CodeSeeker uses the GitHub REST API to search code repositories.

A GitHub personal access token is required. Create a token in your GitHub
Developer Settings and expose it via the `GITHUB_TOKEN` environment variable
or inside a `.env` file in your working directory:

```env
GITHUB_TOKEN=your_github_token_here
```

## Installation

`codeseeker` is available on [PyPi](https://pypi.org/project/codeseeker/) (MIT license).
Using a virtual environment is recommended to keep dependencies isolated.

### Using uv (recommended)

```bash
uv init --bare && uv add codeseeker
```

> [!TIP]
> Alternatively, install `codeseeker` as an isolated CLI tool (`uv tool install codeseeker`)
> or run `codeseeker` directly in an ephemeral environment
> (`uvx codeseeker [command] [arguments]`) without installing.

### Using pip

- Create a virtual environment: `python -m venv .venv`.
- Activate the virtual environment:
  - Linux/macOS: `source .venv/bin/activate`.
  - Windows: `.venv\Scripts\activate`.
- Then execute:

  ```bash
  python -m pip install codeseeker
  ```

## Command Line Usage

The basic syntax for performing a search with `codeseeker` is:

```sh
codeseeker <keyword> [-r REPOSITORY] [-l LANGUAGE] [options]
```

Where:

- `<keyword>` is the required search term.
- `-r REPOSITORY` (optional) specifies a GitHub repository in the format `owner/repo`.
- `-l LANGUAGE` (optional) specifies the programming language to filter by.

### Parameters and Options

| Flag      | Shorthand | Default                  | Description                                          |
| --------- | --------- | ------------------------ | ---------------------------------------------------- |
| `keyword` | `(none)`  | None                     | Keyword to search for in code files                  |
| `--repo`  | `-r`      | AyudaEnPython/Soluciones | Target GitHub repository (owner/repo)                |
| `--lang`  | `-l`      | python                   | Target programming language                          |
| `--tag`   | `-t`      | path                     | Key used to extract file paths from search items     |
| `--open`  | `-o`      | False                    | Open matched file URLs in the default web browser    |
| `--save`  | `-s`      | False                    | Save matched file URLs to `results.txt`              |
| `--links` | `-z`      | False                    | Print matched GitHub file URLs to the terminal       |
| `--get`   | `-g`      | False                    | Download matched files into the `results/` directory |

## Example

To search for a file that contains _"cube"_ in a repository:

    > python -m codeseeker cube
    1 file found.

    repository/path/to/file.py

To open the file in a web browser

    > python -m codeseeker cube -o
    1 file found.

    repository/path/to/file.py

    Opening in a web browser...

To get the file:

    > python -m codeseeker fibonacci --get
    soluciones/serie_fibonacci.py
    sololearn/python_core/code_project_72_Fibonacci.py
    soluciones/menu_ejercicios.py
    soluciones/menu_ejercicios_naive.py
    soluciones/fibonacci.py

    5 file(s) found(s).

    Downloading and creating file(s)...
    Done!

You can also use it like this:

    > codeseeker calendar -r python/cpython
    Lib/test/test_calendar.py
    Lib/calendar.py
    Lib/test/test_strftime.py
    Lib/_strptime.py
    Lib/zoneinfo/_zoneinfo.py
    Tools/scripts/mailerdaemon.py
    Lib/datetime.py
    Lib/email/_parseaddr.py
    Lib/test/test_imaplib.py
    Lib/imaplib.py
    Lib/mailbox.py
    Lib/http/server.py
    Lib/ssl.py
    Lib/http/cookiejar.py
    Lib/test/datetimetester.py

    15 file(s) found(s).

Help command:

```bash
codeseeker -h
```

or:

```bash
codeseeker --help
```

## Contributing

If you'd like to contribute, fork the repository, commit your changes to main branch
and send a pull request. Make sure you add yourself to authors.
