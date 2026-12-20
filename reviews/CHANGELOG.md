# Changes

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
