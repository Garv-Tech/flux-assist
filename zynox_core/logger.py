from datetime import datetime
from zynox_core.storage import (
    data_path
)

LOG_FILE = data_path(
    "errors.log"
)


def log_error(error):

    """
    Saves errors into log file.
    """

    try:

        with open(
            LOG_FILE,
            "a",
            encoding="utf-8"
        ) as file:

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            file.write(
                f"[{timestamp}] {str(error)}\n"
            )

    except:
        pass