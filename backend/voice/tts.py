import pyttsx3
import threading
import queue

tts_queue = queue.Queue()

def _tts_worker():
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    
    while True:
        text = tts_queue.get()
        if text is None:
            break
        engine.say(text)
        engine.runAndWait()
        tts_queue.task_done()

# Start background worker thread
threading.Thread(target=_tts_worker, daemon=True).start()

def speak(text):
    print("🔊 KARON Speaking...")
    tts_queue.put(text)
