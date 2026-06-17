
import tkinter as tk
from tkinter import messagebox
import random

class StonePaperScissorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stone Paper Scissor")
        self.root.geometry("700x500")

        self.choices = ["stone", "paper", "scisor"]

        self.clear_screen()
        self.main_menu()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def main_menu(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="STONE PAPER SCISSOR",
            font=("Arial", 24, "bold")
        ).pack(pady=30)

        tk.Button(
            self.root,
            text="Multiplayer",
            width=25,
            height=2,
            command=self.multiplayer_setup
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Play With Computer",
            width=25,
            height=2,
            command=self.computer_setup
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Exit",
            width=25,
            height=2,
            command=self.root.destroy
        ).pack(pady=10)

    # ---------------- COMPUTER MODE ----------------

    def computer_setup(self):
        self.clear_screen()

        tk.Label(self.root, text="Enter Your Name", font=("Arial", 16)).pack(pady=15)

        self.name_entry = tk.Entry(self, width=30) if False else tk.Entry(self.root, width=30)
        self.name_entry.pack(pady=10)

        tk.Button(self.root, text="3 Rounds",
                  command=lambda: self.start_computer_game(3)).pack(pady=10)

        tk.Button(self.root, text="Unlimited",
                  command=lambda: self.start_computer_game(None)).pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.main_menu).pack(pady=10)

    def start_computer_game(self, rounds):
        self.player_name = self.name_entry.get().strip() or "Player"

        self.mode_rounds = rounds
        self.current_round = 0
        self.human_score = 0
        self.comp_score = 0

        self.clear_screen()

        tk.Label(self.root, text=f"Welcome {self.player_name}",
                 font=("Arial", 18, "bold")).pack(pady=10)

        self.round_label = tk.Label(self.root, text="")
        self.round_label.pack()

        self.result_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(self.root, text="Player: 0 | Computer: 0",
                                    font=("Arial", 14))
        self.score_label.pack(pady=10)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="Stone",
                  command=lambda: self.play_computer("stone")).grid(row=0, column=0, padx=5)

        tk.Button(btn_frame, text="Paper",
                  command=lambda: self.play_computer("paper")).grid(row=0, column=1, padx=5)

        tk.Button(btn_frame, text="Scisor",
                  command=lambda: self.play_computer("scisor")).grid(row=0, column=2, padx=5)

        tk.Button(self.root, text="Back to Menu",
                  command=self.main_menu).pack(pady=20)

        self.update_round_label()

    def update_round_label(self):
        if self.mode_rounds:
            self.round_label.config(
                text=f"Round {self.current_round + 1} of {self.mode_rounds}"
            )
        else:
            self.round_label.config(text="Unlimited Mode")

    def play_computer(self, user_choice):
        comp_choice = random.choice(self.choices)

        if user_choice == comp_choice:
            result = "Tie"
        elif (
            (user_choice == "stone" and comp_choice == "paper") or
            (user_choice == "paper" and comp_choice == "scisor") or
            (user_choice == "scisor" and comp_choice == "stone")
        ):
            self.comp_score += 1
            result = "Computer Won"
        else:
            self.human_score += 1
            result = "You Won"

        self.result_label.config(
            text=f"You: {user_choice} | Computer: {comp_choice}\n{result}"
        )

        self.score_label.config(
            text=f"Player: {self.human_score} | Computer: {self.comp_score}"
        )

        self.current_round += 1

        if self.mode_rounds and self.current_round >= self.mode_rounds:
            self.show_computer_winner()
        else:
            self.update_round_label()

    def show_computer_winner(self):
        if self.human_score > self.comp_score:
            msg = f"{self.player_name} Wins The Game!"
        elif self.comp_score > self.human_score:
            msg = "Computer Wins The Game!"
        else:
            msg = "Game Tie!"

        messagebox.showinfo("Game Over", msg)

    # ---------------- MULTIPLAYER ----------------

    def multiplayer_setup(self):
        self.clear_screen()

        tk.Label(self.root, text="Player 1 Name").pack()
        self.p1_entry = tk.Entry(self.root)
        self.p1_entry.pack(pady=5)

        tk.Label(self.root, text="Player 2 Name").pack()
        self.p2_entry = tk.Entry(self.root)
        self.p2_entry.pack(pady=5)

        tk.Button(self.root, text="3 Rounds",
                  command=lambda: self.start_multiplayer(3)).pack(pady=10)

        tk.Button(self.root, text="Unlimited",
                  command=lambda: self.start_multiplayer(None)).pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.main_menu).pack(pady=10)

    def start_multiplayer(self, rounds):
        self.player1 = self.p1_entry.get().strip() or "Player 1"
        self.player2 = self.p2_entry.get().strip() or "Player 2"

        self.mode_rounds = rounds
        self.current_round = 0

        self.p1_score = 0
        self.p2_score = 0

        self.p1_choice = None
        self.p2_choice = None

        self.turn = 1

        self.clear_screen()

        self.turn_label = tk.Label(self.root, font=("Arial", 16, "bold"))
        self.turn_label.pack(pady=10)

        self.result_label = tk.Label(self.root, font=("Arial", 14))
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(
            self.root,
            text=f"{self.player1}: 0 | {self.player2}: 0",
            font=("Arial", 14)
        )
        self.score_label.pack(pady=10)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="Stone",
                  command=lambda: self.multiplayer_choice("stone")).grid(row=0, column=0, padx=5)

        tk.Button(btn_frame, text="Paper",
                  command=lambda: self.multiplayer_choice("paper")).grid(row=0, column=1, padx=5)

        tk.Button(btn_frame, text="Scisor",
                  command=lambda: self.multiplayer_choice("scisor")).grid(row=0, column=2, padx=5)

        tk.Button(self.root, text="Back to Menu",
                  command=self.main_menu).pack(pady=20)

        self.update_turn_label()

    def update_turn_label(self):
        if self.turn == 1:
            self.turn_label.config(text=f"{self.player1}'s Turn")
        else:
            self.turn_label.config(text=f"{self.player2}'s Turn")

    def multiplayer_choice(self, choice):
        if self.turn == 1:
            self.p1_choice = choice
            self.turn = 2
            self.update_turn_label()
            return

        self.p2_choice = choice

        self.evaluate_multiplayer()

        self.current_round += 1

        if self.mode_rounds and self.current_round >= self.mode_rounds:
            self.show_multiplayer_winner()
            return

        self.turn = 1
        self.update_turn_label()

    def evaluate_multiplayer(self):
        a = self.p1_choice
        b = self.p2_choice

        if a == b:
            result = "Tie"
        elif (
            (a == "stone" and b == "paper") or
            (a == "paper" and b == "scisor") or
            (a == "scisor" and b == "stone")
        ):
            self.p2_score += 1
            result = f"{self.player2} Won"
        else:
            self.p1_score += 1
            result = f"{self.player1} Won"

        self.result_label.config(
            text=f"{self.player1}: {a} | {self.player2}: {b}\n{result}"
        )

        self.score_label.config(
            text=f"{self.player1}: {self.p1_score} | {self.player2}: {self.p2_score}"
        )

    def show_multiplayer_winner(self):
        if self.p1_score > self.p2_score:
            msg = f"{self.player1} Wins The Game!"
        elif self.p2_score > self.p1_score:
            msg = f"{self.player2} Wins The Game!"
        else:
            msg = "Game Tie!"

        messagebox.showinfo("Game Over", msg)


root = tk.Tk()
app = StonePaperScissorApp(root)
root.mainloop()
