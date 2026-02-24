import sys
sys.path.append(".")

import threading
import requests

from backend.voice.stt import listen
from backend.voice.tts import speak

SERVER = "http://127.0.0.1:8000/chat"

voice_enabled = True


def voice_loop():
    global voice_enabled

    while True:
        if voice_enabled:
            try:
                text = listen()
                print("\n[MIC] Voice:", text)

                send_to_karon(text)

            except Exception as e:
                print("Voice Error:", e)


def send_to_karon(text):
    res = requests.post(
        SERVER,
        params={"user_input": text}
    )

    reply = res.json()["response"]

    print("\n🤖 KARON:", reply)

    speak(reply)


print("🚀 KARON Hybrid Mode Started")
print("Type OR Speak anytime")
print("Commands: /voice_off , /voice_on , /exit")

threading.Thread(target=voice_loop, daemon=True).start()


while True:
    text = input("\n⌨ You: ")

    if text == "/exit":
        break

    if text == "/voice_off":
        voice_enabled = False
        print("[MIC] Voice Disabled")
        continue

    if text == "/voice_on":
        voice_enabled = True
        print("[MIC] Voice Enabled")
        continue

    send_to_karon(text)
