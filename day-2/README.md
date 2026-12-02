# Day 2 - Python Variables and Data Types

In this lesson, you will learn how to store information in Python variables, understand basic data types, work with strings, and use f-strings.

You will also build a simple **Personal Profile Generator**.

## Video

[Watch Day 2 - Variables and Data Types](VIDEO_LINK_HERE)

## What You Will Learn

- What variables are and how to create them
- How to update variable values
- Python variable naming rules
- Integer (`int`), Float (`float`), String (`str`), and Boolean (`bool`)
- Checking data types with `type()`
- String concatenation
- Using `len()`, `.upper()`, and `.lower()`
- Formatting strings with f-strings
- Understanding and fixing a `TypeError`
- Building a Personal Profile Generator

## Project Files

| File                      | Description                        |
| ------------------------- | ---------------------------------- |
| `variables_basics.py`     | Creating and updating variables    |
| `data_types.py`           | Understanding Python data types    |
| `strings_and_fstrings.py` | String operations and f-strings    |
| `error_demo.py`           | Understanding and fixing TypeError |
| `profile_card.py`         | Personal Profile Generator         |

## Requirements

- Python 3.10 or newer
- Any Python code editor

No additional packages are required.

## Run the Project

Open your terminal inside the `day-2` folder and run:

```bash
python variables_basics.py
```

You can run any other file in the same way:

```bash
python data_types.py
python strings_and_fstrings.py
python error_demo.py
python profile_card.py
```

## Practice Exercise

Create a Python program that stores:

- Your favourite movie name
- Its release year
- Its rating

Use f-strings to display all three values in one sentence. Also, use `type()` to check the data type of each variable.

\<details> \<summary>Show Exercise Solution\</summary>

```python
movie_name = "Inception"
release_year = 2010
rating = 8.8

print(f"My favourite movie is {movie_name}.")
print(f"It was released in {release_year}.")
print(f"Its rating is {rating}.")

print(type(movie_name))
print(type(release_year))
print(type(rating))
```

\</details>

## Course Navigation

- Previous Lesson: [Day 1 - Hello World, Print & Errors](https://youtu.be/_f4L-W-CCek?si=ws19nTvjen3Uu8S8)
- Next Lesson: [Day 3 - Input, Type Conversion & If/Else](NEXT_VIDEO_LINK_HERE)
- Full Course Playlist: [Python Full Course for Beginners](PLAYLIST_LINK_HERE)

## Repository

[Python Full Course GitHub Repository](https://github.com/awais003/python-full-course)

Keep practicing and build something new every day!
