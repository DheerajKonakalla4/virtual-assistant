# actions.py

import webbrowser
import subprocess
import os
import wikipedia
import pywhatkit
from speech import speak
from memory import save_memory, get_memory


# -------------------- OPEN APPLICATION -------------------- #


def open_application(command):
    app_name = command.replace("open", "").strip().lower()

    try:
        os.startfile(app_name)
        speak(f"Opening {app_name}")
        return True

    except Exception as e:
        print("App open error:", e)
        return False




# -------------------- OPEN WEBSITE -------------------- #
def open_website(command):
    site = command.replace("open", "").strip().lower()
    site = site.replace(" ", "")

    if site.startswith("http"):
        url = site
    elif "." in site:
        url = "https://" + site
    else:
        url = f"https://www.{site}.com"

    webbrowser.open(url)
    speak(f"Opening {site} in browser")



# -------------------- WIKIPEDIA -------------------- #
def search_wikipedia(query):
    try:
        clean_query = query.replace("wikipedia", "").strip()
        result = wikipedia.summary(clean_query, sentences=2)
        speak(result)
    except Exception as e:
        print("Wikipedia error:", e)
        speak("No result found.")


# -------------------- YOUTUBE -------------------- #
def play_youtube(video):
    try:
        speak("Playing on YouTube")
        pywhatkit.playonyt(video)
    except Exception as e:
        print("YouTube error:", e)
        speak("I could not play that video.")


# -------------------- WHATSAPP -------------------- #
def send_whatsapp(number, message):
    try:
        pywhatkit.sendwhatmsg_instantly(number, message, wait_time=10)
        speak("Message sent")
    except Exception as e:
        print("WhatsApp error:", e)
        speak("I could not send the message.")


# -------------------- SYSTEM CONTROL -------------------- #
def system_control(command):
    if "shutdown" in command:
        speak("Shutting down system")
        os.system("shutdown /s /t 1")

    elif "restart" in command:
        speak("Restarting system")
        os.system("shutdown /r /t 1")


# -------------------- MEMORY -------------------- #
def handle_memory(command):
    if "my name is" in command:
        name = command.replace("my name is", "").strip()
        save_memory("username", name)
        speak("Nice to meet you " + name)

    elif "what is my name" in command:
        name = get_memory("username")
        if name:
            speak("Your name is " + name)
        else:
            speak("I don't know your name yet.")
