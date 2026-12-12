"""
game_logic.py
Team 5 - Ahmed, Khairy, Hamza
Zewail City - CSAI101 Final Project

This module handles all game logic operations:
- Input validation (name, answer)
- Text normalization and comparison
- Grade calculation
- Performance messaging
- Hint generation
"""


def check_name(name):
    """
    Input: name (str) - user entered name
    Output: bool - True if valid, False otherwise
    Description: Validates that the user name is not empty.
    Team Member: Khairy
    """
    is_valid = name.strip() != ""
    if not is_valid:
        print("[WARNING] Empty name entered")
    return is_valid


def clean_text(text):
    """
    Input: text (str) - any text string
    Output: str - normalized text
    Description: Normalizes text by stripping whitespace and converting to lowercase.
                 Used for answer comparison to handle case differences.
    Team Member: Khairy
    """
    return text.strip().lower()


def validate_answer_input(user_input):
    """
    Input: user_input (str) - answer entered by user
    Output: bool - True if valid, False otherwise
    Description: Validates that the user entered a non-empty answer.
    Team Member: Khairy
    """
    is_valid = user_input.strip() != ""
    if not is_valid:
        print("[WARNING] Empty answer submitted")
    return is_valid


def get_first_hint(correct_answer):
    """
    Input: correct_answer (str) - the correct answer text
    Output: str - first character or empty string
    Description: Returns the first character of the correct answer as a hint.
    Team Member: Khairy
    """
    if correct_answer and len(correct_answer) > 0:
        print("[DEBUG] Hint generated: first letter is", correct_answer[0])
        return correct_answer[0]
    return ""


def calculate_percentage(score, total):
    """
    Input: score (int), total (int)
    Output: float - percentage value
    Description: Calculates the percentage score.
                 Returns 0 if total is 0 to avoid division by zero.
    Team Member: Khairy
    """
    if total > 0:
        percentage = (score / total) * 100
        print("[DEBUG] Calculated percentage:", round(percentage, 1), "%")
        return percentage
    print("[WARNING] Total is 0, returning 0%")
    return 0


def get_grade_status(score, total):
    """
    Input: score (int), total (int)
    Output: str - grade in Arabic
    Description: Determines the grade based on percentage.
                 90%+ = ممتاز, 75%+ = جيد جداً, 50%+ = مقبول, below = راسب
    Team Member: Hamza
    """
    perc = calculate_percentage(score, total)

    if perc >= 90:
        grade = "ممتاز"
    elif perc >= 75:
        grade = "جيد جداً"
    elif perc >= 50:
        grade = "مقبول"
    else:
        grade = "راسب"

    print("[INFO] Grade calculated:", grade, "(" + str(round(perc, 1)) + "%)")
    return grade


def compare_ans(u_ans, c_ans):
    """
    Input: u_ans (str) - user answer, c_ans (str) - correct answer
    Output: bool - True if match, False otherwise
    Description: Compares user answer with correct answer after normalization.
    Team Member: Hamza
    """
    user_clean = clean_text(u_ans)
    correct_clean = clean_text(c_ans)
    is_correct = user_clean == correct_clean

    if is_correct:
        print("[INFO] Answer comparison: CORRECT")
    else:
        print("[INFO] Answer comparison: WRONG (user:", user_clean, ")")

    return is_correct


def get_performance_message(score, total):
    """
    Input: score (int), total (int)
    Output: str - performance message with emoji
    Description: Returns an encouraging or roasting message based on performance.
    Team Member: Hamza
    """
    perc = calculate_percentage(score, total)

    if perc >= 90:
        msg = "🌟 أداء رائع! انت نجم زويل الحقيقي!"
    elif perc >= 75:
        msg = "👍 كويس جداً! كمل على كده!"
    elif perc >= 50:
        msg = "😐 مقبول.. بس ممكن تبقى أحسن!"
    else:
        msg = "💔 يا خسارة.. راجع نفسك شوية!"

    print("[INFO] Performance message:", msg)
    return msg
