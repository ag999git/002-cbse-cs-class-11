# QR code register

**One row for every QR code in the book.** The QR pictures, the short forwarding pages of the website and the places
of the codes in the chapters are all made from this table by `tools/qr_build.py`, so they can never disagree.

- **ID**: chapter (2 digits) + number (2 digits). It is the short address inside the code: `https://ag999git.github.io/002-cbse-cs-class-11/q/ID/`.
- **Kind** and **Name**: the two-line label printed under the code.
- **Section** and **Beside the paragraph that starts with**: where the code floats in the printed chapter (at the right of that paragraph).
- **Opens**: the page of the website the short address forwards to (a path inside `book/`). To move a page, change only this column: the printed code keeps working.

| ID | Kind | Name | Section | Beside the paragraph that starts with | Opens |
|---|---|---|---|---|---|
| 0101 | Index | All online pages | Start | **The online pages of this chapter.** | unit-1/001-ch01-computer-system-organisation/index.md |
| 0102 | Online | More on 1.1 | 1.1 | **Online for 1.1.** | unit-1/001-ch01-computer-system-organisation/more-1-1-what-is-a-computer-system.md |
| 0103 | Online | More on 1.3 | 1.3 | **Online for 1.3.** | unit-1/001-ch01-computer-system-organisation/more-1-3-input-and-output-devices.md |
| 0104 | Online | More on 1.4 | 1.4 | **Online for 1.4.** | unit-1/001-ch01-computer-system-organisation/more-1-4-the-cpu.md |
| 0105 | Online | More on 1.2 | 1.2 | **Online for 1.2.** | unit-1/001-ch01-computer-system-organisation/more-1-2-hardware-and-software.md |
| 0106 | Online | More on 1.5 | 1.5 | **Online for 1.5.** | unit-1/001-ch01-computer-system-organisation/more-1-5-block-diagram.md |
| 0107 | Online | More on 1.6 | 1.6 | **Online for 1.6.** | unit-1/001-ch01-computer-system-organisation/more-1-6-memory.md |
| 0108 | Online | More on 1.7 | 1.7 | **Online for 1.7.** | unit-1/001-ch01-computer-system-organisation/more-1-7-units-of-memory.md |
| 0109 | Practice | 350 more questions | Questions with answers | These questions are for **learning** | unit-1/001-ch01-computer-system-organisation/questions/index.md |
| 0110 | Revise | Flashcards, glossary | End | **Revise online.** | unit-1/001-ch01-computer-system-organisation/revise-online.md |
| 0111 | Revise | Whole chapter map | Start | **The map of this chapter, online.** | unit-1/001-ch01-computer-system-organisation/revise-chapter-map.md |
| 0201 | Index | All online pages | Start | The grey line under every question | unit-1/002-ch02-software-and-os/index.md |
| 0202 | Online | More on 2.1 | 2.1 | **Online for 2.1.** | unit-1/002-ch02-software-and-os/more-2-1-why-software-and-its-groups.md |
| 0203 | Online | More on 2.5 | 2.5 | **Online for 2.5.** | unit-1/002-ch02-software-and-os/more-2-5-os-and-its-functions.md |
| 0204 | Online | More on 2.2 | 2.2 | **Online for 2.2.** | unit-1/002-ch02-software-and-os/more-2-2-system-software.md |
| 0205 | Step by step | Installing a printer | 2.2 | *A driver works both ways:* | unit-1/002-ch02-software-and-os/step-by-step-installing-a-printer.md |
| 0206 | Online | More on 2.3 | 2.3 | **Online for 2.3.** | unit-1/002-ch02-software-and-os/more-2-3-application-software.md |
| 0207 | Online | More on 2.4 | 2.4 | **Online for 2.4.** | unit-1/002-ch02-software-and-os/more-2-4-languages-and-translators.md |
| 0208 | Challenge | Six-command robot | 2.4 | **Common mistake.** "An interpreter also makes | unit-1/002-ch02-software-and-os/challenge-robot-six-commands.md |
| 0209 | Sometimes asked | Linker and loader | 2.4 | **Answer.** A compiler. *Why:* it translates the whole program | unit-1/002-ch02-software-and-os/sometimes-asked-source-to-running-program.md |
| 0210 | Sometimes asked | Software libraries | 2.4 | **Answer.** Lines 1 to 3. | unit-1/002-ch02-software-and-os/sometimes-asked-software-libraries.md |
| 0211 | Beyond syllabus | How Python runs | 2.4 | *On your phone:* Google Translate does both. | unit-1/002-ch02-software-and-os/beyond-how-python-runs.md |
| 0212 | Explained | The OS at work | 2.5 | **Common mistake.** "The OS is just the home screen." | unit-1/002-ch02-software-and-os/explained-os-at-work.md |
| 0213 | Step by step | Tapping an app | 2.5 | *When you tap an app icon,* | unit-1/002-ch02-software-and-os/step-by-step-tap-an-app.md |
| 0214 | Beyond syllabus | Types of OS | 2.5 | **Answer.** It shares out the CPU, memory, files and devices | unit-1/002-ch02-software-and-os/beyond-types-of-os.md |
| 0215 | Explained | Report a cyber crime | 2.5 | *Cyber link:* the screen lock | unit-1/002-ch02-software-and-os/explained-report-a-cyber-crime.md |
| 0216 | Online | More on 2.6 | 2.6 | **Online for 2.6.** | unit-1/002-ch02-software-and-os/more-2-6-user-interface.md |
| 0217 | Challenge | Ten safe commands | 2.6 | *CUI vs GUI:* a CUI needs | unit-1/002-ch02-software-and-os/challenge-safe-commands.md |
| 0218 | Practice | About 250 questions | Questions | These questions are for **learning** | unit-1/002-ch02-software-and-os/questions/index.md |
| 0219 | Revise | Flashcards, glossary | Summary | **Revise online.** | unit-1/002-ch02-software-and-os/flashcards.md |
| 0220 | Revise | Whole chapter map | Start | **The map of this chapter, online.** | unit-1/002-ch02-software-and-os/revise-chapter-map.md |
| 0301 | Index | All online pages | Start | The grey line under every question | unit-1/003-ch03-boolean-logic/index.md |
| 0302 | Online | More on 3.6 | 3.6 | **Online for 3.6.** | unit-1/003-ch03-boolean-logic/more-3-6-de-morgan.md |
| 0303 | Online | More on 3.4 | 3.4 | **Online for 3.4.** | unit-1/003-ch03-boolean-logic/more-3-4-xor-xnor-all-gates.md |
| 0304 | Online | More on 3.5 | 3.5 | **Online for 3.5.** | unit-1/003-ch03-boolean-logic/more-3-5-truth-tables.md |
| 0305 | Online | More on 3.8 | 3.8 | **Online for 3.8.** | unit-1/003-ch03-boolean-logic/more-3-8-logic-circuits.md |
| 0306 | Online | More on 3.7 | 3.7 | **Online for 3.7.** | unit-1/003-ch03-boolean-logic/more-3-7-boolean-laws.md |
| 0308 | Revise | Whole chapter map | Start | **The map of this chapter, online.** | unit-1/003-ch03-boolean-logic/revise-chapter-map.md |
| 0309 | Online | More on 3.1 | 3.1 | **Online for 3.1.** | unit-1/003-ch03-boolean-logic/more-3-1-boolean-values-and-truth-tables.md |
| 0310 | Online | More on 3.2 | 3.2 | **Online for 3.2.** | unit-1/003-ch03-boolean-logic/more-3-2-not-and-or.md |
| 0311 | Online | More on 3.3 | 3.3 | **Online for 3.3.** | unit-1/003-ch03-boolean-logic/more-3-3-nand-nor-universal.md |
| 0312 | Practice | 290 more questions | Questions with answers | These questions are for **learning** | unit-1/003-ch03-boolean-logic/questions/index.md |
| 0313 | Revise | Flashcards, glossary | End | **Revise online.** | unit-1/003-ch03-boolean-logic/revise-online.md |
| 0401 | Index | All online pages | Start | The grey line under every question | unit-1/004-ch04-number-systems-and-encoding/index.md |
| 0402 | Online | More on 4.2 | 4.2 | **Online for 4.2.** | unit-1/004-ch04-number-systems-and-encoding/more-4-2-place-value.md |
| 0403 | Online | More on 4.3 | 4.3 | **Online for 4.3.** | unit-1/004-ch04-number-systems-and-encoding/more-4-3-conversions.md |
| 0404 | Online | More on 4.1 | 4.1 | **Online for 4.1.** | unit-1/004-ch04-number-systems-and-encoding/more-4-1-why-number-systems.md |
| 0405 | Online | More on 4.4 | 4.4 | **Online for 4.4.** | unit-1/004-ch04-number-systems-and-encoding/more-4-4-fractions.md |
| 0406 | Sometimes asked | Binary arithmetic | 4.4 | **Common mistake.** Multiplying the whole number | unit-1/004-ch04-number-systems-and-encoding/sometimes-asked-binary-arithmetic.md |
| 0407 | Online | More on 4.5 | 4.5 | **Online for 4.5.** | unit-1/004-ch04-number-systems-and-encoding/more-4-5-encoding-schemes.md |
| 0408 | Beyond syllabus | UTF-8 bits | 4.5 | **One register for the whole world.** | unit-1/004-ch04-number-systems-and-encoding/beyond-utf8-bits.md |
| 0409 | Sometimes asked | Typing Indian text | 4.5 | **Online.** How to type Hindi | unit-1/004-ch04-number-systems-and-encoding/sometimes-asked-typing-indian-languages.md |
| 0410 | Practice | 327 more questions | Questions with answers | These questions are for **learning** | unit-1/004-ch04-number-systems-and-encoding/questions/index.md |
| 0411 | Revise | Flashcards, glossary | End | **Revise online.** | unit-1/004-ch04-number-systems-and-encoding/revise-online.md |
| 0412 | Revise | Whole chapter map | Start | **The map of this chapter, online.** | unit-1/004-ch04-number-systems-and-encoding/revise-chapter-map.md |
| 0501 | Index | All online pages | Start | **You find the larger of two numbers | unit-2/005-ch05-problem-solving/index.md |
| 0502 | Online | More on 5.2 | 5.2 | **Online for 5.2.** | unit-2/005-ch05-problem-solving/more-5-2-steps-of-problem-solving.md |
| 0503 | Online | More on 5.3 | 5.3 | **Online for 5.3.** | unit-2/005-ch05-problem-solving/more-5-3-algorithms.md |
| 0504 | Online | More on 5.1 | 5.1 | **Online for 5.1.** | unit-2/005-ch05-problem-solving/more-5-1-problems-and-algorithms.md |
| 0505 | Online | More on 5.4 | 5.4 | **Online for 5.4.** | unit-2/005-ch05-problem-solving/more-5-4-flowcharts.md |
| 0506 | Online | More on 5.5 | 5.5 | **Online for 5.5.** | unit-2/005-ch05-problem-solving/more-5-5-drawing-flowcharts.md |
| 0507 | See it | Dry-run player | 5.5 | **The worked examples are numbered | unit-2/005-ch05-problem-solving/see-it-dry-run-player.md |
| 0508 | Practical | 22 practical charts | 5.5 | *The string, list and dictionary programs | unit-2/005-ch05-problem-solving/practical-flowcharts.md |
| 0509 | Online | More on 5.6 | 5.6 | **Online for 5.6.** | unit-2/005-ch05-problem-solving/more-5-6-pseudocode.md |
| 0510 | Online | More on 5.7 | 5.7 | **Online for 5.7.** | unit-2/005-ch05-problem-solving/more-5-7-dry-run-and-trace-table.md |
| 0511 | Step by step | Halving search | 5.8 | **How halving finds M | unit-2/005-ch05-problem-solving/step-by-step-halving-search.md |
| 0512 | Online | More on 5.8 | 5.8 | **Online for 5.8.** | unit-2/005-ch05-problem-solving/more-5-8-comparing-algorithms.md |
| 0513 | Online | More on 5.9 | 5.9 | **Online for 5.9.** | unit-2/005-ch05-problem-solving/more-5-9-decomposition.md |
| 0514 | Practice | About 300 questions | Questions with answers | These questions are for **learning** | unit-2/005-ch05-problem-solving/questions/index.md |
| 0515 | Revise | Flashcards, glossary | Summary | **Revise online.** | unit-2/005-ch05-problem-solving/revise-online.md |
| 0516 | Revise | Whole chapter map | Start | **The map of this chapter, online.** | unit-2/005-ch05-problem-solving/revise-chapter-map.md |
| 0601 | Index | All online pages | Start | **You have written algorithms in plain words | unit-2/006-ch06-getting-started-with-python/index.md |
| 0602 | Online | More on 6.1 | 6.1 | **Online for 6.1.** | unit-2/006-ch06-getting-started-with-python/more-6-1-meet-python.md |
| 0603 | Helps you understand | Python's limits | 6.1 | Think of a dish at a restaurant | unit-2/006-ch06-getting-started-with-python/helps-python-limits.md |
| 0604 | Step by step | Install Python | 6.2 | Download Python only from **python.org** | get-started/install-python.md |
| 0605 | Online | More on 6.2 | 6.2 | **Online for 6.2.** | unit-2/006-ch06-getting-started-with-python/more-6-2-your-python-workshop.md |
| 0606 | Explained | Where code runs | 6.2 | **Online, in the website | get-started/where-does-my-code-run.md |
| 0607 | Good practice | When things go wrong | 6.3 | **Spaces at the start of a line matter.** | get-started/when-things-go-wrong.md |
| 0608 | Good practice | AI: learn first | 6.2 | Learn on **IDLE** | unit-2/006-ch06-getting-started-with-python/good-practice-ai-assistants.md |
| 0609 | Online | More on 6.3 | 6.3 | **Online for 6.3.** | unit-2/006-ch06-getting-started-with-python/more-6-3-first-program-and-two-modes.md |
| 0610 | Explained | Error messages | 6.3 | **Reading an error message.** | unit-2/006-ch06-getting-started-with-python/explained-reading-an-error-message.md |
| 0611 | Helps you understand | Long statements | 6.3 | A statement normally ends where the line ends | unit-2/006-ch06-getting-started-with-python/helps-statements-over-several-lines.md |
| 0612 | Online | More on 6.4 | 6.4 | **Online for 6.4.** | unit-2/006-ch06-getting-started-with-python/more-6-4-character-set-and-tokens.md |
| 0613 | Online | More on 6.5 | 6.5 | **Online for 6.5.** | unit-2/006-ch06-getting-started-with-python/more-6-5-keywords-and-identifiers.md |
| 0614 | See it | Identifier checker | 6.5 | A name must obey two kinds of rule | unit-2/006-ch06-getting-started-with-python/see-it-identifier-checker.md |
| 0615 | Good practice | PEP 8 for Class XI | 6.5 | **Why follow these conventions?** | unit-2/006-ch06-getting-started-with-python/good-practice-pep8-and-peps.md |
| 0616 | Online | More on 6.6 | 6.6 | **Online for 6.6.** | unit-2/006-ch06-getting-started-with-python/more-6-6-literals-operators-punctuators.md |
| 0617 | Online | More on 6.7 | 6.7 | **Online for 6.7.** | unit-2/006-ch06-getting-started-with-python/more-6-7-variables-l-value-r-value.md |
| 0618 | Practice | Tricky assignments | 6.7 | **Python's shortcut: | unit-2/006-ch06-getting-started-with-python/practice-tricky-assignments-and-none.md |
| 0619 | Online | More on 6.8 | 6.8 | **Online for 6.8.** | unit-2/006-ch06-getting-started-with-python/more-6-8-comments.md |
| 0620 | Practice | Four Colab notebooks | Start | Each line of code has its own stripe | unit-2/006-ch06-getting-started-with-python/practice-colab-notebooks.md |
| 0621 | Revise | Cheat sheet, cards | Summary | **Revise online.** | unit-2/006-ch06-getting-started-with-python/revise-online.md |
| 0622 | Practice | About 320 questions | Questions with answers | These questions are for **learning** | unit-2/006-ch06-getting-started-with-python/questions/index.md |
| 0623 | Revise | Flashcards, glossary | Summary | **Flashcards and glossary.** | unit-2/006-ch06-getting-started-with-python/flashcards.md |
| 0624 | Compare | Python and Java | 6.7 | **Not every language works like this.** | unit-2/006-ch06-getting-started-with-python/compare-python-and-java.md |
| 0625 | Compare | Strong and weak | 6.7 | Static and dynamic answer one question | unit-2/006-ch06-getting-started-with-python/compare-strong-and-weak-typing.md |
| 0626 | Revise | Whole chapter map | Start | **The map of this chapter, online.** | unit-2/006-ch06-getting-started-with-python/revise-chapter-map.md |
| 0627 | Practice | Program flowcharts | Questions with answers | **Flowcharts of the programs.** | unit-2/006-ch06-getting-started-with-python/practice-flowcharts-of-the-programs.md |
| 0701 | Index | All online pages | Start | **In Chapter 6 you wrote your first statements | unit-2/007-ch07-data-types-input-output/index.md |
| 0702 | Revise | Whole chapter map | Start (out of print from Chapter 7 v17; page kept) | **The map of this chapter, online.** | unit-2/007-ch07-data-types-input-output/revise-chapter-map.md |
| 0703 | Helps you understand | Why 0.1 + 0.2 | 7.3 | A Python float has the same problem, in binary. | unit-2/007-ch07-data-types-input-output/helps-why-0-1-plus-0-2.md |
| 0704 | Sometimes asked | Big ints, floats | 7.3 | What does overflow mean? In C and Java | unit-2/007-ch07-data-types-input-output/sometimes-asked-big-ints-big-floats.md |
| 0705 | Sometimes asked | Complex numbers | 7.3 | The third kind of number has no place in the owner's table | unit-2/007-ch07-data-types-input-output/sometimes-asked-complex-numbers.md |
| 0706 | See it | Type detective | 7.9 | How does a program turn "16" into 16? | unit-2/007-ch07-data-types-input-output/see-it-type-detective.md |
| 0707 | Sometimes asked | More conversions | 7.9 | One last point. Sometimes Python converts by itself | unit-2/007-ch07-data-types-input-output/sometimes-asked-more-conversions.md |
| 0708 | Explained | Two names, one list | 7.6 | **Online: "Two names, one list".** | unit-2/007-ch07-data-types-input-output/explained-two-names-one-list.md |
| 0709 | Beyond syllabus | Sets | 7.5 | There is one more collection you may meet: the **set**. | unit-2/007-ch07-data-types-input-output/beyond-sets.md |
| 0710 | Compare | Types in Java | 7.4 (out of print from Chapter 7 v17: linked from the 7.4 page; page kept) | You may ask: could I give `true` a value, then? | unit-2/007-ch07-data-types-input-output/compare-types-in-java-and-javascript.md |
| 0711 | Practice | Ten more programs | 8.8 (was 7.10; moved 1 Dec 2026, not printed) | What does a complete program look like? | unit-2/008-ch08-operators-and-expressions/practice-ten-more-programs.md |
| 0712 | Practice | Colab notebook | Chapter 7, the whole chapter (not printed; stays with Chapter 7 on 1 Dec 2026) | (not printed: linked from the Chapter 7 index) | unit-2/007-ch07-data-types-input-output/practice-colab-notebook.md |
| 0713 | Practice | About 300 questions | Questions with answers | These questions are for **learning** | unit-2/007-ch07-data-types-input-output/questions/index.md |
| 0714 | Revise | Cheat sheet (A4) | Summary | **Revise online.** | unit-2/007-ch07-data-types-input-output/revise-cheat-sheet.md |
| 0715 | Revise | Flashcards, glossary | Glossary | **Flashcards and glossary.** | unit-2/007-ch07-data-types-input-output/flashcards.md |
| 0716 | Online | More on 7.3 | 7.3 | **Online for 7.3:** | unit-2/007-ch07-data-types-input-output/more-7-3-numbers.md |
| 0717 | Online | More on 7.5 | 7.5 | **Online for 7.5:** | unit-2/007-ch07-data-types-input-output/more-7-5-collections.md |
| 0718 | Online | More on 7.6 | 7.6 | **Online for 7.6: | unit-2/007-ch07-data-types-input-output/more-7-6-mutable.md |
| 0719 | Online | More on 7.9 | 7.9 | **Online for 7.9:** | unit-2/007-ch07-data-types-input-output/more-7-9-conversion.md |
| 0720 | Online | Programs, now 8.8 | 8.8 (was 7.10; printed only in Chapter 7 v15 check copies; Chapter 8 gets its own codes) | What does a complete program look like? | unit-2/008-ch08-operators-and-expressions/more-8-8-programs.md |
| 0721 | Practice | Practise, revise | End | **Practise and revise online.** | unit-2/007-ch07-data-types-input-output/practise-and-revise.md |
| 0722 | Online | More on 7.1 | 7.1 | **Online for 7.1.** | unit-2/007-ch07-data-types-input-output/more-7-1-functions.md |
| 0723 | Online | More on 7.2 | 7.2 | **Online for 7.2.** | unit-2/007-ch07-data-types-input-output/more-7-2-data-types.md |
| 0724 | Online | More on 7.4 | 7.4 | **Online for 7.4.** | unit-2/007-ch07-data-types-input-output/more-7-4-true-false-none.md |
| 0725 | Online | More on 7.7 | 7.7 | **Online for 7.7.** | unit-2/007-ch07-data-types-input-output/more-7-7-print.md |
| 0726 | Online | More on 7.8 | 7.8 | **Online for 7.8.** | unit-2/007-ch07-data-types-input-output/more-7-8-input.md |
| 0801 | Index | All online pages | Start | **In Chapter 7 you met the kinds of value | unit-2/008-ch08-operators-and-expressions/index.md |
| 0802 | Revise | Whole chapter map | Start (out of print from Chapter 8 v11; page kept) | **The map of this chapter, online.** | unit-2/008-ch08-operators-and-expressions/revise-chapter-map.md |
| 0803 | Online | More on 8.2 | 8.2 | **Online for 8.2:** | unit-2/008-ch08-operators-and-expressions/more-8-2-arithmetic.md |
| 0804 | Online | More on 8.3 | 8.3 | **Online for 8.3:** | unit-2/008-ch08-operators-and-expressions/more-8-3-relational.md |
| 0805 | Online | More on 8.4 | 8.4 | **Online for 8.4:** | unit-2/008-ch08-operators-and-expressions/more-8-4-logical.md |
| 0806 | Online | More on 8.6 | 8.6 | **Online for 8.6:** | unit-2/008-ch08-operators-and-expressions/more-8-6-identity.md |
| 0807 | See it | Expression stepper | 8.7 | BODMAS is not new to you. | unit-2/008-ch08-operators-and-expressions/see-it-expression-stepper.md |
| 0808 | Online | More on 8.7 | 8.7 | **Online for 8.7:** | unit-2/008-ch08-operators-and-expressions/more-8-7-precedence.md |
| 0809 | Online | More on 8.8 | 8.8 | **Online for 8.8.** | unit-2/008-ch08-operators-and-expressions/more-8-8-programs.md |
| 0810 | Practice | Practise, revise | End | **Practise and revise online.** | unit-2/008-ch08-operators-and-expressions/practise-and-revise.md |
| 0811 | Online | More on 8.1 | 8.1 | **Online for 8.1.** | unit-2/008-ch08-operators-and-expressions/more-8-1-operators.md |
| 0812 | Online | More on 8.5 | 8.5 | **Online for 8.5.** | unit-2/008-ch08-operators-and-expressions/more-8-5-augmented.md |
| 0901 | Index | All online pages | Start | **Until now, every program you wrote | unit-2/009-ch09-conditional-statements/index.md |
| 0902 | Revise | Whole chapter map | End (out of print from Chapter 9 v9; page kept) | **The map of this chapter, online.** | unit-2/009-ch09-conditional-statements/revise-chapter-map.md |
| 0903 | Online | More on 9.2 | 9.2 | **Online for 9.2.** | unit-2/009-ch09-conditional-statements/more-9-2-blocks.md |
| 0904 | Online | More on 9.4 | 9.4 | **Online for 9.4.** | unit-2/009-ch09-conditional-statements/more-9-4-if-else.md |
| 0905 | Online | More on 9.5 | 9.5 | **Online for 9.5.** | unit-2/009-ch09-conditional-statements/more-9-5-elif.md |
| 0906 | Online | More on 9.6 | 9.6 | **Online for 9.6.** | unit-2/009-ch09-conditional-statements/more-9-6-nested.md |
| 0907 | Online | More on 9.7 | 9.7 | **Online for 9.7.** | unit-2/009-ch09-conditional-statements/more-9-7-conditions.md |
| 0908 | Online | More on 9.8 | 9.8 | **Online for 9.8.** | unit-2/009-ch09-conditional-statements/more-9-8-programs.md |
| 0909 | See it | Which branch runs? | 9.5 | **The `else` catches everything.** | unit-2/009-ch09-conditional-statements/see-it-which-branch-runs.md |
| 0910 | Practice | Question flowcharts | Questions | **Flowcharts of the programs, online.** | unit-2/009-ch09-conditional-statements/practice-flowcharts-of-the-programs.md |
| 0911 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/009-ch09-conditional-statements/practise-and-revise.md |
| 0912 | Online | More on 9.1 | 9.1 | **Online for 9.1.** | unit-2/009-ch09-conditional-statements/more-9-1-flow.md |
| 0913 | Online | More on 9.3 | 9.3 | **Online for 9.3.** | unit-2/009-ch09-conditional-statements/more-9-3-if.md |
| 1001 | Index | All online pages | Start | **Chapter 9 taught a program to choose. | unit-2/010-ch10-loops/index.md |
| 1002 | Revise | Whole chapter map | End (out of print from Chapter 10 v6; page kept) | **The map of this chapter, online.** | unit-2/010-ch10-loops/revise-chapter-map.md |
| 1003 | Online | More on 10.3 | 10.3 | **Online for 10.3.** | unit-2/010-ch10-loops/more-10-3-counting.md |
| 1004 | Online | More on 10.4 | 10.4 | **Online for 10.4.** | unit-2/010-ch10-loops/more-10-4-range.md |
| 1005 | Online | More on 10.5 | 10.5 | **Online for 10.5.** | unit-2/010-ch10-loops/more-10-5-for.md |
| 1006 | Online | More on 10.6 | 10.6 | **Online for 10.6.** | unit-2/010-ch10-loops/more-10-6-rewrite.md |
| 1007 | Online | More on 10.7 | 10.7 | **Online for 10.7.** | unit-2/010-ch10-loops/more-10-7-break-continue.md |
| 1008 | Online | More on 10.8 | 10.8 | **Online for 10.8.** | unit-2/010-ch10-loops/more-10-8-patterns.md |
| 1009 | Online | More on 10.9 | 10.9 | **Online for 10.9.** | unit-2/010-ch10-loops/more-10-9-programs.md |
| 1010 | See it | Watch the loop | 10.2 | The test comes **before** every iteration | unit-2/010-ch10-loops/see-it-watch-the-loop.md |
| 1011 | Practice | Program flowcharts | Questions | **Flowcharts of the programs, online.** | unit-2/010-ch10-loops/practice-flowcharts-of-the-programs.md |
| 1012 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/010-ch10-loops/practise-and-revise.md |
| 1013 | Online | More on 10.1 | 10.1 | **Online for 10.1.** | unit-2/010-ch10-loops/more-10-1-why-loops.md |
| 1014 | Online | More on 10.2 | 10.2 | **Online for 10.2.** | unit-2/010-ch10-loops/more-10-2-while.md |
| 1101 | Index | All online pages | Start | **Every programmer makes mistakes; | unit-2/011-ch11-errors-and-debugging/index.md |
| 1102 | Revise | Whole chapter map | End (out of print from Chapter 11 v6; page kept) | **The map of this chapter, online.** | unit-2/011-ch11-errors-and-debugging/revise-chapter-map.md |
| 1103 | Online | More on 11.2 | 11.2 | **Online for 11.2.** | unit-2/011-ch11-errors-and-debugging/more-11-2-syntax.md |
| 1104 | Online | More on 11.3 | 11.3 | **Online for 11.3.** | unit-2/011-ch11-errors-and-debugging/more-11-3-run-time.md |
| 1105 | Online | More on 11.4 | 11.4 | **Online for 11.4.** | unit-2/011-ch11-errors-and-debugging/more-11-4-logical.md |
| 1106 | Online | More on 11.6 | 11.6 | **Online for 11.6.** | unit-2/011-ch11-errors-and-debugging/more-11-6-reading-errors.md |
| 1107 | Online | More on 11.7 | 11.7 | **Online for 11.7.** | unit-2/011-ch11-errors-and-debugging/more-11-7-debugging.md |
| 1108 | Online | More on 11.8 | 11.8 | **Online for 11.8.** | unit-2/011-ch11-errors-and-debugging/more-11-8-correcting-code.md |
| 1109 | See it | Which kind of error? | 11.5 | **Identify the kind.** | unit-2/011-ch11-errors-and-debugging/see-it-which-kind-of-error.md |
| 1110 | Practice | Program flowcharts | Questions | **Flowcharts of the programs, online.** | unit-2/011-ch11-errors-and-debugging/practice-flowcharts-of-the-programs.md |
| 1111 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/011-ch11-errors-and-debugging/practise-and-revise.md |
| 1112 | Online | More on 11.1 | 11.1 | **Online for 11.1.** | unit-2/011-ch11-errors-and-debugging/more-11-1-errors-and-debugging.md |
| 1113 | Online | More on 11.5 | 11.5 | **Online for 11.5.** | unit-2/011-ch11-errors-and-debugging/more-11-5-three-kinds.md |
| 1201 | Index | All online pages | Start | **Almost everything a person types | unit-2/012-ch12-strings/index.md |
| 1202 | Online | More on 12.1 | 12.1 | **Online for 12.1.** | unit-2/012-ch12-strings/more-12-1-strings.md |
| 1203 | Online | More on 12.2 | 12.2 | **Online for 12.2.** | unit-2/012-ch12-strings/more-12-2-indexing.md |
| 1204 | Online | More on 12.3 | 12.3 | **Online for 12.3.** | unit-2/012-ch12-strings/more-12-3-immutable.md |
| 1205 | Online | More on 12.4 | 12.4 | **Online for 12.4.** | unit-2/012-ch12-strings/more-12-4-escape-sequences.md |
| 1206 | Online | More on 12.5 | 12.5 | **Online for 12.5.** | unit-2/012-ch12-strings/more-12-5-operations.md |
| 1207 | Online | More on 12.6 | 12.6 | **Online for 12.6.** | unit-2/012-ch12-strings/more-12-6-slicing.md |
| 1208 | Online | More on 12.7 | 12.7 | **Online for 12.7.** | unit-2/012-ch12-strings/more-12-7-traversing.md |
| 1209 | Online | More on 12.8 | 12.8 | **Online for 12.8.** | unit-2/012-ch12-strings/more-12-8-methods.md |
| 1210 | Online | More on 12.9 | 12.9 | **Online for 12.9.** | unit-2/012-ch12-strings/more-12-9-programs.md |
| 1211 | Practice | Program flowcharts | Questions | **Flowcharts of the programs, online.** | unit-2/012-ch12-strings/practice-flowcharts-of-the-programs.md |
| 1212 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/012-ch12-strings/practise-and-revise.md |
| 1301 | Index | All online pages | Start | **A program often has to keep many values together.** | unit-2/013-ch13-lists/index.md |
| 1302 | Online | More on 13.1 | 13.1 | **Online for 13.1.** | unit-2/013-ch13-lists/more-13-1-lists.md |
| 1303 | Online | More on 13.2 | 13.2 | **Online for 13.2.** | unit-2/013-ch13-lists/more-13-2-positions-and-slices.md |
| 1304 | Online | More on 13.3 | 13.3 | **Online for 13.3.** | unit-2/013-ch13-lists/more-13-3-changing-a-list.md |
| 1305 | Online | More on 13.4 | 13.4 | **Online for 13.4.** | unit-2/013-ch13-lists/more-13-4-names-and-copies.md |
| 1306 | Online | More on 13.5 | 13.5 | **Online for 13.5.** | unit-2/013-ch13-lists/more-13-5-operations.md |
| 1307 | Online | More on 13.6 | 13.6 | **Online for 13.6.** | unit-2/013-ch13-lists/more-13-6-traversing.md |
| 1308 | Online | More on 13.7 | 13.7 | **Online for 13.7.** | unit-2/013-ch13-lists/more-13-7-functions-and-methods.md |
| 1309 | Online | More on 13.8 | 13.8 | **Online for 13.8.** | unit-2/013-ch13-lists/more-13-8-nested-lists.md |
| 1310 | Online | More on 13.9 | 13.9 | **Online for 13.9.** | unit-2/013-ch13-lists/more-13-9-string-to-list.md |
| 1311 | Online | More on 13.10 | 13.10 | **Online for 13.10.** | unit-2/013-ch13-lists/more-13-10-programs.md |
| 1312 | Practice | Program flowcharts | Questions | **Flowcharts of the programs, online.** | unit-2/013-ch13-lists/practice-flowcharts-of-the-programs.md |
| 1313 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/013-ch13-lists/practise-and-revise.md |
| 1401 | Index | All online pages | Start | **Some values belong together and must not change.** | unit-2/014-ch14-tuples/index.md |
| 1402 | Online | More on 14.1 | 14.1 | **Online for 14.1.** | unit-2/014-ch14-tuples/more-14-1-tuples.md |
| 1403 | Online | More on 14.2 | 14.2 | **Online for 14.2.** | unit-2/014-ch14-tuples/more-14-2-creating.md |
| 1404 | Online | More on 14.3 | 14.3 | **Online for 14.3.** | unit-2/014-ch14-tuples/more-14-3-positions-and-operations.md |
| 1405 | Online | More on 14.4 | 14.4 | **Online for 14.4.** | unit-2/014-ch14-tuples/more-14-4-a-tuple-cannot-change.md |
| 1406 | Online | More on 14.5 | 14.5 | **Online for 14.5.** | unit-2/014-ch14-tuples/more-14-5-functions-and-methods.md |
| 1407 | Online | More on 14.6 | 14.6 | **Online for 14.6.** | unit-2/014-ch14-tuples/more-14-6-tuple-assignment.md |
| 1408 | Online | More on 14.7 | 14.7 | **Online for 14.7.** | unit-2/014-ch14-tuples/more-14-7-nested-tuples.md |
| 1409 | Online | More on 14.8 | 14.8 | **Online for 14.8.** | unit-2/014-ch14-tuples/more-14-8-partition.md |
| 1410 | Online | More on 14.9 | 14.9 | **Online for 14.9.** | unit-2/014-ch14-tuples/more-14-9-programs.md |
| 1411 | Online | More on 14.10 | 14.10 | **Online for 14.10.** | unit-2/014-ch14-tuples/more-14-10-list-or-tuple.md |
| 1412 | Practice | Program flowcharts | Questions | **Flowcharts of the programs, online.** | unit-2/014-ch14-tuples/practice-flowcharts-of-the-programs.md |
| 1413 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/014-ch14-tuples/practise-and-revise.md |
| 1501 | Index | All online pages | Start | **Some values are found by a name, not by a position.** | unit-2/015-ch15-dictionaries/index.md |
| 1502 | Online | More on 15.1 | 15.1 | **Online for 15.1.** | unit-2/015-ch15-dictionaries/more-15-1-why-a-dictionary.md |
| 1503 | Online | More on 15.2 | 15.2 | **Online for 15.2.** | unit-2/015-ch15-dictionaries/more-15-2-creating.md |
| 1504 | Online | More on 15.3 | 15.3 | **Online for 15.3.** | unit-2/015-ch15-dictionaries/more-15-3-reading.md |
| 1505 | Online | More on 15.4 | 15.4 | **Online for 15.4.** | unit-2/015-ch15-dictionaries/more-15-4-changing.md |
| 1506 | Online | More on 15.5 | 15.5 | **Online for 15.5.** | unit-2/015-ch15-dictionaries/more-15-5-traversing.md |
| 1507 | Online | More on 15.6 | 15.6 | **Online for 15.6.** | unit-2/015-ch15-dictionaries/more-15-6-functions.md |
| 1508 | Online | More on 15.7 | 15.7 | **Online for 15.7.** | unit-2/015-ch15-dictionaries/more-15-7-copying.md |
| 1509 | Online | More on 15.8 | 15.8 | **Online for 15.8.** | unit-2/015-ch15-dictionaries/more-15-8-records.md |
| 1510 | Online | More on 15.9 | 15.9 | **Online for 15.9.** | unit-2/015-ch15-dictionaries/more-15-9-programs.md |
| 1511 | Online | More on 15.10 | 15.10 | **Online for 15.10.** | unit-2/015-ch15-dictionaries/more-15-10-dictionary-or-list.md |
| 1512 | Practice | Program flowcharts | Questions | These questions are for **learning** | unit-2/015-ch15-dictionaries/practice-flowcharts-of-the-programs.md |
| 1513 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/015-ch15-dictionaries/practise-and-revise.md |
| 1601 | Index | All online pages | Start | **Python comes with thousands of ready-made functions | unit-2/016-ch16-python-modules/index.md |
| 1602 | Online | More on 16.1 | 16.1 | **Online for 16.1.** | unit-2/016-ch16-python-modules/more-16-1-why-modules.md |
| 1603 | Online | More on 16.2 | 16.2 | **Online for 16.2.** | unit-2/016-ch16-python-modules/more-16-2-importing.md |
| 1604 | Online | More on 16.3 | 16.3 | **Online for 16.3.** | unit-2/016-ch16-python-modules/more-16-3-your-own-module.md |
| 1605 | Online | More on 16.4 | 16.4 | **Online for 16.4.** | unit-2/016-ch16-python-modules/more-16-4-math.md |
| 1606 | Online | More on 16.5 | 16.5 | **Online for 16.5.** | unit-2/016-ch16-python-modules/more-16-5-random.md |
| 1607 | Online | More on 16.6 | 16.6 | **Online for 16.6.** | unit-2/016-ch16-python-modules/more-16-6-possible-outputs.md |
| 1608 | Online | More on 16.7 | 16.7 | **Online for 16.7.** | unit-2/016-ch16-python-modules/more-16-7-statistics.md |
| 1609 | Practice | Program flowcharts | Questions | These questions are for **learning** | unit-2/016-ch16-python-modules/practice-flowcharts-of-the-programs.md |
| 1610 | Practice | Practise, revise | End | **Practise and revise online:** | unit-2/016-ch16-python-modules/practise-and-revise.md |
| 1701 | Index | All online pages | Start | **Everything you do online leaves a mark | unit-3/017-ch17-digital-footprints-and-netiquette/index.md |
| 1702 | Online | More on 17.1 | 17.1 | **Online for 17.1.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-1-your-footprint.md |
| 1703 | Online | More on 17.2 | 17.2 | **Online for 17.2.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-2-active-and-passive.md |
| 1704 | Online | More on 17.3 | 17.3 | **Online for 17.3.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-3-why-it-matters.md |
| 1705 | Online | More on 17.4 | 17.4 | **Online for 17.4.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-4-netizen.md |
| 1706 | Online | More on 17.5 | 17.5 | **Online for 17.5.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-5-net-etiquettes.md |
| 1707 | Online | More on 17.6 | 17.6 | **Online for 17.6.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-6-communication.md |
| 1708 | Online | More on 17.7 | 17.7 | **Online for 17.7.** | unit-3/017-ch17-digital-footprints-and-netiquette/more-17-7-social-media.md |
| 1709 | Practice | Questions by type | Questions | These questions are for **learning** | unit-3/017-ch17-digital-footprints-and-netiquette/questions/index.md |
| 1710 | Practice | Practise, revise | End | **Revise online:** | unit-3/017-ch17-digital-footprints-and-netiquette/practise-and-revise.md |
| 1801 | Index | All online pages | Start | The grey line under every question | unit-3/018-ch18-intellectual-property-and-open-source/index.md |
| 1802 | Online | More on 18.1 | 18.1 | **Online for 18.1.** | unit-3/018-ch18-intellectual-property-and-open-source/more-18-1-data-and-ipr.md |
| 1803 | Online | More on 18.2 | 18.2 | **Online for 18.2.** | unit-3/018-ch18-intellectual-property-and-open-source/more-18-2-copyright.md |
| 1804 | Online | More on 18.3 | 18.3 | **Online for 18.3.** | unit-3/018-ch18-intellectual-property-and-open-source/more-18-3-patent-and-trademark.md |
| 1805 | Online | More on 18.4 | 18.4 | **Online for 18.4.** | unit-3/018-ch18-intellectual-property-and-open-source/more-18-4-violations.md |
| 1806 | Online | More on 18.5 | 18.5 | **Online for 18.5.** | unit-3/018-ch18-intellectual-property-and-open-source/more-18-5-the-cake-and-its-recipe.md |
| 1807 | Online | More on 18.6 | 18.6 | **Online for 18.6.** | unit-3/018-ch18-intellectual-property-and-open-source/more-18-6-licences.md |
| 1808 | Practice | Questions by type | Questions | These questions are for **learning** | unit-3/018-ch18-intellectual-property-and-open-source/questions/index.md |
| 1809 | Practice | Practise, revise | End | **Revise online:** | unit-3/018-ch18-intellectual-property-and-open-source/practise-and-revise.md |
| 1901 | Index | All online pages | Start | The grey line under every question | unit-3/019-ch19-cyber-crime-safety-and-it-act/index.md |
| 1902 | Online | More on 19.1 | 19.1 | **Online for 19.1.** | unit-3/019-ch19-cyber-crime-safety-and-it-act/more-19-1-hacking-and-eavesdropping.md |
| 1903 | Online | More on 19.2 | 19.2 | **Online for 19.2.** | unit-3/019-ch19-cyber-crime-safety-and-it-act/more-19-2-malware.md |
| 1904 | Online | More on 19.3 | 19.3 | **Online for 19.3.** | unit-3/019-ch19-cyber-crime-safety-and-it-act/more-19-3-phishing-and-ransomware.md |
| 1905 | Online | More on 19.4 | 19.4 | **Online for 19.4.** | unit-3/019-ch19-cyber-crime-safety-and-it-act/more-19-4-trolls-and-bullying.md |
| 1906 | Online | More on 19.5 | 19.5 | **Online for 19.5.** | unit-3/019-ch19-cyber-crime-safety-and-it-act/more-19-5-safe-browsing.md |
| 1907 | Online | More on 19.6 | 19.6 | **Online for 19.6.** | unit-3/019-ch19-cyber-crime-safety-and-it-act/more-19-6-it-act-and-reporting.md |
| 1908 | Practice | Questions by type | Questions | **Answer.** A virus can delete | unit-3/019-ch19-cyber-crime-safety-and-it-act/questions/index.md |
| 1909 | Practice | Practise, revise | End | **Answer.** (a) **Hacking** | unit-3/019-ch19-cyber-crime-safety-and-it-act/practise-and-revise.md |
| 2001 | Index | All online pages | Start | The grey line under every question | unit-3/020-ch20-e-waste-technology-and-society/index.md |
| 2002 | Online | More on 20.1 | 20.1 | **Online for 20.1.** | unit-3/020-ch20-e-waste-technology-and-society/more-20-1-e-waste-and-harm.md |
| 2003 | Online | More on 20.2 | 20.2 | **Online for 20.2.** | unit-3/020-ch20-e-waste-technology-and-society/more-20-2-proper-disposal.md |
| 2004 | Online | More on 20.3 | 20.3 | **Online for 20.3.** | unit-3/020-ch20-e-waste-technology-and-society/more-20-3-gender-issues.md |
| 2005 | Online | More on 20.4 | 20.4 | **Online for 20.4.** | unit-3/020-ch20-e-waste-technology-and-society/more-20-4-disability-issues.md |
| 2006 | Online | More on 20.5 | 20.5 | **Online for 20.5.** | unit-3/020-ch20-e-waste-technology-and-society/more-20-5-health-and-ergonomics.md |
| 2007 | Practice | Questions by type | Questions | All are 1 mark each | unit-3/020-ch20-e-waste-technology-and-society/questions/index.md |
| 2008 | Practice | Practise, revise | End | **Revise online:** | unit-3/020-ch20-e-waste-technology-and-society/practise-and-revise.md |
| 2101 | Online | More on 21.1 | 21.1 | **Online for 21.1.** | practical/021-practical-file/workbook/index.md |
| 2102 | Online | More on 21.5 | 21.5 | **Online for 21.5.** | practical/021-practical-file/file-template.md |
| 2103 | Online | More on 21.6 | 21.6 | **Online for 21.6.** | practical/021-practical-file/workbook/index.md |
| 2201 | Online | More on 22.2 | 22.2 | **Online for 22.2.** | practical/022-project-guide/index.md |
| 2301 | Online | More on Chapter 23 | Chapter 23 | **Online for Chapter 23.** | practical/023-viva-question-bank/index.md |
| 2401 | Answers | Paper 1 answers | App C | **Online · Answers.** | model-papers/paper-1-answers.md |

**Retired IDs** (never printed; never reuse them): 0307 (memory palace of Chapter 3; removed 26 Nov 2026, when memory palaces were put on hold for the whole book).
