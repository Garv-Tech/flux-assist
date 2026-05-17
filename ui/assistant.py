import customtkinter as ctk
import threading
import random

from zynox_core.settings import (
    get_setting,
    set_setting
)

from zynox_core.voice import (
    speak,
    listen
)

from zynox_core.utilities import (
    clear_temp,
    restart_explorer,
    empty_recycle_bin,
    open_startup
)

from zynox_core.diagnostics import (
    check_internet,
    ping_google,
    reset_network
)

from zynox_core.nlp import (
    detect_intent,
    split_commands
)

from zynox_core.logger import (
    log_error
)


# =========================================================
# SHOW ASSISTANT PAGE
# =========================================================

def show_assistant(app):

    try:

        app.current_page = "assistant"

        app.clear_main()

        # =================================================
        # HEADER
        # =================================================

        heading = ctk.CTkLabel(

            app.main_frame,

            text="Flux Assistant 🧠",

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
                "Your friendly desktop assistant."
            ),

            font=("Segoe UI", 16),

            text_color="#b0b0b0"
        )

        subtitle.pack(
            anchor="w",
            padx=30,
            pady=(0, 20)
        )

        # =================================================
        # OUTPUT BOX
        # =================================================

        app.assistant_output = ctk.CTkTextbox(

            app.main_frame,

            corner_radius=18,

            font=("Segoe UI", 15)
        )

        app.assistant_output.pack(

            fill="both",

            expand=True,

            padx=30,

            pady=(0, 15)
        )

        app.assistant_output.configure(
            state="normal"
        )

        app.assistant_output.insert(

            "end",

            (
                "⚡ Flux Assistant Ready\n\n"

                "You can ask things like:\n\n"

                "• hello\n"
                "• how are you\n"
                "• what can you do\n"
                "• tell me a joke\n"
                "• motivate me\n"
                "• clean junk files\n"
                "• refresh desktop\n"
                "• check internet\n"
                "• repair my internet\n"
                "• empty recycle bin\n"
                "• open startup folder\n"
                "• repair internet and clean junk\n"
            )
        )

        app.assistant_output.configure(
            state="disabled"
        )

        # =================================================
        # STATUS LABEL
        # =================================================

        app.assistant_status = ctk.CTkLabel(

            app.main_frame,

            text="⚡ Ready",

            font=("Segoe UI", 13),

            text_color="#8a8a8a"
        )

        app.assistant_status.pack(

            anchor="w",

            padx=35,

            pady=(0, 12)
        )

        # =================================================
        # INPUT AREA
        # =================================================

        bottom_frame = ctk.CTkFrame(

            app.main_frame,

            fg_color="transparent"
        )

        bottom_frame.pack(

            fill="x",

            padx=30,

            pady=(0, 25)
        )

        app.assistant_input = ctk.CTkEntry(

            bottom_frame,

            placeholder_text=(
                "Type a command..."
            ),

            height=52,

            corner_radius=14,

            font=("Segoe UI", 15)
        )

        app.assistant_input.pack(

            side="left",

            fill="x",

            expand=True,

            padx=(0, 10)
        )

        app.assistant_input.bind(

            "<Return>",

            lambda event:
            process_command(app)
        )

        # =================================================
        # SEND BUTTON
        # =================================================

        send_btn = ctk.CTkButton(

            bottom_frame,

            text="Send",

            width=90,

            height=52,

            corner_radius=14,

            font=("Segoe UI Semibold", 15),

            command=lambda:
            process_command(app)
        )

        send_btn.pack(side="left")

        # =================================================
        # VOICE BUTTON
        # =================================================

        voice_btn = ctk.CTkButton(

            bottom_frame,

            text="🎤",

            width=52,

            height=52,

            corner_radius=14,

            font=("Segoe UI", 18),

            command=lambda:
            start_voice_thread(app)
        )

        voice_btn.pack(
            side="left",
            padx=(10, 0)
        )

        # =================================================
        # NARRATION SWITCH
        # =================================================

        app.narration_enabled = (
            ctk.BooleanVar(

                value=get_setting(
                    "narration"
                )
            )
        )

        narration_switch = ctk.CTkSwitch(

            bottom_frame,

            text="Narration",

            variable=app.narration_enabled,

            command=lambda:
            toggle_narration(app),

            font=("Segoe UI", 13)
        )

        narration_switch.pack(
            side="left",
            padx=(15, 0)
        )

    except Exception as e:

        log_error(e)


# =========================================================
# SAFE OUTPUT APPEND
# =========================================================

def append_output(app, text):

    try:

        if not (
            app.assistant_output
            .winfo_exists()
        ):
            return

        app.assistant_output.configure(
            state="normal"
        )

        app.assistant_output.insert(
            "end",
            text
        )

        app.assistant_output.see("end")

        app.assistant_output.configure(
            state="disabled"
        )

    except Exception as e:

        log_error(e)


# =========================================================
# UPDATE STATUS
# =========================================================

def set_status(

    app,

    text,

    color="#8a8a8a"
):

    try:

        if (
            app.assistant_status
            .winfo_exists()
        ):

            app.assistant_status.configure(

                text=text,

                text_color=color
            )

    except Exception as e:

        log_error(e)


# =========================================================
# PROCESS COMMAND
# =========================================================

def process_command(app):

    try:

        raw_command = (

            app.assistant_input
            .get()
            .strip()
            .lower()
        )

        if not raw_command:
            return

        # =================================================
        # STATUS
        # =================================================

        set_status(

            app,

            "⚡ Processing...",

            "#facc15"
        )

        # =================================================
        # USER MESSAGE
        # =================================================

        append_output(

            app,

            f"\n🧑 You: {raw_command}\n"
        )

        # =================================================
        # SPLIT COMMANDS
        # =================================================

        commands = split_commands(
            raw_command
        )

        all_responses = []

        # =================================================
        # PROCESS EACH COMMAND
        # =================================================

        for command in commands:

            intent = detect_intent(
                command
            )

            response = (
                "I couldn't understand "
                "that yet ⚡"
            )

            # =============================================
            # INTERNET
            # =============================================

            if intent == "check_internet":

                _, response = (
                    check_internet()
                )

            elif intent == "ping_google":

                _, response = (
                    ping_google()
                )

            elif intent == "repair_internet":

                _, response = (
                    reset_network()
                )

            # =============================================
            # STORAGE
            # =============================================

            elif intent == "clean_temp":

                _, response = (
                    clear_temp()
                )

            elif intent == "empty_recycle_bin":

                _, response = (
                    empty_recycle_bin()
                )

            elif intent == "open_startup":

                _, response = (
                    open_startup()
                )

            # =============================================
            # DESKTOP
            # =============================================

            elif intent == "restart_explorer":

                _, response = (
                    restart_explorer()
                )

            # =============================================
            # CONVERSATION
            # =============================================

            elif intent == "greeting":

                greetings = [

                    "Hello 👋 Nice to see you.",

                    "Hey there ⚡",

                    "Hi 👋 How can I help?",

                    "Welcome back 👌"
                ]

                response = random.choice(
                    greetings
                )

            elif intent == "how_are_you":

                responses = [

                    "I'm doing great ⚡",

                    "Running smoothly 👌",

                    "All systems operational 🚀",

                    "Feeling productive today 😄"
                ]

                response = random.choice(
                    responses
                )

            elif intent == "thanks":

                responses = [

                    "You're welcome 👌",

                    "Happy to help ⚡",

                    "Anytime 😄"
                ]

                response = random.choice(
                    responses
                )

            elif intent == "who_are_you":

                response = (

                    "I'm Flux Assist, "
                    "your personal desktop assistant."
                )

            elif intent == "what_can_you_do":

                response = (

                    "I can help with "
                    "system cleanup, internet "
                    "repair, reminders, "
                    "desktop tools, and more ⚡"
                )

            elif intent == "motivate_me":

                motivational = [

                    "Discipline beats motivation.",

                    "Every strong system starts small ⚡",

                    "Consistency creates results.",

                    "You are building real software now 👌"
                ]

                response = random.choice(
                    motivational
                )

            elif intent == "tell_joke":

                jokes = [

                    "Why do programmers hate nature? Too many bugs 🐛",

                    "Debugging is like being the detective and criminal at the same time.",

                    "I told my code to behave. It threw an exception."
                ]

                response = random.choice(
                    jokes
                )

            all_responses.append(
                response
            )

        # =================================================
        # FINAL RESPONSE
        # =================================================

        final_response = "\n".join(
            all_responses
        )

        append_output(

            app,

            f"\n⚡ Flux: {final_response}\n"
        )

        # =================================================
        # VOICE OUTPUT
        # =================================================

        if app.narration_enabled.get():

            speak(final_response)

        # =================================================
        # RESET INPUT
        # =================================================

        app.assistant_input.delete(
            0,
            "end"
        )

        # =================================================
        # READY STATUS
        # =================================================

        set_status(

            app,

            "✅ Ready",

            "#4ade80"
        )

    except Exception as e:

        set_status(

            app,

            "❌ Error occurred",

            "#ef4444"
        )

        log_error(e)


# =========================================================
# START VOICE THREAD
# =========================================================

def start_voice_thread(app):

    thread = threading.Thread(

        target=lambda:
        voice_input(app),

        daemon=True
    )

    thread.start()


# =========================================================
# VOICE INPUT
# =========================================================

def voice_input(app):

    try:

        set_status(

            app,

            "🎤 Listening...",

            "#60a5fa"
        )

        append_output(
            app,
            "\n🎤 Listening...\n"
        )

        command = listen()

        if not command:

            append_output(

                app,

                (
                    "\n❌ I couldn't "
                    "hear clearly.\n"
                )
            )

            set_status(

                app,

                "❌ Voice input failed",

                "#ef4444"
            )

            return

        app.assistant_input.delete(
            0,
            "end"
        )

        app.assistant_input.insert(
            0,
            command
        )

        process_command(app)

    except Exception as e:

        append_output(

            app,

            (
                "\n❌ Microphone error.\n"
                "Check microphone access "
                "in Windows settings.\n"
            )
        )

        set_status(

            app,

            "❌ Microphone error",

            "#ef4444"
        )

        log_error(e)


# =========================================================
# TOGGLE NARRATION
# =========================================================

def toggle_narration(app):

    try:

        value = (
            app.narration_enabled.get()
        )

        set_setting(
            "narration",
            value
        )

    except Exception as e:

        log_error(e)