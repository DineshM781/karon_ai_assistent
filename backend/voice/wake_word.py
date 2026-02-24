from backend.voice.stt import listen

WAKE_WORDS = [
    "hey karon",
    "hi karon",
    "karon"
]

def wait_for_wake_word():
    print("👂 Waiting for Wake Word...")

    while True:
        text = listen()

        print("Heard:", text)

        for word in WAKE_WORDS:
            if word in text.lower():
                print("[OK] Wake word detected!")
                return True
