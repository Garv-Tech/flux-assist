import customtkinter as ctk

from zynox_core.focus import FocusSession
from zynox_core.voice import speak
from zynox_core.logger import log_error


# =========================================================
# GLOBAL FOCUS SESSION
# =========================================================

focus_session = FocusSession()


# =========================================================
# SHOW PAGE
# =========================================================

def show_focus(app):

    try:

        app.current_page = "focus"

        app.clear_main()

        # ---------------- HEADER ----------------

        heading = ctk.CTkLabel(
            app.main_frame,
            text="Focus Mode 🌙",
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
                "Stay focused with calm "
                "and distraction-free sessions."
            ),
            font=("Segoe UI", 16),
            text_color="#b0b0b0"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 30)
        )

        # ---------------- TIMER DISPLAY ----------------

        app.focus_timer_label = ctk.CTkLabel(
            app.main_frame,
            text="25:00",
            font=("Segoe UI Bold", 72)
        )

        app.focus_timer_label.pack(
            pady=(20, 10)
        )

        # ---------------- STATUS ----------------

        app.focus_status = ctk.CTkLabel(
            app.main_frame,
            text="Ready to begin.",
            font=("Segoe UI", 16),
            text_color="#b0b0b0"
        )

        app.focus_status.pack(
            pady=(0, 30)
        )

        # ---------------- BUTTONS ----------------

        button_frame = ctk.CTkFrame(
            app.main_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        start_btn = ctk.CTkButton(
            button_frame,
            text="Start Session",
            height=52,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda: start_focus(
                app,
                25
            )
        )

        start_btn.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        stop_btn = ctk.CTkButton(
            button_frame,
            text="Stop Session",
            height=52,
            corner_radius=14,
            fg_color="#802020",
            hover_color="#a52a2a",
            font=("Segoe UI Semibold", 15),
            command=lambda: stop_focus(app)
        )

        stop_btn.pack(
            side="left",
            fill="x",
            expand=True
        )

        # ---------------- INFO CARD ----------------

        info_card = ctk.CTkFrame(
            app.main_frame,
            corner_radius=18,
            fg_color="#1b1b1b"
        )

        info_card.pack(
            fill="x",
            padx=30,
            pady=(30, 20)
        )

        info_text = (
            "💡 Tips for better focus:\n\n"
            "• Keep water nearby\n"
            "• Maintain good posture\n"
            "• Reduce distractions\n"
            "• Take healthy breaks\n"
        )

        info_label = ctk.CTkLabel(
            info_card,
            text=info_text,
            justify="left",
            font=("Segoe UI", 15)
        )

        info_label.pack(
            anchor="w",
            padx=20,
            pady=20
        )

    except Exception as e:

        log_error(e)


# =========================================================
# START SESSION
# =========================================================

def start_focus(app, minutes):

    try:

        if app.current_page != "focus":
            return

        started = focus_session.start(
            minutes
        )

        if not started:

            app.focus_status.configure(
                text="A session is already running."
            )

            return

        app.focus_status.configure(
            text="Focus session running..."
        )

        # ---------------- CALLBACKS ----------------

        focus_session.on_tick = (
            lambda formatted, _:
            update_timer(app, formatted)
        )

        focus_session.on_reminder = (
            lambda text:
            reminder_callback(app, text)
        )

        focus_session.on_complete = (
            lambda:
            complete_callback(app)
        )

        speak(
            "Focus session started."
        )

    except Exception as e:

        log_error(e)


# =========================================================
# UPDATE TIMER
# =========================================================

def update_timer(app, formatted):

    try:

        if app.current_page != "focus":
            return

        app.focus_timer_label.configure(
            text=formatted
        )

    except Exception as e:

        log_error(e)


# =========================================================
# REMINDER CALLBACK
# =========================================================

def reminder_callback(app, text):

    try:

        if app.current_page != "focus":
            return

        app.focus_status.configure(
            text=text
        )

        speak(text)

    except Exception as e:

        log_error(e)


# =========================================================
# COMPLETE CALLBACK
# =========================================================

def complete_callback(app):

    try:

        if app.current_page != "focus":
            return

        app.focus_timer_label.configure(
            text="Done ✅"
        )

        app.focus_status.configure(
            text=(
                "Great work. "
                "Session completed."
            )
        )

        speak(
            "Great work. "
            "Focus session completed."
        )

    except Exception as e:

        log_error(e)


# =========================================================
# STOP SESSION
# =========================================================

def stop_focus(app):

    try:

        focus_session.stop()

        app.focus_timer_label.configure(
            text="25:00"
        )

        app.focus_status.configure(
            text="Session stopped."
        )

        speak(
            "Focus session stopped."
        )

    except Exception as e:

        log_error(e)