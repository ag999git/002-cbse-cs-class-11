# Try it: encrypt a message in Python

*Chapter 19 · Try it, section 19.5. The book explains encryption in words: data scrambled with a key. Here is the oldest kind of cipher, written in Python with ord() and chr() from Chapter 12, its flowchart, and why real encryption is far stronger*

Some sample papers ask for a short Python program that encrypts a string. This is one such program, written with only what Chapters 6 to 12 teach.

## The shift cipher

Each letter moves **k** places along the alphabet: with k = 3, A becomes D, B becomes E, and so on; after Z the count starts again at A, so X becomes A. The key **k** is the secret the two sides share. The comments give the number of each box of the flowchart below.

```python
message = "MEET AT NOON"      # box 2: the message
k = 3                             # box 2: the key: how far each letter moves
secret = ""
for ch in message:                # box 3: another character?
    if ch.isalpha():              # box 4: is it a letter?
        n = ord(ch) - ord("A")    # box 5: its place in the alphabet, 0 to 25
        n = (n + k) % 26          # box 6: move k places; after Z, start again at A
        secret = secret + chr(n + ord("A"))   # box 7: add the new letter
    else:
        secret = secret + ch      # box 8: keep a space as it is
print(secret)                     # box 9: print the secret message
```

```output
PHHW DW QRRQ
```

![The shift cipher's flowchart, boxes numbered as in the program's comments](../../assets/images/ch19/c19-col-cipher-flow.png){ width="560" }

**How line by line.** `ord(ch) - ord("A")` turns a capital letter into its place: A is 0, Z is 25. `(n + k) % 26` moves it k places, and `% 26` (Chapter 8) brings 26 back to 0, so the count goes round after Z. `chr(n + ord("A"))` turns the place back into a letter. A space is not a letter, so it is copied as it is.

## Decrypting: the same program, the key reversed

With k = -3 every letter moves back three places, and the secret turns back into the message (Python's `%` gives a result from 0 to 25 even for a negative number):

```python
message = "PHHW DW QRRQ"      # box 2: the message
k = -3                            # box 2: the key: how far each letter moves
secret = ""
for ch in message:                # box 3: another character?
    if ch.isalpha():              # box 4: is it a letter?
        n = ord(ch) - ord("A")    # box 5: its place in the alphabet, 0 to 25
        n = (n + k) % 26          # box 6: move k places; after Z, start again at A
        secret = secret + chr(n + ord("A"))   # box 7: add the new letter
    else:
        secret = secret + ch      # box 8: keep a space as it is
print(secret)                     # box 9: print the secret message
```

```output
MEET AT NOON
```

## Why this cipher is weak

There are only **25 useful keys**, so a program can simply try them all and a person picks the line that makes sense:

```python
secret = "PHHW DW QRRQ"
for k in range(1, 26):            # try every key
    plain = ""
    for ch in secret:
        if ch.isalpha():
            plain = plain + chr((ord(ch) - ord("A") - k) % 26 + ord("A"))
        else:
            plain = plain + ch
    print(k, plain)
```

The first lines it prints:

```output
1 OGGV CV PQQP
2 NFFU BU OPPO
3 MEET AT NOON
4 LDDS ZS MNNM
```

Key 3 gives the message. Trying every key like this is called a **brute-force attack**.

## Why real encryption is far stronger

The encryption your phone uses for HTTPS has a key of 128 bits or more. The number of possible 128-bit keys is 2<sup>128</sup> = 340,282,366,920,938,463,463,374,607,431,768,211,456, a number of 39 digits. Even a computer that tried a million million keys every second would need far longer than the age of the universe to try them all. And the scrambling is not a simple shift of letters: every bit of the result depends on every bit of the key and of the message, so no pattern of the message shows through.

**Open in Colab:** the three programs of this page, ready to run and change: [ch19-shift-cipher.ipynb](https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/ch19-shift-cipher.ipynb). Outputs on this page were made by running each program with Python 3.12.7.

## Check yourself

**1.** What does the program print for the message `ZOO` with k = 2?

??? success "The answer (try first)"

    `BQQ`: Z moves to A then B (it goes round after Z), and each O moves to Q.


---

*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official text of the Information Technology Act, 2000 (India Code) on 7 December 2026; this page explains the law for a student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*
