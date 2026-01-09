import random
from math import ceil


def form(num1, num2, op="+"):
    """
    Returns a tuple (question_str, answer_str).
    """
    if op == "+":
        question = f"{num1} + {num2} ="
        answer = f"{num1 + num2}"
    elif op == "-":
        question = f"{num1} - {num2} ="
        answer = f"{num1 - num2}"
    elif op == "*":
        question = f"{num1} × {num2} ="
        answer = f"{num1 * num2}"
    elif op == "/":
        question = f"{num1} ÷ {num2} ="
        if num2 == 0:
            answer = "undefined"
        else:
            quotient = num1 // num2
            remainder = num1 % num2
            if remainder == 0:
                answer = f"{quotient}"
            else:
                answer = f"{quotient} ... {remainder}"
    else:
        return "Invalid operator", "Error"

    return question, answer


def generate_2p2x():
    # Generate two random two-digit numbers
    num1 = random.randint(10, 99)
    while num1 % 10 == 0:
        num1 = random.randint(10, 99)
    num2o = random.randint((10 - num1 % 10), 9)

    num2 = random.randint(1, 9) * 10 + num2o

    return form(num1, num2, "+")


def generate_2p1x():
    num1 = random.randint(10, 99)
    num2 = random.randint((9 - num1 % 10), 9)

    return form(num1, num2, "+")


def generate_2m2():
    num1 = random.randint(10, 99)
    num2 = random.randint(10, num1)

    return form(num1, num2, "-")


def generate_2t1a():
    num1 = random.randint(2, 5)
    num2 = random.randint(10, 30)

    return form(num1, num2, "*")


def generate_2t1b():
    num1 = random.randint(6, 9)
    num2 = random.randint(10, 50)

    return form(num1, num2, "*")


def generate_2t1c():
    num1 = random.randint(2, 5)
    num2 = random.randint(50, 99)

    return form(num1, num2, "*")


def generate_2t1d():
    num1 = random.randint(6, 9)
    num2 = random.randint(50, 99)

    return form(num1, num2, "*")


def generate_3t2():
    num1 = random.randint(11, 99)
    num2 = random.randint(101, 999)

    return form(num1, num2, "*")


def generate_2d2():
    num2 = random.randint(10, 50)
    num1 = random.randint(2, ceil(120 / num2)) * num2

    return form(num1, num2, "/")


def generate_2d1():
    num2 = random.randint(2, 5)
    num1 = random.randint(2, ceil(120 / num2)) * num2

    return form(num1, num2, "/")


def generate_5d2():
    num2 = random.randint(10, 50)
    num1 = random.randint(100, ceil(100000 / num2)) * num2

    return form(num1, num2, "/")


def generate_5d2x():
    num2 = random.randint(10, 50)
    num1 = random.randint(100, ceil(90050 / num2)) * num2 + random.randint(1, num2 - 1)

    return form(num1, num2, "/")


def generate_4p4x():
    num1 = random.randint(1000, 9999)
    num2 = random.randint(1000, 9999)

    return form(num1, num2, "+")


def generate_4m4():
    num1 = random.randint(2000, 9999)
    num2 = random.randint(1000, num1) - 500

    return form(num1, num2, "-")


GENERATORS = {
    "2p2x": generate_2p2x,
    "2p1x": generate_2p1x,
    "2m2": generate_2m2,
    "2t1a": generate_2t1a,
    "2t1b": generate_2t1b,
    "2t1c": generate_2t1c,
    "2t1d": generate_2t1d,
    "3t2": generate_3t2,
    "2d2": generate_2d2,
    "2d1": generate_2d1,
    "5d2": generate_5d2,
    "5d2x": generate_5d2x,
    "4p4x": generate_4p4x,
    "4m4": generate_4m4,
}


class QuestionList:
    def __init__(self, c=3, t=25):
        self.questions = []  # Stores tuples (question_str, answer_str)
        self.c = c
        self.t = t

    def add(self, question_data):
        """
        question_data: tuple (question_str, answer_str)
        """
        self.questions.append(question_data)

    def _format_list(self, items):
        result = ""
        for i in range(0, len(items), self.c):
            for j in range(self.c):
                if i + j < len(items):
                    result += items[i + j].ljust(self.t, " ")
            result += "\n"
        return result

    def get_questions_str(self):
        questions = [q[0] for q in self.questions]
        return self._format_list(questions)

    def get_answers_str(self):
        answers = [f"{q[0]} {q[1]}" for q in self.questions]
        return self._format_list(answers)

    def __str__(self):
        return self.get_questions_str()

    def shuffle(self):
        random.shuffle(self.questions)


def generate(count, c=3, t=25):
    result = QuestionList(c=c, t=t)

    for key, item in count.items():
        if key in GENERATORS:
            func = GENERATORS[key]
            for _ in range(item):
                result.add(func())
        else:
            print(f"Warning: Unknown generator '{key}'")

    return result
