import customtkinter as ctk
import psutil

from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg
)

from matplotlib.figure import Figure

from zynox_core.logger import log_error


# =========================================================
# GRAPH DATA
# =========================================================

cpu_data = [0] * 30
ram_data = [0] * 30


# =========================================================
# SHOW PERFORMANCE PAGE
# =========================================================

def show_performance(app):

    try:

        app.current_page = "performance"

        app.clear_main()

        # ---------------- HEADER ----------------

        heading = ctk.CTkLabel(
            app.main_frame,
            text="Performance Monitor 📊",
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
                "Live system performance "
                "monitoring."
            ),
            font=("Segoe UI", 16),
            text_color="#b0b0b0"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 25)
        )

        # ---------------- STATS FRAME ----------------

        stats_frame = ctk.CTkFrame(
            app.main_frame,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            padx=30,
            pady=(0, 20)
        )

        # CPU CARD
        app.cpu_live_label = create_stat_card(
            stats_frame,
            "CPU Usage",
            "0%"
        )

        app.cpu_live_label.pack(
            side="left",
            expand=True,
            fill="both",
            padx=(0, 10)
        )

        # RAM CARD
        app.ram_live_label = create_stat_card(
            stats_frame,
            "RAM Usage",
            "0%"
        )

        app.ram_live_label.pack(
            side="left",
            expand=True,
            fill="both",
            padx=(10, 0)
        )

        # ---------------- GRAPH FRAME ----------------

        graph_frame = ctk.CTkFrame(
            app.main_frame,
            corner_radius=20,
            fg_color="#1b1b1b"
        )

        graph_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 25)
        )

        # ---------------- MATPLOTLIB FIGURE ----------------

        fig = Figure(
            figsize=(7, 4),
            dpi=100
        )

        fig.patch.set_facecolor(
            "#1b1b1b"
        )

        ax = fig.add_subplot(111)

        ax.set_facecolor("#1b1b1b")

        ax.tick_params(colors="white")

        ax.spines["bottom"].set_color(
            "white"
        )

        ax.spines["left"].set_color(
            "white"
        )

        ax.spines["top"].set_color(
            "#1b1b1b"
        )

        ax.spines["right"].set_color(
            "#1b1b1b"
        )

        canvas = FigureCanvasTkAgg(
            fig,
            master=graph_frame
        )

        canvas_widget = (
            canvas.get_tk_widget()
        )

        canvas_widget.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        # ---------------- START UPDATES ----------------

        update_graph(
            app,
            ax,
            fig,
            canvas
        )

    except Exception as e:

        log_error(e)


# =========================================================
# CREATE STAT CARD
# =========================================================

def create_stat_card(parent, title, value):

    card = ctk.CTkFrame(
        parent,
        corner_radius=18,
        fg_color="#1b1b1b"
    )

    title_label = ctk.CTkLabel(
        card,
        text=title,
        font=("Segoe UI Semibold", 16)
    )

    title_label.pack(
        anchor="w",
        padx=18,
        pady=(18, 5)
    )

    value_label = ctk.CTkLabel(
        card,
        text=value,
        font=("Segoe UI Bold", 36)
    )

    value_label.pack(
        anchor="w",
        padx=18,
        pady=(0, 18)
    )

    return value_label


# =========================================================
# UPDATE GRAPH
# =========================================================

def update_graph(
    app,
    ax,
    fig,
    canvas
):

    try:

        # Stop updates if page changed
        if (
            app.current_page
            != "performance"
        ):
            return

        # ---------------- LIVE DATA ----------------

        cpu = int(
            psutil.cpu_percent()
        )

        ram = int(
            psutil.virtual_memory().percent
        )

        # ---------------- UPDATE LABELS ----------------

        app.cpu_live_label.configure(
            text=f"{cpu}%"
        )

        app.ram_live_label.configure(
            text=f"{ram}%"
        )

        # ---------------- UPDATE DATA ----------------

        cpu_data.append(cpu)
        cpu_data.pop(0)

        ram_data.append(ram)
        ram_data.pop(0)

        # ---------------- DRAW GRAPH ----------------

        ax.clear()

        ax.set_facecolor("#1b1b1b")

        ax.plot(
            cpu_data,
            linewidth=2,
            label="CPU"
        )

        ax.plot(
            ram_data,
            linewidth=2,
            label="RAM"
        )

        ax.set_ylim(0, 100)

        ax.tick_params(colors="white")

        ax.legend()

        fig.patch.set_facecolor(
            "#1b1b1b"
        )

        canvas.draw()

        # ---------------- LOOP ----------------

        app.after(
            1000,
            lambda: update_graph(
                app,
                ax,
                fig,
                canvas
            )
        )

    except Exception as e:

        log_error(e)