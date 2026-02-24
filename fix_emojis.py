import os

files = [
    r'd:\karon\diagnostic.py', 
    r'd:\karon\client\hybrid_cli.py', 
    r'd:\karon\backend\voice\wake_word.py', 
    r'd:\karon\backend\voice\stt.py'
]

replacements = {
    '✅': '[OK]',
    '❌': '[FAIL]',
    '🎙': '[MIC]'
}

for f in files:
    if os.path.exists(f):
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
        for k, v in replacements.items():
            content = content.replace(k, v)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
print("Finished replacement")
