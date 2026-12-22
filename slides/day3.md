---
course: "Python for Data and AI Work"
code: "FN-101"
version: "2027.7.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-101/slides/day3.html"
---

# Python for Data and AI Work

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
- In the capstone walkthrough you read a traceback without an assistant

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
