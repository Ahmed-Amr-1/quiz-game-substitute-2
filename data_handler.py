"""
data_handler.py
Team 5 - Ahmed, Khairy, Hamza
Zewail City - CSAI101 Final Project

This module handles all file input/output operations:
- Reading quiz questions from text files
- Saving student results to final_report.txt
- Reading leaderboard data
- Clearing report history
"""

import os


def load_data(filename):
    """
    Input: filename (str) - path to the questions file
    Output: list of [question, answer] pairs
    Description: Reads quiz questions from a text file.
                 Each line should be in format: question,answer
    Team Member: Ahmed
    """
    questions = []
    print("[DEBUG] Loading questions from file:", filename)

    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                if ',' in line:
                    questions.append(line.strip().split(','))
        print("[DEBUG] Loaded", len(questions), "questions successfully")
    else:
        print("[ERROR] File not found:", filename)

    return questions


def save_to_file(name, score, total, grade):
    """
    Input: name (str), score (int), total (int), grade (str)
    Output: None (writes to file)
    Description: Saves student result to final_report.txt with grade.
                 Appends to existing file to keep history.
    Team Member: Ahmed
    """
    line = "الطالب: " + name + " | الدرجة: " + str(score) + "/" + str(total) + " | التقدير: " + grade

    with open("final_report.txt", "a", encoding='utf-8') as f:
        f.write(line + "\n")

    print("[INFO] Result saved to final_report.txt:", name, "-", score, "/", total, "-", grade)


def read_leaderboard():
    """
    Input: None
    Output: list of tuples (name, score, total)
    Description: Reads all past results from final_report.txt.
    Team Member: Ahmed
    """
    results = []
    print("[DEBUG] Reading leaderboard from final_report.txt")

    if os.path.exists("final_report.txt"):
        with open("final_report.txt", "r", encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if "الدرجة:" in line and "|" in line:
                    try:
                        name_part = line.split("|")[0].replace("الطالب:", "").strip()
                        score_part = line.split("|")[1].replace("الدرجة:", "").strip()
                        score_val = int(score_part.split("/")[0])
                        total_val = int(score_part.split("/")[1])
                        results.append((name_part, score_val, total_val))
                    except:
                        continue
        print("[DEBUG] Found", len(results), "records in leaderboard")
    else:
        print("[INFO] No report file found yet")

    return results


def clear_report_file():
    """
    Input: None
    Output: bool - True if cleared, False if file didn't exist
    Description: Clears the final_report.txt file.
                 Used when user wants to reset all history.
    Team Member: Ahmed
    """
    if os.path.exists("final_report.txt"):
        with open("final_report.txt", "w", encoding='utf-8') as f:
            f.write("")
        print("[INFO] Report file cleared successfully")
        return True

    print("[INFO] No report file to clear")
    return False
