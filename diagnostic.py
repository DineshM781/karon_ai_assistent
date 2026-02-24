
import sys
import os

print("--- Diagnostic Script Start ---")

try:
    print("Checking backend imports...")
    from backend.app import app
    print("[OK] backend.app imported successfully")
except Exception as e:
    print(f"[FAIL] Error importing backend.app: {e}")
    import traceback
    traceback.print_exc()

try:
    print("Checking Vosk model path...")
    from backend.voice.stt import model
    print("[OK] Vosk model initialized successfully")
except Exception as e:
    print(f"[FAIL] Error initializing Vosk model: {e}")

try:
    print("Checking Ollama connection...")
    import requests
    OLLAMA_URL = "http://localhost:11434/api/generate"
    response = requests.get("http://localhost:11434/api/tags")
    if response.status_code == 200:
        print("[OK] Ollama is running")
    else:
        print(f"[FAIL] Ollama returned status {response.status_code}")
except Exception as e:
    print(f"[FAIL] Ollama connection failed: {e}")

print("--- Diagnostic Script End ---")
