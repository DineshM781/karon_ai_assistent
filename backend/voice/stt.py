import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer, SetLogLevel

SetLogLevel(-1) # Hide noisy C++ logs

q = queue.Queue()

# [OK] Your path is correct
model = Model(r"D:\karon\models\vosk-en")

def callback(indata, frames, time, status):
    if status:
        print(status)
    q.put(bytes(indata))

def listen():
    samplerate = 16000
    rec = KaldiRecognizer(model, samplerate)

    print("[MIC] Listening... Speak now")

    with sd.RawInputStream(
        samplerate=samplerate,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    ):
        while True:
            data = q.get()

            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "")

                if text:
                    return text
