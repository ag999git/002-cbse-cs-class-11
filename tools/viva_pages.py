"""The full viva bank (Part D, Chapter 23; promised by "Online for Chapter 23"; 26 Dec 2026): the questions of every
chapter, more than Chapter 23 prints, each with its model answer, grouped by chapter; and the same questions as
flashcards (a page of cards to click, and a CSV for Anki or Quizlet). The 68 printed questions are read from
ch23-viva-question-bank-v2.md and marked "in the book"; the others are written here. A new question must not be a
near-repeat of a printed one (word overlap of the questions, checked). Run: py -3.12 -X utf8 tools/viva_pages.py"""
import csv, html, io, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
CH23 = ROOT.parents[1] / '01-all-chapters-of-cbse-11' / 'ch23-viva-question-bank' / 'ch23-viva-question-bank-v2.md'
OUT = ROOT / 'book' / 'practical' / '023-viva-question-bank'
FC = ROOT / 'book' / 'flashcards'

NAMES = {1: 'Computer System Organisation', 2: 'Software and Operating Systems', 3: 'Boolean Logic and Logic Circuits',
         4: 'Number Systems and Encoding Schemes', 5: 'Problem Solving', 6: 'Getting Started with Python',
         7: 'Data Types, Input and Output', 8: 'Operators and Expressions', 9: 'Conditional Statements', 10: 'Loops',
         11: 'Errors and Debugging', 12: 'Strings', 13: 'Lists', 14: 'Tuples', 15: 'Dictionaries', 16: 'Python Modules',
         17: 'Digital Footprints and Netiquette', 18: 'Intellectual Property and Open Source',
         19: 'Cyber Crime, Cyber Safety, Malware and the IT Act', 20: 'E-waste, Technology and Society',
         21: 'Your practical file and the lab test', 22: 'Your project'}

# The chapter of each printed question (Chapter 23 v2, questions 1-68).
PRINTED_CH = {**{n: 21 for n in range(1, 11)}, **{n: 22 for n in range(11, 17)},
              17: 1, 18: 1, 19: 1, 20: 2, 21: 2, 22: 2, 23: 3, 24: 3, 25: 4, 26: 4, 27: 4, 28: 4,
              29: 6, 30: 6, 31: 6, 32: 6, 33: 7, 34: 7, 35: 7, 36: 8, 37: 8, 38: 8, 39: 8, 40: 8, 41: 9,
              42: 10, 43: 10, 44: 10, 45: 11, 46: 12, 47: 12, 48: 12, 49: 13, 50: 13, 51: 14, 52: 15, 53: 15, 54: 13,
              55: 16, 56: 16, 57: 16, 58: 17, 59: 17, 60: 18, 61: 18, 62: 18, 63: 19, 64: 19, 65: 19, 66: 19, 67: 20, 68: 20}

NEW = {
 1: [('Name the three parts of the CPU.', 'The arithmetic logic unit (ALU), which calculates and compares; the control unit, which directs every other part; and the registers, the CPU\'s own small, fastest memory.'),
     ('How is primary memory different from secondary memory?', 'Primary memory (RAM and ROM) is used directly by the CPU: fast and small. Secondary memory (a hard disk, an SSD, a pen drive) keeps data permanently: larger and slower.'),
     ('Name the units of memory from the bit to the petabyte.', 'Bit, nibble (4 bits), byte (8 bits), then KB, MB, GB, TB and PB, each 1024 times the one before.'),
     ('Give two input and two output devices.', 'Input: a keyboard, a mouse, a scanner, a microphone. Output: a monitor, a printer, a speaker.'),
     ('What is the memory hierarchy?', 'Registers, cache, primary memory, secondary memory: going down, each level is larger, slower and cheaper for each byte.'),
     ('Is a touch screen an input or an output device?', 'Both: it shows the output, and it takes your touch as input.')],
 2: [('What is system software? Name its kinds.', 'Software that runs the computer itself: the operating system, utility programs and device drivers.'),
     ('What is application software? Give two examples.', 'Software for a user\'s own task, such as a word processor, a spreadsheet, a photo editor or a web browser.'),
     ('What is a utility program? Give an example.', 'A program that looks after the computer: an antivirus, a disk clean-up tool, a backup tool or a file compressor.'),
     ('What does an assembler do?', 'It translates a program written in assembly language into machine language.'),
     ('Name two kinds of user interface.', 'A command-line interface, where commands are typed, and a graphical user interface, with windows, icons and menus; touch and voice interfaces too.'),
     ('What is machine language?', 'Instructions in binary that the CPU runs directly; a program in any other language must be translated into it.')],
 3: [('When does an XOR gate give 1?', 'When its two inputs are different; it gives 0 when they are the same.'),
     ('How many rows has the truth table of three inputs?', 'Eight, that is 2³: each input has two values, so every new input doubles the combinations.'),
     ('State De Morgan\'s second law.', '(A · B)\' = A\' + B\': the complement of an AND is the OR of the complements.'),
     ('What does a NAND gate do?', 'It is an AND followed by a NOT: its output is 0 only when all its inputs are 1.'),
     ('When does a NOR gate give 1?', 'Only when all its inputs are 0.'),
     ('What is a logic circuit?', 'Gates joined so that the output of one is the input of another, to work out a Boolean expression.')],
 4: [('Convert binary 1011 to decimal.', '11: the place values are 8, 4, 2, 1, so 8 + 0 + 2 + 1 = 11.'),
     ('What is the base of the octal system, and which digits does it use?', 'Base 8; the digits 0 to 7.'),
     ('Convert binary 11010110 to hexadecimal.', 'D6: group the bits in fours from the right, 1101 is D and 0110 is 6.'),
     ('How do you convert a decimal number to binary?', 'Divide it by 2 again and again, note each remainder, and read the remainders from the last one to the first.'),
     ('What is ISCII?', 'The Indian Script Code for Information Interchange: an 8-bit code for the characters of Indian scripts.'),
     ('Why is UTF-8 used so widely?', 'It stores an ASCII character in one byte and uses more bytes only for other characters, so English text stays small while every script can be stored.')],
 5: [('What is an algorithm?', 'A finite set of clear steps, in order, that solves a problem.'),
     ('What are the steps of problem solving?', 'Analyse the problem, develop an algorithm, code it, test it and debug it; after delivery, maintain it.'),
     ('What is a flowchart? Name two of its symbols.', 'A picture of an algorithm, with standard boxes joined by arrows: an oval for Start and Stop, a parallelogram for input and output, a rectangle for a process, a diamond for a decision.'),
     ('What is pseudocode?', 'The steps of an algorithm written in plain words close to a program, without the exact rules of a programming language.'),
     ('What is decomposition?', 'Breaking a large problem into smaller parts that can be solved one at a time.'),
     ('What is a dry run?', 'Following an algorithm by hand for one input and writing each value in a trace table, to check it before it is run.')],
 6: [('What is a keyword? Give two examples.', 'A word with a fixed meaning in Python, which cannot be used as a name: `if`, `while`, `True`.'),
     ('How do you write a comment in Python?', 'With `#`: Python ignores everything after it on that line.'),
     ('What is a literal?', 'A fixed value written in a program: `25`, `3.14`, `"Hi"`, `True`, `None`.'),
     ('What are an L-value and an R-value?', 'In `x = y + 2`, the L-value `x` is the name that receives the value; the R-value `y + 2` is the value worked out on the right.'),
     ('What does `a, b = b, a` do?', 'It swaps the values of `a` and `b`: the right side is worked out first, then each value goes to the name in the same place on the left.'),
     ('Who made Python, and when was it first released?', 'Guido van Rossum; it was first released in 1991.')],
 7: [('Name Python\'s number types.', '`int`, `float` and `complex`; `bool` is a kind of `int`.'),
     ('What does `type()` give?', 'The type of a value: `type(3.0)` gives `<class \'float\'>`.'),
     ('How is explicit conversion different from implicit conversion?', 'Explicit conversion is written by you, with `int()`, `float()` or `str()`; implicit conversion is done by Python, as when `2 + 3.5` turns the 2 into a `float`.'),
     ('What does `print()` give back?', '`None`: it shows its values on the screen and returns nothing else.'),
     ('Why does `0.1 + 0.2` not give exactly `0.3`?', 'A `float` is stored in binary, and 0.1 has no exact binary form, so the sum is `0.30000000000000004`.'),
     ('How is a list different from a dictionary?', 'A list holds items in order and finds them by position; a dictionary holds key–value pairs and finds a value by its key.')],
 8: [('What is an expression?', 'Values, names and operators that Python works out to a single value, such as `price * 2 + 50`.'),
     ('What is operator precedence?', 'The order in which operators are worked out: `**` first, then the signs, then `*`, `/`, `//`, `%`, then `+` and `-`, then comparisons, then `not`, `and`, `or`.'),
     ('What does `x += 3` mean?', 'The same as `x = x + 3`; `-=`, `*=`, `/=`, `//=`, `%=` and `**=` work the same way.'),
     ('How is `is` different from `==`?', '`==` asks whether two values are equal; `is` asks whether two names are tied to the very same object.'),
     ('What is the value of `10 % 3 ** 2`?', '1: `**` comes first, so it is `10 % 9`.'),
     ('What does `not` do?', 'It turns `True` into `False` and `False` into `True`.')],
 9: [('How is `if`–`else` different from `if`–`elif`–`else`?', '`if`–`else` chooses one of two ways; `elif` adds more conditions, and only the block of the first true condition runs.'),
     ('What is a nested `if`?', 'An `if` inside another `if`: the inner condition is asked only when the outer one is true.'),
     ('Which values count as false in a condition?', '`False`, `0`, `0.0`, the empty string, an empty list, tuple or dictionary, and `None`.'),
     ('Is `else` needed after every `if`?', 'No: an `if` alone runs its block when the condition is true and does nothing otherwise.'),
     ('What is wrong with `if x = 5:`?', '`=` assigns a value; a condition needs `==`. Python stops with a `SyntaxError`.'),
     ('Why does an `if` line end with a colon?', 'The colon ends the condition and says that an indented block follows.')],
 10: [('How is a counting loop different from a conditional loop?', 'A `for` loop counts over a known sequence or range; a `while` loop repeats as long as a condition is true.'),
      ('When does the `else` of a loop run?', 'When the loop ends normally, not when it is ended by `break`.'),
      ('What is a nested loop?', 'A loop inside another: the inner loop runs all its iterations for each iteration of the outer loop.'),
      ('What numbers does `range(5)` give?', '0, 1, 2, 3 and 4: it starts at 0 and stops before 5.'),
      ('What is `pass`?', 'A statement that does nothing; it holds the place where Python needs a statement.'),
      ('How many times does `for i in range(2, 12, 3):` run?', 'Four times, for 2, 5, 8 and 11.')],
 11: [('What is debugging?', 'Finding and correcting the errors in a program.'),
      ('What is an exception?', 'An error found while the program runs, such as a `ZeroDivisionError`; Python stops and prints its message.'),
      ('Give an example of a logical error.', 'Writing `<` where `<=` is needed, so the loop misses its last value: the program runs, but the answer is wrong.'),
      ('What does a `NameError` mean?', 'A name was used before it was given a value, or it was misspelt.'),
      ('What does Python\'s error message tell you?', 'The line where the error was found, the kind of error, and a short description.'),
      ('How does a trace table help in debugging?', 'It shows the value of each name after each step, so you can see where a value first goes wrong.')],
 12: [('What is a string?', 'An ordered, immutable sequence of characters.'),
      ('What does `len("Class XI")` give?', '8: the space is a character too.'),
      ('How is `upper()` different from `isupper()`?', '`upper()` gives a copy of the string in capitals; `isupper()` gives `True` or `False`.'),
      ('What does `split()` do?', 'It breaks a string into a list of words, at the spaces, or at the separator you give.'),
      ('What does `in` do with strings?', 'It tests whether one string is part of another: `"at" in "Data"` is `True`.'),
      ('What does `s[::-1]` give?', 'The string `s` reversed.')],
 13: [('What is a list?', 'An ordered, mutable sequence of items, of any types, written in `[ ]`.'),
      ('What does `insert(i, x)` do?', 'It puts `x` at position `i`, moving the later items one place along.'),
      ('How do you make a true copy of a list?', '`b = a.copy()` or `b = a[:]`; `b = a` gives only a second name for the same list.'),
      ('What is a nested list?', 'A list whose items are lists; `L[i][j]` reaches item `j` of row `i`.'),
      ('What does `count()` give for a list?', 'The number of times a value appears in the list.'),
      ('What does `L * 3` give?', 'A new list with the items of `L` repeated three times; `L` itself does not change.')],
 14: [('How do you write an empty tuple, and a tuple of one item?', '`()` and `(5,)`.'),
      ('What is tuple unpacking?', '`a, b, c = t` gives each item of `t` to a name, in order; the counts must match.'),
      ('When would you use a tuple instead of a list?', 'For data that must not change, such as the days of the week; a tuple can also be a dictionary key.'),
      ('Can a tuple hold a list?', 'Yes: the list inside can change, though the tuple itself cannot.'),
      ('What do `count()` and `index()` of a tuple give?', 'The number of times a value appears, and the position where it first appears.'),
      ('Can a tuple be sorted?', 'Not in place, since it cannot change; `sorted(t)` gives a new sorted list.')],
 15: [('Can a dictionary have two equal keys?', 'No: if a key is repeated, only its last value is kept.'),
      ('Which types can be dictionary keys?', 'Immutable ones: numbers, strings, and tuples of immutable items; not lists or dictionaries.'),
      ('What do `keys()`, `values()` and `items()` give?', 'The keys, the values, and the key–value pairs of the dictionary.'),
      ('How do you add a new pair to a dictionary?', '`d[key] = value`: if the key is already there, its value is replaced.'),
      ('What does `update()` do?', 'It adds the pairs of another dictionary, replacing the values of keys already there.'),
      ('How does a `for` loop go through a dictionary?', '`for k in d:` visits each key; `d[k]` gives its value.')],
 16: [('What is a module?', 'A file of Python code, with functions and names, that a program can import and use.'),
      ('What does `math.ceil(4.2)` give?', '5: the smallest whole number not less than 4.2.'),
      ('How is `math.pow(2, 3)` different from `2 ** 3`?', '`math.pow()` always gives a `float`, 8.0; `2 ** 3` gives the `int` 8.'),
      ('What does `math.fabs(-4)` give?', '4.0: the absolute value, as a `float`.'),
      ('What does `random.seed()` do?', 'It fixes the number the random formula starts from, so the same seed gives the same numbers every time.'),
      ('What does `statistics.mode([2, 2, 3, 3])` give?', '2: when two values are equally common, it gives the one met first.')],
 17: [('What are cookies?', 'Small pieces of data a website stores in your browser, to remember you and what you did on the site.'),
      ('What is cyberbullying?', 'Harassing, threatening or shaming someone online.'),
      ('How can you keep your digital footprint small?', 'Share less, check the privacy settings, delete accounts you no longer use, and refuse cookies you do not need.'),
      ('What is an IP address?', 'A number that identifies a device on a network or on the internet.'),
      ('What is an internet troll?', 'Someone who posts provoking or offensive messages on purpose, to upset others.'),
      ('Give two rules of good communication online.', 'Be polite and brief, and do not send spam or write in capitals, which reads as shouting.')],
 18: [('What is intellectual property?', 'A creation of the mind, such as a work, an invention, a design or a brand name, which belongs to its creator.'),
      ('What is a software licence?', 'The owner\'s permission, which says how the software may be used, copied or shared.'),
      ('What is a Creative Commons licence?', 'A licence with which a creator lets others share a work on conditions, such as giving credit.'),
      ('What is the GPL?', 'A free-software licence: anyone may use, change and share the software, but a changed version must be shared under the same licence.'),
      ('What is software piracy?', 'Copying, using or selling software without its licence.'),
      ('What is copyright infringement?', 'Using a protected work, such as copying or sharing it, without the owner\'s permission.')],
 19: [('What is hacking?', 'Getting into a computer, an account or its data without permission.'),
      ('What is ransomware?', 'Malware that locks or encrypts your files and demands money to give them back.'),
      ('What is a firewall?', 'A program or a device that checks the traffic of a network and blocks what is not allowed.'),
      ('What is identity theft?', 'Using someone\'s personal details to pretend to be them, often to take money.'),
      ('How does antivirus software help?', 'It scans files, finds and removes malware, and blocks known threats.'),
      ('What is spyware?', 'Malware that secretly watches what you do and sends it to someone else.')],
 20: [('Why is e-waste harmful?', 'It holds metals such as lead, mercury and cadmium, which poison the soil and water if it is dumped or burnt.'),
      ('What are the three Rs of e-waste?', 'Reduce, reuse and recycle.'),
      ('What health problems can long use of a computer cause?', 'Eye strain, neck and back pain, pain in the wrists, and poor sleep.'),
      ('How should you sit at a computer?', 'Back straight and supported, feet flat, the screen at eye level about an arm\'s length away, and the wrists straight.'),
      ('How can technology help people with disabilities?', 'Screen readers, text-to-speech, captions, voice input and larger text let more people use computers.'),
      ('What gender issues arise in computing?', 'Fewer girls take up computer science, because of stereotypes and less access; schools can encourage equal participation.')],
 21: [('How are the 30 marks of the practical exam divided?', 'Lab test 12, report file 7, project 8 and viva 3.'),
      ('How is the lab-test program marked?', '60% for logic, 20% for documentation and 20% for code quality.'),
      ('How many programs must the report file have?', 'At least 20, as the syllabus says.'),
      ('Why test with a boundary input?', 'Errors often hide at the edges: 0, 1, two equal numbers, the first or the last item.')],
 22: [('What does your project\'s test table show?', 'For each test: the input, what was expected, and what the program really gave.'),
      ('Why plan the project on paper before typing?', 'The data, the menu and the steps are clear first, so the program has fewer errors and is quicker to write.')],
}

# New questions that share words with a printed one but ask something else (read by hand).
READ_BY_HAND = {"State De Morgan's second law."}

def printed():
    t = CH23.read_text(encoding='utf-8')
    qs = re.findall(r'^(\d+)\. \*\*(.+?)\*\* (.+)$', t, re.M)
    assert [int(n) for n, _, _ in qs] == list(range(1, 69)), len(qs)
    # Q40's code sits after its bold words ("What is the value of this expression:** `2 ** 3 ** 2`? 512 ...")
    out = []
    for n, q, a in qs:
        if q.endswith(':'):
            code, rest = re.match(r'(`[^`]+`\?) (.*)', a).groups()
            q, a = q + ' ' + code, rest
        out.append((int(n), q, a))
    return out

def words(s):
    return set(re.findall(r'`[^`]+`', s)) | set(re.findall(r'[a-z]+', re.sub(r'`[^`]+`', ' ', s).lower())) - {'the', 'a', 'an', 'is', 'of', 'what', 'how', 'and', 'to', 'in', 'does', 'do', 'you', 'it', 'from'}

def code_html(s):
    parts = re.split(r'(`[^`]+`)', s)
    return ''.join(f'<code>{html.escape(p[1:-1])}</code>' if p.startswith('`') else html.escape(p) for p in parts)

def main():
    P = printed()
    for ch, L in NEW.items():                     # no near-repeat of a printed question
        for q, a in L:
            for n, pq, _ in P:
                w1, w2 = words(q), words(pq)
                j = len(w1 & w2) / max(1, len(w1 | w2))
                assert j < 0.6 or q in READ_BY_HAND, (q, pq, round(j, 2))
    bank = {c: [] for c in NAMES}
    for n, q, a in P:
        bank[PRINTED_CH[n]].append((q, a, n))
    for c, L in NEW.items():
        bank[c] += [(q, a, None) for q, a in L]
    order = [c for c in list(range(21, 23)) + list(range(1, 21)) if bank[c]]
    total = sum(len(v) for v in bank.values()); new = total - len(P)
    assert all(bank[c] for c in range(1, 23)), [c for c in range(1, 23) if not bank[c]]
    lines = [f"""# The full viva bank

*Chapter 23 · {total} viva questions, by chapter, each with its model answer: the {len(P)} of Chapter 23 (marked *in the book*, with their number there) and {new} more. The same questions are [flashcards](flashcards.md), to test yourself or a friend.*

**How to use it.** Cover the answer, say yours aloud in one or two sentences, then read the model answer. A viva answer is short: answer the question, give an example if it helps, and stop (section 23.5).

"""]
    for c in order:
        head = f'Chapter {c}: {NAMES[c]}' if c <= 20 else NAMES[c] + f' (Chapter {c})'
        lines.append(f'## {head}\n\n')
        for i, (q, a, n) in enumerate(bank[c], 1):
            tag = f' *(in the book: question {n})*' if n else ''
            lines.append(f'{i}. **{q}**{tag}  \n   {a}\n')
        lines.append('\n')
    page = ''.join(lines)
    cards = [(q, a) for c in order for q, a, _ in bank[c]]
    style = ('<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;'
             'border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}'
             '.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1rem}</style>')
    fpage = (f"# Viva flashcards\n\n*Chapter 23 · {len(cards)} cards: the question on the front, the model answer on the back. "
             "Click a card to turn it over. Say your answer aloud first, then check. Download the same cards for Anki or Quizlet: "
             "[ch23-viva.csv](../../flashcards/ch23-viva.csv).*\n\n" + style + '\n\n<div markdown="0">\n' +
             '\n'.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{code_html(q)}</div>'
                       f'<div class="b">{code_html(a)}</div></div>' for q, a in cards) + '\n</div>\n')
    buf = io.StringIO(); w = csv.writer(buf, lineterminator='\n')
    for q, a in cards: w.writerow([q.replace('`', ''), a.replace('`', '')])
    index = f"""# Chapter 23 Viva Question Bank: online

*The online pages of Chapter 23 (the viva, 3 marks of the practical exam).*

| Page | What it has |
|---|---|
| [The full viva bank](viva-bank.md) | {total} questions by chapter, each with its model answer: the {len(P)} of the book and {new} more |
| [Viva flashcards](flashcards.md) | The same {total} questions as cards to click, and as a file for Anki or Quizlet |
"""
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in {'index.md': index, 'viva-bank.md': page, 'flashcards.md': fpage}.items():
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), name
        (OUT / name).write_text(text, encoding='utf-8')
    (OUT / '.pages').write_text('title: "Viva Question Bank"\nnav:\n  - index.md\n  - viva-bank.md\n  - flashcards.md\n', encoding='utf-8')
    (FC / 'ch23-viva.csv').write_text('\ufeff' + buf.getvalue(), encoding='utf-8')
    print(total, 'questions:', len(P), 'printed,', new, 'new;', len(cards), 'cards')

main()
