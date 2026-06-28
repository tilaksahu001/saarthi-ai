import os


def run(text):

    text = text.lower()

    if "notepad" in text:
        os.system("notepad")
        return "Opened Notepad"

    if "calculator" in text:
        os.system("calc")
        return "Opened Calculator"

    return "System plugin: no action"