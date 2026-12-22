"""Chapter 17 homework sheets and their answer key (6 Dec 2026; online plan ch17-online-plan-v4-1.md, O20), as Chapters
9 to 16: three sheets without answers (A short answers; B sort and name: active or passive, which etiquette; C write and
correct: an email, a reply, a forward checked), and the key on its own page, so that a teacher can give the sheets and
keep the key. None repeats a question of the question pages or of the printed chapter (checked).
Run from the repository root:  python tools/ch17_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch17_typed_questions as T  # noqa: E402
from ch17_common import D, checks, norm, not_printed, ok, page_check, printed_questions  # noqa: E402

SHORT = [
    ('You search for headphones on a shopping app one night. Name two places, other than your own phone, where a record '
     'of that search may be kept.',
     'Any two: the app\'s servers (its record of your searches and its log with the time and your IP address); its '
     'backups; the ISP\'s records of your connection.', '17.1'),
    ('Your phone shows the IP address 198.51.100.77. What does this number identify, and who knows which customer had it?',
     'It identifies your connection to the internet (not you as a person). The ISP knows, from its records, which '
     'customer had the address at a given time.', '17.1'),
    ('Name the two addresses on a request packet, and say why the second is needed.',
     'The destination IP (the server) and the source IP (your device); the source is needed so that the reply can come '
     'back to you.', '17.1'),
    ('Give two examples each of active and passive footprints made while ordering a pizza on an app.',
     'Active: the order you chose, the delivery address you typed, a rating you gave. Passive: your location read by '
     'the app, the time of the order, your phone model and IP address.', '17.2'),
    ('Your cart on a store\'s site is still full the next morning. What made this possible, and was it a first-party or a '
     'third-party cookie?',
     'A cookie the store kept in your browser: the browser sent it back, so the store recognised you and found your '
     'cart. It was the store\'s own cookie, a first-party cookie.', '17.2'),
    ('Give four rules for managing your digital footprint.',
     'Any four: think before you post; set your privacy settings yourself; give apps only the permissions they need; '
     'sign out on shared computers; search your own name; share less in public.', '17.3'),
    ('Who is a good netizen? Give one example each of using the internet safely, ethically and legally.',
     'A user who behaves safely, ethically and legally online. Safely: never sharing an OTP. Ethically: not copying a '
     'classmate\'s work. Legally: not downloading a pirated film.', '17.4'),
    ('Which communication etiquette does each break: (a) an email whose subject is only "hi"; (b) a message written all '
     'in capital letters; (c) a rumour passed on as a fact?',
     '(a) Be precise (the reader cannot tell what it is about); (b) be polite (capitals read as shouting); (c) be '
     'credible (say only what you can stand by).', '17.6'),
]
SORTS = [
    ('You write a poem on a blog', 'Active'), ('The blog notes your city', 'Passive'),
    ('You buy a ticket for a match', 'Active'), ('The ticket app notes the seat you looked at first', 'Passive'),
    ('You set a reminder in a calendar app', 'Active'), ('A site notes your screen size', 'Passive'),
]
NAMES = [
    ('Posting a screenshot of a group chat in another group without asking.', 'Net etiquette, be respectful: respect '
     'privacy'),
    ('Sending the same "good morning" picture to 15 groups every day.', 'Communication etiquette, be precise: respect '
     'time (and data limits)'),
    ('Saying a rumour about a teacher is "confirmed" when it is not.', 'Communication etiquette, be credible'),
    ('Reposting a photographer\'s picture without credit or permission.', 'Net etiquette, be ethical: no copyright '
     'violation'),
    ('Sharing a "free recharge" link received from an unknown number.', 'Social media etiquette, be secure: beware of '
     'fake information'),
    ('Replying to every insult of a provoking account.', 'Net etiquette, be responsible: don\'t feed the troll'),
]
WRITE = [
    ('Write an email to your class teacher asking her to share the notes of a class you missed. Label the parts '
     '(subject, greeting, body, closing, name).',
     'Subject: "Notes of the class on 9 December". Greeting: "Good morning, Ma\'am,". Body: "I was absent on 9 December '
     'because I was unwell. Could you please share the notes of that class?". Closing: "Thank you,". Name: "Isha Rao, '
     'XI B". It is precise (clear subject, to the point), polite and credible.'),
    ('A customer writes on the store\'s page: "Paid twice for one order!! Fix it NOW." Write the store\'s reply.',
     '"We are very sorry about the double payment. Please send us your order number and the two payment times, and we '
     'will refund the extra amount within three working days." Polite (sorry), precise (what is needed and when), '
     'credible (a definite promise).'),
    ('A message says: "From tomorrow all phones will be checked at the school gate. Forward to everyone." Write what '
     'you would check, in three steps, and what you would do.',
     '(1) Who wrote it first: a named, trustworthy source? (2) When: is there a date? (3) Does the school\'s own notice '
     'or a teacher confirm it? If not confirmed, do not forward; ask a teacher.'),
    ('Rewrite this post so that it passes "Is it true? Is it kind? Is it necessary?": "Ravi failed the maths test lol, '
     'he is so dumb".',
     'It should not be posted at all: it is unkind and unnecessary, and it shares Ravi\'s marks without consent. A '
     'kind alternative, sent privately to Ravi: "The test was hard. Want to practise together this week?"'),
]


def main():
    seen = set()
    for q, *_ in T.MCQ + T.FILL + T.TF + T.SHORT + T.LONG + T.CASES:
        seen.add(norm(q))
    printed = printed_questions()
    hw = ('# Homework sheets: Chapter 17\n\n*Chapter 17 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 17\n\n*Chapter 17 · Practice. The answers to the three sheets; '
           'other wordings with the same points earn the marks.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        ok(norm(q) not in seen, q)
        not_printed(q, printed)
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    hw += ('\n## Sheet B: sort and name (1 mark each)\n\n**Active or passive?**\n\n')
    key += '\n## Sheet B\n\n'
    n = 0
    for a, k in SORTS:
        n += 1
        hw += f'{n}. {a}.\n'
        key += f'{n}. {k}.\n'
    ok(sum(1 for _, k in SORTS if k == 'Active') == 3)
    hw += '\n**Name the etiquette broken** (the kind, the part and the rule).\n\n'
    for a, k in NAMES:
        n += 1
        ok(norm(a) not in seen, a)
        hw += f'{n}. {a}\n'
        key += f'{n}. {k}.\n'
    hw += '\n## Sheet C: write and correct (3 marks each)\n\n'
    key += '\n## Sheet C\n\n'
    for i, (q, a) in enumerate(WRITE, 1):
        not_printed(q, printed)
        hw += f'{i}. {q}\n'
        key += f'{i}. {a}\n'
    page_check('homework-sheets.md', hw)
    page_check('homework-answer-key.md', key)
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {n} + {len(WRITE)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
