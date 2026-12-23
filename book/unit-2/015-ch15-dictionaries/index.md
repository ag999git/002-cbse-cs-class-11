# Chapter 15: Dictionaries

The online pages of Chapter 15 of *Computer Science with Python, CBSE Class XI*, in three groups. The tag says whether a page is for the exam.

![The price list of a shopping app: a customer taps Cap, and the lookup prices["Cap"] goes straight to 299](../../assets/images/ch15/c15-col-price-screen.png){ width="680" }

*The store's price list on a phone. A tap on "Cap" is a lookup: the key `"Cap"` leads straight to its value, 299, without looking at the other items.*

## <span class="syl-head syl-head--syllabus"></span>For the exam

| Online page | Tag | In the book |
|---|---|---|
| [The whole chapter map](revise-chapter-map.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Online for 15.1: the mapping in colour, three examples, lookup times](more-15-1-why-a-dictionary.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.1 |
| [Dictionary lab: the mapping explorer](see-it-mapping-explorer.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.1 to 15.7 |
| [Online for 15.2: every way to make one, equal keys, an empty dictionary](more-15-2-creating.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.2 |
| [Online for 15.3: `get()` and `in`, a value 0, keys that must match](more-15-3-reading.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.3 |
| [Online for 15.4: `update()`, which removal, `popitem()` in a loop, a drill](more-15-4-changing.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.4 |
| [Online for 15.5: the loops, views, swapping keys and values](more-15-5-traversing.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.5 |
| [Online for 15.6: keys or values, `sum()`, the highest two](more-15-6-functions.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.6 |
| [Online for 15.7: two names and a copy, a shared list](more-15-7-copying.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.7 |
| [Online for 15.8: records and lists as values, the record figure in colour](more-15-8-records.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.8 |
| [Online for 15.9: the five programs, four more, NCERT's SMIS](more-15-9-programs.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.9 |
| [Count as you go](see-it-count-as-you-go.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.9 |
| [Online for 15.10: the table run, `==` on more pairs](more-15-10-dictionary-or-list.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 15.10 |
| [Flowcharts of the programs: the sections and the questions](practice-flowcharts-of-the-programs.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | every section, the questions |
| [Exam Bytes: the 25 exam tips of the chapter](revise-exam-bytes.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Questions with answers, by type](questions/index.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Homework sheets (questions without answers)](homework-sheets.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Answer key to the homework sheets](homework-answer-key.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Chapter 15 cheat sheet (printable A4)](revise-cheat-sheet.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Dictionaries notebook](practice-colab-notebook.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Flashcards](flashcards.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Glossary](glossary.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Practise and revise](practise-and-revise.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | end of the chapter |

## <span class="syl-head syl-head--sometimes"></span>Sometimes asked

| Online page | Tag | In the book |
|---|---|---|
| [Lists of dictionaries, sorting by price, where NCERT's exercises are](sometimes-asked-more-on-dictionaries.md) | <span class="syl-tag syl-tag--sometimes">Sometimes asked</span> | 15.5 to 15.9 |

## <span class="syl-head syl-head--further"></span>Further study (not in syllabus)

| Online page | Tag | In the book |
|---|---|---|
| [`hash()`, `zip()`, a comprehension, a deep copy, JSON, `Counter`](beyond-more-about-dictionaries.md) | <span class="syl-tag syl-tag--further">Not in syllabus</span> | 15.2, 15.7, 15.9 |
| [Bridge to Class XII: a stack from a dictionary](bridge-to-class-xii.md) | <span class="syl-tag syl-tag--further">Not in syllabus</span> | 15.8 |
| [Dictionaries in Python, maps in Java, and C](compare-dictionaries-in-java-and-c.md) | <span class="syl-tag syl-tag--further">Not in syllabus</span> | 15.10 |

## For teachers: this chapter in NCERT's order

NCERT teaches dictionaries in sections 10.7 to 10.12 of its chapter 10 (the first part of that chapter is tuples: Chapter 14 of this book). This book adds the syllabus's methods NCERT leaves out or only lists (`setdefault()`, `popitem()`, `copy()` with its trap), a section on records as values, and a section on choosing a dictionary or a list; it explains why the keys must be immutable and what "unordered" means since Python 3.7.

| NCERT Class XI | This book |
|---|---|
| 10.7 Introduction to dictionaries | 15.1 |
| 10.7.1 Creating a dictionary | 15.2 |
| 10.7.2 Accessing items in a dictionary | 15.3 |
| 10.8 Dictionaries are mutable: adding, modifying | 15.4 |
| 10.9 Dictionary operations: membership | 15.3 |
| 10.10 Traversing a dictionary | 15.5 |
| 10.11 Dictionary methods and built-in functions | 15.2 to 15.7 |
| 10.12 Manipulating dictionaries (programs) | 15.9 (Program 4 is NCERT's Program 10-8) |
| Case study SMIS (students' records) | 15.9 (*In NCERT*; online without functions) |
| Copying, records as values, dictionary or list (not sections of NCERT) | 15.7, 15.8, 15.10 |
