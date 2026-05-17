import customtkinter as ctk
import psutil
import platform
import socket

from zynox_core.animations import (
    animate_value
)

from zynox_core.utilities import (
    clear_temp,
    restart_explorer,
    open_startup
)

from zynox_core.diagnostics import (
    check_internet
)

from zynox_core.logger import (
    log_error
)


# =========================================================
# SHOW HOME PAGE
# =========================================================

def show_home(app):

    try:

        app.current_page = "home"

        app.clear_main()

        # =================================================
        # GRID CONFIG
        # =================================================

        app.main_frame.grid_columnconfigure(
            (0, 1),
            weight=1
        )

        # =================================================
        # HEADER
        # =================================================

        heading = ctk.CTkLabel(

            app.main_frame,

            text="Flux Dashboard ⚡",

            font=("Segoe UI Bold", 32)
        )

        heading.grid(

            row=0,

            column=0,

            columnspan=2,

            sticky="w",

            padx=30,

            pady=(25, 5)
        )

        subtitle = ctk.CTkLabel(

            app.main_frame,

            text=(
                "System overview and quick tools."
            ),

            font=("Segoe UI", 16),

            text_color="#b0b0b0"
        )

        subtitle.grid(

            row=1,

            column=0,

            columnspan=2,

            sticky="w",

            padx=30,

            pady=(0, 25)
        )

        # =================================================
        # SYSTEM INFO
        # =================================================

        hostname = socket.gethostname()

        system_name = platform.system()

        system_version = platform.release()

        info_card = create_info_card(

            app,

            "System Information 💻",

            (
                f"Device: {hostname}\n"
                f"System: {system_name}\n"
                f"Version: {system_version}"
            )
        )

        info_card.grid(

            row=2,

            column=0,

            columnspan=2,

            sticky="ew",

            padx=30,

            pady=(0, 20)
        )

        # =================================================
        # SYSTEM STATS
        # =================================================

        cpu_percent = int(
            psutil.cpu_percent()
        )

        ram_percent = int(
            psutil.virtual_memory().percent
        )

        disk_percent = int(
            psutil.disk_usage('/').percent
        )

        battery = psutil.sensors_battery()

        battery_percent = (

            int(battery.percent)

            if battery
            else 0
        )

        # CPU

        app.cpu_label = create_stat_card(

            app,

            row=3,

            column=0,

            title="CPU Usage",

            initial="0%"
        )

        # RAM

        app.ram_label = create_stat_card(

            app,

            row=3,

            column=1,

            title="RAM Usage",

            initial="0%"
        )

        # STORAGE

        app.disk_label = create_stat_card(

            app,

            row=4,

            column=0,

            title="Storage Usage",

            initial="0%"
        )

        # BATTERY

        app.battery_label = create_stat_card(

            app,

            row=4,

            column=1,

            title="Battery",

            initial="0%"
        )

        # =================================================
        # SERVICE STATUS
        # =================================================

        service_card = ctk.CTkFrame(

            app.main_frame,

            corner_radius=20,

            fg_color="#1b1b1b"
        )

        service_card.grid(

            row=5,

            column=0,

            sticky="nsew",

            padx=(30, 15),

            pady=(10, 20)
        )

        service_title = ctk.CTkLabel(

            service_card,

            text="Services 🟢",

            font=("Segoe UI Bold", 18)
        )

        service_title.pack(

            anchor="w",

            padx=20,

            pady=(18, 12)
        )

        tracking_label = ctk.CTkLabel(

            service_card,

            text="🟢 Tracking Service Active",

            font=("Segoe UI", 15)
        )

        tracking_label.pack(

            anchor="w",

            padx=20,

            pady=5
        )

        reminder_label = ctk.CTkLabel(

            service_card,

            text="🟢 Reminder Service Active",

            font=("Segoe UI", 15)
        )

        reminder_label.pack(

            anchor="w",

            padx=20,

            pady=(5, 20)
        )

        # =================================================
        # QUICK ACTIONS
        # =================================================

        quick_card = ctk.CTkFrame(

            app.main_frame,

            corner_radius=20,

            fg_color="#1b1b1b"
        )

        quick_card.grid(

            row=5,

            column=1,

            sticky="nsew",

            padx=(15, 30),

            pady=(10, 20)
        )

        quick_title = ctk.CTkLabel(

            quick_card,

            text="Quick Actions ⚡",

            font=("Segoe UI Bold", 18)
        )

        quick_title.pack(

            anchor="w",

            padx=20,

            pady=(18, 12)
        )

        # =================================================
        # ACTION BUTTONS
        # =================================================

        create_action_button(

            quick_card,

            "🧹 Clean Temp Files",

            lambda: clear_temp()
        )

        create_action_button(

            quick_card,

            "🌐 Check Internet",

            lambda: check_internet()
        )

        create_action_button(

            quick_card,

            "📂 Open Startup Folder",

            lambda: open_startup()
        )

        create_action_button(

            quick_card,

            "🖥 Refresh Desktop",

            lambda: restart_explorer()
        )

        # =================================================
        # ANIMATIONS
        # =================================================

        animate_value(
            app,
            app.cpu_label,
            cpu_percent
        )

        animate_value(
            app,
            app.ram_label,
            ram_percent
        )

        animate_value(
            app,
            app.disk_label,
            disk_percent
        )

        animate_value(
            app,
            app.battery_label,
            battery_percent
        )

    except Exception as e:

        log_error(e)


# =========================================================
# CREATE STAT CARD
# =========================================================

def create_stat_card(

    app,

    row,

    column,

    title,

    initial
):

    card = ctk.CTkFrame(

        app.main_frame,

        corner_radius=20,

        fg_color="#1b1b1b"
    )

    card.grid(

        row=row,

        column=column,

        sticky="nsew",

        padx=15,

        pady=15
    )

    title_label = ctk.CTkLabel(

        card,

        text=title,

        font=("Segoe UI Semibold", 17)
    )

    title_label.pack(

        anchor="w",

        padx=20,

        pady=(18, 5)
    )

    value_label = ctk.CTkLabel(

        card,

        text=initial,

        font=("Segoe UI Bold", 42)
    )

    value_label.pack(

        anchor="w",

        padx=20,

        pady=(0, 20)
    )

    return value_label


# =========================================================
# CREATE INFO CARD
# =========================================================

def create_info_card(

    app,

    title,

    text
):

    card = ctk.CTkFrame(

        app.main_frame,

        corner_radius=20,

        fg_color="#1b1b1b"
    )

    title_label = ctk.CTkLabel(

        card,

        text=title,

        font=("Segoe UI Semibold", 18)
    )

    title_label.pack(

        anchor="w",

        padx=20,

        pady=(18, 10)
    )

    content_label = ctk.CTkLabel(

        card,

        text=text,

        justify="left",

        font=("Segoe UI", 15)
    )

    content_label.pack(

        anchor="w",

        padx=20,

        pady=(0, 20)
    )

    return card


# =========================================================
# QUICK ACTION BUTTON
# =========================================================

def create_action_button(

    parent,

    text,

    command
):

    button = ctk.CTkButton(

        parent,

        text=text,

        command=command,

        height=45,

        corner_radius=14,

        fg_color="#262626",

        hover_color="#3a3a3a",

        font=("Segoe UI Semibold", 14)
    )

    button.pack(

        fill="x",

        padx=20,

        pady=7
    )

    return button