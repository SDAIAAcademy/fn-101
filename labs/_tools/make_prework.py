"""Write the pre-work: six exercise sheets, the entry quiz, and their answers.

    uv run labs/_tools/make_prework.py

Every snippet is run here; what it prints (or the last line of the error it raises) is what
goes into labs/solutions/prework.md, and under the examples of sheets 4 to 6. Only the explanations are typed by hand.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]

# (snippet, explanation). A snippet that ends in an error is a "find the mistake" exercise.
# (snippet, explanation, task): a writing exercise. The sheet shows the task and the output, the answers show the snippet.
VALUES = [
    ("litres = 1500\nm3 = litres / 1000\nprint(m3)", "/ always gives a number with a decimal point."),
    ("days = 30\nweeks = days // 7\nleft = days % 7\nprint(weeks, left)", "// is whole division, % is the remainder."),
    ("name = \"meter\"\nprint(name + \"-\" + \"42\")\nprint(len(name))", "+ joins two strings; len counts characters."),
    ("reading = \"0.742\"\nprint(reading * 2)", "The quotes make it text. Text times 2 is the text twice."),
    ("reading = float(\"0.742\")\nprint(reading * 2)", "float turns the text into a number first."),
    ("total = 3\ntotal = total + 2\ntotal += 1\nprint(total)", "A name can be bound again; += is short for the line above it."),
    ("price = 4\nprint(\"total: \" + price)", "Text and a number cannot be joined with +. Write \"total: \" + str(price): str turns the number into text."),
]
CONDITIONS = [
    ("m3 = 0.9\nif m3 > 1:\n    print(\"high\")\nelse:\n    print(\"normal\")", "0.9 is not above 1, so the else branch runs."),
    ("m3 = 250\nif m3 > 200:\n    print(\"reject\")\nelif m3 > 100:\n    print(\"check\")\nelse:\n    print(\"accept\")",
     "The first true condition wins; the others are not looked at."),
    ("district = \"D-05\"\nprint(district == \"d-05\")\nprint(district != \"D-04\")", "Comparison of text is exact: capital letters count."),
    ("m3 = 5\nprint(0 <= m3 <= 200)\nprint(m3 > 1 and m3 < 3)\nprint(not m3 == 5)", "and needs both sides; not turns True into False."),
    ("text = \"\"\nif text:\n    print(\"has text\")\nelse:\n    print(\"empty\")", "An empty string counts as false in a condition."),
    ("m3 = 5\nif m3 = 5:\n    print(\"five\")", "= binds a name, == compares. A condition needs ==."),
]
LOOPS = [
    ("for day in [1, 2, 3]:\n    print(day * 10)", "The body runs once for each item."),
    ("total = 0\nfor value in [0.5, 1.5, 2.0]:\n    total = total + value\nprint(total)", "The print is outside the loop, so it runs once, at the end."),
    ("count = 0\nfor value in [0.5, 250.0, 1.5, 300.0]:\n    if value > 200:\n        count += 1\nprint(count)", "A condition inside a loop: two values are above 200."),
    ("for i in range(3):\n    print(i)", "range(3) gives 0, 1 and 2: three numbers, starting at zero."),
    ("values = [4, 8, 6]\nprint(values[0], values[-1], len(values))", "Positions start at 0; -1 is the last item."),
    ("n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nprint(\"done\")", "A while loop runs as long as its condition is true."),
    ("for value in [1, 2, 3]:\nprint(value)", "The body of a loop must be indented."),
]
# The next three sheets teach their topic first: an introduction, then an example that is run here too.
DICTIONARIES_INTRO = """A list finds a value by its position. A **dictionary** finds a value by a name that you choose, its
**key**. You write it in braces, as pairs of a key and a value with a colon between them. Square
brackets with a key read the value. With `=` after them, they change the value, or add the key if
it is new. In a list, `values[0] = 5` changes the first value in the same way. `in` asks whether a
key is there; on a list, it asks whether a value is there."""
DICTIONARIES_EXAMPLE = (
    "reading = {\"meter_id\": \"M-0042\", \"m3\": 0.742}\nprint(reading[\"meter_id\"])\nreading[\"m3\"] = 0.75\nreading[\"day\"] = 3\n"
    "print(reading[\"m3\"], len(reading))\nprint(\"district\" in reading)",
    "Line 3 changes the value of a key that exists. Line 4 adds a new key, so the dictionary now has three pairs. No key is called `district`.")
DICTIONARIES = [
    ("rows = [{\"meter_id\": \"M-0001\", \"m3\": 0.5}, {\"meter_id\": \"M-0002\", \"m3\": 1.5}]\ntotal = 0\nfor row in rows:\n"
     "    total = total + row[\"m3\"]\nprint(rows[0][\"meter_id\"], total)",
     "A list of dictionaries: rows[0] is the first dictionary, and [\"meter_id\"] then reads one of its values. In the loop, row is one dictionary at a time."),
    ("meter = {\"meter_id\": \"M-0042\", \"district\": \"D-05\"}\nprint(meter[\"District\"])",
     "The dictionary has no key with a capital D. Write the key exactly as it was made: meter[\"district\"]."),
    ("meter = {\"meter_id\": \"M-0007\", \"readings\": [0.4, 0.6]}\nprint(meter[\"readings\"][0])\nprint(len(meter[\"readings\"]))",
     "The value of a key can be a list. The first brackets give the list, the second a position in it.",
     "Make a dictionary `meter` with two keys: `meter_id` holds the text `M-0007`, and `readings` holds the\nlist `[0.4, 0.6]`. "
     "Using `meter`, print the first reading, then the number of readings."),
]
FUNCTIONS_INTRO = """A **function** is a piece of code with a name, so that you can run it many times with different
values. `def` gives the name and, in brackets, the **parameters**: the names of the values that the
function will receive. The indented lines below are its body.

The body does not run when Python reads `def`. It runs when you **call** the function: its name, then
brackets with the values to use, the **arguments**. The first argument goes to the first parameter,
the second to the second. `return` ends the call and hands a value back to the line that made the
call, where you can print it or give it a name. With a comma, `return` hands back two values, and two
names can receive them. A function without `return` just runs its body, and its call stands on a line
of its own."""
FUNCTIONS_EXAMPLE = (
    "def cost(m3, price):\n    amount = m3 * price\n    return amount\n\n\ndef split_litres(litres):\n    return litres // 1000, litres % 1000\n\n\n"
    "print(\"ready\")\njune = cost(10, 2)\nprint(june)\nwhole, left = split_litres(2350)\nprint(whole, left)",
    "`ready` comes first, because the two bodies wait for a call. In `cost(10, 2)`, `m3` is 10 and `price` is 2; the call gives 20, and `june` names it. The second function gives two values: 2 cubic metres and 350 litres.")
FUNCTIONS = [
    ("def status(m3):\n    if m3 > 200:\n        return \"check\"\n    return \"normal\"\n\n\nprint(status(250))\nprint(status(0.7))",
     "return ends the call at once, so the first call never reaches the last line of the body. In the second call the condition is false."),
    ("def cost(m3, price):\n    return m3 * price\n\n\nprint(cost(10))",
     "The function has two parameters and the call gives one argument. Give both: cost(10, 2)."),
    ("def used(before, after):\n    return after - before\n\n\nprint(used(1200, 1215))\nprint(used(1215, 1240))",
     "The function returns the result and the caller prints it. The order of the arguments matters: used(1215, 1200) gives -15.",
     "Write a function `used` with two parameters, `before` and `after`: what a meter's counter showed at the\nstart and at the end of a day. "
     "It returns the difference and prints nothing itself. Call it for 1200 and\n1215, then for 1215 and 1240, and print each result."),
]
METHODS_INTRO = """A **method** is a function that belongs to a value. You write the value, a dot, the name of the method,
and brackets with the arguments, if it takes any: `text.strip()`, `items.append(x)`. Text has its own
methods, and a list has others.

| Call | What it does |
|---|---|
| `text.strip()` | gives new text without the spaces and line ends at both sides |
| `text.upper()` | gives new text in capital letters |
| `text.split(";")` | gives a list of the parts between the semicolons |
| `items.append(x)` | adds `x` at the end of the list |
| `items.remove(x)` | takes the first `x` out of the list |
| `items.clear()` | takes everything out of the list |

The methods of text in this table **give back** a new value: put a name in front to keep it, as in
`clean = text.strip()`. The three methods of a list **change the list** and give back no result, so each
stands on a line of its own. Several calls in a row run from left to right."""
METHODS_EXAMPLE = (
    "text = \" 0.742 \"\nclean = text.strip()\nprint(len(text), len(clean))\nreadings = [0.5]\nreadings.append(float(clean))\nprint(readings)",
    "`strip` gives new text of five characters; `text` still has seven. `append` changes the list, so `readings` has two values after line 5.")
METHODS = [
    ("line = \" M-0042;D-05;0.742 \"\nparts = line.strip().split(\";\")\nprint(parts[0], len(parts))",
     "strip runs first and gives text without the outer spaces; split then cuts that text into a list of three parts."),
    ("reading = 0.742\nprint(reading.strip())",
     "strip belongs to text, and this value is a number. A number has no spaces to remove: print(reading) is enough."),
    ("codes = []\nfor code in [\" d-05\", \"d-04 \"]:\n    codes.append(code.strip().upper())\nprint(codes)",
     "The two text methods give the clean code, and append adds it to the list. Python prints text inside a list with its quotes.",
     "Start with an empty list, `codes = []`. Loop over the list `[\" d-05\", \"d-04 \"]` and add each code to\n`codes`, "
     "without spaces and in capital letters. Print `codes` after the loop."),
]
# (question, options, index of the right one, explanation)
QUIZ = [
    ("What does `print(7 // 2, 7 % 2)` print?", ["3.5 1", "3 1", "3 0.5", "4 1"], 1, "Whole division gives 3, the remainder is 1."),
    ("After `a = 5` and `a = a + 1`, what is `a`?", ["5", "an error: a is already 5", "6", "a + 1"], 2, "The right side is computed first, then the name is bound to the result."),
    ("What is `\"12\" + \"3\"`?", ["15", "an error", "\"123\"", "\"15\""], 2, "Both are text, so + joins them."),
    ("Which line compares two values?", ["x = 3", "x == 3", "x := 3", "x => 3"], 1, "== compares; = binds a name."),
    ("How many times does the body of `for i in range(4):` run?", ["4", "3", "5", "it depends on i"], 0, "range(4) gives 0, 1, 2, 3."),
    ("`values = [10, 20, 30]`. What is `values[1]`?", ["30", "10", "an error", "20"], 3, "Positions start at 0."),
    ("Which condition is true for `m3 = 200`?", ["m3 > 200", "m3 < 200", "m3 >= 200", "m3 != 200"], 2, ">= includes the boundary."),
    ("What does `float(\"N/A\")` do?", ["gives 0.0", "gives None", "gives \"N/A\"", "raises an error"], 3, "Text that is not a number cannot be converted: Python raises a ValueError."),
    ("In `if a:` followed by an indented line and then a line that is not indented, when does the last line run?", ["only if a is true", "only if a is false", "always", "never"], 2, "Only the indented line belongs to the if."),
    ("`total = 0`, then a loop adds 2 three times, then `print(total)` after the loop. What is printed?", ["6", "2", "2 4 6", "0"], 0, "The print is after the loop and runs once."),
    ("`row = {\"meter_id\": \"M-0042\", \"m3\": 0.742}`. What is `row[\"m3\"]`?", ["\"m3\"", "\"M-0042\"", "an error", "0.742"], 3, "Square brackets with a key give the value of that key."),
    ("The body of `def double(x):` is one line, `return x * 2`. What does `print(double(4) + 1)` print?", ["8", "9", "10", "nothing: the function has no print"], 1, "The call hands back 8, and 1 is added to it."),
    ("After `items = [1, 2]` and `items.append(5)`, what is `items`?", ["[1, 2, 5]", "[5]", "[1, 2]", "[1, 7]"], 0, "append adds one value at the end of the list."),
]
# (number, file name, title, exercises, introduction, example); the first three sheets have exercises only.
PARTS = [("1", "values", "Values, names and arithmetic", VALUES, None, None), ("2", "conditions", "Conditions", CONDITIONS, None, None),
         ("3", "loops", "Loops and lists", LOOPS, None, None),
         ("4", "dictionaries", "Dictionaries", DICTIONARIES, DICTIONARIES_INTRO, DICTIONARIES_EXAMPLE),
         ("5", "functions", "Functions", FUNCTIONS, FUNCTIONS_INTRO, FUNCTIONS_EXAMPLE),
         ("6", "methods", "Method calls", METHODS, METHODS_INTRO, METHODS_EXAMPLE)]


def run(source: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        file = Path(tmp) / "exercise.py"
        file.write_text(source, encoding="utf-8")
        done = subprocess.run([sys.executable, str(file)], capture_output=True, text=True, encoding="utf-8",
                              env=dict(os.environ, PYTHONUTF8="1"), check=False)
    if done.returncode != 0:
        return "error: " + done.stderr.strip().splitlines()[-1]
    return " / ".join(done.stdout.strip().splitlines())


def main() -> int:
    answers = ["# Pre-work: answers", "",
               "Every output below was produced by running the snippet. Check your sheet only after you have written all your answers.", ""]
    for number, name, title, items, intro, example in PARTS:
        sheet = [f"# Pre-work {number}: {title}", ""]
        if example:
            source, why = example
            sheet += [intro, "", "## Example", "", f"```python\n{source}\n```", "", "It prints:", "",
                      "```text\n" + run(source).replace(" / ", "\n") + "\n```", "", why, "", "## Exercises", ""]
        sheet += ["Write what each snippet prints before you run it. Then run it and compare. One snippet",
                  "in each sheet stops with an error: say which, and how you would repair it."]
        sheet += ["In the last exercise you write the lines yourself.", ""] if example else [""]
        answers += [f"## Pre-work {number}: {title}", ""]
        for n, (source, why, *task) in enumerate(items, start=1):
            if task:
                sheet += [f"**{n}.** {task[0]}", "", "It should print:", "", "```text\n" + run(source).replace(" / ", "\n") + "\n```", ""]
                answers += [f"**{n}.** One way to write it:", "", f"```python\n{source}\n```", "", f"It prints `{run(source)}`. {why}", ""]
                continue
            sheet += [f"**{n}.**", "", f"```python\n{source}\n```", ""]
            answers += [f"**{n}.** `{run(source)}`. {why}", ""]
        (LABS / "prework" / f"{number}_{name}.md").write_text("\n".join(sheet), encoding="utf-8", newline="\n")
    quiz = ["# Entry quiz", "",
            "Thirteen questions, twenty minutes, without running anything and without an assistant. Eleven right",
            "answers, with questions 11, 12 and 13 among them, mean you are ready for Day 1. Otherwise, work",
            "through the sheets of the questions you missed (sheet 4 for question 11, 5 for 12, 6 for 13),",
            "and tell your trainer before the course starts: nobody is turned away for the result.", ""]
    answers += ["## Entry quiz", ""]
    for n, (question, options, right, why) in enumerate(QUIZ, start=1):
        quiz += [f"**{n}.** {question}", ""] + [f"- {'ABCD'[i]}. {option}" for i, option in enumerate(options)] + [""]
        answers += [f"**{n}.** {'ABCD'[right]}. {why}", ""]
    (LABS / "prework" / "entry_quiz.md").write_text("\n".join(quiz), encoding="utf-8", newline="\n")
    (LABS / "solutions" / "prework.md").write_text("\n".join(answers), encoding="utf-8", newline="\n")
    print("pre-work written:", sum(len(part[3]) for part in PARTS), "exercises,", len(QUIZ), "quiz questions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
