# Changes

## 2027.8.1 (2026-12-24)

No outcome, slide, lab task, data, checkpoint key or practice question changed.

- Pre-work sheets 1 to 3 (values, conditions, loops and lists) now start with a short explanation and one or two examples with their output, as sheets 4 to 6 do. Everything their exercises use is explained in the sheet or in one before it.
- To keep the time the same, sheet 2 has five exercises (it had six): the first, a plain `if` and `else`, is now covered by the example and by exercise 4. The sheets take 25, 20 and 25 minutes, then 30 minutes each for sheets 4 to 6; with the set-up and the quiz the pre-work takes three and a half hours, and with the follow-up task the six self-study hours.
- A few answers use the words of the sheets instead of terms the sheets do not explain, and the answer file says that ` / ` separates printed lines.
- The audience line opens with "Practitioners": people who do, or are training to do, hands-on work in the field.

## 2027.8.0 (2026-12-23)

No outcome, slide text, lab task, data, checkpoint key or practice question changed.

- The pre-work gains three sheets for what Day 1 uses from its first drill: dictionaries, functions (`def`, arguments, `return`) and method calls (`text.strip()`, `items.append(x)`). Each has a short explanation, an example and three exercises, with answers in `labs/solutions/prework.md`.
- The entry quiz has thirteen questions in twenty minutes (it had ten in fifteen), one new question for each new sheet. Eleven right answers, with the three new ones among them, let a participant skip the sheets.
- The pre-work takes about three and a half hours: half an hour to set up, twenty minutes for each of sheets 1 to 3, half an hour for each of sheets 4 to 6, and the quiz. With the follow-up task it stays within the six self-study hours. The prerequisites, the README and the notes of the Day 1 refresher name the new topics.
- Python words that Day 1 uses before it teaches them now have a line where they first appear: the list built in one line and the default value (Lab 1.1); `import`, `open`, `continue`, `try`, `assert`, f-strings and `\n` (Lab 1.2); joining lists, `None`, comments, `import` and `assert` (trainer notes).

## 2027.7.0 (2026-12-22)

No outcome, lab, data, checkpoint key or practice question changed.

- Passing needs 70% overall, with at least 60% on the capstone repository (it was 70% overall alone). The README and the notes of the capstone agenda say so. The 60% is counted on the repository's own marks, not on the walkthrough.

## 2027.6.1 (2026-12-20)

- One trainer note on Day 1 and the tutor rule in `AGENTS.md` still mentioned the removed check. Both now name the capstone walkthrough, which is done without an assistant.

## 2027.6.0 (2026-12-20)

Source: the Director's decision of 20 Dec 2026: the public text promises only what the course has. No outcome, lab step, data, checkpoint key or practice question changed.

- The supervised AI-off check is removed from the README, the slides and their notes, Lab 1.4, the labs' README, the agent notes and the answer key: the course holds no items for it. The slide `supervised-check` (capstone) is gone, and its hour goes to finishing the tool.
- Its 30% is shared among the other parts in proportion: the capstone repository counts 70% (was 50%) and the live walkthrough 30% (was 20%). The points inside the repository rubric stay; a note of Day 4 now says that the hidden tests carry thirty of those hundred points, not thirty per cent of the mark.
- Passing needs 70% overall. The condition of 60% on the check went with the check.
- AI stays off for the daily drills, the first attempts at labs 3.4 and 4.4 and the walkthrough. LO1 is shown by drills 1 and 2 and Lab 1.1.

## 2027.5.0 (2026-12-20)

Source: check of every figure and statement against the labs and the tools' documentation (20 Dec 2026). No answer key, outcome, lab step, check or data changed.

- `bind-before-use` (day 1), Lab 1.4 and `q-d1-parsons-nameerror`: a line placed too early inside a function gives an `UnboundLocalError` (a kind of `NameError`); the message shown was the one for a name that no line binds.
- `hints-are-promises` (day 1): the notes say that `parse_value(3)` returns 3.0; it does not crash. `checker-reads-annotated-only`: the 9 strict errors are all about missing hints, in two kinds of message.
- `check-optional-return` (day 1) and `q-d1-optional-round`: changing the hint to `float` moves the checker's report to the return line, it does not silence it. `check-parsons-order`: the test starts with a bad row, so only one wrong position gives 1.
- `functions-share-arguments` (day 1): the notes say what the tracer prints for snippet 4. Lab 1.2: only rounding to a whole riyal changes `bill(20.0)`. `workspace-setup`: the labs' README now has the line on `UV_PROJECT_ENVIRONMENT`.
- `memory-list-vs-stream` (day 2): a year of hourly readings takes about 1.8 GiB as a list; the slide said that it does not fit on a laptop.
- `two-findings-two-owners` (day 2): the report of Lab 2.2 lists the silent meters, not `readcheck`. `dict-is-an-index`: M-0002 is in D-04, as in the registry. `dataclass-basics`: one line per field. The notes of the first slide and of `set-is-membership` name the right files and the right day.
- `why-lookup-is-fast` (day 2) and `q-d2-tuple-key`: the message for a list used as a key or a set element, as Python 3.14 prints it. Lab 2.1: the ratio stays around 100.
- `default-encoding-trap` (day 3) and Lab 3.2: Python 3.15 came out in October 2026 and makes UTF-8 the default; the slide spoke of it as still to come.
- `exceptions-travel` (day 3): the functions of the figure have their own names, because those of `readcheck` raise and catch another exception. `never-ignore` and `own-exception-with-reason`: the notes agree with the slide (the text that is left; five lines of class).
- `check-decode-choice` (day 3) and `check-hint-or-answer` (day 4): the question now rules out the second-best option in words.
- Trainer texts: Lab 3.1 (the escape of an Arabic letter), Lab 3.3 (nothing is rejected at the start), Lab 4.3 (two wrong versions escape, not one), the answer key (17,591 of the 17,690 rows are DUPLICATE). Lab 2.4: the example in `tickets.py` is the real first ticket.

## 2027.4.0 (2026-12-20)

Source: check of every question in the speaker notes (20 Dec 2026): a question is asked only where nothing on screen gives its answer. What the course teaches is unchanged: no slide text, lab, data, checkpoint key or bank item changed.

- Day 1, `one-job-per-function`: the notes now give the answer to their question on the new tariff (one call to the compute step with 15, checked by hand), where they gave the slide's own kicker as the answer.

## 2027.3.0 (2026-12-15)

Source: editorial pacing pass of the learning paths (15 Dec 2026): the course stands alone, no term before its introduction, ideas revealed at an even pace. What the course teaches is unchanged: no topic, lab, data, solution, checkpoint key or bank item changed.

- Day 1 opens with a refresher of what the course assumes (`course-assumes`, new slide, before drill 1): types, lists, dictionaries, functions and parameters, one line each.
- Every term is introduced where it is first needed, with a one-line definition (50 terms, from `notebook` on Day 1 to `exit code` on Day 4). Headings and kickers that used a term before its definition, or named a lab step instead of an idea, were reworded. Two checkpoint options were reworded, keys unchanged: `check-index-outside-loop` option 3 no longer says "comprehension" before Day 2's session 3 introduces it, and `check-debug-next-step` option 2 says "all the tool's code" where it said "the whole package" (introduced on Day 4).
- Fragments on every slide with three or more points, revealed in speaking order; the speaker notes follow the presses and ask the room to predict only where nothing on screen gives the answer.
- Course map (engine 1.1.0) after the Day 1 agenda, and on every session slide; `course.json` lists the 50 terms the course defines, so the engine checks each is introduced before it is used.
- On-slide words per day stay in the band: 2,597, 2,401, 2,509 and 2,475.

## 2027.2.0 (2026-12-14)

Source: alignment of the learning paths (14 Dec 2026): pace, the start course, one owner per topic, exam-style practice.

- Prerequisites: Productivity, the course that starts every learning path, is named first.
- Pace: on-slide text of all four days cut to the band of the catalog (detail moved to the speaker notes); no slide removed, no id changed.
- Bytes and encodings are owned here on every learning path: `mojibake` (day 3) now shows the repair, `s.encode("cp1256").decode("utf-8")`, and the first outcome of Day 3 Session 2 names it. FN-104 and the data courses recall it.
- Case names: the case organisation is described ("a regional water utility") instead of named; its readings tool is the package `readcheck` (renamed in `labs/kit/base/` and `labs/kit/start/4.2/`); the course tutor is no longer named; the six districts are coded labels D-01 to D-06; the lab workspace folder is `water-labs`. Figures are unchanged except the byte positions of the decoding errors in lab 3.2 (now 125 and 2113, and 98 to 100 within a line), which moved with the shorter district labels.
- Review: `q-d3-decode-error-read` options now quote byte 2,113, the position its prompt gives; the 37 older practice items, all tagged `apply`, carry levels that match what each asks (understand 7, apply 13, analyse 10, evaluate 7 among them; the whole bank is now 10, 21, 16 and 10).
- Practice bank: 20 exam-style items added (scenario, artifact and case items with figures, two "Choose TWO" items); five ids renamed to the course's style (`q-x-trace-nested-share` to `q-d1-trace-nested-share`, `q-x-trace-scope` to `q-d1-trace-scope`, `q-x-home-explore` to `q-d4-home-explore`, `q-x-home-notebook-in-production` to `q-d4-home-notebook-in-production`, `q-x-cli-argument-default` to `q-d4-cli-argument-default`).
