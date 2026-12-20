---
course: "Python for Data and AI Work"
code: "FN-101"
version: "2027.6.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fn-101/slides/day2.html"
---

# Python for Data and AI Work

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
