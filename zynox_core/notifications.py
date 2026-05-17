from winotify import Notification

from zynox_core.logger import (
    log_error
)


# =========================================================
# SHOW NOTIFICATION
# =========================================================

def show_notification(

    title,

    message
):

    try:

        toast = Notification(

            app_id="Flux Assist",

            title=title,

            msg=message,

            duration="short"
        )

        toast.show()

    except Exception as e:

        log_error(e)