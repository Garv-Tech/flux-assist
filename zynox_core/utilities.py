import os
import shutil
import ctypes
import subprocess

from zynox_core.logger import log_error


# ---------------- CLEAR TEMP FILES ----------------

def clear_temp():

    """
    Cleans Windows temporary files.
    """

    temp_path = os.environ.get("TEMP")

    deleted = 0

    try:

        for item in os.listdir(temp_path):

            item_path = os.path.join(
                temp_path,
                item
            )

            try:

                if os.path.isfile(item_path):

                    os.unlink(item_path)

                    deleted += 1

                elif os.path.isdir(item_path):

                    shutil.rmtree(
                        item_path,
                        ignore_errors=True
                    )

                    deleted += 1

            except:
                continue

        return (
            True,
            f"✅ Cleaned {deleted} junk files."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ Failed to clean junk files."
        )


# ---------------- RESTART WINDOWS EXPLORER ----------------

def restart_explorer():

    """
    Restarts Windows Explorer.
    """

    try:

        subprocess.run(
            [
                "taskkill",
                "/f",
                "/im",
                "explorer.exe"
            ],
            shell=True
        )

        subprocess.run(
            "start explorer.exe",
            shell=True
        )

        return (
            True,
            "✅ Desktop refreshed successfully."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ Failed to refresh desktop."
        )


# ---------------- EMPTY RECYCLE BIN ----------------

def empty_recycle_bin():

    """
    Empties Windows recycle bin.
    """

    try:

        ctypes.windll.shell32.SHEmptyRecycleBinW(
            None,
            None,
            0x00000001
        )

        return (
            True,
            "✅ Recycle Bin emptied."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ Failed to empty Recycle Bin."
        )


# ---------------- OPEN STARTUP FOLDER ----------------

def open_startup():

    """
    Opens Windows startup folder.
    """

    try:

        startup_path = (
            r"C:\ProgramData\Microsoft"
            r"\Windows\Start Menu"
            r"\Programs\Startup"
        )

        os.startfile(startup_path)

        return (
            True,
            "✅ Startup folder opened."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ Failed to open startup folder."
        )


# ---------------- SYSTEM STORAGE INFO ----------------

def get_storage_info():

    """
    Returns storage usage information.
    """

    try:

        import psutil

        disk = psutil.disk_usage('/')

        total = round(
            disk.total / (1024**3),
            1
        )

        used = round(
            disk.used / (1024**3),
            1
        )

        free = round(
            disk.free / (1024**3),
            1
        )

        percent = disk.percent

        return {
            "total": total,
            "used": used,
            "free": free,
            "percent": percent
        }

    except Exception as e:

        log_error(e)

        return {
            "total": 0,
            "used": 0,
            "free": 0,
            "percent": 0
        }