import logging

from codeseeker.utils import setup_logging


def test_setup_logging_default_level():
    setup_logging()
    assert logging.getLogger().level == logging.INFO


def test_setup_logging_custom_level():
    setup_logging(logging.DEBUG)
    assert logging.getLogger().level == logging.DEBUG


def test_setup_logging_format():
    setup_logging()
    assert logging.getLogger().handlers
