import wave

import numpy
import sounddevice

RECORDING_FILE = "data/recording.wav"   # temporary audio file (ignored by Git)
SAMPLE_RATE = 16000                     # 16 000 samples per second: enough for a voice
TRANSCRIBE_MODEL = "gpt-transcribe"     # OpenAI speech-to-text (~$0.0045 per minute)


# Record the microphone until the user presses Enter, save it as a .wav file
def record_audio():
    chunks = []  # the audio arrives in small pieces ("chunks")

    # Called automatically by sounddevice each time a new piece of audio arrives
    def on_audio(indata, frames, time, status):
        chunks.append(indata.copy())

    # While the "with" block is open, the microphone records in the background
    with sounddevice.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="int16", callback=on_audio):
        input("Recording... press Enter to stop.")

    if not chunks:
        return None

    audio = numpy.concatenate(chunks)
    
    with wave.open(RECORDING_FILE, "wb") as file:
        file.setnchannels(1)                 # mono
        file.setsampwidth(2)                 # 2 bytes per sample (int16)
        file.setframerate(SAMPLE_RATE)       
        file.writeframes(audio.tobytes()) 

    return RECORDING_FILE


def transcribe(client, path):
    with open(path, "rb") as file:
        result = client.audio.transcriptions.create(
            model=TRANSCRIBE_MODEL,
            file=file,
            language="en", # speech in english
        )
    return result.text

# Quick test: python microphone.py  (records and saves, NO API, no credits)
if __name__ == "__main__":
    input("Press Enter and say something...")
    print("Saved to:", record_audio())
