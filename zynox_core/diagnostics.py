import os
import requests

from zynox_core.logger import log_error


def check_internet():

    """
    Checks whether internet connection is available.
    """

    try:

        requests.get(
            "https://www.google.com",
            timeout=5
        )

        return (
            True,
            "✅ Internet connection is working."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ No internet connection detected."
        )


def ping_google():

    """
    Tests connectivity to Google.
    """

    try:

        response = os.system(
            "ping google.com -n 1 > nul"
        )

        if response == 0:

            return (
                True,
                "✅ Connection test successful."
            )

        return (
            False,
            "❌ Unable to reach Google."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ Connection test failed."
        )


def reset_network():

    """
    Repairs common network issues.
    """

    try:

        os.system("ipconfig /release")
        os.system("ipconfig /renew")
        os.system("ipconfig /flushdns")

        return (
            True,
            "✅ Internet repair completed."
        )

    except Exception as e:

        log_error(e)

        return (
            False,
            "❌ Failed to repair internet."
        )


def get_network_usage():

    """
    Returns current network usage stats.
    """

    try:

        import psutil

        net = psutil.net_io_counters()

        sent_mb = round(
            net.bytes_sent / (1024 * 1024),
            2
        )

        recv_mb = round(
            net.bytes_recv / (1024 * 1024),
            2
        )

        return {
            "sent_mb": sent_mb,
            "received_mb": recv_mb
        }

    except Exception as e:

        log_error(e)

        return {
            "sent_mb": 0,
            "received_mb": 0
        }