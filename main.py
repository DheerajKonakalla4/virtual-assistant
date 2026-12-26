# main.py

from speech import speak, listen
from brain import generate_response
from actions import (
    open_application,
    open_website,
    search_wikipedia,
    play_youtube,
    system_control,
    handle_memory
)

def assistant():
    speak("Hello! I am your local AI assistant.")

    while True:
        command = listen()

        if not command:
            continue

        # ---- EXIT ----
        if "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        # ---- OPEN COMMANDS ----
        elif command.startswith("open"):
            success = open_application(command)

            # If app not found → open website instead
            if not success:
                open_website(command)

        # ---- WIKIPEDIA ----
        elif "wikipedia" in command:
            query = command.replace("wikipedia", "").strip()
            search_wikipedia(query)

        # ---- YOUTUBE ----
        elif command.startswith("play"):
            video = command.replace("play", "").strip()
            play_youtube(video)

        # ---- SYSTEM CONTROL ----
        elif "shutdown" in command or "restart" in command:
            system_control(command)

        # ---- MEMORY ----
        elif "my name is" in command or "what is my name" in command:
            handle_memory(command)

        # ---- GENERAL AI CHAT ----
        else:
            response = generate_response(command)
            speak(response)

if __name__ == "__main__":
    assistant()
