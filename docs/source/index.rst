.. codeseeker documentation master file, created by
   sphinx-quickstart on Tue Feb  1 01:36:19 2022.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Welcome to codeseeker's documentation!
======================================

.. toctree::
   :maxdepth: 2
   :hidden:

   Home <self>
   genindex
   modindex
   modules

.. code-block:: text

             .                 .
   ,-. ,-. ,-| ,-. ,-. ,-. ,-. | , ,-. ,-.
   |   | | | | |-' `-. |-' |-' |<  |-' |
   `-' `-' `-^ `-' `-' `-' `-' ' ` `-' '

``codeseeker`` is a CLI tool that allows you to search for source code across
GitHub repositories directly from your terminal.

Requirements
------------

- Python 3.12 or later.
- A GitHub personal access token with permission to search code.

Authentication
--------------

.. important::

   CodeSeeker uses the GitHub REST API to search code repositories.

A GitHub personal access token is required. Create a token in your GitHub
Developer Settings and expose it via the ``GITHUB_TOKEN`` environment variable
or inside a ``.env`` file in your working directory:

.. code-block:: ini

   GITHUB_TOKEN=your_github_token_here

Installation
------------

``codeseeker`` is available on `PyPi <https://pypi.org/project/codeseeker/>`_ (MIT license).
Using a virtual environment is recommended to keep dependencies isolated.

Using uv (recommended)
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   uv init --bare && uv add codeseeker

.. tip::

   Alternatively, install ``codeseeker`` as an isolated CLI tool (``uv tool install codeseeker``)
   or run ``codeseeker`` directly in an ephemeral environment
   (``uvx codeseeker [command] [arguments]``) without installing.

Using pip
~~~~~~~~~

- Create a virtual environment: ``python -m venv .venv``.
- Activate the virtual environment:

  - Linux/macOS: ``source .venv/bin/activate``.
  - Windows: ``.venv\Scripts\activate``.

- Then execute:

  .. code-block:: bash

     python -m pip install codeseeker

To upgrade the package to the latest version:

.. code-block:: bash

   python -m pip install codeseeker --upgrade

To delete the package:

.. code-block:: bash

   python -m pip uninstall codeseeker

Command Line Usage
------------------

The basic syntax for performing a search with `codeseeker` is:

.. code-block:: console

   codeseeker <keyword> [-r REPOSITORY] [-l LANGUAGE] [options]

Where:

* ``keyword`` is the required search term.
* ``-r REPOSITORY`` (optional) specifies a GitHub repository in the format ``owner/repo``.
* ``-l LANGUAGE`` (optional) specifies the programming language to filter by.

Parameters and Options
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Flag
     - Shorthand
     - Default
     - Description
   * - ``keyword``
     - ``(none)``
     - None
     - Keyword to search for in code files
   * - ``--repo``
     - ``-r``
     - ``AyudaEnPython/Soluciones``
     - Target GitHub repository (owner/repo)
   * - ``--lang``
     - ``-l``
     - ``python``
     - Target programming language
   * - ``--tag``
     - ``-t``
     - ``path``
     - Key used to extract file paths from search items
   * - ``--open``
     - ``-o``
     - False
     - Open matched file URLs in the default web browser
   * - ``--save``
     - ``-s``
     - False
     - Save matched file URLs to ``results.txt``
   * - ``--links``
     - ``-z``
     - False
     - Print matched GitHub file URLs to the terminal
   * - ``--get``
     - ``-g``
     - False
     - Download matched files into the ``results/`` directory


Example
-------

To search for a file that contains *"cube"* in a repository:

.. code-block:: console

   > python -m codeseeker cube
   1 file found

   repository/path/to/file.python

To open the file in a web browser:

.. code-block:: console

   > python -m codeseeker cube -o
   1 file found.

   repository/path/to/file.py

   Opening in a web browser...

To get the file:

.. code-block:: console

   > python -m codeseeker fibonacci --get
   soluciones/serie_fibonacci.py
   sololearn/python_core/code_project_72_Fibonacci.py
   soluciones/menu_ejercicios.py
   soluciones/menu_ejercicios_naive.py
   soluciones/fibonacci.py

   5 file(s) found(s).

   Downloading and creating file(s)...
   Done!

You can use also use it like this:

.. code-block:: console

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

.. code-block:: bash

   codeseeker -h

or:

.. code-block:: bash

   codeseeker --help

Contributing
------------

If you'd like to contribute, fork the repository, commit your changes to main
branch and send a pull request. Make sure you add yourself to authors.
