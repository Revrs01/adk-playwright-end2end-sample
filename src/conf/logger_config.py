import logging
import os
from datetime import datetime
from logging import Logger
from typing import Optional

APP_START_TIMESTAMP = datetime.now().strftime('%Y%m%d_%H%M%S')


class LoggerConfig:
    __logger: Logger
    log_dir: str
    log_filename: str

    def __init__(self,
                 logger_name: str,
                 log_dir: Optional[str] = os.path.join(os.path.abspath(".."), "logs"),
                 log_filename: Optional[str] = f"{os.getenv("APP_NAME")}_{APP_START_TIMESTAMP}.log",
                 log_mode: str = "a"
                 ) -> None:
        assert logger_name is not None and logger_name != ""

        self.__logger = logging.getLogger(logger_name)
        self.__setup_logger(log_dir, log_filename, log_mode)

    def __setup_logger(self, log_dir: str, log_filename: str, log_mode: str) -> None:
        os.makedirs(log_dir, exist_ok=True)
        log_filename = os.path.join(log_dir, log_filename)

        file_handler = logging.FileHandler(log_filename, mode=log_mode, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
        file_handler.setFormatter(formatter)

        self.__logger.setLevel(logging.DEBUG)
        self.__logger.addHandler(file_handler)

    def get_logger(self):
        return self.__logger
