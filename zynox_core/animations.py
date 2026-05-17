def fade_in(app, window, alpha=0.0, step=0.05):

    """
    Smoothly fades in a CTk window.
    """

    try:

        if not window.winfo_exists():
            return

        if alpha < 1.0:

            alpha += step

            window.attributes(
                "-alpha",
                alpha
            )

            app.after(

                20,

                lambda: fade_in(
                    app,
                    window,
                    alpha,
                    step
                )
            )

    except:
        pass


# =========================================================
# ANIMATE VALUE
# =========================================================

def animate_value(

    app,
    label,
    target,
    suffix="%"
):

    """
    Smoothly animates number labels.

    Example:
        20% -> 75%
    """

    try:

        current_text = (
            label.cget("text")
        )

        current = int(

            current_text.replace(
                suffix,
                ""
            )
        )

    except:

        current = 0

    step = (
        1
        if target > current
        else -1
    )

    def animate():

        nonlocal current

        try:

            # Widget destroyed

            if not label.winfo_exists():
                return

            # Animation finished

            if current == target:
                return

            current += step

            label.configure(
                text=f"{current}{suffix}"
            )

            # Safe callback

            if label.winfo_exists():

                app.after(
                    10,
                    animate
                )

        except:
            return

    animate()


# =========================================================
# SLIDE WIDGET
# =========================================================

def slide_widget_y(

    app,
    widget,
    start_y,
    end_y,
    step=5
):

    """
    Smooth vertical slide animation.
    """

    current_y = start_y

    direction = (
        1
        if end_y > start_y
        else -1
    )

    def animate():

        nonlocal current_y

        try:

            if not widget.winfo_exists():
                return

            if (

                direction == 1
                and current_y >= end_y

            ) or (

                direction == -1
                and current_y <= end_y
            ):

                widget.place(y=end_y)

                return

            current_y += (
                step * direction
            )

            widget.place(y=current_y)

            if widget.winfo_exists():

                app.after(
                    10,
                    animate
                )

        except:
            return

    animate()


# =========================================================
# BUTTON PULSE
# =========================================================

def pulse_button(

    app,
    button,
    normal_color="#262626",
    pulse_color="#3a3a3a"
):

    """
    Simple pulse hover effect.
    """

    def pulse_on():

        try:

            if button.winfo_exists():

                button.configure(
                    fg_color=pulse_color
                )

        except:
            pass

    def pulse_off():

        try:

            if button.winfo_exists():

                button.configure(
                    fg_color=normal_color
                )

        except:
            pass

    try:

        button.bind(
            "<Enter>",
            lambda e: pulse_on()
        )

        button.bind(
            "<Leave>",
            lambda e: pulse_off()
        )

    except:
        pass