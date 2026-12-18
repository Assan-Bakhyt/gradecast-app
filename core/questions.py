"""Quiz structure: steps, question types and the allowed feature values.

Every answer is stored as the dataset value itself (for example "M", 2 or "yes"),
so the mapping "UI option -> feature value" is the pair (option text, value)
from i18n.py. The table follows section 3 of design/DESIGN_SPEC.md.
"""

from i18n import t

YES_NO = ["yes", "no"]
SCALE_1_5 = [1, 2, 3, 4, 5]

# type: "chips" (buttons in a row), "scale" (buttons 1-5), "num" (number input)
QUESTIONS = {
    # step 1: about you
    "sex": {"type": "chips", "options": ["M", "F"]},
    "age": {"type": "num", "min": 15, "max": 22},
    "address": {"type": "chips", "options": ["U", "R"]},
    "traveltime": {"type": "chips", "options": [1, 2, 3, 4]},
    # step 2: family
    "famsize": {"type": "chips", "options": ["LE3", "GT3"]},
    "Pstatus": {"type": "chips", "options": ["T", "A"]},
    "Medu": {"type": "chips", "options": [0, 1, 2, 3, 4]},
    "Fedu": {"type": "chips", "options": [0, 1, 2, 3, 4]},
    "famrel": {"type": "scale", "options": SCALE_1_5},
    # step 3: study
    "studytime": {"type": "chips", "options": [1, 2, 3, 4]},
    "failures": {"type": "chips", "options": [0, 1, 2, 3]},
    "absences": {"type": "num", "min": 0, "max": 93},
    "higher": {"type": "chips", "options": YES_NO},
    "paid": {"type": "chips", "options": YES_NO},
    "famsup": {"type": "chips", "options": YES_NO},
    # step 4: free time
    "freetime": {"type": "scale", "options": SCALE_1_5},
    "goout": {"type": "scale", "options": SCALE_1_5},
    "health": {"type": "scale", "options": SCALE_1_5},
    "internet": {"type": "chips", "options": YES_NO},
    "activities": {"type": "chips", "options": YES_NO},
    "romantic": {"type": "chips", "options": YES_NO},
    # step 5: grades (optional)
    "G1": {"type": "num", "min": 0, "max": 20},
    "G2": {"type": "num", "min": 0, "max": 20},
}

STEPS = [
    {"id": "about", "questions": ["sex", "age", "address", "traveltime"], "optional": False},
    {"id": "family", "questions": ["famsize", "Pstatus", "Medu", "Fedu", "famrel"], "optional": False},
    {"id": "study", "questions": ["studytime", "failures", "absences", "higher", "paid", "famsup"],
     "optional": False},
    {"id": "free", "questions": ["freetime", "goout", "health", "internet", "activities", "romantic"],
     "optional": False},
    {"id": "grades", "questions": ["G1", "G2"], "optional": True},
]

# Questions that must be answered before a prediction
REQUIRED = [q for step in STEPS if not step["optional"] for q in step["questions"]]
GRADES = ["G1", "G2"]


def option_label(question, value, lang="ru"):
    """Text shown in the UI for one option of a question."""
    q = QUESTIONS[question]
    if q["type"] == "scale":
        return str(value)
    return t(f"questions.{question}.options", lang)[value]


def option_value(question, label, lang="ru"):
    """Feature value for an option text (the reverse of option_label)."""
    for value in QUESTIONS[question]["options"]:
        if option_label(question, value, lang) == label:
            return value
    raise ValueError(f"Unknown option {label!r} for {question}")


def is_valid(question, value):
    """True if the value is allowed for this question."""
    q = QUESTIONS[question]
    if value is None:
        return False
    if q["type"] == "num":
        return isinstance(value, (int, float)) and q["min"] <= value <= q["max"]
    return value in q["options"]


def missing_answers(answers, questions):
    """List of questions from `questions` that have no valid answer yet."""
    return [q for q in questions if not is_valid(q, answers.get(q))]
