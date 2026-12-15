# Changes

## 2027.2.0 (2026-12-14)

Source: alignment of the learning paths (14 Dec 2026): pace, the start course, one owner per topic, exam-style practice.

- Prerequisites: Productivity, the course that starts every learning path, is named first.
- Pace: on-slide text of all four days cut to the band of the catalog (detail moved to the speaker notes); no slide removed, no id changed.
- Bytes and encodings are owned here on every learning path: `mojibake` (day 3) now shows the repair, `s.encode("cp1256").decode("utf-8")`, and the first outcome of Day 3 Session 2 names it. FN-104 and the data courses recall it.
- Case names: the case organisation is described ("a regional water utility") instead of named; its readings tool is the package `readcheck` (renamed in `labs/kit/base/` and `labs/kit/start/4.2/`); the course tutor is no longer named; the six districts are coded labels D-01 to D-06; the lab workspace folder is `water-labs`. Figures are unchanged except the byte positions of the decoding errors in lab 3.2 (now 125 and 2113, and 98 to 100 within a line), which moved with the shorter district labels.
- Review: `q-d3-decode-error-read` options now quote byte 2,113, the position its prompt gives; the 37 older practice items, all tagged `apply`, carry levels that match what each asks (understand 7, apply 13, analyse 10, evaluate 7 among them; the whole bank is now 10, 21, 16 and 10).
- Practice bank: 20 exam-style items added (scenario, artifact and case items with figures, two "Choose TWO" items); five ids renamed to the course's style (`q-x-trace-nested-share` to `q-d1-trace-nested-share`, `q-x-trace-scope` to `q-d1-trace-scope`, `q-x-home-explore` to `q-d4-home-explore`, `q-x-home-notebook-in-production` to `q-d4-home-notebook-in-production`, `q-x-cli-argument-default` to `q-d4-cli-argument-default`).
