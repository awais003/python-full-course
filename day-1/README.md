# Day 1: Your First Python Program + AI Help

**Python Full Course for Beginners with AI 2026**

- Video: [Watch Day 1 on YouTube](VIDEO_LINK_HERE)
- Full playlist: [Python Full Course for Beginners with AI 2026](PLAYLIST_LINK_HERE)
- Setup video (Python + VS Code): [Watch here](SETUP_VIDEO_LINK_HERE)

---

## What you will learn

- How Python runs your code
- Printing output with `print()`
- Writing comments with `#`
- Using Python as a calculator
- Reading your first error message
- How to ask AI good questions (bad prompt vs good prompt)

## Before you start

- Python and VS Code installed. If not, watch the setup video above first.
- Check that Python works: open the terminal and run

```bash
python --version
```

On some computers the command is `python3 --version`.

---

## 1. How Python runs code

- Python files end with `.py`. Create a file named `first.py`.
- Python reads your code from **top to bottom, one line at a time**.
- To run: press the **play button** (top right in VS Code), or in the terminal run:

```bash
python first.py
```

The result appears in the terminal. **You write code in the editor and see the result in the terminal.**

---

## 2. `print()`: showing output

`print()` displays something on the screen.

```python
print("Hello, World!")
```

Output:

```
Hello, World!
```

### Rules

- Text goes inside quotes. Double `" "` or single `' '` both work, but the opening and closing quotes must match.
- Numbers do not need quotes.
- You can print several things in one `print()` by separating them with commas. Python adds a space between them.

```python
print("My name is Ali")
print('I am learning Python')
print(2026)
print("I am", 25, "years old")
```

Output:

```
My name is Ali
I am learning Python
2026
I am 25 years old
```

---

## 3. Comments

A comment is a note for humans. Python ignores everything after `#`.

```python
# This line is a comment
print("Comments are ignored by Python")  # this is also a comment
```

Use comments to explain what your code does.

---

## 4. Python as a calculator

```python
print(10 + 5)   # addition       -> 15
print(10 - 5)   # subtraction    -> 5
print(5 * 8)    # multiplication -> 40
print(10 / 2)   # division       -> 5.0
```

### Bonus operators (not covered in the video)

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `**` | Power | `2 ** 3` | `8` |
| `//` | Whole-number division | `7 // 2` | `3` |
| `%` | Remainder | `7 % 2` | `1` |

---

## 5. Your first error

Everyone gets errors, including professional developers. An error is Python telling you what went wrong.

```python
prnt("Hello")
```

Output:

```
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

### How to read an error

1. Look at the **last line**. It tells you the type of error and the reason.
2. Look at the **line number** above it. It shows where the problem is.
3. Fix the code and run it again.

### Common beginner mistakes

| Mistake | Example | Fix |
|---|---|---|
| Spelling mistake in a function name | `prnt("Hi")` | `print("Hi")` |
| Missing closing quote | `print("Hi)` | `print("Hi")` |
| Missing closing bracket | `print("Hi"` | `print("Hi")` |
| Wrong capital letters | `Print("Hi")` | `print("Hi")` (Python is case-sensitive) |

---

## 6. Using AI to learn (AI demo)

AI is your tutor, but **you write the code yourself**.

### Bad prompt

```
write python code
```

Result: random code, no explanation, not matched to your level.

### Good prompt

```
I am a complete beginner learning Python. Explain how print() works in
simple words. Give me 3 examples and explain each line.
```

### The formula for a good prompt

1. **Your level:** "I am a complete beginner"
2. **Your goal:** "Explain how print() works"
3. **How to answer:** "Give 3 examples and explain each line"

### Reusable prompts

- When you get an error:

```
I am a beginner in Python. I got this error. Explain it in simple words
and show me how to fix it:

[paste your code and the error here]
```

- When you don't understand a line:

```
Explain this Python line like I am a beginner, word by word:

[paste the line here]
```

### Rules for using AI

- Always **run the code yourself**. AI can be wrong.
- Try to fix the error yourself first, then compare with AI's answer.
- Don't just copy and paste. Make sure you understand each line.

---

## Code files in this folder

| File | What it contains |
|---|---|
| `first.py` | Hello World and the `print()` examples |
| `math_examples.py` | Calculator examples |
| `error_demo.py` | The `prnt` error example |
| `exercise.py` | Your exercise solution |

Rename the files in this table to match the files you actually create while recording.

---

## Exercise

Write a program that:

1. Prints your name
2. Prints your favorite food
3. Prints the answer of `5 * 8`

Add at least one comment in your code.

<details>
<summary>Solution (try it yourself first)</summary>

```python
# My first exercise
print("My name is Ali")
print("My favorite food is biryani")
print(5 * 8)  # prints 40
```

</details>

---

## Quick recap

- Python files end with `.py` and run from top to bottom.
- `print()` shows output. Text needs quotes, numbers don't.
- `#` starts a comment.
- Python can do math with `+`, `-`, `*`, `/`.
- Errors are normal. Read the last line and the line number.
- A good AI prompt has your level, your goal, and the answer format.

---

## Next

[Day 2: Variables and Data Types](../day-2/README.md)