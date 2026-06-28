from core.brain_core import brain_core
from core.memory_manager import memory_manager


def main():

    while True:

        print("\n--- SAARTHI AI ---")
        print("1. Voice Chat")
        print("2. Memory")
        print("3. Exit")

        choice = input("Select: ")

        if choice == "1":

            from tools.voice import listen, speak

            msg = listen()

            if not msg:
                print("Could not hear you")
                continue

            response = brain_core.process(msg)

            print("AI:", response)
            speak(response)

        elif choice == "2":
            print(memory_manager.get_all_memory())

        elif choice == "3":
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()