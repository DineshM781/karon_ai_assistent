import os
import platform
import psutil

SYSTEM = platform.system()

# -------------------------
# OPEN APPLICATIONS
# -------------------------

def open_chrome():
    if SYSTEM == "Windows":
        os.system("start chrome")
        return "Chrome opened successfully"

def open_edge():
    if SYSTEM == "Windows":
        os.system("start msedge")
        return "Edge opened successfully"

def open_vscode():
    if SYSTEM == "Windows":
        os.system("start code")
        return "VS Code opened"

def open_antigravity():
    if SYSTEM == "Windows":
        os.system("start antigravity")
        return "Antigravity opened"

def open_notepad():
    if SYSTEM == "Windows":
        os.system("start notepad")
        return "Notepad opened"

def open_calculator():
    if SYSTEM == "Windows":
        os.system("start calc")
        return "Calculator opened"

# -------------------------
# SYSTEM STATUS
# -------------------------

def check_battery():
    try:
        battery = psutil.sensors_battery()
        if battery:
            return f"Battery is at {battery.percent} percent"
        return "Cannot read battery status"
    except Exception as e:
        return "Error reading battery status"

def check_cpu():
    try:
        cpu = psutil.cpu_percent()
        return f"CPU usage is {cpu} percent"
    except:
        return "Cannot read CPU status"

def check_ram():
    try:
        ram = psutil.virtual_memory().percent
        return f"RAM usage is {ram} percent"
    except:
        return "Cannot read RAM status"

# -------------------------
# SYSTEM CONTROL
# -------------------------

def shutdown_system():
    if SYSTEM == "Windows":
        os.system("shutdown /s /t 5")
        return "Shutting down your system"

def restart_system():
    if SYSTEM == "Windows":
        os.system("shutdown /r /t 5")
        return "Restarting your system"

def sleep_system():
    if SYSTEM == "Windows":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return "Putting system to sleep"

def lock_screen():
    if SYSTEM == "Windows":
        os.system("rundll32.exe user32.dll,LockWorkStation")
        return "Screen locked"

# -------------------------
# MEDIA/VOLUME CONTROL
# -------------------------

def change_volume(action):
    if SYSTEM == "Windows":
        try:
            # 175 is Volume Up, 174 is Volume Down, 173 is Volume Mute
            if action == 'up':
                os.system("powershell -c (new-object -com wscript.shell).SendKeys([char]175)")
                return "Volume increased"
            elif action == 'down':
                os.system("powershell -c (new-object -com wscript.shell).SendKeys([char]174)")
                return "Volume decreased"
            elif action == 'mute':
                os.system("powershell -c (new-object -com wscript.shell).SendKeys([char]173)")
                return "Volume muted/unmuted"
        except:
            pass
    return "Could not change volume"

# -------------------------
# FOLDERS
# -------------------------

def open_downloads():
    if SYSTEM == "Windows":
        os.system("start shell:Downloads")
        return "Opening Downloads folder"

def open_documents():
    if SYSTEM == "Windows":
        os.system("start shell:Documents")
        return "Opening Documents folder"

# -------------------------
# ACTION ROUTER
# -------------------------

def handle_system_action(text):

    text = text.lower().strip()

    # -------------------------
    # MEDIA / VOLUME
    # -------------------------
    if "volume" in text:
        if "up" in text or "increase" in text:
            return change_volume("up")

        if "down" in text or "decrease" in text:
            return change_volume("down")

        if "mute" in text:
            return change_volume("mute")

    # -------------------------
    # SYSTEM CONTROL
    # -------------------------
    if "lock" in text:
        return lock_screen()

    if "shutdown" in text and ("system" in text or "laptop" in text):
        return shutdown_system()

    if "restart" in text:
        return restart_system()

    if "sleep" in text:
        return sleep_system()

    # -------------------------
    # OPEN APPLICATIONS
    # -------------------------
    if "open" in text or "launch" in text or "start" in text:

        if "chrome" in text:
            return open_chrome()

        if "edge" in text:
            return open_edge()

        if "vscode" in text or "vs code" in text:
            return open_vscode()

        if "notepad" in text:
            return open_notepad()

        if "calculator" in text:
            return open_calculator()

        if "anti gravity" in text:
            return open_antigravity()

    # -------------------------
    # SYSTEM STATUS
    # -------------------------
    if "battery" in text:
        return check_battery()

    if "cpu" in text:
        return check_cpu()

    if "ram" in text or "memory" in text:
        return check_ram()

    # -------------------------
    # FOLDERS
    # -------------------------
    if "open" in text:

        if "downloads" in text:
            return open_downloads()

        if "documents" in text:
            return open_documents()

    return None