# Pre-work: from values to functions

For anyone who has not yet written and run a short program. About three and a half hours, at your own
pace, in the week before the course. If you have programmed in any language, do the entry
quiz first: with eleven of thirteen right, questions 11, 12 and 13 among them, you may skip the
sheets.

## Set up once (about half an hour)

1. Install uv, the tool the course uses to run Python: follow https://docs.astral.sh/uv/
   for your system. Nothing else needs installing; uv fetches Python itself.
2. Make a folder for the pre-work, and in it a file `try.py` with one line: `print(2 + 3)`.
3. In a terminal in that folder: `uv run try.py`. It prints 5. You have run a program.

If step 3 fails on your work laptop, write down the message and send it to your trainer
before the course: it is the same setup the labs use.

## The six sheets

| Sheet | What it teaches | Minutes |
|---|---|---|
| [`1_values.md`](1_values.md) | numbers and text, names, arithmetic, turning text into a number | 25 |
| [`2_conditions.md`](2_conditions.md) | `if`, `elif`, `else`, comparisons, `and`, `or`, `not` | 20 |
| [`3_loops.md`](3_loops.md) | `for` over a list, `range`, a running total, `while`, positions in a list | 25 |
| [`4_dictionaries.md`](4_dictionaries.md) | values found by a key, `in`, a list of dictionaries | 30 |
| [`5_functions.md`](5_functions.md) | `def`, parameters, calls and arguments, `return` | 30 |
| [`6_methods.md`](6_methods.md) | calls with a dot on text and lists: `text.strip()`, `items.append(x)` | 30 |

Do the sheets in order; each uses what the sheets before it explain. Every sheet starts with a short
explanation and one or two examples: read them, run the examples, then do the exercises. In sheets
4 to 6, the last exercise asks you to write a few lines yourself.

The minutes are a guide. The sheets take two hours and forty minutes; with half an hour to set up
and twenty minutes for the quiz, the pre-work takes three and a half hours.

For each snippet (a few lines of code): **predict first**, on paper, what it prints. Then put it in `try.py`, run it
and compare. When your prediction was wrong, do not move on: find the line you misread. This
habit, predicting before running, is what the first day of the course is built on.

One snippet in each sheet stops with an error. Read the last line of the message, say what is
wrong, and repair it.

## The entry quiz

[`entry_quiz.md`](entry_quiz.md): thirteen questions, twenty minutes, nothing run and no
assistant. Bring your answers to the first morning. The result decides nothing about your
place in the course; it tells you and your trainer where to look in the first hour.

## AI assistants

Leave them closed for the pre-work. The exercises are small on purpose: the point is that
you can say what a line does. An assistant can say it for you, and then you have not practised.

Answers for all sheets and the quiz: `labs/solutions/prework.md`.
