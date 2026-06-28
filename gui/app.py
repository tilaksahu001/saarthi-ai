import tkinter as tk
from core.brain import brain


class App:

    def __init__(self, root):

        self.root = root
        self.root.title("Saarthi AI")
        self.root.geometry("500x600")

        self.chat_box = tk.Text(root, bg="black", fg="white")
        self.chat_box.pack(expand=True, fill="both")

        self.entry = tk.Entry(root)
        self.entry.pack(fill="x")

        self.button = tk.Button(root, text="Send", command=self.send)
        self.button.pack()

    def send(self):

        user_text = self.entry.get()
        self.entry.delete(0, tk.END)

        self.chat_box.insert(tk.END, f"You: {user_text}\n")

        response = brain.process(user_text)

        self.chat_box.insert(tk.END, f"AI: {response}\n\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()