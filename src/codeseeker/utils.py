import logging


def setup_logging(level: int = logging.INFO) -> None:
    """Configure the root logger for the CodeSeeker CLI application.

    Initializes the root logging configuration using the specified
    logging level and a standardized message format.

    Args:
        level (int): Logging level that determines which messages
            are displayed. Accepts standard logging levels such as
            logging.DEBUG, logging.INFO, logging.WARNING,
            logging.ERROR, and logging.CRITICAL.
            Defaults to logging.INFO.

    Returns:
        None

    Raises:
        ValueError: If the logging configuration contains an invalid
            logging level.
    """
    logging.basicConfig(
        level=level,
        format="%(levelname)s | %(name)s | %(message)s",
        force=True,
    )
