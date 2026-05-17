import os
import sys

import customtkinter as ctk
from PIL import Image

from ui.home import show_home
from ui.assistant import show_assistant
from ui.internet import show_internet
from ui.storage import show_storage
from ui.performance import show_performance
from ui.reminders import show_reminders
from ui.focus import show_focus
from ui.screentime import show_screentime

from zynox_core.tracking import (
    ScreenTracker
)

from zynox_core.logger import (
    log_error
)

from services.startup import (
    setup_startup_services
)

from zynox_core.paths import (
    resource_path
)
from services.startup import (
    setup_startup_services
)
# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


# =========================================================
# APP CONFIG
# =========================================================

ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")


# =========================================================
# MAIN APPLICATION
# =========================================================

class FluxAssist(ctk.CTk):

    def __init__(self):

        super().__init__()
        setup_startup_services()
        try:

            # =================================================
            # WINDOW
            # =================================================

            self.title("Flux Assist")

            self.geometry("1280x760")

            self.minsize(1100, 700)

            self.configure(
                fg_color="#111111"
            )

            try:

                self.iconbitmap(
                    os.path.join(
                        BASE_DIR,
                        "assets",
                        "branding",
                        "icon.ico"
                    )
                )

            except:
                pass

            # =================================================
            # STATE
            # =================================================

            self.current_page = None

            self.sidebar_buttons = {}

            # =================================================
            # TRACKER
            # =================================================

            self.screen_tracker = (
                ScreenTracker()
            )

            self.screen_tracker.load()

            # =================================================
            # STARTUP SERVICES
            # =================================================

            setup_startup_services()

            # =================================================
            # LOAD ICONS
            # =================================================

            self.load_icons()

            # =================================================
            # GRID
            # =================================================

            self.grid_columnconfigure(
                1,
                weight=1
            )

            self.grid_rowconfigure(
                0,
                weight=1
            )

            # =================================================
            # SIDEBAR
            # =================================================

            self.create_sidebar()

            # =================================================
            # MAIN FRAME
            # =================================================

            self.main_frame = ctk.CTkFrame(

                self,

                fg_color="#111111",

                corner_radius=0
            )

            self.main_frame.grid(

                row=0,

                column=1,

                sticky="nsew"
            )

            self.main_frame.grid_columnconfigure(
                (0, 1),
                weight=1
            )

            # =================================================
            # DEFAULT PAGE
            # =================================================

            self.switch_page(
                "home",
                show_home
            )

        except Exception as e:

            log_error(e)

    # =====================================================
    # LOAD ICONS
    # =====================================================

    def load_icons(self):

        try:

            size = (22, 22)

            icon_path = resource_path(
    "assets/icons"
)

            self.icons = {

                "home": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "home.png"
                        )
                    ),
                    size=size
                ),

                "assistant": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "assistant.png"
                        )
                    ),
                    size=size
                ),

                "screentime": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "screentime.png"
                        )
                    ),
                    size=size
                ),

                "internet": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "internet.png"
                        )
                    ),
                    size=size
                ),

                "storage": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "storage.png"
                        )
                    ),
                    size=size
                ),

                "performance": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "performance.png"
                        )
                    ),
                    size=size
                ),

                "reminder": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "reminder.png"
                        )
                    ),
                    size=size
                ),

                "focus": ctk.CTkImage(
                    Image.open(
                        os.path.join(
                            icon_path,
                            "focus.png"
                        )
                    ),
                    size=size
                )
            }

        except Exception as e:

            log_error(e)

            self.icons = {}

    # =====================================================
    # SIDEBAR
    # =====================================================

    def create_sidebar(self):

        sidebar = ctk.CTkFrame(

            self,

            width=250,

            corner_radius=0,

            fg_color="#151515"
        )

        sidebar.grid(

            row=0,

            column=0,

            sticky="ns"
        )

        # =================================================
        # LOGO
        # =================================================

        logo = ctk.CTkLabel(

            sidebar,

            text="Flux Assist",

            font=("Segoe UI Bold", 28)
        )

        logo.pack(
            pady=(30, 40)
        )

        # =================================================
        # BUTTONS
        # =================================================

        buttons = [

            (
                "Home",
                self.icons.get("home"),
                "home",
                lambda:
                self.switch_page(
                    "home",
                    show_home
                )
            ),

            (
                "Assistant",
                self.icons.get("assistant"),
                "assistant",
                lambda:
                self.switch_page(
                    "assistant",
                    show_assistant
                )
            ),

            (
                "Screen Time",
                self.icons.get("screentime"),
                "screentime",
                lambda:
                self.switch_page(
                    "screentime",
                    show_screentime
                )
            ),

            (
                "Internet",
                self.icons.get("internet"),
                "internet",
                lambda:
                self.switch_page(
                    "internet",
                    show_internet
                )
            ),

            (
                "Storage",
                self.icons.get("storage"),
                "storage",
                lambda:
                self.switch_page(
                    "storage",
                    show_storage
                )
            ),

            (
                "Performance",
                self.icons.get("performance"),
                "performance",
                lambda:
                self.switch_page(
                    "performance",
                    show_performance
                )
            ),

            (
                "Reminders",
                self.icons.get("reminder"),
                "reminders",
                lambda:
                self.switch_page(
                    "reminders",
                    show_reminders
                )
            ),

            (
                "Focus Mode",
                self.icons.get("focus"),
                "focus",
                lambda:
                self.switch_page(
                    "focus",
                    show_focus
                )
            )
        ]

        for text, icon, page_name, command in buttons:

            btn = ctk.CTkButton(

                sidebar,

                text=text,

                image=icon,

                compound="left",

                command=command,

                height=58,

                corner_radius=16,

                fg_color="#262626",

                hover_color="#353535",

                border_width=1,

                border_color="#3d3d3d",

                text_color="#f5f5f5",

                anchor="w",

                font=(
                    "Segoe UI Semibold",
                    15
                )
            )

            btn.pack(

                fill="x",

                padx=18,

                pady=7
            )

            self.sidebar_buttons[
                page_name
            ] = btn

        # =================================================
        # FOOTER
        # =================================================

        footer = ctk.CTkLabel(

            sidebar,

            text="Flux Assist v0.1 Beta",

            font=("Segoe UI", 12),

            text_color="#808080"
        )

        footer.pack(
            side="bottom",
            pady=20
        )

    # =====================================================
    # SIDEBAR HIGHLIGHT
    # =====================================================

    def highlight_sidebar_button(self):

        try:

            for page, button in (
                self.sidebar_buttons.items()
            ):

                if page == self.current_page:

                    button.configure(

                        fg_color="#3b82f6",

                        hover_color="#2563eb",

                        border_color="#60a5fa"
                    )

                else:

                    button.configure(

                        fg_color="#262626",

                        hover_color="#353535",

                        border_color="#3d3d3d"
                    )

        except Exception as e:

            log_error(e)

    # =====================================================
    # PAGE SWITCHER
    # =====================================================

    def switch_page(

        self,

        page_name,

        page_function
    ):

        try:

            self.current_page = page_name

            self.highlight_sidebar_button()

            self.clear_main()

            page_function(self)

        except Exception as e:

            log_error(e)

    # =====================================================
    # CLEAR MAIN FRAME
    # =====================================================

    def clear_main(self):

        try:

            for widget in (
                self.main_frame
                .winfo_children()
            ):

                widget.destroy()

        except Exception as e:

            log_error(e)


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    try:

        # =============================================
        # TRACKING SERVICE
        # =============================================

        if (
            len(sys.argv) > 1
            and sys.argv[1]
            == "--tracking-service"
        ):

            from services.tracking_service import (
                run_service
            )

            run_service()

        # =============================================
        # REMINDER SERVICE
        # =============================================

        elif (
            len(sys.argv) > 1
            and sys.argv[1]
            == "--reminder-service"
        ):

            from services.reminder_service import (
                run_service
            )

            run_service()

        # =============================================
        # NORMAL APP
        # =============================================

        else:

            app = FluxAssist()

            app.mainloop()

    except Exception as e:

        log_error(e)