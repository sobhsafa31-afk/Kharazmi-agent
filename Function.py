import os
import psutil
import shutil
import pyttsx3
import subprocess
from datetime import datetime

def list_files(parsed):
    path = parsed.get("path")

    try:
        files_detec = os.listdir(path)
        return files_detec

    except Exception as e:
        return f"Error : {e}"

def chat(parsed):
    return f"Kharazmi : {parsed.get('message')}"

def create_folder(parsed):
    path = parsed.get("path")

    if not path:
        return "Error: no folder path was provided."

    if os.path.exists(path):
        if os.path.isdir(path):
            return "The folder already exists."
        return "Error: a file with that name already exists."

    try:
        os.mkdir(path)
        return "The folder was created."
    except Exception as e:
        return f"Error: {e}"

def delete_file(parsed):
    path = parsed.get("path")

    try:
        os.remove(path)
        return "The file was removed."

    except Exception as e:
        return f"Error: {e}"

def create_file_text(parsed):
    path = parsed.get("path")
    content = parsed.get("content", "")

    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write(content)

        return "The file was created successfully."

    except Exception as e:
        return f"Error: {e}"

def read_file_text(parsed):
    path = parsed.get("path")

    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()

        return content

    except Exception as e:
        return f"Error: {e}"

def open_folder(parsed):
    path = parsed.get("path")

    try:
        os.startfile(path)
        return "The folder was opened successfully."

    except Exception as e:
        return f"Error: {e}"

def disk_usage(parsed):
    path = parsed.get("path", "C:\\")

    try:
        total, usage, free = shutil.disk_usage(path)

        total_gb = round(total / (1024**3))
        usage_gb = round(usage / (1024**3))
        free_gb = round(free / (1024**3))

        return path, total_gb, usage_gb, free_gb

    except Exception as e:
        return f"Error: {e}"

def ram_info(parsed):
    try:
        mem = psutil.virtual_memory()

        total_gb = round(mem.total / (1024**3))
        usage_gb = round(mem.used / (1024**3))
        free_gb = round(mem.available / (1024**3))
        percent = mem.percent

        return total_gb, usage_gb, free_gb, percent

    except Exception as e:
        return f"Error: {e}"

def speak_ai(parsed):
    message = parsed.get("message", "")
    engine = pyttsx3.init()
    engine.say(message)
    engine.runAndWait()

    return message

def open_app(parsed):
    name_app = parsed.get("name_app", "").lower().strip()

    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "cmd": "cmd.exe",
        "explorer": "explorer.exe",
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "downloads": os.path.expanduser("~\\Downloads"),
    }

    if name_app not in apps:
        return f"The program is unknown\nProgram: {name_app}"

    try:
        target = apps[name_app]

        if os.path.isdir(target):
            os.startfile(target)
        else:
            subprocess.Popen(target)

        return f"The program opened: {name_app}"

    except Exception as e:
        return f"The program could not be opened. Error: {e}"

def search_file(parsed):
    name = (parsed.get("name") or "").lower().strip()
    path = parsed.get("path")

    if not name:
        return "The file name was not specified."

    if not path or not os.path.isdir(path):
        return "The search directory does not exist or is not accessible."

    found = []

    try:
        for root, directories, files in os.walk(path):
            for file in files:
                if name in file.lower():
                    full_path = os.path.join(root, file)
                    found.append(full_path)

            if len(found) >= 20:
                break

        if not found:
            return "No matching files were found."

        return found

    except Exception as e:
        return f"Error: {e}"
