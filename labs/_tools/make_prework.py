"""Write the pre-work: six exercise sheets, the entry quiz, and their answers.

    uv run labs/_tools/make_prework.py

Every snippet is run here; what it prints (or the last line of the error it raises) is what
goes into labs/solutions/prework.md, and under the examples of the sheets. Only the explanations are typed by hand.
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
    ("name = \"meter\"\nprint(name + \"-\" + \"42\")\nprint(len(name))", "+ joins two texts; len counts characters."),
    ("reading = \"0.742\"\nprint(reading * 2)", "The quotes make it text. Text times 2 is the text twice."),
    ("reading = float(\"0.742\")\nprint(reading * 2)", "float turns the text into a number first."),
    ("total = 3\ntotal = total + 2\ntotal += 1\nprint(total)", "A name can be given a new value; += is a shorter way to write the same."),
    ("price = 4\nprint(\"total: \" + price)", "Text and a number cannot be joined with +. Write \"total: \" + str(price): str turns the number into text."),
]
CONDITIONS = [
    ("m3 = 250\nif m3 > 200:\n    print(\"reject\")\nelif m3 > 100:\n    print(\"check\")\nelse:\n    print(\"accept\")",
     "The first true condition wins; the others are not looked at."),
    ("district = \"D-05\"\nprint(district == \"d-05\")\nprint(district != \"D-04\")", "Comparison of text is exact: capital letters count."),
    ("m3 = 5\nprint(0 <= m3 <= 200)\nprint(m3 > 1 and m3 < 3)\nprint(not m3 == 5)", "and needs both sides; m3 == 5 is True, and not turns it into False."),
    ("text = \"\"\nif text:\n    print(\"has text\")\nelse:\n    print(\"empty\")", "An empty text counts as false in a condition."),
    ("m3 = 5\nif m3 = 5:\n    print(\"five\")", "= gives a name to a value, == compares. A condition needs ==: if m3 == 5:"),
]
LOOPS = [
    ("for day in [1, 2, 3]:\n    print(day * 10)", "The body runs once for each item."),
    ("total = 0\nfor value in [0.5, 1.5, 2.0]:\n    total = total + value\nprint(total)", "The print is outside the loop, so it runs once, at the end."),
    ("count = 0\nfor value in [0.5, 250.0, 1.5, 300.0]:\n    if value > 200:\n        count += 1\nprint(count)", "A condition inside a loop: two values are above 200."),
    ("for i in range(3):\n    print(i)", "range(3) gives 0, 1 and 2: three numbers, starting at zero."),
    ("values = [4, 8, 6]\nprint(values[0], values[-1], len(values))", "Positions start at 0; -1 is the last item."),
    ("n = 3\nwhile n > 0:\n    print(n)\n    n -= 1\nprint(\"done\")", "A while loop runs as long as its condition is true."),
    ("for value in [1, 2, 3]:\nprint(value)", "The body of a loop must be indented: put four spaces before print."),
]
# Each sheet teaches its topic first: an introduction, then one or two examples that are run here too.
VALUES_INTRO = """A program is a list of instructions in a file. Python carries them out line by line, from top to
bottom. If it cannot read or carry out a line, it stops and shows an error message. A few lines of a
program are called a **snippet**.

A **value** is a piece of data. A number is written as it is: `12`, or `0.5` with a decimal point.
Text is written between quotes, so `12` is a number and `"12"` is text. `print(...)` shows the value
in its brackets, text without its quotes. With a comma between two values, it shows both, with a
space between them.

`=` gives a value a **name**: after `pumps = 4`, the name `pumps` stands for 4. Python works out the
right side first. So `pumps = pumps + 1` takes the old value, adds 1, and gives the name to the
result. `pumps += 1` is a shorter way to write the same line.

| You write | What it gives |
|---|---|
| `a + b` | the sum of two numbers, or two texts joined into one; not one of each |
| `a - b` | the difference |
| `a * b` | the product; if one of them is text, that text repeated: `"ab" * 3` is `"ababab"` |
| `a / b` | the division, always with a decimal point: `6 / 2` is `3.0` |
| `a // b` | how many whole times `b` fits into `a` |
| `a % b` | what is left over after that |
| `len(text)` | how many characters (letters, digits, signs, spaces) the text has |
| `float(text)` | the number that the text spells, with a decimal point; an error if it spells none |
| `str(number)` | the number as text: `str(12)` is `"12"` |

A sum or product with a decimal number in it has a decimal point too: `0.5 + 0.5` is `1.0`. In the
exercises, `m3` is a name for an amount of water in cubic metres; one cubic metre is 1,000 litres."""
VALUES_EXAMPLES = [
    ("pumps = 17\nprint(pumps / 2)\nprint(pumps // 5, pumps % 5)\npumps += 3\nprint(pumps)",
     "5 fits into 17 three whole times, and 2 are left over. The fourth line gives the name `pumps` to 17 + 3."),
    ("code = \"D-\" + \"04\"\nprint(code, len(code))\nlitres = \"250\"\nprint(float(litres) + 1)",
     "The joined text has four characters, and the hyphen is one of them. `litres` is text, so `float` makes a number of it before 1 is added."),
]
CONDITIONS_INTRO = """A program often has to choose. It does so with a **condition**: a question whose answer is one of two
values, `True` or `False`. Most conditions compare two values.

| You write | It asks |
|---|---|
| `a == b` | are they equal? |
| `a != b` | are they different? |
| `a < b`, `a > b` | is `a` smaller? is `a` larger? |
| `a <= b`, `a >= b` | the same two questions, and equal counts as true |
| `1 < a < 5` | is `a` between the two? Both comparisons must be true |

One `=` gives a name to a value, as in sheet 1. Two, `==`, ask a question. Two texts are equal only
if every character is the same, and `a` and `A` are different characters.

`and` gives `True` when both sides are true, `or` when at least one side is. `not` turns the answer
that follows it into the opposite.

`if` runs the lines below it only when its condition is true. `elif`, short for "else if", gives
another condition to try when the ones above were false. `else` runs when none was true. Python starts
at the top and runs only the first part that fits. Each of these three lines ends with a colon. The
lines that belong to it are **indented**: they start four spaces further in. The next line that is not
indented runs in every case.

Text can also stand alone as a condition: `""`, the empty text, counts as false, any other text as true."""
CONDITIONS_EXAMPLES = [
    ("pressure = 3\nif pressure < 2:\n    print(\"low\")\nelif pressure < 6:\n    print(\"good\")\nelse:\n    print(\"high\")\nprint(\"checked\")\n"
     "print(pressure > 8 or pressure == 3, not pressure < 8)",
     "3 is not below 2, but it is below 6. `checked` is not indented, so it is printed whatever the pressure is. In the last line, one side of `or` is true; `pressure < 8` is true as well, and `not` makes it `False`."),
]
LOOPS_INTRO = """A **list** holds several values in order, in square brackets with commas between them: `[2, 9, 5]`. To
read one value, write its **position** in square brackets after the name of the list. Positions start
at 0: `levels[0]` is the first value, `levels[1]` the second. `levels[-1]` is the last, and
`len(levels)` says how many values there are.

A **loop** runs the same lines several times. `for level in levels:` takes the values of the list one
after the other: `level` stands for the first value and the lines below run, then `level` stands for
the second value and they run again, up to the last. The lines that repeat are the **body** of the
loop. As with `if`, the first line ends with a colon and the body is indented by four spaces. The
next line that is not indented runs once, after the loop. An `if` can stand in the body; its own
lines are then indented by four more spaces.

`range(2)` gives a loop the numbers 0 and 1: two numbers, starting at 0. To add up or to count, give
a name the value 0 before the loop and change it in the body.

`while` repeats its body as long as a condition is true, and asks again before each turn. The body must
change something in the condition, or the loop never ends; Ctrl and C together stop such a program.
`tank -= 2` takes 2 away, just as `+=` adds."""
LOOPS_EXAMPLES = [
    ("levels = [2, 9, 5]\ntotal = 0\nfor level in levels:\n    total += level\n    print(level, total)\nprint(\"last:\", levels[-1])",
     "The body has two lines and runs three times, so `total` grows from 0 to 2, 11 and 16. The last line runs once."),
    ("tank = 5\nwhile tank > 1:\n    tank -= 2\n    print(tank)\nprint(\"stop\")",
     "Before the first turn `tank` is 5, before the second it is 3. Then it is 1, which is not above 1, so the loop ends."),
]
DICTIONARIES_INTRO = """A list finds a value by its position. A **dictionary** finds a value by a name that you choose, its
**key**. You write it in braces, as pairs of a key and a value with a colon between them. Square
brackets with a key read the value. With `=` after them, they change the value, or add the key if
it is new. In a list, `values[0] = 5` changes the first value in the same way. `in` asks whether a
key is there; on a list, it asks whether a value is there."""
DICTIONARIES_EXAMPLES = [(
    "reading = {\"meter_id\": \"M-0042\", \"m3\": 0.742}\nprint(reading[\"meter_id\"])\nreading[\"m3\"] = 0.75\nreading[\"day\"] = 3\n"
    "print(reading[\"m3\"], len(reading))\nprint(\"district\" in reading)",
    "Line 3 changes the value of a key that exists. Line 4 adds a new key, so the dictionary now has three pairs. No key is called `district`.")]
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
FUNCTIONS_EXAMPLES = [(
    "def cost(m3, price):\n    amount = m3 * price\n    return amount\n\n\ndef split_litres(litres):\n    return litres // 1000, litres % 1000\n\n\n"
    "print(\"ready\")\njune = cost(10, 2)\nprint(june)\nwhole, left = split_litres(2350)\nprint(whole, left)",
    "`ready` comes first, because the two bodies wait for a call. In `cost(10, 2)`, `m3` is 10 and `price` is 2; the call gives 20, and `june` names it. The second function gives two values: 2 cubic metres and 350 litres.")]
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
METHODS_EXAMPLES = [(
    "text = \" 0.742 \"\nclean = text.strip()\nprint(len(text), len(clean))\nreadings = [0.5]\nreadings.append(float(clean))\nprint(readings)",
    "`strip` gives new text of five characters; `text` still has seven. `append` changes the list, so `readings` has two values after line 5.")]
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
    ("After `a = 5` and `a = a + 1`, what is `a`?", ["5", "an error: a is already 5", "6", "a + 1"], 2, "The right side is computed first, then the result gets the name."),
    ("What is `\"12\" + \"3\"`?", ["15", "an error", "\"123\"", "\"15\""], 2, "Both are text, so + joins them."),
    ("Which line compares two values?", ["x = 3", "x == 3", "x := 3", "x => 3"], 1, "== compares; = gives a name to a value."),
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
# (number, file name, title, exercises, introduction, examples)
PARTS = [("1", "values", "Values, names and arithmetic", VALUES, VALUES_INTRO, VALUES_EXAMPLES),
         ("2", "conditions", "Conditions", CONDITIONS, CONDITIONS_INTRO, CONDITIONS_EXAMPLES),
         ("3", "loops", "Loops and lists", LOOPS, LOOPS_INTRO, LOOPS_EXAMPLES),
         ("4", "dictionaries", "Dictionaries", DICTIONARIES, DICTIONARIES_INTRO, DICTIONARIES_EXAMPLES),
         ("5", "functions", "Functions", FUNCTIONS, FUNCTIONS_INTRO, FUNCTIONS_EXAMPLES),
         ("6", "methods", "Method calls", METHODS, METHODS_INTRO, METHODS_EXAMPLES)]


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
               "Every output below was produced by running the snippet. Check your sheet only after you have written all your answers.", "",
               "Where a snippet prints several lines, the answer gives them on one line, with ` / ` between them.", ""]
    for number, name, title, items, intro, examples in PARTS:
        sheet = [f"# Pre-work {number}: {title}", "", intro, ""]
        for n, (source, why) in enumerate(examples, start=1):
            sheet += ["## Example" + (f" {n}" if len(examples) > 1 else ""), "", f"```python\n{source}\n```", "", "It prints:", "",
                      "```text\n" + run(source).replace(" / ", "\n") + "\n```", "", why, ""]
        sheet += ["## Exercises", "", "Write what each snippet prints before you run it. Then run it and compare. One snippet",
                  "in each sheet stops with an error: say which, and how you would repair it."]
        sheet += ["In the last exercise you write the lines yourself.", ""] if len(items[-1]) == 3 else [""]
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
