import tkinter as tk
import random

# WordWise - an educational word scramble puzzle game.
# Run with: python main.py

WORD_BANK = {
    "Animals": [
        ("ELEPHANT", "A very large animal with a trunk.", "E"),
        ("GIRAFFE", "A tall animal with a very long neck.", "G"),
        ("DOLPHIN", "A clever sea mammal.", "D"),
        ("PENGUIN", "A bird that cannot fly and loves cold places.", "P"),
        ("KANGAROO", "An Australian animal that hops.", "K"),
        ("TORTOISE", "A slow reptile with a hard shell.", "T"),
    ],
    "Science": [
        ("PLANET", "A large object that orbits a star.", "P"),
        ("OXYGEN", "A gas humans need to breathe.", "O"),
        ("VOLCANO", "A mountain that can release lava.", "V"),
        ("GRAVITY", "The force that pulls objects toward Earth.", "G"),
        ("CRYSTAL", "A solid with atoms arranged in an orderly pattern.", "C"),
        ("ENERGY", "The ability to do work.", "E"),
    ],
    "Technology": [
        ("KEYBOARD", "A device used to type letters and numbers.", "K"),
        ("INTERNET", "A worldwide network connecting computers.", "I"),
        ("PYTHON", "A popular programming language named after a snake.", "P"),
        ("BROWSER", "An app used to visit websites.", "B"),
        ("DATABASE", "An organised collection of information.", "D"),
        ("ROBOT", "A machine that can perform tasks automatically.", "R"),
    ],
    "Geography": [
        ("MOUNTAIN", "A very high natural area of land.", "M"),
        ("OCEAN", "A very large body of salt water.", "O"),
        ("ISLAND", "Land surrounded by water.", "I"),
        ("DESERT", "A very dry region with little rainfall.", "D"),
        ("RIVER", "A natural stream of flowing water.", "R"),
        ("FOREST", "A large area covered with trees.", "F"),
    ],
    "General Knowledge": [
        ("LIBRARY", "A place where people can read or borrow books.", "L"),
        ("TELESCOPE", "An instrument used to observe distant objects in space.", "T"),
        ("COMPASS", "A tool that helps you find directions.", "C"),
        ("CALENDAR", "A chart showing days, weeks and months.", "C"),
        ("DICTIONARY", "A book that explains the meanings of words.", "D"),
        ("HISTORY", "The study of events from the past.", "H"),
    ],
}


class WordWise:
    BG = "#F4F6FC"
    NAVY = "#182544"
    BLUE = "#536DFE"
    TEXT = "#26334D"
    MUTED = "#78849B"
    WHITE = "#FFFFFF"
    GREEN = "#16865B"
    RED = "#C84C5A"

    def __init__(self, root):
        self.root = root
        self.root.title("WordWise | Word Puzzle")
        self.root.geometry("850x650")
        self.root.minsize(720, 590)
        self.root.configure(bg=self.BG)

        self.category = "Animals"
        self.rounds = []
        self.round_index = 0
        self.score = 0
        self.streak = 0
        self.hints_used = 0
        self.current_word = None
        self.scrambled = ""
        self.answered = False
        self.answer_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Unscramble the letters to find the word!")

        self.show_home()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_header(self):
        header = tk.Frame(self.root, bg=self.NAVY, height=66)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="✦ WORDWISE", bg=self.NAVY, fg=self.WHITE,
                 font=("Arial", 19, "bold")).pack(side="left", padx=28)
        tk.Label(header, text="THINK  •  UNSCRAMBLE  •  LEARN",
                 bg=self.NAVY, fg="#C9D3F5",
                 font=("Arial", 9, "bold")).pack(side="right", padx=28)

    def panel(self, parent):
        return tk.Frame(parent, bg=self.WHITE, highlightbackground="#E2E7F1",
                        highlightthickness=1)

    def show_home(self):
        self.clear()
        self.make_header()
        main = tk.Frame(self.root, bg=self.BG)
        main.pack(fill="both", expand=True, padx=42, pady=34)

        tk.Label(main, text="Ready to train your brain?",
                 bg=self.BG, fg=self.NAVY,
                 font=("Arial", 26, "bold")).pack(anchor="w")
        tk.Label(main, text="Solve word puzzles, discover new vocabulary and build your streak.",
                 bg=self.BG, fg=self.MUTED, font=("Arial", 11)).pack(anchor="w", pady=(8, 24))

        card = self.panel(main)
        card.pack(fill="x", pady=(0, 18))
        body = tk.Frame(card, bg=self.WHITE)
        body.pack(fill="x", padx=24, pady=22)

        tk.Label(body, text="CHOOSE A CATEGORY", bg=self.WHITE, fg=self.MUTED,
                 font=("Arial", 9, "bold")).pack(anchor="w")
        self.category_var = tk.StringVar(value=self.category)
        grid = tk.Frame(body, bg=self.WHITE)
        grid.pack(fill="x", pady=(12, 2))
        categories = list(WORD_BANK.keys())
        for i, name in enumerate(categories):
            r, c = divmod(i, 3)
            btn = tk.Radiobutton(
                grid, text=name, variable=self.category_var, value=name,
                indicatoron=False, width=18, pady=11,
                bg="#F0F3FF", fg=self.TEXT, selectcolor="#DDE4FF",
                activebackground="#DDE4FF", activeforeground=self.NAVY,
                font=("Arial", 10, "bold"), relief="flat",
                cursor="hand2"
            )
            btn.grid(row=r, column=c, padx=5, pady=5, sticky="ew")
        for c in range(3):
            grid.grid_columnconfigure(c, weight=1)

        features = self.panel(main)
        features.pack(fill="x", pady=(0, 20))
        feature_text = tk.Frame(features, bg=self.WHITE)
        feature_text.pack(fill="x", padx=22, pady=17)
        tk.Label(feature_text, text="HOW TO PLAY", bg=self.WHITE, fg=self.NAVY,
                 font=("Arial", 11, "bold")).pack(anchor="w")
        tk.Label(feature_text,
                 text="1. Look at the scrambled letters.   2. Type the correct word.   3. Use hints if you get stuck.",
                 bg=self.WHITE, fg=self.MUTED, font=("Arial", 10),
                 wraplength=690, justify="left").pack(anchor="w", pady=(8, 0))
        tk.Button(main, text="START PUZZLE  →", command=self.start_game,
                  bg=self.BLUE, fg=self.WHITE, activebackground="#4058E8",
                  activeforeground=self.WHITE, relief="flat", cursor="hand2",
                  font=("Arial", 12, "bold"), padx=28, pady=13).pack(anchor="w")

        tk.Label(main, text="5 categories  •  6 words per round  •  Learn as you play",
                 bg=self.BG, fg=self.MUTED, font=("Arial", 9)).pack(anchor="w", pady=(17, 0))

    def scramble_word(self, word):
        letters = list(word)
        for _ in range(20):
            random.shuffle(letters)
            scrambled = "".join(letters)
            if scrambled != word:
                return scrambled
        return word[::-1]

    def start_game(self):
        self.category = self.category_var.get()
        self.rounds = random.sample(WORD_BANK[self.category], len(WORD_BANK[self.category]))
        self.round_index = 0
        self.score = 0
        self.streak = 0
        self.hints_used = 0
        self.show_game()
        self.load_question()

    def show_game(self):
        self.clear()
        self.make_header()
        outer = tk.Frame(self.root, bg=self.BG)
        outer.pack(fill="both", expand=True, padx=55, pady=25)

        top = tk.Frame(outer, bg=self.BG)
        top.pack(fill="x")
        tk.Button(top, text="← Home", command=self.show_home,
                  bg=self.BG, fg=self.MUTED, relief="flat",
                  activebackground=self.BG, cursor="hand2",
                  font=("Arial", 10, "bold")).pack(side="left")
        self.progress_label = tk.Label(top, text="", bg=self.BG, fg=self.MUTED,
                                       font=("Arial", 10, "bold"))
        self.progress_label.pack(side="right")

        stats = tk.Frame(outer, bg=self.BG)
        stats.pack(fill="x", pady=(16, 18))
        self.score_label = tk.Label(stats, text="SCORE  0", bg="#E7ECFF",
                                    fg=self.BLUE, padx=14, pady=8,
                                    font=("Arial", 10, "bold"))
        self.score_label.pack(side="left")
        self.streak_label = tk.Label(stats, text="STREAK  0", bg="#E6F5EF",
                                     fg=self.GREEN, padx=14, pady=8,
                                     font=("Arial", 10, "bold"))
        self.streak_label.pack(side="left", padx=9)
        tk.Label(stats, text=self.category.upper(), bg=self.BG, fg=self.MUTED,
                 font=("Arial", 9, "bold")).pack(side="right")

        card = self.panel(outer)
        card.pack(fill="both", expand=True)
        content = tk.Frame(card, bg=self.WHITE)
        content.pack(fill="both", expand=True, padx=30, pady=24)

        tk.Label(content, text="UNSCRAMBLE THE WORD", bg=self.WHITE, fg=self.MUTED,
                 font=("Arial", 10, "bold")).pack()
        self.letter_label = tk.Label(content, text="", bg=self.WHITE, fg=self.NAVY,
                                     font=("Arial", 30, "bold"))
        self.letter_label.pack(pady=(18, 8))
        tk.Label(content, text="Rearrange the letters to make a meaningful word.",
                 bg=self.WHITE, fg=self.MUTED, font=("Arial", 10)).pack()

        self.hint_label = tk.Label(content, text="", bg=self.WHITE, fg="#9A6A16",
                                   font=("Arial", 10), wraplength=600)
        self.hint_label.pack(pady=(20, 8))

        entry_wrap = tk.Frame(content, bg=self.WHITE)
        entry_wrap.pack(pady=(8, 12))
        self.answer_entry = tk.Entry(
            entry_wrap, textvariable=self.answer_var, width=24,
            justify="center", font=("Arial", 17, "bold"),
            relief="flat", bg="#F1F4FB", fg=self.TEXT,
            insertbackground=self.BLUE
        )
        self.answer_entry.pack(ipady=11, ipadx=8)
        self.answer_entry.bind("<Return>", lambda event: self.check_answer())

        self.feedback = tk.Label(content, textvariable=self.status_var,
                                 bg=self.WHITE, fg=self.MUTED,
                                 font=("Arial", 10, "bold"))
        self.feedback.pack(pady=(2, 12))

        buttons = tk.Frame(content, bg=self.WHITE)
        buttons.pack(pady=5)
        self.check_btn = tk.Button(buttons, text="CHECK ANSWER", command=self.check_answer,
                                   bg=self.BLUE, fg=self.WHITE, activebackground="#4058E8",
                                   activeforeground=self.WHITE, relief="flat",
                                   font=("Arial", 10, "bold"), padx=20, pady=11,
                                   cursor="hand2")
        self.check_btn.pack(side="left", padx=5)
        self.hint_btn = tk.Button(buttons, text="💡 HINT", command=self.show_hint,
                                  bg="#FFF3D8", fg="#946515", activebackground="#FCE8B8",
                                  relief="flat", font=("Arial", 10, "bold"),
                                  padx=18, pady=11, cursor="hand2")
        self.hint_btn.pack(side="left", padx=5)
        self.next_btn = tk.Button(buttons, text="NEXT →", command=self.next_question,
                                  bg="#E9EDF6", fg=self.TEXT, activebackground="#DDE3F0",
                                  relief="flat", font=("Arial", 10, "bold"),
                                  padx=20, pady=11, cursor="hand2", state="disabled")
        self.next_btn.pack(side="left", padx=5)

        tk.Label(outer, text="Correct answer: +10 points  •  Hint used: +5 points",
                 bg=self.BG, fg=self.MUTED, font=("Arial", 9)).pack(pady=(13, 0))

    def load_question(self):
        self.answered = False
        self.answer_var.set("")
        self.status_var.set("Unscramble the letters to find the word!")
        self.feedback.config(fg=self.MUTED)
        self.hint_label.config(text="")
        self.check_btn.config(state="normal")
        self.hint_btn.config(state="normal")
        self.next_btn.config(state="disabled")

        self.current_word, clue, first_letter = self.rounds[self.round_index]
        self.current_clue = clue
        self.first_letter = first_letter
        self.scrambled = self.scramble_word(self.current_word)
        self.letter_label.config(text="   ".join(self.scrambled))
        self.progress_label.config(text=f"PUZZLE {self.round_index + 1} / {len(self.rounds)}")
        self.score_label.config(text=f"SCORE  {self.score}")
        self.streak_label.config(text=f"STREAK  {self.streak}")
        self.answer_entry.focus_set()

    def check_answer(self):
        if self.answered:
            return
        guess = self.answer_var.get().strip().upper()
        if not guess:
            self.status_var.set("Type your answer first.")
            self.feedback.config(fg=self.RED)
            return
        if guess == self.current_word:
            self.answered = True
            points = 5 if self.hints_used > 0 else 10
            self.score += points
            self.streak += 1
            self.status_var.set(f"✓ Correct! +{points} points. {self.rounds[self.round_index][1]}")
            self.feedback.config(fg=self.GREEN)
            self.check_btn.config(state="disabled")
            self.hint_btn.config(state="disabled")
            self.next_btn.config(state="normal")
            self.score_label.config(text=f"SCORE  {self.score}")
            self.streak_label.config(text=f"STREAK  {self.streak}")
        else:
            self.streak = 0
            self.streak_label.config(text="STREAK  0")
            self.status_var.set("Not quite! Try again — you can do it.")
            self.feedback.config(fg=self.RED)

    def show_hint(self):
        if self.answered:
            return
        self.hints_used += 1
        self.hint_label.config(
            text=f"💡 Hint: {self.current_clue}  First letter: {self.first_letter}"
        )
        self.hint_btn.config(state="disabled")

    def next_question(self):
        self.round_index += 1
        if self.round_index >= len(self.rounds):
            self.show_results()
        else:
            self.load_question()

    def show_results(self):
        self.clear()
        self.make_header()
        body = tk.Frame(self.root, bg=self.BG)
        body.pack(fill="both", expand=True, padx=60, pady=45)

        card = self.panel(body)
        card.pack(fill="both", expand=True)
        inner = tk.Frame(card, bg=self.WHITE)
        inner.pack(expand=True, fill="both", padx=35, pady=30)

        tk.Label(inner, text="ROUND COMPLETE!", bg=self.WHITE, fg=self.GREEN,
                 font=("Arial", 11, "bold")).pack(pady=(8, 12))
        tk.Label(inner, text="Great work! 🎉", bg=self.WHITE, fg=self.NAVY,
                 font=("Arial", 28, "bold")).pack()
        tk.Label(inner, text=f"You scored {self.score} out of {len(self.rounds) * 10}",
                 bg=self.WHITE, fg=self.BLUE,
                 font=("Arial", 17, "bold")).pack(pady=(16, 8))

        percentage = self.score / (len(self.rounds) * 10) * 100
        if percentage == 100:
            message = "Perfect score! You're a word wizard."
        elif percentage >= 70:
            message = "Excellent effort! Your vocabulary is growing."
        elif percentage >= 40:
            message = "Good attempt! Keep practising and improving."
        else:
            message = "Every puzzle is a chance to learn. Try again!"
        tk.Label(inner, text=message, bg=self.WHITE, fg=self.MUTED,
                 font=("Arial", 11)).pack(pady=(0, 22))

        tk.Button(inner, text="PLAY AGAIN", command=self.show_home,
                  bg=self.BLUE, fg=self.WHITE, activebackground="#4058E8",
                  activeforeground=self.WHITE, relief="flat",
                  font=("Arial", 11, "bold"), padx=25, pady=12,
                  cursor="hand2").pack()
        tk.Label(inner, text=f"Category: {self.category}   •   Best streak: {self.streak}",
                 bg=self.WHITE, fg=self.MUTED, font=("Arial", 9)).pack(pady=(20, 0))


if __name__ == "__main__":
    root = tk.Tk()
    app = WordWise(root)
    root.mainloop()
