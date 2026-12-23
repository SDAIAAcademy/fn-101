# Pre-work 6: Method calls

A **method** is a function that belongs to a value. You write the value, a dot, the name of the method,
and brackets with the arguments, if it takes any: `text.strip()`, `items.append(x)`. Text has its own
methods, and a list has others.

| Call | What it does |
|---|---|
| `text.strip()` | gives new text without the spaces and line ends at both sides |
| `text.upper()` | gives new text in capital letters |
| `text.split(";")` | gives a list of the parts between the semicolons |
| `items.append(x)` | adds `x` at the end of the list |
| `items.remove(x)` | takes the first `x` out of the list |
| `items.clear()` | takes everything out of the list |

The methods of text in this table **give back** a new value: put a name in front to keep it, as in
`clean = text.strip()`. The three methods of a list **change the list** and give back no result, so each
stands on a line of its own. Several calls in a row run from left to right.

## Example

```python
text = " 0.742 "
clean = text.strip()
print(len(text), len(clean))
readings = [0.5]
readings.append(float(clean))
print(readings)
```

It prints:

```text
7 5
[0.5, 0.742]
```

`strip` gives new text of five characters; `text` still has seven. `append` changes the list, so `readings` has two values after line 5.

## Exercises

Write what each snippet prints before you run it. Then run it and compare. One snippet
in each sheet stops with an error: say which, and how you would repair it.
In the last exercise you write the lines yourself.

**1.**

```python
line = " M-0042;D-05;0.742 "
parts = line.strip().split(";")
print(parts[0], len(parts))
```

**2.**

```python
reading = 0.742
print(reading.strip())
```

**3.** Start with an empty list, `codes = []`. Loop over the list `[" d-05", "d-04 "]` and add each code to
`codes`, without spaces and in capital letters. Print `codes` after the loop.

It should print:

```text
['D-05', 'D-04']
```
