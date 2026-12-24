# Pre-work: answers

Every output below was produced by running the snippet. Check your sheet only after you have written all your answers.

Where a snippet prints several lines, the answer gives them on one line, with ` / ` between them.

## Pre-work 1: Values, names and arithmetic

**1.** `1.5`. / always gives a number with a decimal point.

**2.** `4 2`. // is whole division, % is the remainder.

**3.** `meter-42 / 5`. + joins two texts; len counts characters.

**4.** `0.7420.742`. The quotes make it text. Text times 2 is the text twice.

**5.** `1.484`. float turns the text into a number first.

**6.** `6`. A name can be given a new value; += is a shorter way to write the same.

**7.** `error: TypeError: can only concatenate str (not "int") to str`. Text and a number cannot be joined with +. Write "total: " + str(price): str turns the number into text.

## Pre-work 2: Conditions

**1.** `reject`. The first true condition wins; the others are not looked at.

**2.** `False / True`. Comparison of text is exact: capital letters count.

**3.** `True / False / False`. and needs both sides; m3 == 5 is True, and not turns it into False.

**4.** `empty`. An empty text counts as false in a condition.

**5.** `error: SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`. = gives a name to a value, == compares. A condition needs ==: if m3 == 5:

## Pre-work 3: Loops and lists

**1.** `10 / 20 / 30`. The body runs once for each item.

**2.** `4.0`. The print is outside the loop, so it runs once, at the end.

**3.** `2`. A condition inside a loop: two values are above 200.

**4.** `0 / 1 / 2`. range(3) gives 0, 1 and 2: three numbers, starting at zero.

**5.** `4 6 3`. Positions start at 0; -1 is the last item.

**6.** `3 / 2 / 1 / done`. A while loop runs as long as its condition is true.

**7.** `error: IndentationError: expected an indented block after 'for' statement on line 1`. The body of a loop must be indented: put four spaces before print.

## Pre-work 4: Dictionaries

**1.** `M-0001 2.0`. A list of dictionaries: rows[0] is the first dictionary, and ["meter_id"] then reads one of its values. In the loop, row is one dictionary at a time.

**2.** `error: KeyError: 'District'`. The dictionary has no key with a capital D. Write the key exactly as it was made: meter["district"].

**3.** One way to write it:

```python
meter = {"meter_id": "M-0007", "readings": [0.4, 0.6]}
print(meter["readings"][0])
print(len(meter["readings"]))
```

It prints `0.4 / 2`. The value of a key can be a list. The first brackets give the list, the second a position in it.

## Pre-work 5: Functions

**1.** `check / normal`. return ends the call at once, so the first call never reaches the last line of the body. In the second call the condition is false.

**2.** `error: TypeError: cost() missing 1 required positional argument: 'price'`. The function has two parameters and the call gives one argument. Give both: cost(10, 2).

**3.** One way to write it:

```python
def used(before, after):
    return after - before


print(used(1200, 1215))
print(used(1215, 1240))
```

It prints `15 / 25`. The function returns the result and the caller prints it. The order of the arguments matters: used(1215, 1200) gives -15.

## Pre-work 6: Method calls

**1.** `M-0042 3`. strip runs first and gives text without the outer spaces; split then cuts that text into a list of three parts.

**2.** `error: AttributeError: 'float' object has no attribute 'strip'`. strip belongs to text, and this value is a number. A number has no spaces to remove: print(reading) is enough.

**3.** One way to write it:

```python
codes = []
for code in [" d-05", "d-04 "]:
    codes.append(code.strip().upper())
print(codes)
```

It prints `['D-05', 'D-04']`. The two text methods give the clean code, and append adds it to the list. Python prints text inside a list with its quotes.

## Entry quiz

**1.** B. Whole division gives 3, the remainder is 1.

**2.** C. The right side is computed first, then the result gets the name.

**3.** C. Both are text, so + joins them.

**4.** B. == compares; = gives a name to a value.

**5.** A. range(4) gives 0, 1, 2, 3.

**6.** D. Positions start at 0.

**7.** C. >= includes the boundary.

**8.** D. Text that is not a number cannot be converted: Python raises a ValueError.

**9.** C. Only the indented line belongs to the if.

**10.** A. The print is after the loop and runs once.

**11.** D. Square brackets with a key give the value of that key.

**12.** B. The call hands back 8, and 1 is added to it.

**13.** A. append adds one value at the end of the list.
