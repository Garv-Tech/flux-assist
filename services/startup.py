import os
import sys

from zynox_core.logger import (
    log_error
)


# =========================================================
# STARTUP FOLDER
# =========================================================

STARTUP_FOLDER = os.path.join(

    os.getenv("APPDATA"),

    "Microsoft",

    "Windows",

    "Start Menu",

    "Programs",

    "Startup"
)


# =========================================================
# CREATE STARTUP BAT
# =========================================================

def create_startup_service(

    filename,

    argument
):

    try:

        exe_path = sys.executable

        bat_path = os.path.join(

            STARTUP_FOLDER,

            filename
        )

        content = (

            "@echo off\n"

            f'start "" '
            f'"{exe_path}" '
            f'{argument}\n'
        )

        with open(

            bat_path,

            "w",

            encoding="utf-8"
        ) as file:

            file.write(content)

    except Exception as e:

        log_error(e)


# =========================================================
# SETUP STARTUP
# =========================================================

def setup_startup_services():

    try:

        create_startup_service(

            "FluxTrackingService.bat",

            "--tracking-service"
        )

        create_startup_service(

            "FluxReminderService.bat",

            "--reminder-service"
        )

    except Exception as e:

        log_error(e)