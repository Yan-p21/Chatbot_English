import pyttsx3

VOICE_NAME = "Zira"  # English voice installed on Windows ("Zira" = US, "Hazel" = UK)
SPEECH_RATE = 190    # words per minute (default is ~200, slower is easier to understand)


# Read text aloud with an English Windows voice (free, offline)
def speak(text):
    engine = pyttsx3.init()  # new engine each time (reusing it can stay silent on Windows)
    voices = engine.getProperty("voices")  # lists all voices installed on Windows

    for voice in voices:
        if VOICE_NAME in voice.name:
            engine.setProperty("voice", voice.id)  # use the English voice
            break

    engine.setProperty("rate", SPEECH_RATE)  # speaking speed

    engine.say(text)  # queue the text
    engine.runAndWait()  # speak and wait until finished

# # Quick test: python voice.py  (no API, no credits)
# if __name__ == "__main__":
#     speak("Hello Yan! I am FRIDAY, your English tutor. What are you doing today?")
