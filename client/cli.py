import requests

while True:
    text = input("You: ")
    if text == "exit":
        break

    res = requests.post(
        "http://localhost:8000/chat",
        params={"user_input": text}
    )
    print("KARON:", res.json()["response"])
