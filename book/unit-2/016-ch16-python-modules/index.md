# Chapter 16: Python Modules

The online pages of Chapter 16 of *Computer Science with Python, CBSE Class XI*, in three groups. The tag says whether a page is for the exam.

![The store app's lucky-draw screen: orders 1001 to 1600, the winning order 1371 drawn by random.randint(1001, 1600), with the code beside it](../../assets/images/ch16/c16-col-lucky-draw.png){ width="680" }

*The store's lucky draw on a phone. One line, `random.randint(1001, 1600)`, chooses the winning order; every order from 1001 to 1600, both ends included, has the same chance. The run shown is the book's (made with a seed).*

## <span class="syl-head syl-head--syllabus"></span>For the exam

| Online page | Tag | In the book |
|---|---|---|
| [Online for 16.1: built in or in a module, counted; module, package, library](more-16-1-why-modules.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.1 |
| [Online for 16.2: every form run, the names traced, `*` both ways, the errors](more-16-2-importing.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.2 |
| [Import visualiser](see-it-import-visualiser.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.2 |
| [Online for 16.3: two programs, runs once, the file-name trap](more-16-3-your-own-module.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.3 |
| [Online for 16.4: more values, formulas as expressions, four flowcharts, NCERT's table](more-16-4-math.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.4 |
| [Online for 16.5: every range checked, scaling, five flowcharts](more-16-5-random.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.5 |
| [Random lab: throw a dice 600 times](see-it-random-lab.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.5 |
| [Online for 16.6: every shape of the papers, every output](more-16-6-possible-outputs.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.6 |
| [Possible outputs explorer](see-it-possible-outputs-explorer.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.6 |
| [Online for 16.7: more lists, a tie, the errors, two flowcharts](more-16-7-statistics.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.7 |
| [Mean, median, mode of any list](see-it-mean-median-mode.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 16.7 |
| [The flowcharts of the programs](practice-flowcharts-of-the-programs.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | every section and the questions |
| [The whole chapter map](revise-chapter-map.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Exam Bytes: the 11 exam tips of the chapter](revise-exam-bytes.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Questions with answers, by type](questions/index.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Homework sheets (questions without answers)](homework-sheets.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Answer key to the homework sheets](homework-answer-key.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Chapter 16 cheat sheet (printable A4)](revise-cheat-sheet.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Python modules notebook](practice-colab-notebook.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Flashcards](flashcards.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Glossary](glossary.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Practise and revise](practise-and-revise.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | end of the chapter |

## <span class="syl-head syl-head--sometimes"></span>Sometimes asked

| Online page | Tag | In the book |
|---|---|---|
| [`help()`, `dir()`, other `math` functions, `choice()`, `shuffle()`, `sample()`, `seed()`](sometimes-asked-more-on-modules.md) | <span class="syl-tag syl-tag--sometimes">Sometimes asked</span> | 16.2, 16.4, 16.5, 16.7 |

## <span class="syl-head syl-head--further"></span>Further study (not in syllabus)

| Online page | Tag | In the book |
|---|---|---|
| [How `import` finds a module, `pip`, `datetime`, `Counter`, big numbers](beyond-more-about-modules.md) | <span class="syl-tag syl-tag--further">Not in syllabus</span> | 16.2, 16.3, 16.5 |
| [Bridge to Class XII: a module with functions](bridge-to-class-xii.md) | <span class="syl-tag syl-tag--further">Not in syllabus</span> | 16.3 |
| [Modules in Python, Java and C](compare-modules-in-java-and-c.md) | <span class="syl-tag syl-tag--further">Not in syllabus</span> | 16.2 |

## For teachers: this chapter in NCERT's order

NCERT teaches modules at the end of its chapter 7 (Functions), sections 7.5 and 7.6, after user-defined functions, which are Class XII in the syllabus. This book teaches modules without functions of your own (a module of values in 16.3; functions on the Bridge page), gives each import form with the names it adds, and gives "What possible outputs?" a section of its own, because the papers ask it most.

| NCERT Class XI | This book |
|---|---|
| 7.5.1 Built-in functions; modules | 16.1 |
| 7.6 Python standard library: modules | 16.1 |
| 7.6.1 Importing a module: import, from | 16.2 |
| Module math (table of functions) | 16.4 |
| Module random (table of functions) | 16.5 |
| Module statistics (table of functions) | 16.7 |
| 7.6.2 Creating a user-defined module (with functions) | 16.3 (values); functions: Bridge to Class XII |
| "What possible outputs?" (not a section of NCERT; the papers' favourite question) | 16.6 |
