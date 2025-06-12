"""
Contains the logger setup for the BeeSafe application.
"""
import logging

def setup_logger(name="BeeSafeLogger", log_file="data/logs/beesafe.log"):
    """
    Sets up a logger for the BeeSafe application.
    Args:
        name (str): Name of the logger.
        log_file (str): Path to the log file.
    Returns:
        logging.Logger: Configured logger instance.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        console = logging.StreamHandler()
        console.setLevel(logging.INFO)

        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        console.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        logger.addHandler(console)
        logger.addHandler(file_handler)

    return logger
