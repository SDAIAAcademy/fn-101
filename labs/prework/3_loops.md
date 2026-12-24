# Pre-work 3: Loops and lists

A **list** holds several values in order, in square brackets with commas between them: `[2, 9, 5]`. To
read one value, write its **position** in square brackets after the name of the list. Positions start
at 0: `levels[0]` is the first value, `levels[1]` the second. `levels[-1]` is the last, and
`len(levels)` says how many values there are.

A **loop** runs the same lines several times. `for level in levels:` takes the values of the list one
after the other: `level` stands for the first value and the lines below run, then `level` stands for
the second value and they run again, up to the last. The lines that repeat are the **body** of the
loop. As with `if`, the first line ends with a colon and the body is indented by four spaces. The
next line that is not indented runs once, after the loop. An `if` can stand in the body; its own
lines are then indented by four more spaces.

`range(2)` gives a loop the numbers 0 and 1: two numbers, starting at 0. To add up or to count, give
a name the value 0 before the loop and change it in the body.

`while` repeats its body as long as a condition is true, and asks again before each turn. The body must
change something in the condition, or the loop never ends; Ctrl and C together stop such a program.
`tank -= 2` takes 2 away, just as `+=` adds.

## Example 1

```python
levels = [2, 9, 5]
total = 0
for level in levels:
    total += level
    print(level, total)
print("last:", levels[-1])
```

It prints:

```text
2 2
9 11
5 16
last: 5
```

The body has two lines and runs three times, so `total` grows from 0 to 2, 11 and 16. The last line runs once.

## Example 2

```python
tank = 5
while tank > 1:
    tank -= 2
    print(tank)
print("stop")
```

It prints:

```text
3
1
stop
```

Before the first turn `tank` is 5, before the second it is 3. Then it is 1, which is not above 1, so the loop ends.

## Exercises

Write what each snippet prints before you run it. Then run it and compare. One snippet
in each sheet stops with an error: say which, and how you would repair it.

**1.**

```python
for day in [1, 2, 3]:
    print(day * 10)
```

**2.**

```python
total = 0
for value in [0.5, 1.5, 2.0]:
    total = total + value
print(total)
```

**3.**

```python
count = 0
for value in [0.5, 250.0, 1.5, 300.0]:
    if value > 200:
        count += 1
print(count)
```

**4.**

```python
for i in range(3):
    print(i)
```

**5.**

```python
values = [4, 8, 6]
print(values[0], values[-1], len(values))
```

**6.**

```python
n = 3
while n > 0:
    print(n)
    n -= 1
print("done")
```

**7.**

```python
for value in [1, 2, 3]:
print(value)
```
