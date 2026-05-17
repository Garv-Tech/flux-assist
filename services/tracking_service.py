import time

from zynox_core.tracking import (
    ScreenTracker
)

from zynox_core.logger import (
    log_error
)


# =========================================================
# RUN SERVICE
# =========================================================

def run_service():

    try:

        print(
            "Tracking Service Started"
        )

        tracker = ScreenTracker()

        tracker.load()

        while True:

            tracker.track()

            tracker.save()

            time.sleep(1)

    except Exception as e:

        print(e)

        log_error(e)


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    run_service()