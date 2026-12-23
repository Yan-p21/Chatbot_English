import pyttsx3  # offline Windows voices (fallback)
import edge_tts  # natural Microsoft voices, online (Ava)
from playsound3 import playsound  # plays an audio file and waits until it ends

VOICE_NAME = "Zira"  # English voice installed on Windows ("Zira" = US, "Hazel" = UK)
SPEECH_RATE = 190    # words per minute (default is ~200, slower is easier to understand)

ONLINE_VOICE = "en-US-AvaNeural"  # natural Microsoft voice used by edge-tts (needs internet)
SPEECH_FILE = "data/speech.mp3"   # FRIDAY's last answer as audio (overwritten each time)


# Read text aloud with Ava (natural, online); falls back to the Windows voice
def speak(text):
    try:
        communicate = edge_tts.Communicate(text, ONLINE_VOICE)
        communicate.save_sync(SPEECH_FILE)

        playsound(SPEECH_FILE)
    except Exception:  # no internet or service refused: use the offline voice
        print("(Ava unavailable, using the Windows voice)")
        speak_windows(text)


# Fallback voice: read text aloud with an offline Windows voice (Zira), used when Ava is unavailable
def speak_windows(text):
    engine = pyttsx3.init()  # new engine each time (reusing it can stay silent on Windows)
    voices = engine.getProperty("voices")  # lists all voices installed on Windows

    for voice in voices:
        if VOICE_NAME in voice.name:
            engine.setProperty("voice", voice.id)  # use the English voice
            break

    engine.setProperty("rate", SPEECH_RATE)  # speaking speed

    engine.say(text)  # queue the text
    engine.runAndWait()  # speak and wait until finished


# Quick test: python voice.py  (no OpenAI API, no credits)
if __name__ == "__main__":
    speak("Hi! I'm FRIDAY, your English tutor. How are you doing today?")
