# Pre-work 4: Dictionaries

A list finds a value by its position. A **dictionary** finds a value by a name that you choose, its
**key**. You write it in braces, as pairs of a key and a value with a colon between them. Square
brackets with a key read the value. With `=` after them, they change the value, or add the key if
it is new. In a list, `values[0] = 5` changes the first value in the same way. `in` asks whether a
key is there; on a list, it asks whether a value is there.

## Example

```python
reading = {"meter_id": "M-0042", "m3": 0.742}
print(reading["meter_id"])
reading["m3"] = 0.75
reading["day"] = 3
print(reading["m3"], len(reading))
print("district" in reading)
```

It prints:

```text
M-0042
0.75 3
False
```

Line 3 changes the value of a key that exists. Line 4 adds a new key, so the dictionary now has three pairs. No key is called `district`.

## Exercises

Write what each snippet prints before you run it. Then run it and compare. One snippet
in each sheet stops with an error: say which, and how you would repair it.
In the last exercise you write the lines yourself.

**1.**

```python
rows = [{"meter_id": "M-0001", "m3": 0.5}, {"meter_id": "M-0002", "m3": 1.5}]
total = 0
for row in rows:
    total = total + row["m3"]
print(rows[0]["meter_id"], total)
```

**2.**

```python
meter = {"meter_id": "M-0042", "district": "D-05"}
print(meter["District"])
```

**3.** Make a dictionary `meter` with two keys: `meter_id` holds the text `M-0007`, and `readings` holds the
list `[0.4, 0.6]`. Using `meter`, print the first reading, then the number of readings.

It should print:

```text
0.4
2
```
