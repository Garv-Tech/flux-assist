import json
import os
import time

from datetime import datetime

import psutil
import win32gui
import win32process

from zynox_core.logger import (
    log_error
)

from zynox_core.storage import (
    data_path
)


# =========================================================
# FILE
# =========================================================

USAGE_FILE = data_path(
    "usage.json"
)


# =========================================================
# TRACKER
# =========================================================

class ScreenTracker:

    def __init__(self):

        self.current_app = None

        self.last_switch_time = time.time()

        self.data = {

            "date": self.today(),

            "apps": {}
        }

        self.load()

    # =====================================================
    # TODAY
    # =====================================================

    def today(self):

        return datetime.now().strftime(
            "%Y-%m-%d"
        )

    # =====================================================
    # LOAD
    # =====================================================

    def load(self):

        try:

            if not os.path.exists(
                USAGE_FILE
            ):

                self.save()

                return

            with open(

                USAGE_FILE,

                "r",

                encoding="utf-8"
            ) as file:

                content = file.read().strip()

                # EMPTY FILE FIX

                if not content:

                    self.save()

                    return

                self.data = json.loads(
                    content
                )

            # DAILY RESET

            if (

                self.data.get("date")
                != self.today()

            ):

                 self.data = {

                    "date": self.today(),

                    "apps": {}
                }

            self.save()

        except Exception as e:

            log_error(e)

            # RECOVER AUTOMATICALLY

            self.data = {

                "date": self.today(),

                "apps": {}
            }

            self.save()

    # =====================================================
    # SAVE
    # =====================================================

    def save(self):

        try:

            with open(

                USAGE_FILE,

                "w",

                encoding="utf-8"
            ) as file:

                json.dump(

                    self.data,

                    file,

                    indent=4
                )

        except Exception as e:

            log_error(e)

    # =====================================================
    # TRACK
    # =====================================================

    def track(self):

        try:

            hwnd = (
                win32gui
                .GetForegroundWindow()
            )

            if hwnd == 0:
                return

            _, pid = (

                win32process
                .GetWindowThreadProcessId(
                    hwnd
                )
            )

            process = psutil.Process(pid)

            app_name = (
                process.name()
            )

            ignored_apps = [

                "python.exe",

                "Flux Assist.exe"
            ]

            if (
                app_name
                in ignored_apps
            ):

                return

            current_time = time.time()

            # =============================================
            # SAVE PREVIOUS APP TIME
            # =============================================

            if self.current_app:

                elapsed = int(

                    current_time
                    - self.last_switch_time
                )

                if elapsed > 0:

                    apps = self.data[
                        "apps"
                    ]

                    apps[
                        self.current_app
                    ] = (

                        apps.get(
                            self.current_app,
                            0
                        )

                        + elapsed
                    )

            # =============================================
            # UPDATE ACTIVE APP
            # =============================================

            self.current_app = app_name

            self.last_switch_time = (
                current_time
            )

            self.save()

        except Exception as e:

            log_error(e)

    # =====================================================
    # TOP APPS
    # =====================================================

    def top_apps(self, limit=10):

        try:

            apps = self.data.get(
                "apps",
                {}
            )

            sorted_apps = sorted(

                apps.items(),

                key=lambda x: x[1],

                reverse=True
            )

            return sorted_apps[:limit]

        except Exception as e:

            log_error(e)

            return []

    # =====================================================
    # TOTAL SCREEN TIME
    # =====================================================

    def total_screen_time(self):

        try:

            total = sum(

                self.data[
                    "apps"
                ].values()
            )

            return self.format_time(
                total
            )

        except:

            return "0h 0m"

    # =====================================================
    # MOST USED APP
    # =====================================================

    def most_used_app(self):

        try:

            apps = self.top_apps(1)

            if not apps:

                return (

                    "No Data",

                    "0h 0m"
                )

            app, seconds = apps[0]

            return (

                app,

                self.format_time(
                    seconds
                )
            )

        except:

            return (

                "No Data",

                "0h 0m"
            )

    # =====================================================
    # FORMAT TIME
    # =====================================================

    @staticmethod
    def format_time(seconds):

        hours = seconds // 3600

        minutes = (
            seconds % 3600
        ) // 60

        return (
            f"{hours}h {minutes}m"
        )