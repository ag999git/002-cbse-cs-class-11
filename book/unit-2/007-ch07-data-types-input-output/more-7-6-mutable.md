# Online for 7.6: mutable and immutable types

*Chapter 7 · section 7.6. More on what "change" means in Python.*

| Online page | What you will find |
|---|---|
| [Two names, one list](explained-two-names-one-list.md) | Two names on one list, step by step with id(), and five predict-the-output questions |

## Other languages

Is Python alone in making strings immutable? No: Java, JavaScript and C# make strings immutable too, for the same reason: text that many parts of a program share should not change under their feet. C++ chose the other way: its strings can be changed in place. So immutability is a design choice, and Python made it for numbers, strings and tuples.
