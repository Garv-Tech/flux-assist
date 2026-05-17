import customtkinter as ctk
import threading

from zynox_core.diagnostics import (
    check_internet,
    ping_google,
    reset_network,
    get_network_usage
)

from zynox_core.logger import log_error


# =========================================================
# SHOW INTERNET PAGE
# =========================================================

def show_internet(app):

    try:

        app.current_page = "internet"

        app.clear_main()

        # ---------------- HEADER ----------------

        heading = ctk.CTkLabel(
            app.main_frame,
            text="Internet Diagnostics 🌐",
            font=("Segoe UI Bold", 30)
        )

        heading.pack(
            anchor="w",
            padx=30,
            pady=(25, 5)
        )

        subtitle = ctk.CTkLabel(
            app.main_frame,
            text=(
                "Check and repair "
                "your internet connection."
            ),
            font=("Segoe UI", 16),
            text_color="#b0b0b0"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 25)
        )

        # ---------------- STATUS CARD ----------------

        status_card = ctk.CTkFrame(
            app.main_frame,
            corner_radius=20,
            fg_color="#1b1b1b"
        )

        status_card.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        app.internet_status_label = (
            ctk.CTkLabel(
                status_card,
                text="🌐 Ready to check connection.",
                font=("Segoe UI Semibold", 18)
            )
        )

        app.internet_status_label.pack(
            anchor="w",
            padx=20,
            pady=20
        )

        # ---------------- NETWORK USAGE ----------------

        usage = get_network_usage()

        usage_card = ctk.CTkFrame(
            app.main_frame,
            corner_radius=20,
            fg_color="#1b1b1b"
        )

        usage_card.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        usage_title = ctk.CTkLabel(
            usage_card,
            text="Network Usage 📊",
            font=("Segoe UI Semibold", 18)
        )

        usage_title.pack(
            anchor="w",
            padx=20,
            pady=(18, 10)
        )

        usage_text = (
            f"Uploaded: "
            f"{usage['sent_mb']} MB\n\n"
            f"Downloaded: "
            f"{usage['received_mb']} MB"
        )

        usage_label = ctk.CTkLabel(
            usage_card,
            text=usage_text,
            justify="left",
            font=("Segoe UI", 15)
        )

        usage_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 20)
        )

        # ---------------- BUTTONS ----------------

        button_frame = ctk.CTkFrame(
            app.main_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        check_btn = ctk.CTkButton(
            button_frame,
            text="Check Internet",
            height=52,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda:
            start_network_thread(
                app,
                "check"
            )
        )

        check_btn.pack(
            fill="x",
            pady=(0, 10)
        )

        ping_btn = ctk.CTkButton(
            button_frame,
            text="Test Connection",
            height=52,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda:
            start_network_thread(
                app,
                "ping"
            )
        )

        ping_btn.pack(
            fill="x",
            pady=(0, 10)
        )

        repair_btn = ctk.CTkButton(
            button_frame,
            text="Repair Internet",
            height=52,
            corner_radius=14,
            fg_color="#802020",
            hover_color="#a52a2a",
            font=("Segoe UI Semibold", 15),
            command=lambda:
            start_network_thread(
                app,
                "repair"
            )
        )

        repair_btn.pack(fill="x")

    except Exception as e:

        log_error(e)


# =========================================================
# THREAD STARTER
# =========================================================

def start_network_thread(app, action):

    thread = threading.Thread(
        target=lambda:
        run_network_action(
            app,
            action
        ),
        daemon=True
    )

    thread.start()


# =========================================================
# RUN NETWORK ACTION
# =========================================================

def run_network_action(app, action):

    try:

        if app.current_page != "internet":
            return

        # ---------------- STATUS ----------------

        app.internet_status_label.configure(
            text="🌐 Processing..."
        )

        # ---------------- ACTIONS ----------------

        if action == "check":

            _, response = check_internet()

        elif action == "ping":

            _, response = ping_google()

        elif action == "repair":

            _, response = reset_network()

        else:

            response = "Unknown action."

        # ---------------- UPDATE UI ----------------

        if app.current_page != "internet":
            return

        app.internet_status_label.configure(
            text=response
        )

    except Exception as e:

        log_error(e)