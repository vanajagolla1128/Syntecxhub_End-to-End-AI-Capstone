import webbrowser
import datetime

def execute(command):

    if "time" in command:
        return "Time: " + datetime.datetime.now().strftime("%H:%M")

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    elif "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    elif "search" in command:
        query = command.replace("search", "")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return "Searching " + query

    elif "hello" in command:
        return "Hello! I am your assistant"

    return "Command not recognized"