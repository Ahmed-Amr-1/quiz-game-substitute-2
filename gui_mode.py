"""
gui_mode.py
Team 5 - Ahmed, Khairy, Hamza
Zewail City - CSAI101 Final Project

This module provides a Graphical User Interface (GUI) version of the quiz.
Uses tkinter for interactive windows.
"""

import tkinter as tk
from tkinter import messagebox
import random
from data_handler import load_data, save_to_file, read_leaderboard, clear_report_file
from game_logic import check_name, validate_answer_input, compare_ans, get_grade_status, get_performance_message, calculate_percentage, get_first_hint


# --- Global list of roast responses for wrong answers ---
قائمة_الردود = [
    "إيه يا نجم؟ ركز شوية الله يكرمك!",
    "الإجابة دي انت مخترعها يعني؟",
    "غلط يا باشا.. شكلك كنت نايم في المحاضرة!",
    "يا خسارة تعليم زويل فيك يا شيخ!",
    "يا نهار اسوووود! مين قال لك الإجابة دي؟",
    "استحالة حاسبات زويل تخرج طالب يجاوب زي كده!",
    "الذكاء العام ليك فين يا معلم؟"
]


class QuizApp:
    """
    Main GUI application class for the quiz game.
    """
    
    def __init__(self, root):
        """
        Initializes the Quiz application with tkinter root window.
        Sets up window properties and initial state.
        """
        self.root = root
        self.root.title("مسابقة زويل الممتعة - الفريق 5")
        self.root.geometry("600x600")
        self.root.configure(bg="#f0f0f0")
        self.score = 0
        self.current_q = 0
        self.user_name = ""
        self.qs = []
        self.hints_used = 0
        self.setup_ui()

    def clear(self):
        """
        Clears all widgets from the root window.
        Called before switching between screens.
        """
        for w in self.root.winfo_children():
            w.destroy()

    def setup_ui(self):
        """
        Sets up the welcome screen with name entry and difficulty selection.
        This is the first screen the user sees.
        """
        self.clear()
        tk.Label(self.root, text="أهلاً بك يا نجم في مسابقة زويل", 
                 font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=30)
        
        tk.Label(self.root, text="اكتب اسمك هنا:", bg="#f0f0f0", 
                 font=("Arial", 12)).pack()
        self.name_ent = tk.Entry(self.root, font=("Arial", 14), width=30, justify="center")
        self.name_ent.pack(pady=10)
        
        tk.Label(self.root, text="اختار المستوى اللي تقدر عليه:", 
                 bg="#f0f0f0", font=("Arial", 12, "bold")).pack(pady=15)
        
        tk.Button(self.root, text="🟢 سهل (Easy)", 
                  command=lambda: self.start("easy.txt"), 
                  bg="#2ecc71", fg="white", width=25, font=("Arial", 12)).pack(pady=5)
        tk.Button(self.root, text="🟡 متوسط (Medium)", 
                  command=lambda: self.start("medium.txt"), 
                  bg="#f39c12", fg="white", width=25, font=("Arial", 12)).pack(pady=5)
        tk.Button(self.root, text="🔴 صعب (Hard)", 
                  command=lambda: self.start("hard.txt"), 
                  bg="#e74c3c", fg="white", width=25, font=("Arial", 12)).pack(pady=5)
        
        tk.Button(self.root, text="📊 عرض لوحة الشرف", 
                  command=self.show_leaderboard_screen, 
                  bg="#9b59b6", fg="white", width=25, font=("Arial", 12)).pack(pady=15)

    def start(self, filename):
        """
        Starts the quiz with the selected difficulty file.
        Validates name, loads questions, shuffles them, and shows first question.
        """
        self.user_name = self.name_ent.get()
        if not check_name(self.user_name):
            messagebox.showwarning("تنبيه", "اكتب اسمك الأول يا بطل!")
            return
        
        self.qs = load_data(filename)
        if not self.qs:
            messagebox.showerror("خطأ", "الملف فاضي يا شيخ!")
            return
        
        random.shuffle(self.qs)
        self.current_q = 0
        self.score = 0
        self.hints_used = 0
        self.show_q()

    def show_q(self):
        """
        Displays the current question with answer entry and hint option.
        Shows progress indicator (question X of Y).
        """
        self.clear()
        if self.current_q < len(self.qs):
            q_data = self.qs[self.current_q]
            
            # Progress bar frame
            progress_frame = tk.Frame(self.root, bg="#f0f0f0")
            progress_frame.pack(pady=10)
            tk.Label(progress_frame, text="سؤال " + str(self.current_q + 1) + " من " + str(len(self.qs)), 
                     font=("Arial", 12), bg="#f0f0f0", fg="#7f8c8d").pack()
            
            # Question text
            tk.Label(self.root, text=q_data[0], font=("Arial", 16, "bold"), 
                     wraplength=500, bg="#f0f0f0", fg="#2c3e50").pack(pady=30)
            
            # Answer entry
            tk.Label(self.root, text="اكتب إجابتك:", bg="#f0f0f0", font=("Arial", 11)).pack(pady=5)
            self.ans_ent = tk.Entry(self.root, font=("Arial", 14), width=35, justify="center")
            self.ans_ent.pack(pady=10)
            self.ans_ent.focus()
            
            # Buttons frame
            btn_frame = tk.Frame(self.root, bg="#f0f0f0")
            btn_frame.pack(pady=20)
            
            tk.Button(btn_frame, text="✅ تأكيد الإجابة", command=self.check, 
                      bg="#3498db", fg="white", font=("Arial", 12), width=18).pack(side="left", padx=5)
            tk.Button(btn_frame, text="💡 تلميح", command=self.show_hint, 
                      bg="#9b59b6", fg="white", font=("Arial", 12), width=12).pack(side="left", padx=5)
            
            self.root.bind('<Return>', lambda e: self.check())
        else:
            self.finish()

    def show_hint(self):
        """
        Displays the first letter of the correct answer as a hint.
        Increments hint counter.
        """
        correct = self.qs[self.current_q][1]
        hint = get_first_hint(correct)
        self.hints_used += 1
        hint_msg = "أول حرف في الإجابة هو: " + hint
        messagebox.showinfo("تلميح", hint_msg)

    def check(self):
        """
        Validates and checks the user answer.
        Shows appropriate feedback and moves to next question.
        """
        u = self.ans_ent.get()
        
        if not validate_answer_input(u):
            messagebox.showwarning("تنبيه", "اكتب إجابة الأول يا معلم!")
            return
        
        c = self.qs[self.current_q][1]
        
        if compare_ans(u, c):
            self.score += 1
            messagebox.showinfo("صح ✅", " ايوة يا هندسة فوق معانا كدة ! إجابة صح")
        else:
            roast = random.choice(قائمة_الردود)
            error_msg = roast + chr(10) + chr(10) + "الصح هو: " + c
            messagebox.showerror("غلط ❌", error_msg)
        
        self.current_q += 1
        self.show_q()

    def finish(self):
        """
        Displays final results screen with score, grade, and performance message.
        Saves result to file and offers replay/exit options.
        """
        self.clear()
        grade = get_grade_status(self.score, len(self.qs))
        save_to_file(self.user_name, self.score, len(self.qs), grade)
        
        perf_msg = get_performance_message(self.score, len(self.qs))
        perc = calculate_percentage(self.score, len(self.qs))
        
        final_txt = "خلصت يا " + self.user_name + "! 🎉" + chr(10) + chr(10)
        final_txt += "درجتك: " + str(self.score) + " من " + str(len(self.qs)) + chr(10)
        final_txt += "النسبة: " + str(round(perc, 1)) + "%" + chr(10)
        final_txt += "التقدير: " + grade + chr(10)
        final_txt += "تلميحات مستخدمة: " + str(self.hints_used) + chr(10) + chr(10)
        final_txt += perf_msg
        
        tk.Label(self.root, text=final_txt, font=("Arial", 14, "bold"), 
                 bg="#f0f0f0", fg="#2c3e50", justify="center").pack(pady=40)
        
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="🔄 العب تاني", command=self.restart, 
                  width=15, bg="#3498db", fg="white", font=("Arial", 12)).pack(side="left", padx=5)
        tk.Button(btn_frame, text="📊 لوحة الشرف", command=self.show_leaderboard_screen, 
                  width=15, bg="#9b59b6", fg="white", font=("Arial", 12)).pack(side="left", padx=5)
        tk.Button(btn_frame, text="🚪 خروج", command=self.root.quit, 
                  width=15, bg="#e74c3c", fg="white", font=("Arial", 12)).pack(side="left", padx=5)

    def show_leaderboard_screen(self):
        """
        Displays a leaderboard screen showing past quiz results.
        Sorted by score percentage in descending order.
        """
        self.clear()
        results = read_leaderboard()
        
        tk.Label(self.root, text="📊 لوحة الشرف", font=("Arial", 20, "bold"), 
                 bg="#f0f0f0", fg="#2c3e50").pack(pady=20)
        
        if not results:
            tk.Label(self.root, text="مفيش نتايج لسه! العب أول مرة.", 
                     font=("Arial", 14), bg="#f0f0f0", fg="#7f8c8d").pack(pady=30)
        else:
            # Sort by percentage descending
            sorted_results = sorted(results, key=lambda x: (x[1]/x[2]) if x[2] > 0 else 0, reverse=True)
            
            # Header
            header = tk.Frame(self.root, bg="#34495e")
            header.pack(pady=5, padx=20, fill="x")
            tk.Label(header, text="الاسم", font=("Arial", 12, "bold"), 
                     bg="#34495e", fg="white", width=20).pack(side="left", padx=5)
            tk.Label(header, text="الدرجة", font=("Arial", 12, "bold"), 
                     bg="#34495e", fg="white", width=15).pack(side="left", padx=5)
            tk.Label(header, text="النسبة", font=("Arial", 12, "bold"), 
                     bg="#34495e", fg="white", width=15).pack(side="left", padx=5)
            
            # Results
            for i, (name, score, total) in enumerate(sorted_results[:10]):
                perc = calculate_percentage(score, total)
                row_bg = "#ecf0f1" if i % 2 == 0 else "#ffffff"
                row = tk.Frame(self.root, bg=row_bg)
                row.pack(pady=2, padx=20, fill="x")
                tk.Label(row, text=name, font=("Arial", 11), 
                         bg=row_bg, width=20).pack(side="left", padx=5)
                tk.Label(row, text=str(score) + "/" + str(total), font=("Arial", 11), 
                         bg=row_bg, width=15).pack(side="left", padx=5)
                tk.Label(row, text=str(round(perc, 1)) + "%", font=("Arial", 11), 
                         bg=row_bg, width=15).pack(side="left", padx=5)
        
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(pady=20)
        tk.Button(btn_frame, text="🗑️ امسح السجل", command=self.confirm_clear, 
                  bg="#e74c3c", fg="white", font=("Arial", 11), width=15).pack(side="left", padx=5)
        tk.Button(btn_frame, text="🔙 رجوع", command=self.setup_ui, 
                  bg="#3498db", fg="white", font=("Arial", 11), width=15).pack(side="left", padx=5)

    def confirm_clear(self):
        """
        Asks for confirmation before clearing the report file.
        Prevents accidental data loss.
        """
        answer = messagebox.askyesno("تأكيد", "متأكد إنك عايز تمسح كل السجل؟")
        if answer:
            if clear_report_file():
                messagebox.showinfo("تم", "تم مسح السجل بنجاح!")
            self.show_leaderboard_screen()

    def restart(self):
        """
        Resets the quiz and returns to the welcome screen.
        """
        self.setup_ui()


def run_gui():
    """
    Entry point for GUI mode.
    Creates the tkinter window and starts the application.
    """
    print("[INFO] Starting GUI mode...")
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
    print("[INFO] GUI mode closed")


if __name__ == "__main__":
    run_gui()
