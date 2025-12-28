import tkinter as tk
from tkinter import messagebox

from app.game import HangmanGame
from app.words import get_random_word


class HangmanGUI:
    def __init__(self):
        self.game = HangmanGame(get_random_word())

        self.root = tk.Tk()
        self.root.title("Jogo da Forca")
        self.root.geometry("400x300")

        self.word_label = tk.Label(
            self.root,
            text=self.game.masked_word(),
            font=("Arial", 24)
        )
        self.word_label.pack(pady=20)

        self.info_label = tk.Label(
            self.root,
            text=self._info_text(),
            font=("Arial", 12)
        )
        self.info_label.pack()

        self.entry = tk.Entry(self.root, font=("Arial", 14), width=5)
        self.entry.pack(pady=10)
        self.entry.focus()

        self.button = tk.Button(
            self.root,
            text="Tentar",
            command=self.make_guess
        )
        self.button.pack()

    def _info_text(self) -> str:
        return f"Erros: {self.game.wrong_attempts} / {self.game.max_attempts}"

    def make_guess(self):
        letter = self.entry.get().strip()
        self.entry.delete(0, tk.END)

        if not letter:
            return

        self.game.guess(letter[0])
        self.update_ui()

        if self.game.is_won():
            messagebox.showinfo("Parabéns 🎉", "Você venceu!")
            self.root.destroy()

        elif self.game.is_lost():
            messagebox.showerror(
                "Fim de jogo 💀",
                f"A palavra era: {self.game.secret_word}"
            )
            self.root.destroy()

    def update_ui(self):
        self.word_label.config(text=self.game.masked_word())
        self.info_label.config(text=self._info_text())

    def run(self):
        self.root.mainloop()
