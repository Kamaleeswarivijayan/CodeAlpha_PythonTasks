import tkinter as tk
import random
from tkinter import messagebox
import math

class PremiumHangmanGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Hangman | Premium Edition")
        self.root.geometry("800x900")
        self.root.configure(bg="#f4f6f8")
        self.root.resizable(False, False)

        self.WORDS = ["butterfly","garden","sunset","blossom","gentle",
                      "peaceful","harmony","serenity","breeze","meadow"]

        self.games_played = 0
        self.wins = 0
        self.float_offset = 0

        self.colors = {
            'bg': "#f4f6f8",
            'primary': "#6b7c93",
            'secondary': "#aab7c4",
            'accent': "#c8d3dc",
            'text': "#2f3e46",
            'highlight': "#9db4c0",
            'glass': "#e8edf2",
            'success': "#8ba88b",
            'warning': "#c9a87b",
            'light_bg': "#fafbfc"
        }

        self.setup_ui()
        self.animate_background()
        self.reset_game()

    # ---------------- UI ----------------
    def setup_ui(self):
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        self.main_frame.pack(expand=True)

        title = tk.Label(self.main_frame, text="🎯 HANGMAN",
                         font=("Helvetica", 28),
                         fg=self.colors['primary'],
                         bg=self.colors['bg'])
        title.pack(pady=15)

        self.canvas = tk.Canvas(self.main_frame, width=320, height=320,
                                bg=self.colors['light_bg'], highlightthickness=0)
        self.canvas.pack(pady=10)

        self.word_label = tk.Label(self.main_frame, font=("Courier", 28, "bold"),
                                  fg=self.colors['text'], bg=self.colors['bg'])
        self.word_label.pack(pady=10)

        self.status_label = tk.Label(self.main_frame, font=("Helvetica", 12),
                                    fg=self.colors['secondary'], bg=self.colors['bg'])
        self.status_label.pack()

        self.create_keyboard()

    # ---------------- Keyboard ----------------
    def create_keyboard(self):
        frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        frame.pack(pady=20)

        self.buttons = []

        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        rows = [letters[i:i+7] for i in range(0, len(letters), 7)]

        for row in rows:
            row_frame = tk.Frame(frame, bg=self.colors['bg'])
            row_frame.pack(pady=5)

            for letter in row:
                btn = tk.Button(row_frame, text=letter, width=4, height=2,
                                font=("Helvetica", 12, "bold"),
                                bg="#e9edf2", fg="#333",
                                relief="flat",
                                command=lambda l=letter.lower(): self.guess(l))
                btn.pack(side="left", padx=4)

                btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#d0d7e2"))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#e9edf2"))

                self.buttons.append(btn)

    # ---------------- Game Logic ----------------
    def reset_game(self):
        self.word = random.choice(self.WORDS)
        self.guessed = set()
        self.wrong = 0
        self.max_wrong = 6

        for b in self.buttons:
            b.config(state="normal")

        self.update_display()

    def guess(self, letter):
        if letter in self.guessed:
            return

        self.guessed.add(letter)

        for b in self.buttons:
            if b.cget("text").lower() == letter:
                b.config(state="disabled")

        if letter not in self.word:
            self.wrong += 1

        self.update_display()

    def update_display(self):
        display = " ".join([l if l in self.guessed else "◯" for l in self.word])
        self.word_label.config(text=display.upper())

        self.status_label.config(
            text=f"{self.max_wrong - self.wrong} attempts left"
        )

        self.draw()

        if all(l in self.guessed for l in self.word):
            messagebox.showinfo("Win 🎉", self.word.upper())
            self.reset_game()

        if self.wrong >= self.max_wrong:
            messagebox.showinfo("Game Over", self.word.upper())
            self.reset_game()

    # ---------------- Drawing ----------------
    def draw(self):
        self.canvas.delete("all")

        # Base
        self.canvas.create_line(50, 280, 200, 280, width=3)
        self.canvas.create_line(100, 280, 100, 50, width=3)
        self.canvas.create_line(100, 50, 200, 50, width=3)
        self.canvas.create_line(200, 50, 200, 80, width=2)

        if self.wrong >= 1:
            self.canvas.create_oval(190, 80, 210, 100)
        if self.wrong >= 2:
            self.canvas.create_line(200, 100, 200, 150)
        if self.wrong >= 3:
            self.canvas.create_line(200, 120, 180, 140)
        if self.wrong >= 4:
            self.canvas.create_line(200, 120, 220, 140)
        if self.wrong >= 5:
            self.canvas.create_line(200, 150, 180, 180)
        if self.wrong >= 6:
            self.canvas.create_line(200, 150, 220, 180)

    # ---------------- Animation ----------------
    def animate_background(self):
        def wave():
            self.float_offset += 0.03

            r = int(240 + math.sin(self.float_offset) * 5)
            g = int(244 + math.sin(self.float_offset + 1) * 5)
            b = int(248 + math.sin(self.float_offset + 2) * 5)

            color = f"#{r:02x}{g:02x}{b:02x}"

            self.root.configure(bg=color)
            self.main_frame.configure(bg=color)
            self.word_label.configure(bg=color)
            self.status_label.configure(bg=color)

            self.root.after(60, wave)

        wave()

# ---------------- RUN ----------------
root = tk.Tk()
app = PremiumHangmanGUI(root)
root.mainloop()
