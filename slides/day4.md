---
course: "Python for Data and AI Work"
code: "FN-101"
version: "2027.5.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-101/slides/day4.html"
---

# Python for Data and AI Work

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
