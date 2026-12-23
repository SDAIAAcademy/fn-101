# Pre-work 5: Functions

A **function** is a piece of code with a name, so that you can run it many times with different
values. `def` gives the name and, in brackets, the **parameters**: the names of the values that the
function will receive. The indented lines below are its body.

The body does not run when Python reads `def`. It runs when you **call** the function: its name, then
brackets with the values to use, the **arguments**. The first argument goes to the first parameter,
the second to the second. `return` ends the call and hands a value back to the line that made the
call, where you can print it or give it a name. With a comma, `return` hands back two values, and two
names can receive them. A function without `return` just runs its body, and its call stands on a line
of its own.

## Example

```python
def cost(m3, price):
    amount = m3 * price
    return amount


def split_litres(litres):
    return litres // 1000, litres % 1000


print("ready")
june = cost(10, 2)
print(june)
whole, left = split_litres(2350)
print(whole, left)
```

It prints:

```text
ready
20
2 350
```

`ready` comes first, because the two bodies wait for a call. In `cost(10, 2)`, `m3` is 10 and `price` is 2; the call gives 20, and `june` names it. The second function gives two values: 2 cubic metres and 350 litres.

## Exercises

Write what each snippet prints before you run it. Then run it and compare. One snippet
in each sheet stops with an error: say which, and how you would repair it.
In the last exercise you write the lines yourself.

**1.**

```python
def status(m3):
    if m3 > 200:
        return "check"
    return "normal"


print(status(250))
print(status(0.7))
```

**2.**

```python
def cost(m3, price):
    return m3 * price


print(cost(10))
```

**3.** Write a function `used` with two parameters, `before` and `after`: what a meter's counter showed at the
start and at the end of a day. It returns the difference and prints nothing itself. Call it for 1200 and
1215, then for 1215 and 1240, and print each result.

It should print:

```text
15
25
```
