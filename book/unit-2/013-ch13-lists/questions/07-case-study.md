# Chapter 13: Lists: Case studies (22)

*Chapter 13 · Questions (online). One mark each part. Read the story, then answer each part. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

## Case 1: The score card

A school cricket app keeps the runs of six batters, in batting order.

```python
runs = [45, 12, 78, 0, 33, 101]
```

**1.1** How many runs did the team's batters make in all? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `sum(runs)` gives `269`. *Why:* `sum()` adds the items.

**1.2** What was the highest score? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `max(runs)` gives `101`. *Why:* `max()` gives the largest item.

**1.3** How many batters were out for 0 (a duck)? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `runs.count(0)` gives `1`. *Why:* `count()` counts the items equal to 0.

**1.4** At which position did the top scorer bat (counted from 0)? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `runs.index(max(runs))` gives `5`. *Why:* `index()` of the largest item.

**1.5** What were the three highest scores, highest first? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `sorted(runs, reverse=True)[:3]` gives `[101, 78, 45]`. *Why:* Sort a copy from largest to smallest, then slice the first three.

**1.6** What did the last batter score? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `runs[-1]` gives `101`. *Why:* −1 is the last position.

## Case 2: A week's temperatures

A weather app keeps the highest temperature of each day of a week, Monday first.

```python
temps = [31, 33, 35, 34, 30, 29, 32]
```

**2.1** What was the hottest temperature? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `max(temps)` gives `35`.

**2.2** By how many degrees did the hottest and coolest days differ? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `max(temps) - min(temps)` gives `6`. *Why:* The largest minus the smallest.

**2.3** What was the average, to one decimal place? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `round(sum(temps) / len(temps), 1)` gives `32.0`. *Why:* The total divided by the number of days.

**2.4** What were the temperatures from Wednesday to Friday? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `temps[2:5]` gives `[35, 34, 30]`. *Why:* Wednesday is position 2; the stop, 5, is left out.

**2.5** What is the middle temperature when they are sorted (the median)? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `sorted(temps)[3]` gives `32`. *Why:* Seven numbers: the middle one is at position 3 of the sorted list.

**2.6** Was any day below 30 degrees? Use `min()`. Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `min(temps) < 30` gives `True`. *Why:* The coolest day was 29.

## Case 3: The playlist

A music app keeps a playlist as a list of song names.

```python
songs = ["Intro", "Raga", "Beat", "Outro"]
```

**3.1** Which song plays first? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `songs[0]` gives `'Intro'`.

**3.2** How many songs are on the playlist? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `len(songs)` gives `4`.

**3.3** Is "Beat" on the playlist? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `"Beat" in songs` gives `True`. *Why:* `in` tests the items.

**3.4** At which position is "Beat"? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `songs.index("Beat")` gives `2`.

**3.5** Which songs are between the first and the last? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `songs[1:-1]` gives `['Raga', 'Beat']`. *Why:* From position 1 up to the last, which is left out.

## Case 4: The class table

A teacher keeps each student's name and the marks of two tests as one row of a nested list.

```python
marks = [["Asha", 67, 88], ["Ravi", 91, 72], ["Neha", 85, 94]]
```

**4.1** Whose row is the last one? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `marks[-1][0]` gives `'Neha'`. *Why:* The last row, then its item 0, the name.

**4.2** What did Ravi get in the first test? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `marks[1][1]` gives `91`. *Why:* Row 1, item 1.

**4.3** What is Asha's total? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `marks[0][1] + marks[0][2]` gives `155`. *Why:* Items 1 and 2 of row 0.

**4.4** How many students are in the table? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `len(marks)` gives `3`. *Why:* One row per student.

**4.5** What is Neha's better mark? Write the expression and its value. *(M · 13.2–13.8)*

**Answer.** `max(marks[2][1:])` gives `94`. *Why:* The slice leaves out the name; `max()` of the two marks.

