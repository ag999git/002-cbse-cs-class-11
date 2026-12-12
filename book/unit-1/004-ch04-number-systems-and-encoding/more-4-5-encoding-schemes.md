# Online for 4.5: encoding schemes: ASCII, ISCII and Unicode

*Chapter 4 · section 4.5. The book explains ASCII, ISCII, Unicode, code points, UTF-8 and UTF-32. This page links the letters-to-bytes page, the whole ASCII table, extended ASCII and garbled text, how UTF-8 packs its bits, other codes and, beyond the syllabus but in the NCERT textbook, UTF-16, the Devanagari block and typing Indian languages.*

| Online page | What you will find |
|---|---|
| [From a letter to bytes](see-it-letters-to-bytes.md) | *See it:* type any text, your own name too, and see its codes and its bytes in ASCII, UTF-8 and UTF-32 |
| [The full ASCII table, explained](helps-full-ascii-table.md) | *Helps you understand:* all 128 ASCII codes, every control code explained, and the patterns in the bits |
| [Extended ASCII and garbled text](sometimes-asked-extended-ascii-garbled-text.md) | *Sometimes asked:* extended ASCII, and why text sometimes comes out garbled |
| [How UTF-8 packs the bits](beyond-utf8-bits.md) | *Beyond the syllabus:* how UTF-8 packs a code point into 1 to 4 bytes |
| [Other codes: BCD, Excess-3, Gray code, EBCDIC and parity](beyond-other-codes.md) | *Beyond the syllabus:* BCD, Excess-3, Gray code, EBCDIC and parity |
| [Characters that join: why नमस्ते is 6 code points](beyond-joining-characters.md) | *Beyond the syllabus:* why नमस्ते is 6 code points |
| [UTF-16, the third way](sometimes-asked-utf16.md) | *Beyond the syllabus (in NCERT):* UTF-16, which stores a character in 2 or 4 bytes |
| [Unicode code points of Indian scripts](sometimes-asked-unicode-indian-scripts.md) | *Beyond the syllabus (in NCERT):* the block of every Indian script, and how to look up any character |
| [Typing Hindi and other Indian languages](sometimes-asked-typing-indian-languages.md) | *Beyond the syllabus (in NCERT):* typing Hindi and other Indian languages: three ways, the InScript keyboard, an activity |

## Encoding a word, as a flowchart

The five numbered steps of the book, drawn as a loop:

![Flowchart: encoding a word in ASCII](../../assets/images/ch04/c04-flow-ascii.png){ width="600" }

## ASCII and ISCII compared

| Basis of difference | ASCII | ISCII |
|---|---|---|
| Full form | American Standard Code for Information Interchange | Indian Script Code for Information Interchange |
| Bits per character | 7 | 8 |
| Number of codes | 2⁷ = 128 (0 to 127) | 2⁸ = 256 (0 to 255) |
| Languages | English only | English + ten Indian scripts |
| Made in | USA, 1963 | India, 1980s (standard 1991) |
| Relation | — | Its codes 0 to 127 are the ASCII codes |

## The whole Devanagari block (in the NCERT textbook)

*Beyond the syllabus (in NCERT):* the block runs from U+0900 to U+097F. Here are its vowels, consonants and digits, each with its code point.

**Vowels** (16):

| | | | | | |
|---|---|---|---|---|---|
| अ U+0905 | आ U+0906 | इ U+0907 | ई U+0908 | उ U+0909 | ऊ U+090A |
| ऋ U+090B | ऌ U+090C | ऍ U+090D | ऎ U+090E | ए U+090F | ऐ U+0910 |
| ऑ U+0911 | ऒ U+0912 | ओ U+0913 | औ U+0914 |  |  |

**Consonants** (37):

| | | | | | |
|---|---|---|---|---|---|
| क U+0915 | ख U+0916 | ग U+0917 | घ U+0918 | ङ U+0919 | च U+091A |
| छ U+091B | ज U+091C | झ U+091D | ञ U+091E | ट U+091F | ठ U+0920 |
| ड U+0921 | ढ U+0922 | ण U+0923 | त U+0924 | थ U+0925 | द U+0926 |
| ध U+0927 | न U+0928 | ऩ U+0929 | प U+092A | फ U+092B | ब U+092C |
| भ U+092D | म U+092E | य U+092F | र U+0930 | ऱ U+0931 | ल U+0932 |
| ळ U+0933 | ऴ U+0934 | व U+0935 | श U+0936 | ष U+0937 | स U+0938 |
| ह U+0939 |  |  |  |  |  |

**Digits** (10):

| | | | | | |
|---|---|---|---|---|---|
| ० U+0966 | १ U+0967 | २ U+0968 | ३ U+0969 | ४ U+096A | ५ U+096B |
| ६ U+096C | ७ U+096D | ८ U+096E | ९ U+096F |  |  |

## Typing in an Indian language with Unicode (NCERT exercises 15 and 16)

*Beyond the syllabus (in NCERT):* no recent paper has asked these.

**What is the advantage of preparing digital content in an Indian language using Unicode?** The text shows the same on every phone, computer and website, because every device uses the same code points; it can be searched, sorted, copied and read aloud by a screen reader; and one file can hold English, Hindi, Tamil and any other script together. With the old font-based methods, the text turned into wrong letters on a device without that font.

**What are the steps to type in an Indian language using Unicode?**

1. Add a keyboard or an input method for the language (on a computer in the language settings; on a phone in the keyboard settings).
2. Use a Unicode font for the script: phones and computers already have them.
3. Switch to that keyboard and type: in a word processor, a browser, any app.
4. Save the file in UTF-8, so that every other device shows the same letters.

**In one line:** an **encoding scheme** gives every character a fixed number (its **code**); ASCII uses 7 bits, ISCII 8 bits, and Unicode gives every character of every language a **code point**, stored in 1 to 4 bytes by UTF-8 or always 4 by UTF-32.
