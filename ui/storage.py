import customtkinter as ctk
from tkinter import messagebox

from zynox_core.utilities import (
    clear_temp,
    empty_recycle_bin,
    open_startup,
    get_storage_info
)

from zynox_core.logger import log_error


# =========================================================
# SHOW STORAGE PAGE
# =========================================================

def show_storage(app):

    try:

        app.current_page = "storage"

        app.clear_main()

        # ---------------- HEADER ----------------

        heading = ctk.CTkLabel(
            app.main_frame,
            text="Storage Cleaner 🧹",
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
                "Clean junk files and "
                "manage storage easily."
            ),
            font=("Segoe UI", 16),
            text_color="#b0b0b0"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 25)
        )

        # ---------------- STORAGE CARD ----------------

        storage = get_storage_info()

        storage_card = ctk.CTkFrame(
            app.main_frame,
            corner_radius=20,
            fg_color="#1b1b1b"
        )

        storage_card.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        title = ctk.CTkLabel(
            storage_card,
            text="Disk Usage 💾",
            font=("Segoe UI Semibold", 18)
        )

        title.pack(
            anchor="w",
            padx=20,
            pady=(18, 10)
        )

        storage_text = (
            f"Used: {storage['used']} GB\n\n"
            f"Free: {storage['free']} GB\n\n"
            f"Total: {storage['total']} GB"
        )

        info = ctk.CTkLabel(
            storage_card,
            text=storage_text,
            justify="left",
            font=("Segoe UI", 15)
        )

        info.pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        # ---------------- PROGRESS BAR ----------------

        progress = ctk.CTkProgressBar(
            storage_card,
            height=18
        )

        progress.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        progress.set(
            storage["percent"] / 100
        )

        # ---------------- ACTION BUTTONS ----------------

        button_frame = ctk.CTkFrame(
            app.main_frame,
            fg_color="transparent"
        )

        button_frame.pack(
            fill="x",
            padx=30,
            pady=(0, 25)
        )

        # Clean Junk Files
        clean_btn = ctk.CTkButton(
            button_frame,
            text="Clean Junk Files",
            height=52,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda:
            clean_junk_files(app)
        )

        clean_btn.pack(
            fill="x",
            pady=(0, 10)
        )

        # Empty Recycle Bin
        recycle_btn = ctk.CTkButton(
            button_frame,
            text="Empty Recycle Bin",
            height=52,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda:
            clear_recycle_bin(app)
        )

        recycle_btn.pack(
            fill="x",
            pady=(0, 10)
        )

        # Open Startup Folder
        startup_btn = ctk.CTkButton(
            button_frame,
            text="Open Startup Folder",
            height=52,
            corner_radius=14,
            font=("Segoe UI Semibold", 15),
            command=lambda:
            open_startup_folder(app)
        )

        startup_btn.pack(fill="x")

    except Exception as e:

        log_error(e)


# =========================================================
# CLEAN TEMP FILES
# =========================================================

def clean_junk_files(app):

    try:

        _, response = clear_temp()

        messagebox.showinfo(
            "Flux Assist",
            response
        )

    except Exception as e:

        log_error(e)


# =========================================================
# EMPTY RECYCLE BIN
# =========================================================

def clear_recycle_bin(app):

    try:

        _, response = empty_recycle_bin()

        messagebox.showinfo(
            "Flux Assist",
            response
        )

    except Exception as e:

        log_error(e)


# =========================================================
# OPEN STARTUP FOLDER
# =========================================================

def open_startup_folder(app):

    try:

        _, response = open_startup()

        messagebox.showinfo(
            "Flux Assist",
            response
        )

    except Exception as e:

        log_error(e)