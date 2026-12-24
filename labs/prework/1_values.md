# Pre-work 1: Values, names and arithmetic

A program is a list of instructions in a file. Python carries them out line by line, from top to
bottom. If it cannot read or carry out a line, it stops and shows an error message. A few lines of a
program are called a **snippet**.

A **value** is a piece of data. A number is written as it is: `12`, or `0.5` with a decimal point.
Text is written between quotes, so `12` is a number and `"12"` is text. `print(...)` shows the value
in its brackets, text without its quotes. With a comma between two values, it shows both, with a
space between them.

`=` gives a value a **name**: after `pumps = 4`, the name `pumps` stands for 4. Python works out the
right side first. So `pumps = pumps + 1` takes the old value, adds 1, and gives the name to the
result. `pumps += 1` is a shorter way to write the same line.

| You write | What it gives |
|---|---|
| `a + b` | the sum of two numbers, or two texts joined into one; not one of each |
| `a - b` | the difference |
| `a * b` | the product; if one of them is text, that text repeated: `"ab" * 3` is `"ababab"` |
| `a / b` | the division, always with a decimal point: `6 / 2` is `3.0` |
| `a // b` | how many whole times `b` fits into `a` |
| `a % b` | what is left over after that |
| `len(text)` | how many characters (letters, digits, signs, spaces) the text has |
| `float(text)` | the number that the text spells, with a decimal point; an error if it spells none |
| `str(number)` | the number as text: `str(12)` is `"12"` |

A sum or product with a decimal number in it has a decimal point too: `0.5 + 0.5` is `1.0`. In the
exercises, `m3` is a name for an amount of water in cubic metres; one cubic metre is 1,000 litres.

## Example 1

```python
pumps = 17
print(pumps / 2)
print(pumps // 5, pumps % 5)
pumps += 3
print(pumps)
```

It prints:

```text
8.5
3 2
20
```

5 fits into 17 three whole times, and 2 are left over. The fourth line gives the name `pumps` to 17 + 3.

## Example 2

```python
code = "D-" + "04"
print(code, len(code))
litres = "250"
print(float(litres) + 1)
```

It prints:

```text
D-04 4
251.0
```

The joined text has four characters, and the hyphen is one of them. `litres` is text, so `float` makes a number of it before 1 is added.

## Exercises

Write what each snippet prints before you run it. Then run it and compare. One snippet
in each sheet stops with an error: say which, and how you would repair it.

**1.**

```python
litres = 1500
m3 = litres / 1000
print(m3)
```

**2.**

```python
days = 30
weeks = days // 7
left = days % 7
print(weeks, left)
```

**3.**

```python
name = "meter"
print(name + "-" + "42")
print(len(name))
```

**4.**

```python
reading = "0.742"
print(reading * 2)
```

**5.**

```python
reading = float("0.742")
print(reading * 2)
```

**6.**

```python
total = 3
total = total + 2
total += 1
print(total)
```

**7.**

```python
price = 4
print("total: " + price)
```
