import json
import os

import customtkinter as ctk
from tkinter import messagebox

from zynox_core.logger import (
    log_error
)


# =========================================================
# FILE PATH
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

REMINDER_FILE = os.path.join(
    BASE_DIR,
    "data",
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
# SHOW PAGE
# =========================================================

def show_reminders(app):

    try:

        app.current_page = "reminders"

        app.clear_main()

        # =================================================
        # HEADER
        # =================================================

        heading = ctk.CTkLabel(
            app.main_frame,
            text="Reminders 🔔",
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
                "Manage reminders for "
                "important daily tasks."
            ),
            font=("Segoe UI", 16),
            text_color="#b0b0b0"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 25)
        )

        # =================================================
        # INPUT CARD
        # =================================================

        input_card = ctk.CTkFrame(
            app.main_frame,
            corner_radius=20,
            fg_color="#1b1b1b"
        )

        input_card.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        # ---------------- REMINDER TEXT ----------------

        app.reminder_text_entry = (
            ctk.CTkEntry(
                input_card,
                placeholder_text=(
                    "Reminder text..."
                ),
                height=50,
                corner_radius=14,
                font=("Segoe UI", 15)
            )
        )

        app.reminder_text_entry.pack(
            fill="x",
            padx=20,
            pady=(20, 15)
        )

        # =================================================
        # TIME PICKER
        # =================================================

        time_frame = ctk.CTkFrame(
            input_card,
            fg_color="transparent"
        )

        time_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        # ---------------- HOURS ----------------

        hours = [
            f"{i:02d}"
            for i in range(24)
        ]

        app.hour_menu = (
            ctk.CTkOptionMenu(
                time_frame,
                values=hours,
                width=120,
                height=45,
                font=("Segoe UI", 14)
            )
        )

        app.hour_menu.set("12")

        app.hour_menu.pack(
            side="left",
            padx=(0, 10)
        )

        # ---------------- MINUTES ----------------

        minutes = [
            f"{i:02d}"
            for i in range(60)
        ]

        app.minute_menu = (
            ctk.CTkOptionMenu(
                time_frame,
                values=minutes,
                width=120,
                height=45,
                font=("Segoe UI", 14)
            )
        )

        app.minute_menu.set("00")

        app.minute_menu.pack(
            side="left"
        )

        # =================================================
        # ADD BUTTON
        # =================================================

        add_btn = ctk.CTkButton(
            input_card,
            text="Add Reminder",
            height=50,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda:
            add_reminder(app)
        )

        add_btn.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        # =================================================
        # REMINDER LIST
        # =================================================

        app.reminder_container = (
            ctk.CTkScrollableFrame(
                app.main_frame,
                corner_radius=18,
                fg_color="#151515"
            )
        )

        app.reminder_container.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 25)
        )

        update_reminder_display(app)

    except Exception as e:

        log_error(e)


# =========================================================
# ADD REMINDER
# =========================================================

def add_reminder(app):

    try:

        text = (
            app.reminder_text_entry
            .get()
            .strip()
        )

        hour = (
            app.hour_menu.get()
        )

        minute = (
            app.minute_menu.get()
        )

        if not text:

            messagebox.showwarning(
                "Flux Assist",
                "Please enter reminder text."
            )

            return

        time_value = (
            f"{hour}:{minute}"
        )

        reminders = load_reminders()

        reminders.append({

            "text": text,

            "time": time_value,

            "triggered": False
        })

        save_reminders(reminders)

        app.reminder_text_entry.delete(
            0,
            "end"
        )

        update_reminder_display(app)

    except Exception as e:

        log_error(e)


# =========================================================
# DELETE REMINDER
# =========================================================

def delete_reminder(app, index):

    try:

        reminders = load_reminders()

        if (
            0 <= index
            < len(reminders)
        ):

            reminders.pop(index)

            save_reminders(reminders)

            update_reminder_display(app)

    except Exception as e:

        log_error(e)


# =========================================================
# UPDATE DISPLAY
# =========================================================

def update_reminder_display(app):

    try:

        # ---------------- CLEAR OLD ----------------

        for widget in (
            app.reminder_container
            .winfo_children()
        ):

            widget.destroy()

        reminders = load_reminders()

        # ---------------- EMPTY STATE ----------------

        if not reminders:

            empty = ctk.CTkLabel(

                app.reminder_container,

                text=(
                    "No reminders added yet."
                ),

                font=("Segoe UI", 16),

                text_color="#b0b0b0"
            )

            empty.pack(
                pady=30
            )

            return

        # ---------------- REMINDER CARDS ----------------

        for index, reminder in (
            enumerate(reminders)
        ):

            card = ctk.CTkFrame(

                app.reminder_container,

                corner_radius=16,

                fg_color="#1f1f1f"
            )

            card.pack(
                fill="x",
                padx=10,
                pady=8
            )

            # Reminder Text

            status = (
                "✅"
                if reminder.get(
                    "triggered",
                    False
                )
                else "⏰"
            )

            text = ctk.CTkLabel(

                card,

                text=(
                    f"{status} "
                    f"{reminder['time']}"
                    f"   •   "
                    f"{reminder['text']}"
                ),

                font=("Segoe UI", 15)
            )

            text.pack(
                side="left",
                padx=20,
                pady=18
            )

            # Delete Button

            delete_btn = ctk.CTkButton(

                card,

                text="Delete",

                width=90,

                height=36,

                fg_color="#c0392b",

                hover_color="#a93226",

                corner_radius=10,

                command=lambda i=index:
                delete_reminder(app, i)
            )

            delete_btn.pack(
                side="right",
                padx=20
            )

    except Exception as e:

        log_error(e)