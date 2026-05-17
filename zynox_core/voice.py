import os
import tempfile

import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import pyttsx3

from zynox_core.logger import (
    log_error
)


# =========================================================
# TEXT TO SPEECH
# =========================================================

engine = pyttsx3.init()

engine.setProperty(
    "rate",
    175
)


def speak(text):

    try:

        engine.say(text)

        engine.runAndWait()

    except Exception as e:

        log_error(e)


# =========================================================
# RECORD AUDIO
# =========================================================

def record_audio(

    duration=5,

    sample_rate=44100
):

    try:

        recording = sd.rec(

            int(duration * sample_rate),

            samplerate=sample_rate,

            channels=1,

            dtype="float32"
        )

        sd.wait()

        temp_file = tempfile.NamedTemporaryFile(

            delete=False,

            suffix=".wav"
        )

        sf.write(

            temp_file.name,

            recording,

            sample_rate
        )

        return temp_file.name

    except Exception as e:

        log_error(e)

        return None


# =========================================================
# SPEECH TO TEXT
# =========================================================

def listen():

    try:

        audio_path = record_audio()

        if not audio_path:
            return None

        recognizer = sr.Recognizer()

        with sr.AudioFile(
            audio_path
        ) as source:

            audio = recognizer.record(
                source
            )

        text = recognizer.recognize_google(
            audio
        )

        # Cleanup temp file

        try:
            os.remove(audio_path)
        except:
            pass

        return text.lower()

    except Exception as e:

        log_error(e)

        return None