import os
import json
import time

from datetime import datetime

from zynox_core.voice import speak

from zynox_core.logger import (
    log_error
)

from zynox_core.notifications import (
    show_notification
)
from zynox_core.storage import (
    data_path
)

# =========================================================
# FILE PATH
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

REMINDER_FILE = data_path(
    "reminders.json"
)


# =========================================================
# LOAD REMINDERS
# =========================================================

def load_reminders():

    try:

        if not os.path.exists(
            REMINDER_FILE
        ):

            return []

        with open(

            REMINDER_FILE,

            "r",

            encoding="utf-8"
        ) as file:

            return json.load(file)

    except Exception as e:

        log_error(e)

        return []


# =========================================================
# SAVE REMINDERS
# =========================================================

def save_reminders(reminders):

    try:

        with open(

            REMINDER_FILE,

            "w",

            encoding="utf-8"
        ) as file:

            json.dump(

                reminders,

                file,

                indent=4
            )

    except Exception as e:

        log_error(e)


# =========================================================
# CHECK REMINDERS
# =========================================================

def check_reminders():

    try:

        current_time = (

            datetime.now()
            .strftime("%H:%M")
        )

        reminders = load_reminders()

        updated = False

        for reminder in reminders:

            try:

                if (

                    reminder["time"]
                    == current_time

                    and not reminder[
                        "triggered"
                    ]
                ):

                    # =====================================
                    # WINDOWS NOTIFICATION
                    # =====================================

                    show_notification(

                        "Reminder 🔔",

                        reminder["text"]
                    )

                    # =====================================
                    # VOICE NARRATION
                    # =====================================

                    speak(
                        reminder["text"]
                    )

                    # =====================================
                    # MARK TRIGGERED
                    # =====================================

                    reminder[
                        "triggered"
                    ] = True

                    updated = True

            except Exception as e:

                log_error(e)

        if updated:

            save_reminders(
                reminders
            )

    except Exception as e:

        log_error(e)


# =========================================================
# RESET DAILY FLAGS
# =========================================================

def reset_daily_flags():

    """
    Resets reminders every day
    so recurring reminders work.
    """

    try:

        reminders = load_reminders()

        changed = False

        for reminder in reminders:

            if reminder.get(
                "triggered"
            ):

                reminder[
                    "triggered"
                ] = False

                changed = True

        if changed:

            save_reminders(
                reminders
            )

    except Exception as e:

        log_error(e)


# =========================================================
# MAIN SERVICE LOOP
# =========================================================

def run_service():

    try:

        print(
            "Reminder Service Started"
        )

        last_day = (
            datetime.now().day
        )

        while True:

            try:

                # =========================================
                # DAILY RESET
                # =========================================

                current_day = (
                    datetime.now().day
                )

                if current_day != last_day:

                    reset_daily_flags()

                    last_day = current_day

                # =========================================
                # CHECK REMINDERS
                # =========================================

                check_reminders()

                # =========================================
                # LOOP DELAY
                # =========================================

                time.sleep(5)

            except Exception as e:

                log_error(e)

                time.sleep(5)

    except Exception as e:

        log_error(e)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    try:

        run_service()

    except Exception as e:

        log_error(e)