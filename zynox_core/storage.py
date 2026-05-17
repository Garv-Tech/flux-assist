import os


# =========================================================
# APP DATA DIRECTORY
# =========================================================

APP_NAME = "Flux Assist"

APP_DATA_DIR = os.path.join(

    os.getenv("LOCALAPPDATA"),

    APP_NAME
)


# =========================================================
# CREATE DIRECTORY
# =========================================================

os.makedirs(

    APP_DATA_DIR,

    exist_ok=True
)


# =========================================================
# GET DATA PATH
# =========================================================

def data_path(filename):

    return os.path.join(

        APP_DATA_DIR,

        filename
    )