---
course: "Python for Data and AI Work"
code: "FN-101"
version: "2027.5.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-101/"
---

# Python for Data and AI Work

Read, trace and debug Python by hand, then write small typed functions that grow into a command-line tool that reruns

Participants write Python the way data and AI work needs it: small typed functions over collections and files, errors that fail loudly, and code moved out of notebooks into scripts that rerun. The case is a fictional regional water utility with synthetic meter readings in comma-separated values (CSV) files and bilingual service tickets in JavaScript Object Notation (JSON) Lines. Each day opens with an AI-off drill in reading, tracing or debugging code by hand, and the labs grow into a command-line tool that validates readings, flags anomalies and writes a summary report. Arabic text normalisation and SQL are left to FN-104, version control to FN-102.

- **Audience:** Beginners. Graduates and career changers entering the AI Engineering or Data Science track; computing and data graduates who pass the placement test skip the courses it covers.
- **Prerequisites:** Productivity (https://sdaiaacademy.github.io/productivity/), the course that starts every learning path; Has written and run a short program in any language, or completed the guided pre-work on values, conditions and loops
- **Case study:** A regional water utility: A fictional utility with 600 meters in six districts. Its metering team checks a month of daily readings (a CSV file with missing, repeated, out-of-range and unknown-meter rows) and its customer care team works a queue of service tickets in Arabic and English (JSON Lines). Every lab works on these files and the labs grow into readcheck, a command-line tool that validates the readings, flags anomalies and writes a report; all data is synthetic and the same on every machine.

## Outcomes

- LO1 (Awareness): Explain what a short program prints, step by step, including name binding, shared mutable lists and dictionaries, and scope, given ten unseen snippets on paper, without a computer or assistant
- LO2 (Awareness): Distinguish when a notebook, a script or an importable module is the right home for a piece of code, given four tasks described by the utility's analysts
- LO3 (Applied): Implement typed functions that load, validate and aggregate records with lists, dictionaries, sets and comprehensions, given a month of meter readings with missing, duplicated and out-of-range values
- LO4 (Applied): Apply exception handling and input validation so that each bad record is reported with a reason instead of crashing or passing silently, given a ticket file with malformed lines, mixed Arabic and English text and a wrong encoding
- LO5 (Applied): Use a repeatable debugging method: reproduce, shrink the input, form a hypothesis, test it, fix, and add a regression check, given three seeded defects in the course codebase, with AI assistance off
- LO6 (Applied): Prepare a command-line tool from an exploratory notebook, with an entry point, arguments and a written report, given the utility's analysis notebook and raw files

## Day 1: Read before you write

Tracing code by hand, functions with contracts, type hints, and rebuilding code from its lines

#### [day1#title] Read before you write

*SDAIA Academy · Python for Data and AI Work*

Day 1: Tracing code by hand, functions with contracts, type hints, and rebuilding code from its lines

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FN-101

#### [day1#four-days-one-tool] Four days from reading one line to shipping one tool

*The week*

1. **Day 1**: Read before you write
2. **Day 2**: Collections
3. **Day 3**: Files, text and failure
4. **Day 4**: From notebook to tool
5. **Capstone**: Your own tool

#### [day1#ai-off-tutor-full] Three ways of working with an assistant, and every lab says which

*How we work*

- **AI off.** Drills, the first try at each debugging lab, the supervised check.
- **AI tutor.** The other labs. Hints and explanations, no code.
- **AI full.** The capstone. You delegate, then explain and change the code live.

#### [day1#utility-case] A regional water utility: 600 meters, one month, two messy files

*The case study*

| File | Holds |
| --- | --- |
| `meters.csv` | 600 meters in six districts |
| `readings_2026_09.csv` | 17,690 daily readings, 129 of them bad |
| `tickets.jsonl` | 400 service tickets, Arabic and English |

- **The metering analyst**: a notebook (code and results on one page) nobody else can rerun
- **The customer care lead**: wants the ticket queue sorted
- **You**: the junior analyst who builds **readcheck**, a command-line tool

#### [day1#workspace-setup] One command builds the workspace; every lab has its own folder

*Setup*

```bash
# file: terminal
uv run labs/kit/setup.py
cd ../water-labs
uv run lab.py list
cd 1.1
```

- `uv run …` runs Python with the project's tools
- `lab.py start 2.1 --discard` resets a lab
- `lab.py check 2.1` says what is still to do

#### [day1#course-assumes] What this course assumes

*Refresher*

- Every value has a type: `int` and `float` for numbers, `str` for text, `bool` for `True` or `False`
- A list holds values in order; counted from position 0
- A dictionary finds a value by its **key**, written in square brackets
- A function is named code: `def` lists its parameters, a call fills them, `return` hands back a result

#### [day1#drill-1] Predict the output · 10 minutes

*Drill 1 · AI off*

Five snippets on paper: `labs/drills/day1.md`. No computer, no assistant. Write what each prints.

#### [day1#agenda] Read before you write

*Today*

- **Session 1 · Values, names and references**: Names bind to objects, assignment never copies, and a shared list changes for every name that holds it
- **Session 2 · Functions with clear contracts**: One job per function, inputs and outputs stated, effects kept at the edge, and scope explained by the call stack
- **Session 3 · Type hints and a checker**: Type hints as promises a checker verifies: built-in generics, None as a value that must be handled, and reading the checker's report
- **Session 4 · Parsons problems**: Rebuilding a function from its scrambled lines: order, indentation, and the lines that do not belong

#### [day1#course-map] The course at a glance

*Python for Data and AI Work*

### Session 1: Values, names and references

#### [day1#s1] Values, names and references

*Session 1*

- Trace a short program line by line with a table of names and objects
- Predict when two names share one mutable object and when they do not
- Distinguish rebinding a name from mutating an object

Course map: Day 1 of 4, session 1 of 4

#### [day1#a-name-is-a-label] A name is a label tied to an object, not a box that holds a value

*Names and objects*

```python
# file: names.py
reading = 0.742
latest = reading
reading = 0.810
print(latest)
```

- Line 1 ties, or **binds**, `reading` to the object `0.742`
- Line 2 ties a **second name** to the same object
- Line 3 ties `reading` to a new object
- It prints `0.742`

> **Read `=` as "now names".**

#### [day1#assignment-never-copies] Does b = a copy the list?

*Assignment*

```python
# file: snippets/s1.py
a = [1, 2, 3]
b = a
b.append(4)
print(a, len(b))
```

- **It prints.** `[1, 2, 3, 4] 4`

No: assignment never copies. One list, two names, each an alias of the other.

> **What goes wrong.** `backup = rows`, then you clean `rows`: the backup is cleaned too.

#### [day1#mutate-or-rebind] A line either changes an object or moves a name. Know which.

*Two different things a line can do*

| The line | What it does | Who sees it |
| --- | --- | --- |
| `b.append(4)`, `b[0] = 9`, `d["k"] = 1` | changes the object (mutation) | every name |
| `b = b + [4]`, `b = []`, `n = n + 1` | moves the name (rebinding) | that name only |

> **The test.** A bare name left of `=` is rebinding. A dot or a bracket is mutation.

#### [day1#immutable-values] Numbers and text cannot change, so sharing them is harmless

*What can change*

- **Immutable: cannot be changed.** `int`, `float`, `str`, `bool`, `tuple`, `None`. A "change" makes a new object.
- **Mutable: can be changed in place.** `list`, `dict`, `set`, most objects you define.

```python
# file: snippets/s2.py
x = 10
y = x
y = y + 5
print(x, y)          # 10 15
```

#### [day1#copies-are-shallow] What does a copy of a dictionary share with the original?

*Copies*

```python
# file: snippets/s6.py
meter = {"id": "M-0042", "readings": [0.6]}
backup = dict(meter)
backup["id"] = "M-0043"
backup["readings"].append(0.7)
print(meter["id"], meter["readings"])
```

- **It prints.** `M-0042 [0.6, 0.7]`: only the id was safe.

- A copy is one level deep: `a[:]`, `list(a)`, `dict(d)`, `.copy()` make a new outer object
- The inside is **not** copied: one list of readings, two dictionaries
- `copy.deepcopy` copies all levels

#### [day1#equal-or-same] == asks "equal value?"; is asks "the same object?"

*Two questions*

```python
# file: same.py
a = [0.7, 0.9]
b = a
c = a[:]
print(a == c, a is c)    # True False
print(a == b, a is b)    # True True
```

- Use `==` for values, almost always
- Use `is` for `None`: `if value is None`

#### [day1#functions-share-arguments] A call ties the parameter name to the caller's object: no copy there either

*Calling a function*

```python
# file: snippets/s4.py
def add_reading(log, value):
    log.append(value)
    log = []
    log.append(-1)

day = [1.2]
add_reading(day, 0.8)
print(day)
```

- call: `log` and `day` name one list
- line 2: that list becomes `[1.2, 0.8]`
- line 3: `log` is tied to a new empty list
- line 4: the new list gets `-1`; nobody else sees it
- prints: `[1.2, 0.8]`

#### [day1#trace-table] Trace on paper: a column per name, a row per line that runs

*Tracing by hand*

| Line | `readings` | `copy` | Note |
| --- | --- | --- | --- |
| `readings = [0.7, 0.9]` | A: 0.7, 0.9 |  | new list A |
| `copy = readings[:]` | A | B: 0.7, 0.9 | slice: new list B |
| `copy[0] = 9.9` | A | B: 9.9, 0.9 | B changes |
| `readings.append(1.1)` | A: 0.7, 0.9, 1.1 | B | A changes |
| `print(readings, copy)` | `[0.7, 0.9, 1.1] [9.9, 0.9]` |  |  |

> **Give objects letters.** Two names with one letter share an object.

#### [day1#check-shared-list] What does the last line print?

*Checkpoint*

**Question:** `rows` starts as `[0.7, -1.0]`. Then: `before = rows`, `rows.remove(-1.0)`, `rows = rows + [0.5]`. What is `before` now?

- A. [0.7, -1.0]
- B. [0.7]
- C. [0.7, 0.5]
- D. [0.7, -1.0, 0.5]

#### [day1#lab-1-1] Trace eight snippets

Lab 1.1 · 25 min

Trace eight snippets on paper, then check each answer in a step visualiser.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D1_1_trace_eight_snippets.html)

- [ ] Build the workspace and open the lab folder (4 min)
- [ ] Predict the output of all eight on paper (10 min)
- [ ] Step through each wrong one in a visualiser (7 min)
- [ ] Note what you misread; run the check (4 min)
- [ ] ✱ Stretch: Change one line of snippet 7 so that both grids print the same, and predict before you run

### Session 2: Functions with clear contracts

#### [day1#s2] Functions with clear contracts

*Session 2*

- Split a script into functions that each do one job
- State a function's inputs and output in its signature and docstring
- Explain what a function can see and change, using scope and the call stack

Course map: Day 1 of 4, session 2 of 4

#### [day1#one-job-per-function] A forty-line script does four jobs, and you can test none of them

*One job each*

1. **1 · Load** read the file into rows
2. **2 · Clean** keep the numbers, count the rest
3. **3 · Compute** the amount due
4. **4 · Present** four lines of text

> A function per job gives each job a **name**, a **way in** and a **way out**.

#### [day1#contract-in-signature] Everything in comes through parameters; everything out through return

*In and out*

```python
# file: monthly_bill.py
def bill(total_m3):
    """Take a month's consumption in
    cubic metres; return the amount
    due in SAR."""
    if total_m3 <= 15:
        amount = total_m3 * 2.0
    else:
        amount = 30.0 + (total_m3 - 15) * 4.5
    return amount + 5.0
```

- The `def` line, the **signature**, names what comes in; the **docstring** says what comes out
- Together they are its contract: nothing outside is read or changed
- One line checks it: `bill(15.0) == 35.0`

> **What goes wrong.** A function that `print`s its result returns `None`.

#### [day1#pure-core-effects-edge] Keep files and printing at the edge, and the middle becomes easy to test

*Where the effects go*

- **Edge in.** `load_rows(path)` is the only function that opens a file.
- **The middle.** `clean`, `bill`, `format_bill`: same input, same output.
- **Edge out.** `main()` is the only place that prints.

> **This shape returns all week** in `readcheck`.

#### [day1#scope-local-names] A name bound inside a function lives inside that call, and nowhere else

*Names inside a function*

```python
# file: snippets/s5.py
total = 0

def add(value):
    total = value
    return total

add(5)
print(total, add(7))     # 0 7
```

- Assigning `total` inside `add` makes a **local** name
- A name's scope is where it can be seen; line 1's `total` is in the file's global scope
- A function may **read** an outer name; assigning never reaches it

#### [day1#call-stack] Every call gets its own frame of names, stacked on the caller's

*Calls inside calls*

1. **bill(17.211)** total_m3, amount
2. **main()** rows, values, skipped
3. **the file itself** load_rows, clean, bill, main

- The pile is the call stack; its top frame is the function running now
- When it returns, its frame and names are gone
- At an error, Python prints this stack, top frame last: a traceback

#### [day1#docstrings-and-doctests] A docstring states the contract; a doctest is an example that runs

*Saying the contract*

```python
# file: readings.py
def parse_value(text):
    """Turn the consumption cell into
    cubic metres.

    >>> parse_value(" 0.750 ")
    0.75
    >>> parse_value("12")
    12.0
    """
```

- First line: what goes in, what comes out
- `>>>` lines are examples anyone can retype
- `python -m doctest file.py` runs them

#### [day1#main-guard] The main guard lets a file be both a script and something to import

*Run or import*

```python
# file: monthly_bill.py
def main():
    rows = load_rows("data/sample_meter.csv")
    values, skipped = clean(rows)
    amount = bill(sum(values))
    ...

if __name__ == "__main__":
    main()
```

- Run the file: `__name__` is `"__main__"`, so `main()` runs
- Import it from another file: `__name__` is `"monthly_bill"`, nothing runs
- Tests import it, so they print no bill

#### [day1#default-argument-trap] A default value is made once, when the function is defined

*A trap in the signature*

```python
# file: snippets/s8.py
def tag(reading, tags=[]):
    tags.append(reading)
    return tags

first = tag("high")
second = tag("low")
print(first, second, first is second)
```

- **It prints.** `['high', 'low'] ['high', 'low'] True`

```python
# file: the fix
def tag(reading, tags=None):
    if tags is None:
        tags = []
```

> **One list for every call.** A mutable default remembers earlier calls.

#### [day1#check-function-contract] Which version of the function can be tested with one line?

*Checkpoint*

**Question:** A function counts the rows with an empty consumption cell. Which version can one `assert` check, with no file on disk?

- A. count_missing() opens the file and returns the count
- B. count_missing(rows) prints the count
- C. count_missing(rows) returns the count
- D. count_missing(rows) stores the count in a global

#### [day1#lab-1-2] Split a script into four functions

Lab 1.2 · 25 min

Split a 40-line script into four functions with stated inputs and outputs.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D1_2_split_40_line.html)

- [ ] Run the script and mark its four jobs (5 min)
- [ ] Move each job into a function with a docstring (12 min)
- [ ] Put the script part under a main guard (4 min)
- [ ] Run the tests and the check (4 min)
- [ ] ✱ Stretch: Add a doctest to bill for a month of exactly 15 cubic metres and run it

### Session 3: Type hints and a checker

#### [day1#s3] Type hints and a checker

*Session 3*

- Annotate parameters and return values with built-in types
- Read a type checker's report and find the line it points at
- Handle a value that may be None before using it

Course map: Day 1 of 4, session 3 of 4

#### [day1#hints-are-promises] A type hint is a promise about a value, written where a tool can check it

*Promises in the code*

```python
# file: parser.py
def parse_value(text: str) -> float | None:
    if text == "":
        return None
    return float(text)
```

- `text: str`: callers pass text
- `-> float | None`: a number, or `None`
- Python **ignores** hints at run time
- A type checker, a tool, finds lines that break them

#### [day1#built-in-generics] Say what is inside: a list of what, a dictionary from what to what

*Hints for collections*

| Hint | Reads as | At the water utility |
| --- | --- | --- |
| `list[float]` | a list of numbers | one meter's month |
| `dict[str, int]` | text keys, whole-number values | readings per district |
| `set[str]` | text values, each once | the known meter ids |
| `tuple[str, str, float]` | a tuple: three values, in order, fixed | meter, day, cubic metres |
| `dict[str, str]` | text to text | one row read from a file |

> **The last row matters.** Read from a file, every cell is text.

#### [day1#none-is-a-value] "Or None" in a hint forces every caller to handle the missing case

*The value that is not there*

```python
# file: before
value = parse_value(text)
return meter_id, day, round(value, 3)
```

An empty cell crashes at `round(None, 3)`.

```python
# file: after
value = parse_value(text)
if value is None:
    return None
return meter_id, day, round(value, 3)
```

After the test, the checker knows `value` is a `float`: narrowing.

> **Not `if not value`.** A reading of `0.0` is real, and "not value" too.

#### [day1#checker-reads-annotated-only] On code without hints, a clean report from the checker proves nothing

*Code without hints*

- **0** issues on the supplied parser; 4 of 6 tests fail
- **9** strict errors, all about missing hints
- **9** new errors after five signatures: real bugs

> **Strict mode** refuses functions without hints. The labs use `mypy --strict`.

#### [day1#read-a-checker-report] Every line of the report is a place, a complaint and a code

*Reading the report*

```text
# file: uv run mypy --strict parser.py
parser.py:26: error: "None" object is not iterable  [misc]
parser.py:43: error: Unsupported operand types for > ("float" and "str")  [operator]
parser.py:45: error: Incompatible return value type (got "str", expected "float | None")  [return-value]
```

- **Line 26.** Takes apart a value that may be `None`.
- **Line 43.** Compares a number with text: a TypeError.
- **Line 45.** Returns text where a number was promised.

#### [day1#hints-do-not-validate-data] A checker verifies your code, not the file someone sends you

*What hints cannot do*

- **The checker catches.** Text added to a number, a forgotten `None`, a wrong return: mistakes in the **program**.
- **The checker cannot see.** A cell holding `N/A`, 9,000 cubic metres, an unknown meter: mistakes in the **data**.

> **Both are needed.** Hints check code; validation checks data (Day 3).

#### [day1#checker-and-linter] A type checker and a linter read your code without running it

*Two kinds of tool*

| Tool | Asks | Examples | In the workspace |
| --- | --- | --- | --- |
| Type checker | do the values fit the hints? | mypy, Pyright | `uv run mypy --strict file.py` |
| Linter | anything unused or suspicious? | Ruff | `uv run ruff check` |
| Formatter | is the layout the usual one? | Ruff | `uv run ruff format` |

#### [day1#check-optional-return] The checker rejects this line. What is the right repair?

*Checkpoint*

**Question:** `highest(lines)` returns `float | None`. On `peak = highest(lines) * 1.1` the checker says `None` has no `*`.

- A. Keep the result in a name, test `is None`, then multiply
- B. Add `# type: ignore`, since files are never empty
- C. Change the hint of `highest` to `-> float`
- D. Write `if not highest(lines)` and return early

#### [day1#lab-1-3] Annotate the reading parser

Lab 1.3 · 25 min

Annotate the supplied reading parser and fix every error the type checker reports.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D1_3_annotate_supplied_reading.html)

- [ ] Run the tests and the checker on the supplied parser (4 min)
- [ ] Annotate every function (7 min)
- [ ] Fix each error the checker reports (10 min)
- [ ] Run the tests, the strict check and the lab check (4 min)
- [ ] ✱ Stretch: Replace the tuple with a NamedTuple so that reading[2] becomes reading.m3

### Session 4: Parsons problems

#### [day1#s4] Parsons problems

*Session 4*

- Order the lines of a function so that each name is bound before it is used
- Use indentation to say which lines belong to a branch, a loop or a try
- Reject a distractor by saying what it would do

Course map: Day 1 of 4, session 4 of 4

#### [day1#what-is-a-parsons-problem] All the lines are given, scrambled. You decide order and indentation.

*Scrambled lines*

```python
# file: scrambled
return total
if value >= 0:
total = value
def total_valid(values):
total += value
for value in values:
total = 0.0
```

- This is a Parsons problem: no syntax to recall, every character is on the page
- Left to you: the **structure**
- One line is a distractor: it does not belong

#### [day1#bind-before-use] A line can run only after the lines that bind the names it reads

*Rule 1: order*

1. **text = row[…].strip()** needs `row`, a parameter
2. **value = float(text)** needs `text`
3. **if value < 0 or value > 200:** needs `value`

- For each line, list the names it **reads**; find where each is **bound**
- Too early, and Python says `UnboundLocalError: cannot access local variable 'value'`

#### [day1#indentation-is-structure] Indentation says what belongs to what, and one level changes the answer

*Rule 2: indentation*

```python
# file: right
for value in values:
    if value >= 0:
        total += value
return total
```

```python
# file: one level off
for value in values:
    if value >= 0:
        total += value
    return total
```

- Left: return after the loop: the sum of valid values
- Right: return **inside** the loop: ends after the first value

#### [day1#guard-clauses-first] Reject each bad case early; what reaches the last line is good

*The shape of a validation function*

```python
# file: validate.py
def validate_reading(row, known):
    text = row["consumption_m3"].strip()
    if text == "":
        return "MISSING_VALUE"
    ...
    if row["meter_id"] not in known:
        return "UNKNOWN_METER"
    return ""
```

- Each `if` with its `return` is a guard clause: one bad case, one reason
- The order of guards is part of the specification

#### [day1#try-wraps-one-line] try wraps the one line that can fail; except names that failure

*Where the try goes*

```python
# file: validate.py
try:
    value = float(text)
except ValueError:
    return "NOT_A_NUMBER"
```

- `float("N/A")` stops with a **ValueError**, an exception: an error that code can catch
- `except TypeError:` catches nothing here: the function crashes
- A bare `except:` also catches your own mistakes

> **Name the exception you expect.** Try the failing call once and read the last line.

#### [day1#distractors-look-alike] Decide between two lines that look alike by running one row in your head

*Distractors*

| The row has | `if value < 0 or value > 200:` | `if value < 0 and value > 200:` |
| --- | --- | --- |
| `"250"` | False or True: **rejected** | False and True: accepted |
| `"-0.5"` | True or False: **rejected** | True and False: accepted |
| `"0.742"` | accepted | accepted |

> **No number is below 0 and above 200 at once.**

#### [day1#from-lines-to-writing] The same three questions build a function when no lines are given

*From reading to writing*

- **1 · What is the contract?** Inputs, output, the cases. Session 2.
- **2 · What must exist first?** The chain of names. Rule 1.
- **3 · What is inside what?** Loop, branch, try. Rule 2.

#### [day1#check-parsons-order] Where does the last line of the function go?

*Checkpoint*

**Question:** Placed: `count = 0`, the `for` line, the `if` line, `count += 1`. Left: `return count`. A test gets 1 for a bad row, then 30 good.

- A. Before the loop
- B. Under `count += 1`, same depth
- C. Under the `if` line, same depth
- D. After the loop, at the depth of `for`

#### [day1#lab-1-4] Rebuild a validation function

Lab 1.4 · 25 min

Reorder scrambled lines, with distractors, into a working validation function.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D1_4_reorder_scrambled_lines.html)

- [ ] Order the warm-up on paper, then in the editor (6 min)
- [ ] Order and indent the validation function (11 min)
- [ ] Run the tests; fix order or indentation (4 min)
- [ ] Say why each distractor is wrong; check (4 min)
- [ ] ✱ Stretch: Write one more distractor for a neighbour and say which test catches it

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **One object, many names.** Assignment never copies. Mutation shows in every name; rebinding in one.
- **A function is a contract.** In through parameters, out through return. Hints make it checkable.
- **Give the line an input.** Judge a line by running one value through it by hand.

#### [day1#next] Day 2: Collections for data work

*Next*

Finish any lab at home from its own folder. Tomorrow opens with drill 2.

## Day 2: Collections for data work

Dictionaries, sets, comprehensions, generators and data classes on a month of readings and a ticket queue

#### [day2#title] Collections for data work

*SDAIA Academy · Python for Data and AI Work*

Day 2: Dictionaries, sets, comprehensions, generators and data classes on a month of readings and a ticket queue

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FN-101

#### [day2#drill-2] Lists and dictionaries that share · 10 minutes

*Drill 2 · AI off*

Five snippets on paper: `labs/drills/day2.md`. No computer, no assistant. Write what each prints.

#### [day2#review-day1] One list or two?

*Review of Day 1*

**Question:** A function `clean(rows)` runs `rows.sort()` and returns `rows[:10]`. A caller writes `top = clean(month)`. Afterwards, what is true of `month`?

- A. It is unchanged: the function worked on its own copy
- B. It is sorted, and still has all its rows
- C. It is sorted and cut to ten rows
- D. It is the same object as `top`

#### [day2#agenda] Collections for data work

*Today*

- **Session 1 · Dictionaries for counting and grouping**: A dictionary as an index: counting, grouping, and why one lookup replaces a loop
- **Session 2 · Sets and membership**: Sets answer membership and difference questions directly: what is missing, what is unknown, what repeats
- **Session 3 · Comprehensions and generators**: Comprehensions build a collection in one expression; generators hand over one item at a time and keep memory flat
- **Session 4 · Records as data classes**: A data class gives a record named, typed fields; sorting with a key puts a queue in working order

### Session 1: Dictionaries for counting and grouping

#### [day2#s1] Dictionaries for counting and grouping

*Session 1*

- Count and group records with a dictionary in one pass
- Build an index from a key to a record and use it in place of a search
- Explain why a loop inside a loop is slow on 100,000 rows, and measure it

Course map: Day 2 of 4, session 1 of 4

#### [day2#dict-is-an-index] A dictionary answers "what belongs to this key?" in one step

*Dictionaries*

```python
# file: index.py
district_of = {
    "M-0001": "D-05",
    "M-0002": "D-04",
}
print(district_of["M-0002"])
print("M-9001" in district_of)
```

- Each **key** appears once and leads to one **value**
- A lookup does not search: it goes straight there
- `in` asks whether a key exists

> **That is an index, like the back of a book.** You do not read the book to find a word; you look it up.

#### [day2#counting-pattern] Counting: one pass, one dictionary, get with a default

*Pattern 1*

```python
# file: count.py
counts: dict[str, int] = {}
for reading in readings:
    meter_id = reading["meter_id"]
    counts[meter_id] = counts.get(meter_id, 0) + 1
```

- `counts.get(key, 0)`: the count so far, or 0
- `counts[key] += 1` alone raises `KeyError` on a new key
- `collections.Counter(…)` is this loop, ready made

- **On the month.** 588 meters; M-0001 has 30 readings, one per day.

#### [day2#grouping-pattern] Grouping: the value is a list, and each record joins the list of its key

*Pattern 2*

```python
# file: group.py
by_meter: dict[str, list[float]] = {}
for reading in readings:
    value = float(reading["consumption_m3"])
    meter_id = reading["meter_id"]
    by_meter.setdefault(meter_id, []).append(value)
```

- `setdefault(key, [])` gives the key's list, made empty the first time
- After the loop, `by_meter["M-0042"]` is that meter's month
- `readcheck` groups like this to find each meter's median, its middle value

> **What goes wrong.** `dict.fromkeys(ids, [])` gives every key the **same** list.

#### [day2#index-then-lookup] To combine two files, index one of them and look up from the other

*Pattern 3*

1. **1 · Index** meter id → district, once
2. **2 · Walk** each reading, one after another
3. **3 · Look up** its district, in one step

```python
# file: count.py
district_of = {m["meter_id"]: m["district"] for m in meters}
for reading in readings:
    district = district_of[reading["meter_id"]]
```

#### [day2#nested-loop-cost] The same counts, a hundred times slower: a loop inside a loop

*The cost of searching*

- **2.3 s** nested loop: search 600 meters per reading
- **0.024 s** dictionary: index once, one lookup per reading
- **300** comparisons per reading in the nested loop

> **It gets worse with size.** Ten times the meters: the nested loop is ten times slower.

#### [day2#why-lookup-is-fast] The key itself says where its value is stored

*Why one step*

- Python turns the key into a number, its hash: an address
- Finding a key costs the same in 600 entries or 600,000
- The price: a key must never change. Lists cannot be keys

```python
# file: at a prompt
>>> {["M-0001", "2026-09-01"]: 0.7}
TypeError: cannot use 'list' as a dict key
    (unhashable type: 'list')
>>> {("M-0001", "2026-09-01"): 0.7}
{('M-0001', '2026-09-01'): 0.7}
```

#### [day2#missing-keys] Three ways to ask for a key, and they fail differently on purpose

*When the key is not there*

| You write | Key missing | Use it when |
| --- | --- | --- |
| `district_of[meter_id]` | raises `KeyError` | missing is a fault to hear about |
| `district_of.get(meter_id)` | gives `None` | missing is normal; handle `None` |
| `meter_id in district_of` | gives `False` | you only need to know |

> **At the water utility,** 20 rows name an unknown meter. A loud `KeyError` finds them; a quiet `get` hides them.

#### [day2#check-index-outside-loop] Why is this version still slow?

*Checkpoint*

**Question:** Inside `for reading in readings:` the first line is now `district_of = {m["meter_id"]: m["district"] for m in meters}`, then a lookup. Counts are right; 100,000 rows take seconds.

- A. The index is rebuilt for every reading, walking all the meters
- B. Dictionary lookups are slow when the dictionary has 600 keys
- C. A one-line dictionary is slower to build than the same loop written out
- D. 100,000 rows are too many for a Python loop

#### [day2#lab-2-1] Count readings per meter and district

Lab 2.1 · 25 min

Count readings per meter and district, then time a nested-loop version on 100,000 rows.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D2_1_count_readings_per.html)

- [ ] Count the readings of each meter in one pass (7 min)
- [ ] Build an index of meters; count per district (8 min)
- [ ] Time both versions on 100,000 rows (6 min)
- [ ] Run the type checker and the lab check (4 min)
- [ ] ✱ Stretch: Group the readings by district into lists of values and print each district's highest reading

### Session 2: Sets and membership

#### [day2#s2] Sets and membership

*Session 2*

- Answer a membership question with a set in place of a search through a list
- Compare two collections with difference and intersection
- Use a tuple as a key to find repeated records

Course map: Day 2 of 4, session 2 of 4

#### [day2#set-is-membership] A set holds each value once and answers "is it in there?" in one step

*Membership*

```python
# file: known.py
known = {m["meter_id"] for m in meters}
print(len(known))             # 600
print("M-0042" in known)      # True
print("M-9001" in known)      # False
```

- A set is a dictionary with keys and no values
- `x in a_list` walks the list; `x in a_set` goes straight there
- No order, no repeats: only membership

> **You used one yesterday:** `known` in `validate_reading`.

#### [day2#set-algebra] Three operators answer what is missing, what is extra and what is shared

*Comparing two collections*

| Expression | Reads as | At the water utility |
| --- | --- | --- |
| `registered` | ids in the registry | 600 |
| `reporting` | ids in the month's readings | 593 |
| `registered - reporting` | registered and silent | 12 |
| `reporting - registered` | reporting and unknown | 5 |
| `registered & reporting` | in both | 588 |
| `registered \| reporting` | in either | 605 |

#### [day2#two-findings-two-owners] The same operator, two different problems, two different owners

*What the two differences mean*

- **12 meters sent nothing.** Registered, no row in September. Perhaps a dead meter or an empty house. A question for **the field team**.
- **5 ids are unknown.** M-9001 to M-9005, 20 rows. Perhaps a mistyped id. A problem in **the data**: no one to bill.

> **A check that finds something says who acts on it.** `readcheck` rejects the 20 rows as UNKNOWN_METER. The report of lab 2.2 lists the silent meters for the field team.

#### [day2#dedup-and-order] A set drops repeats and forgets order: sort before you show it

*What a set gives up*

```python
# file: at a prompt
>>> ids = ["M-0002", "M-0001", "M-0002"]
>>> set(ids)
{'M-0002', 'M-0001'}
>>> sorted(set(ids))
['M-0001', 'M-0002']
```

- `set(a_list)` drops repeats
- The printed order is not promised; it can change between runs
- `sorted(…)` gives a list in a fixed order

> **A report is the same on two runs.** Sort anything that goes to a file or a screen.

#### [day2#seen-set-pattern] Finding repeats: remember what you have seen, as a set of tuples

*A pattern with sets*

```python
# file: coverage_report.py
seen: set[tuple[str, str]] = set()
repeated: set[tuple[str, str]] = set()
for reading in readings:
    key = (reading["meter_id"], reading["date"])
    if key in seen:
        repeated.add(key)
    seen.add(key)
```

- A reading is identified by the **pair**: meter and date
- A tuple cannot change, so a set can hold it
- `set()` is an empty set; `{}` an empty dictionary

- **On the month.** 30 pairs repeat. `readcheck` keeps the first and rejects the repeat as DUPLICATE.

#### [day2#choosing-a-collection] Choose the collection by the question you will ask of it

*Four collections*

| You will ask | Use | Example |
| --- | --- | --- |
| what is at position 3? what is next? | `list` | rows of a file, in order |
| what belongs to this key? | `dict` | meter id → district; district → count |
| is it in there? what differs? | `set` | the known meter ids |
| a few values that travel together | `tuple` | (meter id, date) |

> **Changing your mind is cheap:** `set(a_list)`, `sorted(a_set)`.

#### [day2#check-set-difference] Which expression finds them?

*Checkpoint*

**Question:** `ticketed` holds meter ids in open tickets; `flagged` holds meter ids with an anomaly. Care wants to call first the meters with an anomaly and **no** open ticket. Which expression finds them?

- A. ticketed & flagged
- B. ticketed - flagged
- C. ticketed | flagged
- D. flagged - ticketed

#### [day2#lab-2-2] Find silent meters and unknown ids

Lab 2.2 · 25 min

Find meters with no reading and readings with no known meter.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D2_2_find_meters_no.html)

- [ ] Build the two sets of meter ids (5 min)
- [ ] Find the meters with no reading (5 min)
- [ ] Find the readings with no known meter (5 min)
- [ ] Find the repeated meter and date pairs (6 min)
- [ ] Run the type checker and the lab check (4 min)
- [ ] ✱ Stretch: List the meters that have fewer than 30 different dates, with the number of dates each has

### Session 3: Comprehensions and generators

#### [day2#s3] Comprehensions and generators

*Session 3*

- Write list, dictionary and set comprehensions with a filter
- Write a generator function that yields records while a file is read
- Compare the peak memory of a list and of a stream, and say when each fits

Course map: Day 2 of 4, session 3 of 4

#### [day2#comprehension-forms] A comprehension builds a collection in one expression: what, from where, which

*One expression*

```python
# file: forms.py
values = [float(r["consumption_m3"]) for r in rows]                 # a list
high = [v for v in values if v > 5.0]                               # with a filter
known = {m["meter_id"] for m in meters}                             # a set
district_of = {m["meter_id"]: m["district"] for m in meters}        # a dictionary
```

- **What.** The expression at the front.
- **From where.** `for … in …`, as in a loop.
- **Which.** An optional `if` at the end.

#### [day2#when-a-loop-reads-better] One expression and one condition fit a comprehension; anything more wants a loop

*Judgement*

- **Comprehension.** Transform each item, or keep some.
- **Loop.** Counting, grouping, a `try` per item, two results, an early exit.

```python
# file: too much
ok = [float(r["consumption_m3"]) for r in rows if r["consumption_m3"].strip() != ""
      and r["meter_id"] in known and 0 <= float(r["consumption_m3"]) <= 200]
```

> **What goes wrong.** It converts twice, crashes on `N/A`, and gives no reason.

#### [day2#generator-function] A function with yield hands over one value, then waits to be asked again

*Pausing a function*

```python
# file: stream.py
def read_values(path):
    with open(path, encoding="utf-8",
              newline="") as file:
        for row in csv.DictReader(file):
            yield float(row["consumption_m3"])
```

- `return` ends a function; `yield` **pauses** it
- The next request resumes it after the `yield`
- Such a function is a generator: one row exists at a time

#### [day2#lazy-nothing-runs] Calling a generator function runs nothing: the work happens when values are asked for

*Nothing runs yet*

- call: `values = read_values("data/readings_large.csv")` no file opened yet
- next(values): opens the file, gives `0.606`, pauses
- next(values): gives `0.544`, pauses
- sum(values): asks until the file ends: the total of what is **left**

> Work done only when asked for is lazy. **`for` and `sum` ask for you.**

#### [day2#memory-list-vs-stream] The same total of 100,000 rows: how much memory does each way need?

*Memory*

| Item | Value |
| --- | --- |
| List of all rows | 35,900 KiB |
| Stream, one row at a time | 160 KiB |

- Both give **137,769.165** cubic metres
- Ten times the file: ten times the list's memory; the stream stays at 160 KiB
- A year of hourly readings: about 1.8 GiB as a list, 160 KiB as a stream

#### [day2#one-pass-only] A generator can be walked once. Then it is empty.

*The price*

```python
# file: at a prompt
>>> values = read_values(path)
>>> sum(values)
137769.165
>>> sum(values)
0
>>> len(values)
TypeError: object of type 'generator' has no len()
```

- No length, no positions, no second pass
- Two results? Both in **one** loop, or a fresh generator
- Need to sort, or a median? You need all values: use a list

> **The silent zero.** A second pass raises nothing: it gives the result for no data.

#### [day2#generator-expression] Round brackets make a comprehension lazy

*The short form*

```python
# file: two ways
total = sum([float(r["consumption_m3"])
             for r in rows])

total = sum(float(r["consumption_m3"])
            for r in rows)
```

- First: a list of 100,000 numbers, added, then thrown away
- Second: each number goes to `sum` as it is made
- Works with `sum`, `max`, `min`, `any`, `all`

#### [day2#check-generator-twice] What does the report show?

*Checkpoint*

**Question:** `values = read_values(path)`, then `highest = max(values)`, then `total = sum(values)`. The file holds 100,000 good readings.

- A. The right highest value and the right total
- B. The right highest value, then an error on the second line
- C. The right highest value and a total of 0
- D. A highest of 0 and the right total

#### [day2#lab-2-3] Stream a large readings file

Lab 2.3 · 25 min

Stream a large readings file with a generator and compare peak memory with a list.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D2_3_stream_large_readings.html)

- [ ] Run the list version and read how it works (4 min)
- [ ] Write the generator that yields one value per row (8 min)
- [ ] Add up the stream; compare the two totals (4 min)
- [ ] Measure both peaks of memory (5 min)
- [ ] Run the type checker and the lab check (4 min)
- [ ] ✱ Stretch: Use the generator twice in a row and explain what the second pass returns

### Session 4: Records as data classes

#### [day2#s4] Records as data classes

*Session 4*

- Model a record as a frozen data class with typed fields and a method
- Sort records by several fields with a key function that returns a tuple
- Leave out of a record the personal data the task does not need

Course map: Day 2 of 4, session 4 of 4

#### [day2#dict-records-fail-late] A dictionary as a record accepts any mistake until the line that uses it

*Records*

```python
# file: queue.py
ticket = json.loads(line)
ticket["priorty"] = "urgent"
if ticket["opened"] < "2026-09-01":
    ...
```

- Line 2 misspells the field and **adds a key**. No error, ever
- Line 3 compares dates as text: right only while every file writes year-month-day
- The checker sees `dict[str, str]` and cannot help

#### [day2#dataclass-basics] A data class is a record with named, typed fields, one line per field

*Records with names*

```python
# file: tickets.py
@dataclass(frozen=True)
class Ticket:
    ticket_id: str
    opened: date
    district: str
    priority: str
    status: str
    text: str
```

- The `@dataclass` line writes the code that builds one, a printout and `==`
- `Ticket(ticket_id="T-20001", opened=…)` builds one; `t.priority` reads a field
- A misspelt field: the checker reports it before the run

#### [day2#frozen-records] frozen=True makes a record that nobody can change behind your back

*Frozen*

```python
# file: at a prompt
>>> t.priority = "low"
dataclasses.FrozenInstanceError:
    cannot assign to field 'priority'
>>> urgent = replace(t, priority="urgent")
```

- Yesterday: a shared mutable object changes for every name
- A frozen record can be shared freely: nothing to mutate
- A "change" makes a new record with `dataclasses.replace`
- Frozen records can be dictionary keys and set members

#### [day2#methods-on-records] A method is a function that lives with the data it needs

*Behaviour that belongs to the record*

```python
# file: tickets.py
    def age_days(self, today: date) -> int:
        """Whole days from the day the
        ticket was opened to today."""
        return (today - self.opened).days
```

- `self` is the record: `t.age_days(today)`
- `today` is a parameter. A method that asked the clock would give another answer tomorrow
- `opened` is a `date`, so subtraction gives days

- **On the queue.** T-20087, the oldest urgent ticket, is 41 days old on 1 October 2026.

#### [day2#sort-with-key] sorted needs to be told what to compare

*Sorting*

```python
# file: sorting.py
RANK = {"urgent": 0, "high": 1,
        "normal": 2, "low": 3}

by_text = sorted(tickets,
                 key=lambda t: t.priority)
by_rank = sorted(tickets,
                 key=lambda t: RANK[t.priority])
```

- A key function is called once per item; items sort by what it returns
- `lambda t: …` is a small function written in place
- By text: high, low, normal, urgent. Useless
- By rank: urgent first, because 0 is smallest

#### [day2#tuple-keys-multi-sort] A key that returns a tuple sorts by the first item, then the second, then the third

*Sorting by several fields*

```python
# file: tickets.py
sorted(waiting, key=lambda t: (PRIORITY_RANK[t.priority], t.opened, t.ticket_id))
```

| Ticket | Rank | Opened | Age in days | District |
| --- | --- | --- | --- | --- |
| T-20087 | 0 urgent | 2026-08-21 | 41 | D-06 |
| T-20274 | 0 urgent | 2026-08-24 | 38 | D-04 |
| T-20066 | 0 urgent | 2026-08-25 | 37 | D-02 |
| T-20196 | 0 urgent | 2026-08-26 | 36 | D-04 |

> **The last item breaks ties.** Without it, two urgent tickets of one day come out in file order. With it, the queue is the same on every run.

#### [day2#carry-only-what-you-need] A record carries only the fields the task needs

*Responsible use*

- **In the file.** Ten fields, with a phone number and an identity number: personal data, which can identify a person.
- **In `Ticket`.** Six fields. The queue needs to call nobody and identify nobody.

- A field never copied cannot be printed, logged or written by mistake
- Free **text** can hold a phone number too: tomorrow's first lab masks it

> **The data is synthetic; the habit is real.** The data protection officer reads your output files.

#### [day2#check-sort-key] Which key puts the queue in working order?

*Checkpoint*

**Question:** Most urgent first; within a priority, oldest first. `RANK` gives urgent 0 and low 3. Which call is right?

- A. sorted(waiting, key=lambda t: (t.priority, t.opened))
- B. sorted(waiting, key=lambda t: (RANK[t.priority], t.opened))
- C. sorted(waiting, key=lambda t: (RANK[t.priority], t.opened), reverse=True)
- D. sorted(waiting, key=lambda t: (t.opened, RANK[t.priority]))

#### [day2#lab-2-4] Model and sort the ticket queue

Lab 2.4 · 25 min

Model a ticket as a data class and sort tickets by priority and age.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D2_4_model_ticket_as.html)

- [ ] Define the frozen data class and its age method (8 min)
- [ ] Build tickets from the lines of the file (6 min)
- [ ] Sort the open tickets by priority, then age (7 min)
- [ ] Run the type checker and the lab check (4 min)
- [ ] ✱ Stretch: Count the open tickets per district and priority with a dictionary whose keys are tuples

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Choose by the question.** Dictionary for keys, set for membership, list for order. One lookup replaces a loop.
- **Stream what you use once.** A generator keeps memory flat, for one pass only. A median needs a list.
- **Records have names and types.** Frozen data classes with only the fields the task needs; a tuple key orders them.

#### [day2#next] Day 3: Files, text and failure

*Next*

Tomorrow: text that will not read, broken lines and two planted defects. Drill 3 is a traceback on paper.

## Day 3: Files, text and failure

Reading and writing CSV and JSON Lines, bytes and encodings, exceptions that give a reason, and a method for debugging

#### [day3#title] Files, text and failure

*SDAIA Academy · Python for Data and AI Work*

Day 3: Reading and writing CSV and JSON Lines, bytes and encodings, exceptions that give a reason, and a method for debugging

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FN-101

#### [day3#drill-3] Read a traceback · 10 minutes

*Drill 3 · AI off*

A program, its traceback, five questions: `labs/drills/day3.md`. On paper, no assistant.

#### [day3#review-day2] Which collection answers the question?

*Review of Day 2*

**Question:** For each of 17,690 rows, is its meter id one of the 600 registered ids? Which choice needs one step per row?

- A. A list of the registered ids, tested with `in`
- B. A sorted list of the registered ids, tested with `in`
- C. A set of the registered ids, tested with `in`
- D. A generator of the registered ids, tested with `in`

#### [day3#agenda] Files, text and failure

*Today*

- **Session 1 · CSV and JSON Lines**: Reading CSV and JSON Lines with the standard library, writing JSON that reruns the same, and keeping personal data out of every output
- **Session 2 · Text, bytes and encodings**: Text is bytes plus an encoding: UTF-8, the default that open uses, decoding errors, and why ignoring them is not a repair
- **Session 3 · Exceptions that explain**: Raising early with a specific exception, an exception of your own that carries a reason code, and a loop that accounts for every line
- **Session 4 · A debugging method**: Six steps that turn a symptom into a fix that stays fixed: reproduce, shrink, hypothesis, test, fix, regression

### Session 1: CSV and JSON Lines

#### [day3#s1] CSV and JSON Lines

*Session 1*

- Read a CSV file and a JSON Lines file with the encoding and newline handling named
- Write JSON output that is the same on every run and keeps Arabic readable
- Mask personal data before anything is written, printed or logged

Course map: Day 3 of 4, session 1 of 4

#### [day3#open-with-names] Three things to say every time you open a text file

*Opening a file*

```python
# file: load.py
with open(path, encoding="utf-8",
          newline="") as file:
    rows = list(csv.DictReader(file))
```

- `with`: the file is closed when the block ends, even after an error
- `encoding="utf-8"`: the encoding, the table that turns stored numbers into letters, is yours to name
- `newline=""`: the `csv` reader then handles line ends itself

> **What goes wrong.** No encoding named: Arabic reads on one laptop and crashes on the next.

#### [day3#csv-everything-is-text] In a comma-separated values (CSV) file every cell is text. Numbers and dates are your job.

*Reading a table*

```python
# file: at a prompt
>>> row = rows[0]
>>> row
{'meter_id': 'M-0001', 'date': '2026-09-01',
 'consumption_m3': '5.399'}
>>> row["consumption_m3"] * 2
'5.3995.399'
```

- A table as text: one row per line, commas between cells, a header row of names
- `csv.DictReader`: one `dict[str, str]` per row, keyed by the header
- CSV has no types: `'5.399'` is text until `float`
- Convert at the door; reject there what will not convert

#### [day3#csv-is-not-split] A comma inside a cell is why line.split(",") is not a CSV reader

*Why a reader, not split*

```text
# file: readings_2026_09.csv
meter_id,date,consumption_m3
M-0001,2026-09-01,5.399
M-0580,2026-09-01,"0,361"
```

|  | Third row gives |
| --- | --- |
| `line.split(",")` | four pieces: `"0` and `361"` apart |
| `csv.DictReader` | three cells; the value is `0,361` |

- A spreadsheet with a decimal comma writes numbers this way, in quotes
- 7 such cells: the reader keeps them whole; `float` refuses them (NOT_A_NUMBER)

#### [day3#json-lines] One ticket per line: a file you can read one record at a time

*Records as text*

```python
# file: load.py
with open(path, encoding="utf-8") as file:
    for line in file:
        ticket = json.loads(line)
```

- Each line is one JSON (JavaScript Object Notation) value: a record written as text
- A file of one JSON value per line is JSON Lines
- A broken line spoils one record, not the file; records can be appended and streamed
- Unlike CSV, values have types: text, number, true, false, null

- **At the water utility.** 400 tickets, one line each. Text in Arabic, English or both.

#### [day3#write-reproducible] Write output that is identical on every run, and that a person can read

*Writing*

```python
# file: summary.py
with open(path, "w", encoding="utf-8",
          newline="\n") as file:
    json.dump(summary, file,
              ensure_ascii=False, indent=2)
    file.write("\n")
```

- `ensure_ascii=False`: Arabic stays Arabic, not escapes
- `indent=2`: one field per line, easy to compare
- Keys in a fixed order, from `sorted` names
- No clock time in the file: put it in the run's log

> **Same input, same file.** Then two files answer "did anything change?".

#### [day3#tickets-are-personal-data] A ticket is personal data in three places, and the third is easy to miss

*Responsible use*

- **The phone field.** Callbacks need the last two digits, not the number.
- **The identity field.** No report needs it. Never copied out.
- **The free text.** "Call me on 05…": 14 of 400 texts hold a phone number.

> **Mask, keeping only what the task needs, before anything is written, printed or logged.** A debug print is a leak too.

#### [day3#mask-before-write] Two patterns for a phone number, tried on the 14 texts that hold one

*Testing a mask*

| Pattern | Found |
| --- | --- |
| `\+?[0-9]{9,}` | 9 of 14 |
| `\+?\d{9,}` | 14 of 14 |

- A **regular expression** is a search pattern: `[0-9]{9,}` means nine or more of the digits 0 to 9
- Five numbers are in Arabic-Indic digits: ٠٥٥…
- `\d` matches a digit of any script; `[0-9]` only ten characters

> **Test a mask on the data it must protect,** and count what it caught.

#### [day3#check-mask-where] Where does the masking go?

*Checkpoint*

**Question:** A script loads tickets, logs each one "for debugging" and writes a summary file. Phone numbers must not leave the program. Where does masking go?

- A. In the function that writes the summary file
- B. Where each ticket line is first turned into a record
- C. In a second script that cleans the file afterwards
- D. Nowhere, if the file is only sent to colleagues

#### [day3#lab-3-1] Write a district summary with phones masked

Lab 3.1 · 25 min

Load readings and tickets and write a JSON summary per district, masking phone numbers before anything is written.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D3_1_load_readings_tickets.html)

- [ ] Load the two CSV files and the JSON Lines file (7 min)
- [ ] Mask the phone field and the phone numbers in text (8 min)
- [ ] Write the summary as JSON; read it as a reviewer (6 min)
- [ ] Run the type checker and the lab check (4 min)
- [ ] ✱ Stretch: Change the pattern to [0-9] and count the phone numbers that now slip through; say why

### Session 2: Text, bytes and encodings

#### [day3#s2] Text, bytes and encodings

*Session 2*

- Explain the difference between bytes and text, what an encoding does, and how to undo text decoded with the wrong table
- Read a UnicodeDecodeError: the codec, the byte and the position
- Decode a file line by line and report the lines that fail instead of ignoring them

Course map: Day 3 of 4, session 2 of 4

#### [day3#bytes-and-text] A file holds bytes, numbers from 0 to 255. Text appears only when an encoding is applied.

*What a file holds*

| The word عداد (meter) | Bytes |
| --- | --- |
| in UTF-8, today's usual encoding | `d8 b9 d8 af d8 a7 d8 af` |
| in Windows-1256, an older Arabic one | `da cf c7 cf` |

- **Text** (`str`): 4 characters here
- **Bytes**: 8 here, or 4
- An **encoding** is the table between them: `encode`, `decode`

> **The bytes do not say which table wrote them.**

#### [day3#utf8-in-one-slide] UTF-8 covers every script and is the encoding to write, always

*UTF-8*

- **One byte.** English letters and digits. `M-0042` is six bytes.
- **Two bytes.** Each Arabic letter: ف is `d9 81`.
- **Not every byte order is valid.** Bytes that are **not** UTF-8 fail loudly.

- Older systems wrote one byte per Arabic letter (Windows-1256)
- Read with the encoding the file was written in. Write UTF-8

#### [day3#default-encoding-trap] Before Python 3.15, open(path) without an encoding uses whatever the machine prefers

*The trap*

```python
# file: decode.py
with open(path) as file:        # which encoding?
    return [json.loads(line) for line in file]
```

- Many Windows laptops: a one-byte Western table (cp1252)
- Most servers and cloud notebooks: UTF-8
- The same script and file work in one place, fail in the other

> **This has changed.** Python 3.15 makes UTF-8 the default (Python Enhancement Proposal 686). Older versions do not: name the encoding.

#### [day3#read-a-decode-error] A decode error says which table, which byte and where. Use all three.

*Reading the error*

```text
# file: uv run python decode.py
UnicodeDecodeError: 'charmap' codec can't decode byte 0x81 in position 125:
    character maps to <undefined>
```

- **The codec.** Python's word for the table: "charmap", a one-byte table, the default.
- **The byte.** `0x81`: in UTF-8, half of ف.
- **The position.** Byte 125: where to look in the file.

#### [day3#mojibake] The wrong one-byte table raises nothing and gives you the wrong text

*The quiet failure*

| The UTF-8 bytes of عداد, decoded as | Result | Error? |
| --- | --- | --- |
| UTF-8 | عداد | no |
| Windows-1256 | ط¹ط¯ط§ط¯ | no |
| cp1252, errors replaced | Ø¹Ø¯Ø§Ø¯ | no |

> **"No error" is not "decoded correctly".** Text like rows 2 and 3 means a wrong table upstream.

**Undo it:** `s.encode("cp1256").decode("utf-8")`: encode back with the wrong table, decode with the right one.

#### [day3#never-ignore] errors="ignore" makes the error go away by deleting the customer's words

*The tempting repair*

| Line 12 of the branch file, decoded as UTF-8 with | The text of the ticket becomes |
| --- | --- |
| `errors="strict"` (the default) | a `UnicodeDecodeError`: you are told |
| `errors="ignore"` | spaces, a stray letter, M-0365 |
| `errors="replace"` | rows of � marks and M-0365 |
| the encoding it was written in (Windows-1256) | الفاتورة مرتفعة جدا هذا الشهر، أرجو مراجعة قراءة العداد M-0365 |

> **Fail loudly, then report.** Decode strictly and list each failing line with its byte.

#### [day3#line-by-line-report] Decode each line by itself, so that one bad line cannot hide the rest

*Decoding line by line*

```python
# file: decode.py
data = Path(path).read_bytes()
for line_no, raw in enumerate(
        data.splitlines(), start=1):
    try:
        decoded.append(raw.decode(encoding))
    except UnicodeDecodeError as problem:
        failed.append(...)
```

**113 + 7** decoded and reported: all 120 lines

The 7 fail at Arabic letters written in Windows-1256.

#### [day3#check-decode-choice] The export fails on a few lines. What do you do?

*Checkpoint*

**Question:** A nightly file of 50,000 tickets is declared UTF-8. Tonight the load stops with a `UnicodeDecodeError`. The queue, even a partial one, is needed by morning.

- A. Add `errors="ignore"` so the load finishes
- B. Read the whole file as Windows-1256, which never raises
- C. Refuse the file until the sender fixes it
- D. Load the lines that decode; report the rest by line and byte

#### [day3#lab-3-2] Decode a ticket file that fails

Lab 3.2 · 25 min

Open a ticket file that fails to decode, read it with the declared encoding and list the lines that still fail.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D3_2_open_ticket_file.html)

- [ ] Run the loader and read the error it raises (5 min)
- [ ] Open the file with its declared encoding (5 min)
- [ ] Decode line by line and collect each failure (9 min)
- [ ] Write the report; run the lab check (6 min)
- [ ] ✱ Stretch: Decode the failing lines as Windows-1256 and print the tickets they hold

### Session 3: Exceptions that explain

#### [day3#s3] Exceptions that explain

*Session 3*

- Raise and catch specific exceptions, around the one call that can fail
- Define an exception that carries a reason code and a detail
- Write a loader in which accepted plus rejected equals the lines of the input

Course map: Day 3 of 4, session 3 of 4

#### [day3#three-ways-to-meet-bad-data] A program can meet a bad record in three ways. Only one is acceptable.

*Bad input*

- **Crash.** Line 37 is broken, so nobody gets the other 434.
- **Pass silently.** Skip it or fill a default. The report is wrong by an unknown amount.
- **Reject with a reason.** The good records are used; each bad one is listed with where and why.

> **The rule of the house.** Accepted plus rejected equals the lines of the input, checked by the program.

#### [day3#exceptions-travel] An exception travels up the call stack until some caller catches it

*Exceptions*

1. **to_number("N/A")** raises ValueError
2. **read_row(row)** no `try` and `except`: passes it on
3. **read_file(path)** its `try` and `except`, the **handler**: handles it, goes on

- `raise` stops the function at once
- Each caller handles it or is stopped too
- If nobody handles it, the program prints the traceback
- The place that **detects** need not be the place that **decides**

#### [day3#catch-specific] Catch the exception you expect, by name. A wide net catches your own mistakes too.

*Catching*

```python
# file: too wide
try:
    value = flaot(text)
except Exception:
    skipped += 1
```

`flaot` raises `NameError` on every row; all 17,690 are "skipped".

```python
# file: specific
try:
    value = float(text)
except ValueError:
    skipped += 1
```

Only "not a number" is handled. Anything else stops the run.

> **A bare `except:` is the widest net.** The labs refuse it.

#### [day3#own-exception-with-reason] An exception of your own can carry what the handler needs: a code and a detail

*Your own exception*

```python
# file: intake.py
class Rejected(Exception):
    def __init__(self, reason, detail):
        super().__init__(f"{reason}: {detail}")
        self.reason = reason
        self.detail = detail

raise Rejected("BAD_PRIORITY",
               f"priority is {value!r}")
```

- A reason code for programs: counted, grouped, tested
- A **detail** for people: the actual value
- The handler catches only `Rejected`; anything else is a bug

#### [day3#raise-early-guards] Day 1's guard clauses, with raise in place of return

*Validation as guards*

```python
# file: intake.py
if ticket["priority"] not in PRIORITIES:
    raise Rejected("BAD_PRIORITY", ...)
try:
    date.fromisoformat(ticket["opened"])
except ValueError:
    raise Rejected("BAD_DATE", ...) from None
return ticket
```

- It returns **only** good tickets
- Let Python's own date code judge: `fromisoformat` knows September has 30 days
- Translate its `ValueError` into your own exception
- The first guard that fires wins: one reason per line

#### [day3#try-around-one-record] The try wraps one call for one line, and the loop goes on

*The loop*

```python
# file: intake.py
for line_no, line in enumerate(file, start=1):
    try:
        accepted.append(parse_ticket(line))
    except Rejected as problem:
        rejected.append((line_no,
                         problem.reason,
                         problem.detail))
```

- Inside the loop: one bad line costs one line
- Around the **whole loop**: the first rejection ends it
- The line number is stored with the reason

> **Session 2's decode loop has the same shape.**

#### [day3#account-for-every-line] 435 lines in: 400 accepted, 35 rejected, 0 unaccounted for

*Accounting for every line*

| Reason | Lines |
| --- | --- |
| MISSING_FIELD | 8 |
| BAD_JSON | 6 |
| BAD_PRIORITY | 5 |
| BAD_DATE, BAD_METER_ID | 4 + 4 |
| EMPTY_LINE, EMPTY_TEXT | 3 + 3 |
| NOT_OBJECT | 2 |

```python
# file: intake.py
assert len(accepted) + len(rejected) == lines
```

- The program checks its own accounting
- The table tells the sender what to fix first
- `rejections.csv` gives each line and its content

#### [day3#check-except-scope] The log says 435 rejected and 0 accepted. Why?

*Checkpoint*

**Question:** Every line is rejected as `UNKNOWN`. The loop: `try: accepted.append(parse_tiket(line))`, then `except Exception: rejected.append((line_no, "UNKNOWN", ""))`.

- A. Every line of the file is malformed
- B. A typo raises NameError on every line; the wide except logs it
- C. The try is inside the loop and should be around it
- D. The file was opened with the wrong encoding

#### [day3#lab-3-3] Reject malformed lines with a reason

Lab 3.3 · 25 min

Reject malformed lines with a reason code so every input line is accounted for.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D3_3_reject_malformed_lines.html)

- [ ] Run the intake and read the first crash (4 min)
- [ ] Add the six checks, each raising a reason (10 min)
- [ ] Catch the rejection around one call per line (4 min)
- [ ] Write the rejection log; run the lab check (7 min)
- [ ] ✱ Stretch: Add a ninth reason, DUPLICATE_ID, for a ticket id that an earlier line already used

### Session 4: A debugging method

#### [day3#s4] A debugging method

*Session 4*

- Read a traceback from its last line upward
- Shrink a failing input to the smallest one that still fails
- Write a regression test that fails on the defect and passes on the fix

Course map: Day 3 of 4, session 4 of 4

#### [day3#six-steps] Six steps turn "it gives wrong numbers" into a fix that stays fixed

*A routine, not a talent*

- **1 · Reproduce.** One command that shows the wrong result, every time.
- **2 · Shrink.** The smallest input that still shows it.
- **3 · Hypothesis.** One sentence: "I think … because …".
- **4 · Test it.** An observation that would prove you wrong.
- **5 · Fix.** The smallest change, at the cause.
- **6 · Regression.** Keep it fixed with a regression test: a test that fails without the fix.

#### [day3#read-traceback-bottom-up] Read a traceback from its last line upward

*When it crashes*

```text
# file: the traceback of drill 3
Traceback (most recent call last):
  File "drill.py", line 22, in <module>
    print(total(rows))
  File "drill.py", line 17, in total
    result += to_number(row["consumption_m3"])
  File "drill.py", line 11, in to_number
    return float(text)
ValueError: could not convert string to float: 'N/A'
```

- **Last line.** **What** went wrong, and with which value.
- **The frame above it.** **Where**: file, line, function.
- **The frames further up.** **How we got there**: who called whom.

#### [day3#quiet-wrong-answers] The harder defects raise nothing: they give a wrong answer politely

*When it does not crash*

- **Report A.** One file, read twice in one job. Run 1: 17,561 accepted. Run 2: 0.
- **Report B.** Median 0.653 for M-0012. Sorted by hand: 0.696.

- No traceback. You start from a **difference**: what you got against what must be true
- Step 1 makes that difference appear with one command

#### [day3#shrink-the-input] Shrink until the failing case fits in your head

*Shrinking the input*

1. **17,690 rows** fails, and tells you nothing
2. **Half of them** still fails? Halve again
3. **2 rows, or 3 values** fails, and you can check it by hand

- Shrink the **data**, the **steps** and the **calls**
- A cut that loses the failure shows what matters
- The smallest failing case is the regression test, almost written

#### [day3#hypothesis-then-test] Say what you think is wrong before you touch the code, then try to prove yourself wrong

*Guess, then try to disprove it*

- **A hypothesis.** "Line 40 of report.py starts the total at 1." A file, a line, a reason.
- **A test of it.** "Then one row gives 2." It gives 1: the hypothesis is dead, no code changed.

```python
# file: looking inside
print("start:", len(seen))   # quick look
breakpoint()                 # or stop here:
# p name  print   n  next line
# s  step into    c  continue
```

#### [day3#regression-test] A regression test fails on the defect and passes on the fix. Then it stays.

*Keeping the fix*

```python
# file: test_regression.py
def test_total_of_one_row():
    rows = [{"consumption_m3": "0.5"}]
    assert total(rows) == 0.5
```

- Write it from the shrunk case
- See it fail on the old code: a test never seen failing may test nothing
- See it pass on the new code, then keep it

> **The lab's check** puts each defect back and expects your test to fail.

#### [day3#why-ai-off-here] The first attempt at a debugging lab is yours alone

*How we work*

- An assistant finds a seeded defect in seconds; then you only learnt to ask
- You need the six steps for the defect no assistant has seen
- The supervised check has one debugging task

- **After the attempt.** Still stuck? Tomorrow's tutor gives hints you turn into your own explanation.

#### [day3#check-debug-next-step] Which step comes next?

*Checkpoint*

**Question:** The report shows district D-05 with twice its readings. One command reproduces it every time. You have not opened the code yet.

- A. Find the smallest input that still doubles: a handful of rows
- B. Read all the tool's code from the top until something looks wrong
- C. Divide the count of that district by two in the report
- D. Write a regression test on the whole month file

#### [day3#lab-3-4] Find and fix two seeded defects

Lab 3.4 · 25 min

With AI off, find and fix two seeded defects and write a regression test for each.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D3_4_ai_off_find.html)

- [ ] Reproduce both reports and write what you see (5 min)
- [ ] Defect A: shrink, hypothesis, test, fix (8 min)
- [ ] Defect B: shrink, hypothesis, test, fix (7 min)
- [ ] Write a regression test for each; run the check (5 min)
- [ ] ✱ Stretch: Step through defect A with the debugger: stop on the first line of the function in each call and print what it starts with

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Name the encoding.** Decode strictly, report what fails, never ignore.
- **Every line is accounted for.** Reject with a code and a detail; catch only what you expect.
- **Six steps.** Reproduce, shrink, hypothesis, test, fix, regression check.

#### [day3#next] Day 4: From notebook to tool

*Next*

Tomorrow the analyst's notebook becomes a command anyone can rerun. Have a tool that opens notebooks ready.

## Day 4: From notebook to tool

What a notebook hides, a module with a command line, tests that pin a rule down, and an assistant that gives hints instead of answers

#### [day4#title] From notebook to tool

*SDAIA Academy · Python for Data and AI Work*

Day 4: What a notebook hides, a module with a command line, tests that pin a rule down, and an assistant that gives hints instead of answers

Data & AI Foundations Track · 4 teaching days + capstone day · 4 sessions · 4 labs · FN-101

#### [day4#drill-4] Order the lines, find the bug · 10 minutes

*Drill 4 · AI off*

A scrambled function, then a bug to find by hand: `labs/drills/day4.md`. On paper, no assistant.

#### [day4#review-day3] Where does the try go?

*Review of Day 3*

**Question:** An intake reads 435 ticket lines. A broken line is recorded with its reason; the next lines are still read. Where does the `try` go?

- A. Around the whole loop over the lines
- B. Inside the loop, around the one call that parses one line
- C. Around the call of the intake function, in the script
- D. Inside the loop, with `except: pass` to keep going

#### [day4#agenda] From notebook to tool

*Today*

- **Session 1 · What notebooks hide**: What the kernel remembers and the page does not show; restart and run all
- **Session 2 · Scripts, modules and an entry point**: From cells to a tool: an entry point, arguments, exit codes, logging, the same report on every run
- **Session 3 · Tests as a safety net**: A test is an example with a verdict: boundaries, empty input, and what passing proves
- **Session 4 · Learning with an assistant without losing the skill**: What a controlled study found about learning with an assistant, and a way of working that keeps the skill

### Session 1: What notebooks hide

#### [day4#s1] What notebooks hide

*Session 1*

- Read the execution counts of a saved notebook and say in which order it was run
- Find a name that only the kernel remembers and an output that the code on screen does not produce
- Choose a notebook, a script or a module for a task, with a one-line reason

Course map: Day 4 of 4, session 1 of 4

#### [day4#page-and-kernel] A notebook is two things: a page that is saved and a memory that is not

*Notebooks*

- **The page.** Cells, and under each the output of its last run. The file `analysis.ipynb` that you send.
- **The memory.** The kernel, a running Python, holds every name bound since it started. It lives on your laptop only.

> **What goes wrong.** The page and the kernel can disagree, and nothing on screen says so.

#### [day4#execution-counts] The number in brackets, the execution count, is the order of running, not the order on the page

*Reading a saved notebook*

| Cell, top to bottom | Count |
| --- | --- |
| Load the two files | [1] |
| Keep the valid readings | [3] |
| Set the factor to 3.0 | [4] |
| Find the anomalies | [8] |
| Count per district | [9] |
| What if: set the factor to 2.0 | [7] |

- A **gap** (no 2, 5, 6): a cell was deleted or run again
- A **step back** (9, then 7): a lower cell ran first
- **1, 2, 3 and on**: one run, top to bottom

#### [day4#deleted-cell] A deleted cell leaves its names behind in the kernel

*What the kernel keeps*

```python
# file: cell [2], run once, then deleted
known = set(district_of)
```

```python
# file: cell [3], still on the page
if row["meter_id"] not in known:
    continue
```

- For its author it works: the kernel still holds `known`
- For anyone else, or after a restart: `NameError: name 'known' is not defined`

> **The file does not contain the code behind its own outputs.** What the kernel holds and the page does not show is hidden state.

#### [day4#stale-output] An output can be older, or newer, than the code printed above it

*Hidden state, second form*

```python
# file: cell [4]
factor = 3.0
```

```python
# file: cell [8], with its saved output
anomalies = [...]   # above factor * median
print(len(anomalies), "anomalies")
# 27 anomalies
```

- **27** on the page, under "factor = 3.0"
- **18** on a clean run from top to bottom

> **What happened.** A lower cell set `factor = 2.0`, then the anomaly cell ran again.

#### [day4#restart-run-all] Restart and run all, then read the numbers

*The one habit*

- **Restart** empties the kernel
- **Run all** runs the page in reading order
- If it stops, the page needed something it does not hold
- If a number changes, the old one was stale
- Save: counts 1, 2, 3 show it was done

- **One rule of writing.** Set each name in one cell. A second question gets a new name: `strict_factor`.

#### [day4#three-homes] Three homes for code, each good at one thing

*Where code lives*

- **Notebook.** For looking: a question asked once, results and notes on one page.
- **Script.** For repeating: the same steps on new files, with one command.
- **Module.** For sharing: a module is a file of functions other code imports, tested in one place.

> **They work together.** A notebook that imports a tested module is a good notebook.

#### [day4#choose-a-home] Four questions decide the home

*Choosing*

| Ask | If yes |
| --- | --- |
| Is the way to the answer unknown, and asked once? | Notebook |
| Will a person read outputs and notes as a page? | Notebook |
| Will it run again on new input, by others or a schedule? | Script |
| Do several programs, or a test, need the same piece? | Module |

> **The usual journey.** Explore in a notebook, move functions to a module, run them from a script.

#### [day4#check-notebook-home] Which home for this task?

*Checkpoint*

**Question:** Every Sunday a ticket file arrives. It must be decoded, checked and turned into a rejection log before work starts. Nobody watches it run.

- A. A notebook the analyst on duty runs each Sunday
- B. A module with the decoding and checking functions only
- C. A one-command script built on functions in a module
- D. A notebook, because the outputs stay visible under each cell

#### [day4#lab-4-1] Find the notebook's hidden state

Lab 4.1 · 25 min

Run a notebook out of order, find the hidden-state bug, then restart and run all; then choose a home for four tasks.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D4_1_run_notebook_out.html)

- [ ] Read the saved notebook and its execution counts (4 min)
- [ ] Restart and run all; find the missing name (7 min)
- [ ] Find the stale number and give factor one home (7 min)
- [ ] Choose a home for four tasks; run the check (7 min)
- [ ] ✱ Stretch: Run the notebook from the terminal with one command and compare the count with the saved one

### Session 2: Scripts, modules and an entry point

#### [day4#s2] Scripts, modules and an entry point

*Session 2*

- Explain what runs when a file is imported and when it is run, and what an entry point is for
- Write a command line with required arguments, a default and a useful exit code
- Produce a report that is byte for byte the same on two runs over the same files

Course map: Day 4 of 4, session 2 of 4

#### [day4#cells-to-functions] Each cell becomes a function. What is left is the order, and that is main.

*From notebook to tool*

| In the notebook | In the tool |
| --- | --- |
| Read the registry | `load_meters(path)` |
| Keep valid readings | `load_readings(path, known)` |
| Find anomalies | `find_anomalies(readings, factor)` |
| Print tables | `render(...)`, which returns text |
| File names typed into cells | words typed after the command |
| You, pressing run in order | `main()` |

> **What changed.** Kernel names became parameters and return values.

#### [day4#import-against-run] Importing a file runs its top level. So the top level should only define things.

*One file, two uses*

```python
# file: report_tool.py
def build_report(path):
    ...

def main():
    print(build_report("readings.csv"))

if __name__ == "__main__":
    main()
```

- `python report_tool.py`: `__name__` is `"__main__"`; `main()` runs
- `import report_tool`: `__name__` is `"report_tool"`; nothing is called
- A test imports `build_report` without starting the tool

#### [day4#entry-point] An entry point is the one door through which the tool is started

*Starting the tool*

```text
# file: the tool's folder
readcheck/
  __init__.py
  __main__.py     the door
  cli.py          the command line and main()
  readings.py     load and validate
  anomalies.py    the rule
  report.py       aggregate and render
```

```python
# file: readcheck/__main__.py
from readcheck.cli import main

raise SystemExit(main())
```

- A package is a folder of modules; `python -m readcheck` runs its `__main__.py`
- `SystemExit` hands `main()`'s number to the system

#### [day4#arguments] Command-line arguments, the words after the command, replace the file names typed into cells

*The command line*

```python
# file: readcheck/cli.py
report.add_argument("--readings", type=Path, required=True,
                    help="the readings file (CSV)")
report.add_argument("--factor", type=float, default=3.0,
                    help="anomaly threshold, times the median")
```

- **Converted.** `type=` makes a path or a float, or refuses.
- **Required or default.** An input is required; a setting has a default.
- **Documented.** `--help` is built from these calls.

#### [day4#exit-codes] A tool ends with a number, its exit code, that tells a schedule whether it worked

*Speaking to other programs*

| Code | Meaning in readcheck |
| --- | --- |
| 0 | The report was written |
| 2 | A missing input or wrong arguments |
| 1 | Unexpected: a traceback |

- Not zero means "do not use the output"
- A missing file: one clear line and code 2
- Rejected rows are counted; the code is still 0

#### [day4#log-not-print] The result goes to the file. What happened on the way goes to the log.

*Messages*

```python
# file: readcheck/cli.py
log = logging.getLogger("readcheck")

log.info("%d rows accepted, %d rejected",
         len(readings), len(rejections))
log.error("no such file: %s", path)
```

- Every message has a level: `-v` shows the steps
- Logs go to a second channel, the error stream; the output stays clean
- Counts and file names belong in a log; phone numbers do not

> **Personal data.** A log is copied and kept for years. Mask before you log.

#### [day4#same-bytes-twice] Same files in, same bytes out: a property you can test

*Reproducibility*

- No run time in the report: it goes in the log
- A fixed order everywhere
- Encoding and line ends named when writing
- Nothing remembered between runs

```bash
# file: terminal
python -m readcheck report ... --out a.md
python -m readcheck report ... --out b.md
# then compare the bytes of a.md and b.md
```

> **Why it matters.** When the report changes, the input or the code changed.

#### [day4#check-entry-point] The test run prints a report. Why?

*Checkpoint*

**Question:** `monthly.py` defines three functions and ends with `main()`. A test file starts with `from monthly import clean`. Running the tests prints the whole report first.

- A. pytest calls every function it finds in an imported file
- B. Importing runs the top level, where `main()` is called
- C. Importing `clean` also imports `main`, which runs once
- D. The file has no `__main__.py` beside it

#### [day4#lab-4-2] Give the notebook a command line

Lab 4.2 · 25 min

Move the supplied notebook logic into a module with a command-line entry point.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D4_2_move_supplied_notebook.html)

- [ ] Match the notebook's cells to the package's functions (4 min)
- [ ] Add the three arguments and the entry point (6 min)
- [ ] Write main: the cells' order as calls, with logging (9 min)
- [ ] Run twice, compare the bytes, run the check (6 min)
- [ ] ✱ Stretch: Add an argument that also writes every rejected row, with its reason, to a CSV file

### Session 3: Tests as a safety net

#### [day4#s3] Tests as a safety net

*Session 3*

- Write a test as an arranged input, one call and an asserted result
- Choose examples at the boundary, for empty input and for each argument of a rule
- Judge a set of tests by the wrong versions of the code it would catch

Course map: Day 4 of 4, session 3 of 4

#### [day4#example-with-a-verdict] A test is an example with a verdict

*Tests*

```python
# file: at a prompt: you are the verdict
>>> is_anomaly(5.0, [1.0, 1.0, 1.0])
True
```

```python
# file: in a test: the verdict is written down
def test_far_above_is_an_anomaly():
    assert is_anomaly(5.0, [1.0, 1.0, 1.0]) is True
```

- All week you judged examples by eye
- A test keeps the example and its answer, so a machine judges again
- `uv run pytest` runs every `test_` function and reports false asserts

#### [day4#arrange-act-assert] Arrange, act, assert: three parts, one reason to fail

*The shape of a test*

```python
# file: test_anomalies.py
def test_exactly_three_times_is_not_an_anomaly():
    history = [1.0, 1.0, 1.0]             # arrange
    result = is_anomaly(3.0, history)     # act
    assert result is False                # assert
```

- **Arrange** an input you can check in your head
- **Act** with one call
- **Assert** one fact about the result
- The **name** is the sentence the test proves

#### [day4#choose-examples] Mistakes live at the edges, so that is where the examples go

*Choosing examples*

- **The boundary.** Exactly three times the median, and just above. `>` and `>=` differ at one point.
- **Nothing.** An empty history: the docstring decides, a test holds it.
- **Each parameter.** If no test changes with `factor`, ignoring it goes unseen.

> **To find them,** read the docstring and signature: each promise gets an example.

#### [day4#median-not-mean] A good example gives different answers for the right rule and a wrong one

*An example that discriminates*

- First history: a rule on the mean passes every test
- Second: 3.5 is an anomaly by the median (above 3.0), not by the mean (below 8.4)

| History | Median | Mean |
| --- | --- | --- |
| 1, 1, 1 | 1.0 | 1.0 |
| 1, 1, 1, 1, 10 | 1.0 | 2.8 |

#### [day4#what-passing-proves] Passing tests prove the examples, not the program

*What passing means*

- **What you know.** On these inputs, these answers, after every change.
- **What you do not know.** Inputs nobody thought of. Defect B passed every test on a sorted list.

- Tests and types catch different mistakes
- A test that cannot fail reports safety that is not there

#### [day4#read-a-failing-test] A failing test is a traceback with the values filled in

*Reading the output*

```text
# file: terminal
    def test_exactly_three_times_is_not_an_anomaly():
        history = [1.0, 1.0, 1.0]
        result = is_anomaly(3.0, history)
>       assert result is False
E       assert True is False

test_anomalies.py:14: AssertionError
1 failed, 6 passed in 0.03s
```

- Read from the bottom: how many failed, where, then the `>` line
- The `E` line: expected False, got True
- The test is already the small failing case

#### [day4#tests-make-change-safe] Tests are what lets you, or an assistant, change code without fear

*Why keep them*

1. **Tests pass** the rule is pinned down
2. **Change the code** by hand or with an assistant
3. **Run the tests** a second, every time
4. **Still pass?** keep the change, or undo it

- Each fixed defect adds a test: the net grows where code failed before
- Your tests hold an assistant's code to the rule

#### [day4#check-which-test] Which test would catch it?

*Checkpoint*

**Question:** Someone "tidies" the rule to `value >= factor * median(history)` where it said `>`. Which test fails?

- A. The value 5.0 with the history 1, 1, 1 is an anomaly
- B. The value 1.1 with the history 1, 1, 1 is not an anomaly
- C. The value 100.0 with an empty history is not an anomaly
- D. The value 3.0 with the history 1, 1, 1 is not an anomaly

#### [day4#lab-4-3] Pin the anomaly rule down with tests

Lab 4.3 · 25 min

Write five tests for the anomaly rule, including empty and boundary inputs.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D4_3_write_five_tests.html)

- [ ] Read the rule's docstring and the one supplied test (3 min)
- [ ] Write a test for the boundary and one for no history (8 min)
- [ ] Write three more: the median and the factor (8 min)
- [ ] Run the check against four wrong versions (6 min)
- [ ] ✱ Stretch: Rewrite your examples as one table with pytest's parametrize, one row per case

### Session 4: Learning with an assistant without losing the skill

#### [day4#s4] Learning with an assistant without losing the skill

*Session 4*

- State what the evidence shows about delegating to an assistant while learning
- Ask an assistant for a hint that leaves the reasoning with you
- Explain a fix in your own words, without the code and without the assistant

Course map: Day 4 of 4, session 4 of 4

#### [day4#the-honest-question] An assistant can write this week's code in seconds. So what did you learn it for?

*The question of the week*

- Someone has to say whether the code is right
- Reading, tracing and debugging are what judging needs
- The defects of labs 3.4 and 4.4 print plausible numbers

- **The claim of this session.** Whether an assistant changes what you learn depends on how you use it.

#### [day4#the-evidence] Learning a new library with an assistant: the task got done, less of it stayed

*One study, 2026*

- Developers learnt a new Python library, half with an assistant
- Then all took the same quiz, without help
- A company that builds assistants ran the study

- **67%** average quiz score, coding by hand
- **50%** average quiz score, coding with an AI assistant

Source: Anthropic, "How AI assistance impacts the formation of coding skills" (2026), arXiv 2601.20245.

#### [day4#where-the-gap-is] The largest gap was on debugging questions

*The same study*

- The quiz covered concepts, reading code and debugging
- The assistant group fell behind most on finding what was wrong
- That skill checks what an assistant hands you

- **Why this course works as it does.** Paper drills. First debugging attempts alone. A supervised check. A capstone you change live.

#### [day4#how-you-use-it] How people used the assistant mattered, not only whether

*The same study*

- **Handing the work over.** Ask for code, paste it, ask again. The reasoning was never yours.
- **Keeping the thinking.** Ask why, ask about the idea, write the code yourself. These participants kept more.

> **The choice is yours each time:** an answer machine or a tutor.

#### [day4#attempt-hint-explain] Attempt first, ask for a hint, explain it back

*A way of working while you learn*

1. **1 · Attempt** reproduce, shrink, a written hypothesis
2. **2 · Hint** one at a time; act on it first
3. **3 · Explain** assistant closed, in your words, no code

- Without an attempt, a hint is an answer in slow motion
- If you cannot explain it, you have a fix, not an understanding

#### [day4#ask-for-a-hint] A question that gets a hint says what you expected, what you saw and what you tried

*Asking well*

- **Gets an answer to paste.** "Here is report.py. The district counts are wrong. Fix it."
- **Gets a hint to use.** "Every district shows 18; I expected different counts. Two meters, one anomaly: both districts show it. I think the lists are shared. No code: what should I check?"

> **The course tutor** gives one hint at a time and no code.

#### [day4#what-leaves-the-laptop] What you send to a hosted assistant has left the organisation

*Before you paste*

- Lab code: fine. A traceback: read it first, it may quote a record
- A ticket, phone number or meter history: personal data. Only to approved services
- Shrink first: two invented meters show the defect, with nobody's data

- **In this lab.** The tutor sends your question and named files. It refuses `data/`.

#### [day4#three-modes] Three modes, each with a reason

*How this course uses assistants*

- **Off.** Drills, first attempts at labs 3.4 and 4.4, the supervised check.
- **Tutor.** The other labs: hints and explanations, no code.
- **Full.** The capstone: any tool. Then you run it and change it live.

> **What all three protect.** That the person who signs the work can explain it.

#### [day4#check-hint-or-answer] What do you do next?

*Checkpoint*

**Question:** You are learning to debug. A report shows the same count for every district. You reproduced it; the cause is unknown. An assistant is open.

- A. Paste the package and ask for the corrected file
- B. Paste the package, ask which line is wrong, fix it yourself
- C. Shrink it, write a first guess, then ask for one hint
- D. Close the assistant and never use it for debugging

#### [day4#lab-4-4] Debug a third defect with the tutor

Lab 4.4 · 25 min

Get hints from the course tutor on a new defect, then explain the fix in your own words.

[Open the lab](https://sdaiaacademy.github.io/fn-101/labs/D4_4_get_hints_from.html)

- [ ] Reproduce and shrink on your own, in the log (6 min)
- [ ] Ask the tutor for one hint at a time (6 min)
- [ ] Fix the line and write the regression test (6 min)
- [ ] Close the tutor; explain the fix in words (7 min)
- [ ] ✱ Stretch: Ask the hosted tutor for the corrected code outright and note in the log what it does

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Restart and run all.** Read numbers only after a clean run; repeat work in a script.
- **One command, same bytes.** Arguments, an exit code, a log, tests at the edges.
- **Attempt, hint, explain.** What you can explain without an assistant is what you learnt.

#### [day4#next] The capstone: a tool of your own

*Next*

The water utility's maintenance work orders: load, validate, report, with one command. Any tool is allowed; then ten minutes live. The brief: `labs/capstone/`.

## Capstone: Capstone project presentations

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Python for Data and AI Work*

Capstone

Data & AI Foundations Track · 4 teaching days + capstone day · 10 min talk and demo · FN-101

#### [capstone#agenda] How the day runs

*Capstone*

- **The supervised check**: one hour, on paper and in a locked editor, no assistant
- **Finishing the tool**: the brief, the public tests, the README; any tool is allowed
- **Walkthroughs**: ten minutes each: run it, change it, read a traceback
- **Review and closing**: what the tools showed, the follow-up task, what comes next

#### [capstone#supervised-check] Trace, order, debug · 60 minutes

*Supervised check · AI off*

Ten snippets to trace on paper, one function to put in order, one defect to find with a log. Laptops closed for the first two parts; a locked editor for the third.

#### [capstone#the-brief] One command that turns the work-order export into a report the maintenance planner can trust

*The capstone*

- **In:** 505 work orders (CSV) and the crews (JSON Lines), with planted problems
- **Rules:** eight reasons to reject a row, applied in a fixed order
- **Out:** a report for a person, a summary for a program, a rejection log
- **Always:** accepted plus rejected equals the rows; two runs, the same bytes; nothing from the notes in any output

```bash
# file: terminal
python -m workorders report \
  --orders data/work_orders.csv \
  --crews data/crews.jsonl \
  --as-of 2026-10-31 --out out
```

#### [capstone#rubric] The rubric

*How your work is scored*

Your **repository** is the project folder and its saved history; a **fresh clone** is a new copy of it, as the assessor gets it.

| Item | Value |
| --- | --- |
| Correctness on hidden tests | 30% |
| Validation and errors | 20% |
| Structure and types | 20% |
| Reproducibility | 15% |
| README | 15% |

> **The hidden tests run your command on files you have not seen.** Other rows, the same rules. The public sample shows their shape.

#### [capstone#format] 10 minutes each, questions included

*The walkthrough · no assistant*

- **1 · Run it.** From a fresh clone: the one command, then the report. About three minutes.
- **2 · Change it.** The assessor asks for one small change. You make it live, with a test. About four minutes.
- **3 · Read a traceback.** Produced from your code, chosen by the assessor. From the last line up: what, where, what you would check first.

> **While you wait.** Read a neighbour's README and run their command. Write one thing that is clear and one question.

#### [capstone#running-order] Who presents when

*Running order*

| # | Participant | Repository |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first walkthrough*

Clone your own repository into a new folder and run the command there. Run the public tests. Read your README as a stranger would.

#### [capstone#now-presenting] Run, change, traceback

*Now presenting*

#### [capstone#review] What the tools showed

*Trainer review*

- **Strongest patterns.** What several repositories got right.
- **Common gaps.** What most tools would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** one new validation rule for `readcheck`, with tests, reviewed by a peer. It is tracked: `labs/followup/`
- **Your tool stays yours:** keep it reproducible, and add the next rule you named in "what the tool does not check"
- **Next Academy courses:** FN-102 for version control, FN-104 for databases with SQL and for Arabic text normalisation, then the AI Engineering or the Data Science track

#### [capstone#thanks] Thank you

*SDAIA Academy*

Python for Data and AI Work
