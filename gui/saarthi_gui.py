"""
Saarthi AI V8
saarthi_gui.py (FINAL STABLE VERSION)

Clean GUI connected with Brain system.
"""

import threading
import customtkinter as ctk

from brain import Brain
from core.memory_manager import memory_manager

# =========================
# INIT UI
# =========================

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Saarthi AI V8")
app.geometry("900x650")

# SINGLE BRAIN INSTANCE (IMPORTANT FIX)
brain = Brain()

# =========================
# TITLE
# =========================

title = ctk.CTkLabel(
    app,
    text="🤖 Saarthi AI V8",
    font=("Arial", 26)
)
title.pack(pady=15)

# =========================
# CHAT BOX
# =========================

chat_box = ctk.CTkTextbox(app, width=800, height=450)
chat_box.pack(pady=10)

chat_box.insert("end", "🤖 Saarthi AI Ready...\n\n")

# =========================
# INPUT BOX
# =========================

entry = ctk.CTkEntry(app, width=650)
entry.pack(pady=10)

# =========================
# MESSAGE HANDLER
# =========================

def process_message(user_text):
    try:
        if not user_text:
            return

        chat_box.insert("end", f"You: {user_text}\n")
        chat_box.insert("end", "🔎 Thinking...\n\n")

        reply = brain.chat(user_text)

        chat_box.insert("end", f"Saarthi: {reply}\n\n")

        # show memory (optional debug view)
        memory = memory_manager.get_all_memory()
        chat_box.insert("end", f"Memory: {memory}\n\n")

        chat_box.see("end")

    except Exception as e:
        chat_box.insert("end", f"Error: {str(e)}\n\n")


# =========================
# SEND FUNCTION (THREAD SAFE)
# =========================

def send_message():
    user_text = entry.get().strip()
    entry.delete(0, "end")

    thread = threading.Thread(
        target=process_message,
        args=(user_text,),
        daemon=True
    )
    thread.start()


# =========================
# BUTTON
# =========================

send_btn = ctk.CTkButton(
    app,
    text="Send",
    command=send_message
)
send_btn.pack(pady=5)


# ENTER KEY SUPPORT
entry.bind("<Return>", lambda event: send_message())

# =========================
# RUN APP
# =========================

app.mainloop()