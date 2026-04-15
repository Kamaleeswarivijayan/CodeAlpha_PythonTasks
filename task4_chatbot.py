import tkinter as tk
from tkinter import scrolledtext
import random

# Responses
RESPONSES = {
    "hello": ["Hi! 😊", "Hello there!", "Hey 👋"],
    "how": ["I'm doing great!", "All good here 😄"],
    "bye": ["Goodbye! 👋", "See you soon!"],
    "default": ["Hmm... I don't understand 🤔", "Try asking something else!"]
}

def get_response(msg):
    msg = msg.lower()

    if "hello" in msg or "hi" in msg:
        return random.choice(RESPONSES["hello"])
    elif "how" in msg:
        return random.choice(RESPONSES["how"])
    elif "bye" in msg:
        return random.choice(RESPONSES["bye"])
    else:
        return random.choice(RESPONSES["default"])

class ChatUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 CodeBot Chat")
        self.root.geometry("500x600")
        self.root.configure(bg="#eef2f7")

        self.build_ui()

    def build_ui(self):
        # Title
        tk.Label(self.root, text="🤖 CodeBot",
                 font=("Segoe UI", 18, "bold"),
                 bg="#eef2f7").pack(pady=10)

        # Chat area
        self.chat_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            font=("Segoe UI", 10),
            bg="white",
            relief="flat"
        )
        self.chat_area.pack(padx=10, pady=10, fill="both", expand=True)
        self.chat_area.config(state="disabled")

        # Input
        frame = tk.Frame(self.root, bg="#eef2f7")
        frame.pack(fill="x", padx=10, pady=10)

        self.entry = tk.Entry(frame, font=("Segoe UI", 11))
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        send_btn = tk.Button(frame, text="Send",
                             bg="#6b7c93", fg="white",
                             relief="flat",
                             command=self.send_message)
        send_btn.pack()

    def send_message(self):
        user_msg = self.entry.get().strip()
        if not user_msg:
            return

        self.entry.delete(0, tk.END)

        self.add_message("You", user_msg)

        bot_reply = get_response(user_msg)
        self.root.after(500, lambda: self.add_message("Bot", bot_reply))

    def add_message(self, sender, message):
        self.chat_area.config(state="normal")

        if sender == "You":
            self.chat_area.insert(tk.END, f"You: {message}\n", "user")
        else:
            self.chat_area.insert(tk.END, f"Bot: {message}\n", "bot")

        self.chat_area.config(state="disabled")
        self.chat_area.yview(tk.END)

# Run
root = tk.Tk()
app = ChatUI(root)
root.mainloop()