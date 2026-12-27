import mlx_whisper
import sounddevice as sd

SAMPLE_RATE = 16000
MODEL = "mlx-community/whisper-large-v3-turbo"


def record(seconds=4):
    audio = sd.rec(seconds * SAMPLE_RATE, samplerate=SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    return audio.flatten()


def transcribe(audio):
    result = mlx_whisper.transcribe(audio, path_or_hf_repo=MODEL, language="en")
    return result["text"].strip()


if __name__ == "__main__":
    print("Speak now...")
    audio = record()
    print("Whisper heard:", transcribe(audio))
    