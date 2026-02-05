def process(command: str):
    command = command.lower().strip()

    open_words = ["open", "launch", "start"]

    for word in open_words:
        if command.startswith(word):
            rest = command.replace(word, "").strip()

            if "and search" in rest:
                app, query = rest.split("and search", 1)
                return "OPEN_AND_SEARCH", (app.strip(), query.strip())

            return "OPEN_APP", rest

    if "remember" in command:
        return "REMEMBER", command.replace("remember", "").strip()

    if "my name" in command and "what" in command:
        return "RECALL", "name"

    if "time" in command:
        return "GET_TIME", None

    if "date" in command:
        return "GET_DATE", None

    if command.startswith("search"):
        return "WEB_SEARCH", command.replace("search", "").strip()

    return "UNKNOWN", None
