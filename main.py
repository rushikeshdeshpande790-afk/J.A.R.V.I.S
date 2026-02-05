from brain import process
from voice import listen, speak
from skills.system import open_app, get_time, get_date
from skills.web import web_search
from memory import remember, recall
from ai_brain import ask_ai


def run_jarvis():
    speak("Jarvis smart mode activated")

    while True:
        command = listen()

        if not command:
            continue

        if "exit" in command or "shutdown" in command:
            speak("Goodbye")
            break

        intent, data = process(command)

        if intent == "OPEN_APP":
            response = open_app(data)

        elif intent == "OPEN_AND_SEARCH":
            app, query = data
            open_app(app)
            response = web_search(query)

        elif intent == "REMEMBER":
            if "my name is" in data:
                name = data.replace("my name is", "").strip()
                remember("name", name)
                response = f"I will remember your name is {name}"
            else:
                response = ask_ai(command)


        elif intent == "RECALL":
            value = recall(data)
            if value:
                response = f"Your {data} is {value}"
            else:
                response = ask_ai(command)
                

        elif intent == "GET_TIME":
            response = f"The time is {get_time()}"

        elif intent == "GET_DATE":
            response = f"Today's date is {get_date()}"

        elif intent == "WEB_SEARCH":
            response = web_search(data)

        else:
            response = ask_ai(command)
        speak(response)

if __name__ == "__main__":
    run_jarvis()
 