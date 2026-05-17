import time
import threading

from zynox_core.logger import log_error


class FocusSession:

    def __init__(self):

        self.running = False

        self.total_seconds = 0

        self.on_tick = None
        self.on_complete = None
        self.on_reminder = None

        self.thread = None

    # ---------------- START ----------------

    def start(self, minutes):

        """
        Starts a focus session.
        """

        try:

            if self.running:
                return False

            self.total_seconds = minutes * 60

            self.running = True

            self.thread = threading.Thread(
                target=self._run,
                daemon=True
            )

            self.thread.start()

            return True

        except Exception as e:

            log_error(e)

            return False

    # ---------------- STOP ----------------

    def stop(self):

        """
        Stops current focus session.
        """

        self.running = False

    # ---------------- MAIN LOOP ----------------

    def _run(self):

        """
        Internal timer loop.
        """

        try:

            while (
                self.running
                and self.total_seconds >= 0
            ):

                minutes = (
                    self.total_seconds // 60
                )

                seconds = (
                    self.total_seconds % 60
                )

                formatted = (
                    f"{minutes:02}:{seconds:02}"
                )

                # Tick callback
                if self.on_tick:

                    self.on_tick(
                        formatted,
                        self.total_seconds
                    )

                # Wellness reminders
                if self.total_seconds in [
                    1200,
                    600,
                    300
                ]:

                    reminder = (
                        "Stay hydrated and "
                        "maintain good posture."
                    )

                    if self.on_reminder:

                        self.on_reminder(
                            reminder
                        )

                # Session completed
                if self.total_seconds <= 0:

                    self.running = False

                    if self.on_complete:

                        self.on_complete()

                    break

                time.sleep(1)

                self.total_seconds -= 1

        except Exception as e:

            log_error(e)

    # ---------------- STATUS ----------------

    def is_running(self):

        return self.running

    # ---------------- REMAINING TIME ----------------

    def remaining_time(self):

        minutes = (
            self.total_seconds // 60
        )

        seconds = (
            self.total_seconds % 60
        )

        return (
            f"{minutes:02}:{seconds:02}"
        )