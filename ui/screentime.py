import customtkinter as ctk

from zynox_core.logger import (
    log_error
)


# =========================================================
# SHOW SCREEN TIME PAGE
# =========================================================

def show_screentime(app):

    try:

        app.current_page = "screentime"

        app.clear_main()

        tracker = app.screen_tracker

        # ---------------- HEADER ----------------

        heading = ctk.CTkLabel(
            app.main_frame,
            text="Screen Time 📱",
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
                "Track your digital habits "
                "and application usage."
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
        # SUMMARY CARDS
        # =================================================

        summary_frame = ctk.CTkFrame(
            app.main_frame,
            fg_color="transparent"
        )

        summary_frame.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        # ---------------- TOTAL SCREEN TIME ----------------

        total_time = (
            tracker.total_screen_time()
        )

        total_card = create_card(
            summary_frame,
            "Total Screen Time ⏱️",
            total_time
        )

        total_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        # ---------------- MOST USED APP ----------------

        top_app, top_time = (
            tracker.most_used_app()
        )

        top_card = create_card(
            summary_frame,
            "Most Used App 🏆",
            f"{top_app}\n{top_time}"
        )

        top_card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        # =================================================
        # APP LIST
        # =================================================

        list_frame = ctk.CTkFrame(
            app.main_frame,
            corner_radius=20,
            fg_color="#1b1b1b"
        )

        list_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 25)
        )

        title = ctk.CTkLabel(
            list_frame,
            text="Application Usage 📊",
            font=("Segoe UI Bold", 20)
        )

        title.pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        app.usage_box = ctk.CTkTextbox(
            list_frame,
            font=("Segoe UI", 15),
            corner_radius=12
        )

        app.usage_box.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        update_usage_display(app)

    except Exception as e:

        log_error(e)


# =========================================================
# CREATE CARD
# =========================================================

def create_card(parent, title, value):

    card = ctk.CTkFrame(
        parent,
        corner_radius=18,
        fg_color="#1b1b1b",
        height=140
    )

    title_label = ctk.CTkLabel(
        card,
        text=title,
        font=("Segoe UI Semibold", 17)
    )

    title_label.pack(
        anchor="w",
        padx=20,
        pady=(18, 10)
    )

    value_label = ctk.CTkLabel(
        card,
        text=value,
        justify="left",
        font=("Segoe UI Bold", 28)
    )

    value_label.pack(
        anchor="w",
        padx=20,
        pady=(0, 20)
    )

    return card


# =========================================================
# UPDATE USAGE DISPLAY
# =========================================================

def update_usage_display(app):

    try:

        if (
            app.current_page
            != "screentime"
        ):
            return

        tracker = app.screen_tracker

        top_apps = tracker.top_apps(
            limit=25
        )

        # ---------------- ENABLE TEMPORARILY ----------------

        app.usage_box.configure(
            state="normal"
        )

        app.usage_box.delete(
            "1.0",
            "end"
        )

        # ---------------- EMPTY STATE ----------------

        if not top_apps:

            app.usage_box.insert(

                "end",

                (
                    "No screen usage data yet.\n\n"
                    "Use your computer for a few "
                    "minutes and return here."
                )
            )

        else:

            rank = 1

            for app_name, seconds in top_apps:

                formatted = (
                    tracker
                    .format_time(seconds)
                )

                line = (

                    f"{rank}. "
                    f"{app_name}\n"

                    f"   Usage: "
                    f"{formatted}\n\n"
                )

                app.usage_box.insert(
                    "end",
                    line
                )

                rank += 1

        # ---------------- LOCK TEXTBOX ----------------

        app.usage_box.configure(
            state="disabled"
        )

        # ---------------- AUTO REFRESH ----------------

        if app.usage_box.winfo_exists():

            app.after(

                5000,

                lambda:
                update_usage_display(app)
            )

    except Exception as e:

        log_error(e)
        
        # ---------------- AUTO REFRESH ----------------

        app.after(
            5000,
            lambda:
            update_usage_display(app)
        )

    except Exception as e:

        log_error(e)