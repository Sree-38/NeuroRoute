
import re


def calculate_complexity(question):

    score = 0

    # 1. Count the number of words
    words = question.split()
    word_count = len(words)

    if word_count > 20:
        score += 2
    elif word_count > 10:
        score += 1

    # 2. Check for complex keywords
    complex_keywords = [
        "compare",
        "analyse",
        "analyze",
        "evaluate",
        "justify",
        "recommend",
        "optimize",
        "optimise",
        "predict",
        "multiple",
        "relationship",
        "limitations"
    ]

    for keyword in complex_keywords:
        if keyword in question.lower():
            score += 2

    # 3. Check for multiple tasks
    task_words = [
        "and",
        "also",
        "then",
        "finally"
    ]

    for word in task_words:
        if re.search(r"\b" + word + r"\b", question.lower()):
            score += 1

    # 4. Assign complexity level
    if score <= 2:
        complexity = "low"

    elif score <= 5:
        complexity = "medium"

    else:
        complexity = "high"

    return complexity, score


# Test the complexity detector
if __name__ == "__main__":

    questions = [
        "What is Python?",
        "Explain supervised learning with an example.",
        "Compare decision trees and random forests, analyse their limitations and recommend the best algorithm."
    ]

    for question in questions:

        complexity, score = calculate_complexity(question)

        print("\nQuestion:", question)
        print("Complexity:", complexity)
        print("Score:", score)
