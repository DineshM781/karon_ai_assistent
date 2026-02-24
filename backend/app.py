from fastapi import FastAPI
from .llm.ollama_client import ask_llm
from .llm.prompt import SYSTEM_PROMPT
from .nlp.intent_router import route_intent
from .action.system_actions import handle_system_action
from backend.memory.language_state import set_language, get_language

app = FastAPI()

@app.post("/chat")
def chat(user_input: str):

    text = user_input.lower().strip()

    # -------------------------
    # LANGUAGE SWITCH
    # -------------------------

    if text == "tamil":
        set_language("ta")
        return {"response": "சரி, இனிமேல் நான் தமிழில் பேசுவேன்"}

    if text == "english":
        set_language("en")
        return {"response": "Okay, I will speak in English"}

    # -------------------------
    # 🚨 ACTION ENGINE FIRST 🚨
    # -------------------------

    action_result = handle_system_action(text)

    if action_result is not None:
        print("⚙ ACTION EXECUTED:", action_result)
        return {"response": action_result}

    # -------------------------
    # LLM ONLY IF NO ACTION
    # -------------------------

    lang = get_language()

    if lang == "ta":
        system_prompt = SYSTEM_PROMPT + "\nReply ONLY in Tamil."
    else:
        system_prompt = SYSTEM_PROMPT + "\nReply ONLY in English."

    prompt = system_prompt + "\nUser: " + user_input

    reply = ask_llm(prompt)

    return {"response": reply}