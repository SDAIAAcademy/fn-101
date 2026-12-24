# Pre-work 2: Conditions

A program often has to choose. It does so with a **condition**: a question whose answer is one of two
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

Text can also stand alone as a condition: `""`, the empty text, counts as false, any other text as true.

## Example

```python
pressure = 3
if pressure < 2:
    print("low")
elif pressure < 6:
    print("good")
else:
    print("high")
print("checked")
print(pressure > 8 or pressure == 3, not pressure < 8)
```

It prints:

```text
good
checked
True False
```

3 is not below 2, but it is below 6. `checked` is not indented, so it is printed whatever the pressure is. In the last line, one side of `or` is true; `pressure < 8` is true as well, and `not` makes it `False`.

## Exercises

Write what each snippet prints before you run it. Then run it and compare. One snippet
in each sheet stops with an error: say which, and how you would repair it.

**1.**

```python
m3 = 250
if m3 > 200:
    print("reject")
elif m3 > 100:
    print("check")
else:
    print("accept")
```

**2.**

```python
district = "D-05"
print(district == "d-05")
print(district != "D-04")
```

**3.**

```python
m3 = 5
print(0 <= m3 <= 200)
print(m3 > 1 and m3 < 3)
print(not m3 == 5)
```

**4.**

```python
text = ""
if text:
    print("has text")
else:
    print("empty")
```

**5.**

```python
m3 = 5
if m3 = 5:
    print("five")
```
