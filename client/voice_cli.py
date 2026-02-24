import sys
sys.path.append(".")

import requests
from backend.voice.stt import listen
from backend.voice.tts import speak
from backend.voice.wake_word import wait_for_wake_word

print("🚀 KARON Voice Mode Started")

while True:
    try:
        wait_for_wake_word()

        speak("Yes Dinesh, I am listening")

        text = listen()

        print("You said:", text)

        res = requests.post(
            "http://127.0.0.1:8002/chat",
            params={"user_input": text}
        )

        reply = res.json()["response"]

        print("KARON:", reply)

        speak(reply)

    except Exception as e:
        print("Error:", e)
