# Online for 7.1: functions

*Chapter 7 · section 7.1. Two parts: where functions come from, and a voice assistant compared with a function call.*

## Explained: Where functions come from

![The three kinds of function, and where the book teaches each](../../assets/images/ch07/c07-fig-kinds-functions.png){ width="640" }

## A voice assistant and a function call

You use the same idea every day when you ask a voice assistant for something. Say to the voice assistant on your phone: "Convert 100 dollars to rupees". You name the job (convert), you give what it needs (100 dollars), and an answer **comes back**: the amount in rupees. You can even use that answer in your next request: "Now split that among 4 friends." The second request uses the answer of the first, without you writing the number down. Where does the comparison stop? An assistant may misunderstand you, and may answer differently another day. A function always does exactly the same job: the same argument gives the same return value every time.

**Table.** A voice assistant and a function call

| Asking the assistant | Calling a function |
|---|---|
| The job you name: "convert" | The function's name: `round` |
| What you give it: 100 dollars | The argument, inside the brackets: `7.65` |
| The answer that comes back | The return value: `8` |
| Using the answer in the next request | The return value takes the place of the call: `print(round(7.65))` prints 8 |
| A ready-made assistant you only ask | A built-in function: you call it; you do not write it |
| Some requests give no answer back ("set an alarm") | Some functions have no answer to give back, such as `print()` (section 7.7) |
