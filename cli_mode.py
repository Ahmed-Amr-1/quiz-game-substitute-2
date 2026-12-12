"""
cli_mode.py
Team 5 - Ahmed, Khairy, Hamza
Zewail City - CSAI101 Final Project

This module provides a Command Line Interface (CLI) version of the quiz.
It prints all output to the terminal/command window as required by the project.
"""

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


def print_header():
    """
    Prints the welcome header to the command window.
    """
    print("=" * 60)
    print("     مسابقة زويل الممتعة - نسخة سطر الأوامر (CLI)")
    print("     الفريق 5 - Ahmed, Khairy, Hamza")
    print("=" * 60)
    print()


def get_user_name_cli():
    """
    Gets user name from command line input.
    Validates and returns the name.
    """
    while True:
        name = input("اكتب اسمك: ").strip()
        if check_name(name):
            print("[INFO] Welcome,", name)
            return name
        print("[ERROR] الاسم فاضي! اكتب اسمك الأول.")


def select_difficulty_cli():
    """
    Displays difficulty options and gets user choice.
    Returns the selected filename.
    """
    print()
    print("اختار المستوى:")
    print("  1. 🟢 سهل (Easy)    - easy.txt")
    print("  2. 🟡 متوسط (Medium) - medium.txt")
    print("  3. 🔴 صعب (Hard)    - hard.txt")
    print()

    while True:
        choice = input("اختار رقم (1-3): ").strip()
        if choice == "1":
            print("[INFO] Selected: Easy mode")
            return "easy.txt"
        elif choice == "2":
            print("[INFO] Selected: Medium mode")
            return "medium.txt"
        elif choice == "3":
            print("[INFO] Selected: Hard mode")
            return "hard.txt"
        print("[ERROR] اختار رقم صحيح (1, 2, أو 3)")


def ask_question_cli(q_num, total, question, correct_answer):
    """
    Asks a single question via command line.
    Returns True if correct, False if wrong.
    Also handles hint requests.
    """
    print()
    print("-" * 50)
    print("سؤال", q_num, "من", total)
    print("-" * 50)
    print(question)
    print()

    hints_used = 0
    while True:
        answer = input("إجابتك (اكتب 'hint' للتلميح): ").strip()

        if answer.lower() == "hint":
            hint = get_first_hint(correct_answer)
            print("💡 تلميح: أول حرف هو '" + hint + "'")
            hints_used += 1
            continue

        if validate_answer_input(answer):
            break
        print("[ERROR] اكتب إجابة يا معلم!")

    if compare_ans(answer, correct_answer):
        print("✅ إجابة صحيحة! أحسنت!")
        return True, hints_used
    else:
        roast = random.choice(قائمة_الردود)
        print("❌", roast)
        print("الإجابة الصحيحة هي:", correct_answer)
        return False, hints_used


def run_quiz_cli():
    """
    Main CLI quiz flow.
    Loads questions, asks them, calculates score, saves results.
    All output is printed to the command window.
    """
    print_header()

    # Get user info
    name = get_user_name_cli()
    filename = select_difficulty_cli()

    # Load questions
    questions = load_data(filename)
    if not questions:
        print("[ERROR] ملف الأسئلة فاضي أو مش موجود!")
        return

    random.shuffle(questions)
    print("[INFO] Loaded", len(questions), "questions. Let's start!")
    print()

    # Quiz loop
    score = 0
    total_hints = 0

    for i, (q_text, q_answer) in enumerate(questions, 1):
        is_correct, hints = ask_question_cli(i, len(questions), q_text, q_answer)
        if is_correct:
            score += 1
        total_hints += hints

    # Final results
    print()
    print("=" * 60)
    print("                    🎉 النتيجة النهائية 🎉")
    print("=" * 60)
    print("الطالب:", name)
    print("الدرجة:", score, "من", len(questions))

    perc = calculate_percentage(score, len(questions))
    print("النسبة المئوية:", round(perc, 1), "%")

    grade = get_grade_status(score, len(questions))
    print("التقدير:", grade)
    print("تلميحات مستخدمة:", total_hints)

    perf_msg = get_performance_message(score, len(questions))
    print(perf_msg)

    print("=" * 60)

    # Save to file
    save_to_file(name, score, len(questions), grade)
    print("[INFO] Result saved to final_report.txt")


def show_leaderboard_cli():
    """
    Displays leaderboard in the command window.
    """
    print()
    print("=" * 60)
    print("                    📊 لوحة الشرف")
    print("=" * 60)

    results = read_leaderboard()

    if not results:
        print("مفيش نتايج لسه! العب أول مرة.")
    else:
        sorted_results = sorted(results, key=lambda x: (x[1]/x[2]) if x[2] > 0 else 0, reverse=True)
        print()
        print(f"{'الاسم':<20} {'الدرجة':<12} {'النسبة':<10}")
        print("-" * 50)
        for name, score, total in sorted_results[:10]:
            perc = calculate_percentage(score, total)
            print(f"{name:<20} {str(score)+'/'+str(total):<12} {round(perc,1):<10}%")

    print("=" * 60)


def main_cli():
    """
    Main entry point for CLI mode.
    Provides menu to start quiz, view leaderboard, or exit.
    """
    while True:
        print_header()
        print("القائمة الرئيسية:")
        print("  1. 🎮 ابدأ المسابقة")
        print("  2. 📊 عرض لوحة الشرف")
        print("  3. 🚪 خروج")
        print()

        choice = input("اختار رقم (1-3): ").strip()

        if choice == "1":
            run_quiz_cli()
        elif choice == "2":
            show_leaderboard_cli()
        elif choice == "3":
            print("شكراً للعب! مع السلامة يا نجم! 👋")
            break
        else:
            print("[ERROR] اختار رقم صحيح")

        print()
        input("اضغط Enter للاستمرار...")
        print()


if __name__ == "__main__":
    main_cli()
