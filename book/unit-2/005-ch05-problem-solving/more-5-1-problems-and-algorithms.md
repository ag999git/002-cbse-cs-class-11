# Online for 5.1: problems and algorithms around you

*Chapter 5 · section 5.1. The book explains what a problem, an algorithm and a program are, defines problem solving, lists five algorithms you use every day and explains garbage in, garbage out. This page writes each of those five algorithms out as its input, its steps and its output, and works out more cases of garbage in, garbage out.*

*Explained.* **Every app you use is an algorithm with an input, exact steps and an output.** The book names five; here each is written out. The steps are simplified, but each one is exact: a computer could follow it without guessing.

| Algorithm | Input | The exact steps (simplified) | Output | Building blocks |
|---|---|---|---|---|
| UPI payment | Your PIN, the amount, the person to be paid | 1 check the PIN; 2 if it is wrong, refuse; 3 check the balance; 4 if it is too small, refuse; 5 take the amount from your account; 6 add it to the other account | "Paid" or "Payment failed"; the money moved | sequence, selection |
| A maps app | Where you are, where you want to go, the roads and the traffic now | 1 list the roads that join the two places; 2 work out the time for each route; 3 keep the fastest; 4 show it; 5 as you move, check whether you are still on it, and work it out again if not | The route on the map, the time to reach | sequence, repetition, selection |
| Railway booking | The train, the date, the class, the number of passengers | 1 look for a free berth in that class; 2 if there is one, allot it and take the fare; 3 if not, put the passenger on the waiting list; 4 repeat for each passenger | A ticket with the berth, or a waiting-list number | repetition, selection |
| A search engine | The words you type | 1 find the pages that contain the words; 2 give each page a score: a page that many good pages link to scores higher; 3 sort the pages by score; 4 show the best first | A list of pages, the best first | sequence, repetition |
| Board results | The marks of every student in every subject | 1 for each student, add the marks; 2 work out the percentage; 3 decide pass or fail and the division; 4 repeat for the next student; lakhs of students in a few hours | The result of every student | repetition, selection |

*Reading the table:* the last column names the building blocks of section 5.4: a **sequence** of steps, a **selection** (a choice: "if it is wrong, refuse") and a **repetition** (a loop: "repeat for each passenger"). The search engine does not read your mind: it scores pages by the links other pages make to them.

## More garbage in, garbage out

*Explained.* In each case the algorithm is right; only the input is wrong, so the output is wrong too.

| What went wrong | The right output | The output with the wrong input | Worked out with |
|---|---|---|---|
| A teacher types 39 instead of 93 in one of five subjects | 85.6 per cent | 74.8 per cent | the average of 93, 88, 76, 81 and 90 |
| A meter reader types 2000 units instead of 200 | ₹1,575 | ₹37,075 | the water bill of question Q33 |
| A user types the year of birth as 2010 instead of 2001 | Adult (age 25 in 2026) | Teenager (age 16 in 2026) | the age classes of question Q26 |

**What protects against garbage in?** Checks on the input, written into the algorithm: "the marks must be from 0 to 100", "this month's reading cannot be ten times last month's", "ask the user to confirm the year". Question Q27 of the book improves exactly such a check.

**For the exam,** what is printed in section 5.1 is enough: the meaning of problem solving, input, output, algorithm and program, and GIGO.

**In one line:** **problem solving** means identifying a problem, developing an algorithm for it and implementing it as a program; a correct program still gives a wrong output for a wrong input (**garbage in, garbage out**).
