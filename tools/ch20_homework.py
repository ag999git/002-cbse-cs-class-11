"""Chapter 20 homework sheets and their answer key (8 Dec 2026; online plan ch20-online-plan-v3-1.md, P17), as Chapter 19:
three sheets without answers (A short answers; B sort: which R, which assistive technology or fix; C apply: advise in a
real case), and the key on its own page. None repeats a question of the question pages or of the printed chapter.
Run from the repository root:  python tools/ch20_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch20_typed_questions as T  # noqa: E402
from ch20_common import D, checks, norm, not_printed, ok, page_check, printed_questions  # noqa: E402

SHORT = [
    ('Why is a phone harmless in your pocket but harmful in a landfill?',
     'In use, its lead, mercury and cadmium stay sealed inside; in a landfill rain makes them leach into soil and ground '
     'water.', '20.1'),
    ('Why are children harmed more than adults by e-waste burnt nearby?',
     'They take in the smoke, dust and polluted water more easily, and their brains and bodies are still growing.', '20.1'),
    ('Why does a phone repaired after two years save more than one recycled after two years?',
     'Repair keeps the whole phone in use, so no new phone is made; recycling recovers only some materials and uses energy.',
     '20.2'),
    ('Why must dangerous parts be removed before a gadget is shredded?',
     'A battery can catch fire and a lamp or screen can release mercury or lead if crushed with the rest.', '20.2'),
    ('Why is a receipt from the recycler useful to a school or store?',
     'It proves that the e-waste went to a registered recycler and was not dumped or sold to a scrap dealer.', '20.2'),
    ('Why is "girls are not interested in coding" not a reason to give them less lab time?',
     'Interest grows with practice and encouragement; less lab time only makes the gap larger.', '20.3'),
    ('Why does a labelled button help a sighted user too?',
     'The words say exactly what the button does, so no one has to guess from an icon.', '20.4'),
    ('Why should the screen be slightly below eye level rather than above it?',
     'The eyes look slightly down, so the neck stays upright and the eyes open less wide and tire less.', '20.5'),
]
WHICH_R = [('Using the old phone for one more year instead of buying a new one', 'Reduce'),
           ('Giving a working tablet to a younger cousin, after a reset', 'Reuse'),
           ('A new battery for a laptop that lasts only twenty minutes', 'Repair'),
           ('A cut cable and a dead power bank taken to a registered recycler', 'Recycle'),
           ('Buying a refurbished laptop instead of a new one', 'Reuse (and reduce)'),
           ('A loose charging port fixed at a repair shop', 'Repair')]
# book v5 (22 Dec 2026, plan ch20-online-plan-v5-1.md, O-D): the first three needs repeated printed items (Check
# yourself 20.4 (1) and Q9) and became three other needs; Sheet C item 4 repeated the printed Q11 and became a lab check.
WHICH_HELP = [('A student with low vision finds small text on the screen hard to read', 'A screen magnifier or larger text'),
              ('A student who cannot speak must answer in a class quiz', 'Typing the answer, read out by text to speech'),
              ('A student who tires quickly when using a mouse', 'Keyboard shortcuts (everything works from the keyboard)'),
              ('A student with a reading difficulty finds long texts hard', 'Text to speech'),
              ('A student in a wheelchair cannot reach the lab', 'A ramp and wide doors'),
              ('An app marks wrong fields only in red', 'A written message under each wrong field')]
APPLY = [
    ('Your housing society wants to "get rid of" its old electronics by selling them to the highest bidder. Write a '
     'better plan for the society in four steps.',
     'List what works and give or sell it for reuse, after erasing data; repair what can be repaired; collect the rest '
     'safely, never opened or broken; hand it to a registered recycler and keep the receipt.'),
    ('A coding club of 30 has only 4 girls. As its student secretary, suggest three things you would do this term.',
     'Invite a woman engineer to speak; run a beginners\' session open to all with mixed pairs and rotating roles; make '
     'sure everyone gets equal time at the computers and is encouraged by name.'),
    ('The school is making its website. Write four checks it should make so that every student can use it.',
     'Every button and picture has a text label; videos have captions; no meaning is shown by colour alone; buttons are '
     'large and apart, and everything works with a keyboard.'),
    ('Your school is setting up a new computer lab. Write four checks that would make every seat safe and comfortable '
     'for students.',
     'Chairs that adjust in height and support the lower back; screens at or slightly below eye level, about an arm\'s '
     'length away; keyboards at elbow height so the wrists stay straight; footrests for shorter students, and no glare '
     'from windows on the screens.'),
]


def main():
    seen = {norm(q) for q, *_ in T.MCQ + T.FILL + T.TF + T.SHORT + T.LONG + T.CASE}
    seen |= {norm(t) for t, *_ in T.WAY + T.ISSUE}
    printed = printed_questions()
    hw = ('# Homework sheets: Chapter 20\n\n*Chapter 20 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 20\n\n*Chapter 20 · Practice. The answers to the three sheets; '
           'other wordings with the same points earn the marks.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        ok(norm(q) not in seen, q)
        not_printed(q, printed)
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    hw += '\n## Sheet B: sort (1 mark each)\n\n**Which R?**\n\n'
    key += '\n## Sheet B\n\n'
    n = 0
    for a, k in WHICH_R:
        n += 1
        ok(norm(a) not in seen, a)
        hw += f'{n}. {a}.\n'
        key += f'{n}. {k}.\n'
    hw += '\n**What helps?**\n\n'
    for a, k in WHICH_HELP:
        n += 1
        ok(norm(a) not in seen, a)
        hw += f'{n}. {a}.\n'
        key += f'{n}. {k}.\n'
    hw += '\n## Sheet C: apply (3 marks each)\n\n'
    key += '\n## Sheet C\n\n'
    for i, (q, a) in enumerate(APPLY, 1):
        not_printed(q, printed)
        hw += f'{i}. {q}\n'
        key += f'{i}. {a}\n'
    page_check('homework-sheets.md', hw)
    page_check('homework-answer-key.md', key)
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {n} + {len(APPLY)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
