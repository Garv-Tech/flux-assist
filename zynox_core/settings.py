import json
import os

from zynox_core.logger import (
    log_error
)
from zynox_core.storage import (
    data_path
)

# =========================================================
# SETTINGS FILE
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

SETTINGS_FILE = data_path(
    "settings.json"
)


# =========================================================
# DEFAULT SETTINGS
# =========================================================

DEFAULT_SETTINGS = {

    "narration": True
}


# =========================================================
# LOAD SETTINGS
# =========================================================

def load_settings():

    try:

        if not os.path.exists(
            SETTINGS_FILE
        ):

            save_settings(
                DEFAULT_SETTINGS
            )

            return DEFAULT_SETTINGS

        with open(

            SETTINGS_FILE,

            "r",

            encoding="utf-8"
        ) as file:

            return json.load(file)

    except Exception as e:

        log_error(e)

        return DEFAULT_SETTINGS


# =========================================================
# SAVE SETTINGS
# =========================================================

def save_settings(settings):

    try:

        with open(

            SETTINGS_FILE,

            "w",

            encoding="utf-8"
        ) as file:

            json.dump(

                settings,

                file,

                indent=4
            )

    except Exception as e:

        log_error(e)


# =========================================================
# GET SETTING
# =========================================================

def get_setting(key):

    try:

        settings = load_settings()

        return settings.get(
            key,
            DEFAULT_SETTINGS.get(key)
        )

    except Exception as e:

        log_error(e)

        return None


# =========================================================
# SET SETTING
# =========================================================

def set_setting(key, value):

    try:

        settings = load_settings()

        settings[key] = value

        save_settings(settings)

    except Exception as e:

        log_error(e)