from core.brain import brain
from tools.voice import listen, speak


speak("Saarthi AI is now active")

while True:

    text = listen()

    if not text:
        continue

    if "exit" in text.lower():
        speak("Goodbye")
        break

    response = brain.process(text)

    speak(response)