import tkinter as tk
from tkinter import messagebox
import random

class AIStudyAssistant:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Study Assistant")
        self.root.geometry("700x500")

        self.flashcards = []
        self.correct_answers = 0
        self.total_questions = 0

        title = tk.Label(
            root,
            text="AI Study Assistant",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=10)

        tk.Button(
            root,
            text="Add Flashcard",
            width=20,
            command=self.add_flashcard_window
        ).pack(pady=5)

        tk.Button(
            root,
            text="Review Flashcards",
            width=20,
            command=self.review_flashcards
        ).pack(pady=5)

        tk.Button(
            root,
            text="Start Quiz",
            width=20,
            command=self.start_quiz
        ).pack(pady=5)

        tk.Button(
            root,
            text="View Progress",
            width=20,
            command=self.view_progress
        ).pack(pady=5)

        self.output = tk.Text(root, height=15, width=70)
        self.output.pack(pady=20)

    def add_flashcard_window(self):
        window = tk.Toplevel(self.root)
        window.title("Add Flashcard")

        tk.Label(window, text="Question").pack()
        question_entry = tk.Entry(window, width=50)
        question_entry.pack()

        tk.Label(window, text="Answer").pack()
        answer_entry = tk.Entry(window, width=50)
        answer_entry.pack()

        def save_flashcard():
            question = question_entry.get()
            answer = answer_entry.get()

            if question and answer:
                self.flashcards.append({
                    "question": question,
                    "answer": answer
                })
                messagebox.showinfo(
                    "Success",
                    "Flashcard Added!"
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    "Fill all fields."
                )

        tk.Button(
            window,
            text="Save",
            command=save_flashcard
        ).pack(pady=10)

    def review_flashcards(self):
        self.output.delete("1.0", tk.END)

        if not self.flashcards:
            self.output.insert(tk.END, "No flashcards available.\n")
            return

        for i, card in enumerate(self.flashcards, start=1):
            self.output.insert(
                tk.END,
                f"{i}. Q: {card['question']}\n"
                f"   A: {card['answer']}\n\n"
            )

    def start_quiz(self):
        if not self.flashcards:
            messagebox.showwarning(
                "Warning",
                "Add flashcards first."
            )
            return

        card = random.choice(self.flashcards)

        quiz_window = tk.Toplevel(self.root)
        quiz_window.title("Quiz")

        tk.Label(
            quiz_window,
            text=card["question"],
            font=("Arial", 14)
        ).pack(pady=10)

        answer_entry = tk.Entry(
            quiz_window,
            width=40
        )
        answer_entry.pack()

        def check_answer():
            user_answer = answer_entry.get().strip().lower()
            correct_answer = card["answer"].strip().lower()

            self.total_questions += 1

            if user_answer == correct_answer:
                self.correct_answers += 1
                messagebox.showinfo(
                    "Correct",
                    "Correct Answer!"
                )
            else:
                messagebox.showerror(
                    "Wrong",
                    f"Correct answer: {card['answer']}"
                )

            quiz_window.destroy()

        tk.Button(
            quiz_window,
            text="Submit",
            command=check_answer
        ).pack(pady=10)

    def view_progress(self):
        if self.total_questions == 0:
            accuracy = 0
        else:
            accuracy = (
                self.correct_answers /
                self.total_questions
            ) * 100

        self.output.delete("1.0", tk.END)

        self.output.insert(
            tk.END,
            f"Study Progress\n\n"
            f"Total Questions Attempted: "
            f"{self.total_questions}\n"
            f"Correct Answers: "
            f"{self.correct_answers}\n"
            f"Accuracy: "
            f"{accuracy:.2f}%\n"
        )

root = tk.Tk()
app = AIStudyAssistant(root)
root.mainloop()