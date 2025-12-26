import re
import tkinter as tk
from tkinter.scrolledtext import ScrolledText


class SpellingChecker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("600x500")
        self.root.title("Spelling Checker")

        self.text = ScrolledText(self.root, font=("Arial", 14))
        self.text.pack(expand=True, fill="both")

        self.text.bind("<KeyRelease>", self.check)

        self.old_spaces = 0

        # Load words from file
        with open("words_alpha.txt", "r") as f:
            self.word_list = set(word.strip().lower() for word in f)

        self.root.mainloop()

    def check(self, event):
        content = self.text.get("1.0", tk.END)

        space_count = content.count(' ')
        self.text.tag_remove("misspelled", "1.0", tk.END)

        if space_count != self.old_spaces:
            self.old_spaces = space_count

            for match in re.finditer(r'\b[a-zA-Z]+\b', content):
                word = match.group().lower()

                if word not in self.word_list:
                    start = f"1.0+{match.start()}c"
                    end = f"1.0+{match.end()}c"
                    self.text.tag_add("misspelled", start, end)

            self.text.tag_config("misspelled", foreground="red")


SpellingChecker()
