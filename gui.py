# gui.py

import tkinter as tk
from tkinter import messagebox, simpledialog

from game import HangmanGame
from score import ScoreManager
from database import save_score, get_top_scores

import theme


class HangmanGUI:

    def __init__(self, root):
        self.root = root

        self.root.title("Hangman Game")
        self.root.geometry("700x550")
        self.root.config(bg=theme.BG_COLOR)
        self.root.resizable(False, False)
        self.difficulty_var = tk.StringVar(value="Easy")
      
        self.start_new_game()
        self.create_widgets()
        
       

    def start_new_game(self):
        difficulty = self.difficulty_var.get()
        self.game = HangmanGame(difficulty)
        self.score_manager = ScoreManager()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="🎯 Hangman Game",
            font=theme.FONT_TITLE,
            bg=theme.BG_COLOR,
            fg=theme.TEXT_COLOR
        )
        title.pack(pady=15)
      
        
        difficulty_label = tk.Label(
           self.root,
           text="Select Difficulty",
           font=theme.FONT_NORMAL,
           bg=theme.BG_COLOR,
           fg="yellow"
        )
        difficulty_label.pack()

        difficulty_menu = tk.OptionMenu(
         self.root,
         self.difficulty_var,
         "Easy",
         "Medium",
         "Hard",
         "Expert"
        )
        difficulty_menu.pack(pady=5)

        self.category_label = tk.Label(
            self.root,
            text=f"Category: {self.game.category}",
            font=theme.FONT_NORMAL,
            bg=theme.BG_COLOR,
            fg="orange"
        )
        self.category_label.pack()

        self.word_label = tk.Label(
            self.root,
            text=self.game.get_display_word(),
            font=("Consolas", 26, "bold"),
            bg=theme.BG_COLOR,
            fg="cyan"
        )
        self.word_label.pack(pady=20)

        self.lives_label = tk.Label(
            self.root,
            text=f"Lives Left: {self.game.attempts_left()}",
            font=theme.FONT_NORMAL,
            bg=theme.BG_COLOR,
            fg="red"
        )
        self.lives_label.pack()

        self.score_label = tk.Label(
            self.root,
            text="Score: 0",
            font=theme.FONT_NORMAL,
            bg=theme.BG_COLOR,
            fg="lightgreen"
        )
        self.score_label.pack(pady=5)

        self.guessed_label = tk.Label(
            self.root,
            text="Wrong Letters:",
            font=theme.FONT_NORMAL,
            bg=theme.BG_COLOR,
            fg=theme.TEXT_COLOR
        )
        self.guessed_label.pack(pady=5)

        self.letter_entry = tk.Entry(
            self.root,
            width=5,
            font=("Arial", 18)
        )
        self.letter_entry.pack(pady=10)

        guess_btn = tk.Button(
            self.root,
            text="Guess",
            font=theme.FONT_BUTTON,
            bg=theme.BUTTON_COLOR,
            fg="white",
            command=self.make_guess
        )
        guess_btn.pack(pady=5)

        restart_btn = tk.Button(
            self.root,
            text="Restart Game",
            font=theme.FONT_BUTTON,
            bg="green",
            fg="white",
            command=self.restart_game
        )
        restart_btn.pack(pady=5)

        score_btn = tk.Button(
            self.root,
            text="High Scores",
            font=theme.FONT_BUTTON,
            bg="purple",
            fg="white",
            command=self.show_scores
        )
        score_btn.pack(pady=5)

      
    def make_guess(self):

        letter = self.letter_entry.get().strip().upper()

        self.letter_entry.delete(0, tk.END)

        if len(letter) != 1 or not letter.isalpha():
            messagebox.showwarning(
                "Invalid Input",
                "Enter a single letter."
            )
            return

        if letter in self.game.guessed_letters or letter in self.game.wrong_letters:
            messagebox.showinfo(
                "Already Used",
                "You already guessed that letter."
            )
            return

        if self.game.guess(letter):
            self.score_manager.correct_guess()
        else:
            self.score_manager.wrong_guess()

        self.update_display()

        if self.game.is_won():

            self.score_manager.bonus(
                self.game.attempts_left()
            )

            player = simpledialog.askstring(
                "Winner",
                "Enter your name:"
            )

            if player:
                save_score(
                    player,
                    self.score_manager.get_score()
                )

            messagebox.showinfo(
                "Congratulations",
                f"You won!\nWord: {self.game.word}"
            )

        elif self.game.is_lost():

            messagebox.showerror(
                "Game Over",
                f"You lost!\nWord was: {self.game.word}"
            )

    def update_display(self):

        self.word_label.config(
            text=self.game.get_display_word()
        )

        self.lives_label.config(
            text=f"Lives Left: {self.game.attempts_left()}"
        )

        self.score_label.config(
            text=f"Score: {self.score_manager.get_score()}"
        )

        self.guessed_label.config(
            text="Wrong Letters: " +
            ", ".join(
                sorted(self.game.wrong_letters)
            )
        )

    def restart_game(self):
        print("Dropdown Value =", self.difficulty_var.get()) 
        self.game = HangmanGame( 
            self.difficulty_var.get()
         )
        self.score_manager = ScoreManager()

        self.category_label.config(
            text=f"Category: {self.game.category}"
        )

        self.update_display()

    def show_scores(self):

        scores = get_top_scores()

        if not scores:
            messagebox.showinfo(
                "Scores",
                "No scores available."
            )
            return

        text = ""

        for name, score in scores:
            text += f"{name} : {score}\n"

        messagebox.showinfo(
            "Top Scores",
            text
        )