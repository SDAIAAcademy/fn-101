---
course: "Python for Data and AI Work"
code: "FN-101"
version: "2027.5.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-101/slides/day1.html"
---

# Python for Data and AI Work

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
