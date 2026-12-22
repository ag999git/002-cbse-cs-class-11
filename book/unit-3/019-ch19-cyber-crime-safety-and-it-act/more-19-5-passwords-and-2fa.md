# Online for 19.5: passwords and two-factor authentication

*Chapter 19 · section 19.5. The book builds a strong password in four steps (long, not about you, different for every account, and changed from time to time), adds the swaps box, and explains know, have, are. This page adds a sentence as a password, why swaps alone fail, NCERT's Activity 11.3, and the three factors on your own phone*

| Online page | What you will find |
|---|---|
| [How strong is this password?](see-it-how-strong-is-this-password.md) | Type one and see how many guesses it would take; nothing you type leaves your browser |

## Long first, then make it yours

A cracking program does not guess like a person: it tries **millions of passwords a second**, starting with the most common ones, every word of a dictionary, names, years, and the common swaps. What defeats it is **length**: every extra character multiplies the number of guesses.

| Password made of small letters only | Number of possible passwords |
|---|---|
| 8 letters | 26<sup>8</sup> = 208,827,064,576 |
| 16 letters | 26<sup>16</sup> = 43,608,742,899,428,874,059,776 |

Doubling the length did not double the guesses: it multiplied them by 208,827,064,576.

## A sentence as a password

A sentence you will not forget makes a long password: take the first letters, keep the numbers, add the symbols you like.

| Sentence | Password |
|---|---|
| "My bus 14 leaves at 7:10 every day" | `MyBu$14l@7:10ed` |
| "Three mangoes and a kite on Sunday!" | `3M&aKoSun!` is too short: keep more words, `3Mangoes&aKiteOnSun!` |

(Both are made up for this page; never use a password printed anywhere.)

## Why swaps alone fail

Swapping `a` for `@` or `o` for `0` turns `Password` into `P@ssw0rd`, which looks strong. But cracking programs know these swaps: for every dictionary word they also try it with the common swaps. So `P@ssw0rd` falls almost at once. The swaps help **on top of length**, never instead of it: `M3tro7!Mang0!Che$$` is strong because it is long and unrelated, and the swaps add a little more.

## Remembering many passwords

A different password for every important account is hard to remember. A **password manager** is a program that stores them all, scrambled, behind one long master password, and fills them in for you. Choose one carefully, guard the master password, and turn on two-factor authentication for it.

!!! example "Try it: make a weak password stronger (NCERT Activity 11.3)"

    Start from the weak password `tecnnology`, one word with a spelling slip. Make it stronger in steps, and say what each step improves:

    1. `tecnnology` is one dictionary-like word, 10 small letters.
    2. Add two unrelated words: `tecnnologyMangoBus`.
    3. Add a number and symbols in the middle: `tecnnology7!Mango!Bus`.
    4. Add your own swaps: `t3cnnology7!Mang0!Bu$`.

    Then type each one into **How strong is this password?** and compare the guesses.

## Know, have, are: on the exam hall and on your phone

![Know, have, are: two factors must be of two different kinds (Figure 19.7)](../../assets/images/ch19/c19-col-factors.png){ width="560" }

| Factor | At the board-exam hall | On your own phone |
|---|---|---|
| Something you **know** | The roll number you write | The PIN or pattern that unlocks it |
| Something you **have** | The admit card you carry | The phone itself, which receives the OTP |
| Something you **are** | Your face, checked against the admit card's photo | Your fingerprint or face unlock |

Two-factor authentication needs **two different rows**. A password and a PIN are both "know": still one factor.

## Confidentiality and encryption, a step further

Encryption scrambles data with a **key**. Two kinds are used together: in **symmetric** encryption the same key scrambles and unscrambles (fast, but both sides must already share the key); in **asymmetric** encryption there is a **key pair**, a public key that anyone may use to scramble a message for you and a private key that only you have to unscramble it. HTTPS uses the key pair to agree safely on a shared key, then the shared key for the rest of the visit. The digital signature of section 19.6 uses the same key pair the other way round. The Try-it page shows a very simple cipher in Python, and why real encryption is far stronger.

## Check yourself

**1.** Why is `Rahul2008!` weaker than `tile river cup 9 lamp`, though the first has a capital, a number and a symbol?

??? success "The answer (try first)"

    It is a name and a year, the first things a cracking program tries, and it is short. The second is longer and made of unrelated words, so far more guesses are needed.

**2.** A site asks for your password and then your date of birth. Is this two-factor authentication?

??? success "The answer (try first)"

    No: both are things you know, so it is one factor. Two-factor authentication needs two different kinds, such as a password and an OTP sent to your phone.


---

*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official text of the Information Technology Act, 2000 (India Code) on 7 December 2026; this page explains the law for a student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*
