"""Chapter 18 homework sheets and their answer key (7 Dec 2026; online plan ch18-online-plan-v4-1.md, O16), as Chapter 17:
three sheets without answers (A short answers; B sort and name: which right, which violation; C apply: cite, choose a
licence, advise), and the key on its own page. None repeats a question of the question pages or of the printed chapter.
Run from the repository root:  python tools/ch18_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch18_typed_questions as T  # noqa: E402
from ch18_common import D, checks, norm, not_printed, ok, page_check, printed_questions  # noqa: E402

SHORT = [
    ('Why is a password easier to protect after a leak than a fingerprint?',
     'A leaked password can be changed; a fingerprint cannot, so biometric data needs the most care.', '18.1'),
    ('Name the three intellectual property rights of the syllabus and one thing each protects.',
     'Copyright (a book, a song, code), patent (an invention), trademark (a brand\'s name or logo).', '18.1–18.3'),
    ('A poet published a book and died in 1980. Until when is the book protected in India?',
     'Until the end of 2040: 60 years from the beginning of the year after the year of death (1981).', '18.2'),
    ('Why can two people each hold a copyright in a photo of the same monument?',
     'Copyright protects each photo, the expression; the monument and the idea of photographing it are not owned.', '18.2'),
    ('What is the bargain a patent makes between an inventor and the public?',
     'The inventor gets 20 years in which no one else may make, use or sell the invention; the public gets the invention '
     'described, and free to use after that.', '18.3'),
    ('A classmate prints a new poem from a poet\'s website in the school newsletter, with the poet\'s name under it. Which violation has she '
     'avoided, and which has she not? Why?',
     'She has avoided plagiarism, because she gave credit; she has not avoided copyright infringement, because she did '
     'not have the poet\'s permission to copy the poem.', '18.4'),
    ('In the cake picture, what are freeware and open source software?',
     'Freeware: a free cake without its recipe. Open source: the recipe, with permission to change and share it, free or '
     'paid.', '18.5'),
    ('What does the Apache licence allow that the GPL does not?',
     'A changed version may be shared as closed, proprietary software, if the licence and notices are kept and changes '
     'marked.', '18.6'),
]
RIGHTS = [('A new kind of umbrella that folds into a pen', 'Patent'), ('A comic book', 'Copyright'),
          ('A car maker\'s badge', 'Trademark'), ('The code of a calculator app', 'Copyright'),
          ('A juice brand\'s slogan', 'Trademark'), ('A new way of storing solar energy', 'Patent')]
VIOLS = [('Copying a friend\'s science project and handing it in.', 'Plagiarism'),
         ('Using a newspaper\'s photo on a sale banner.', 'Copyright infringement'),
         ('Selling schoolbags with a famous sports brand\'s logo.', 'Trademark infringement'),
         ('Installing a paid accounting program on all office computers with one licence.', 'Software piracy'),
         ('Using a CC BY-NC song in a paid advertisement.', 'Copyright infringement'),
         ('Reading out a published poem at a competition as your own.', 'Plagiarism')]
APPLY = [
    ('Write how you would cite (a) a web page by an organisation and (b) a picture under CC BY, using made-up names.',
     '(a) Organisation, "title of the page", www.site.example/page, seen on (date). (b) "Title of the picture" by '
     '(creator), CC BY 4.0.'),
    ('You wrote a program to help classmates learn Python. You want everyone to improve it, and every improved version '
     'shared to stay open. Which licence do you choose, and what will it ask of people who share changed versions?',
     'The GNU GPL: they must share their changed versions under the GPL, with the source code.'),
    ('Your friend wants to sell T-shirts printed with a famous cartoon character and the name of a famous brand. Advise '
     'her, naming the rights involved.',
     'Both are not hers to use: the character is protected by copyright, the brand\'s name by its trademark. Without '
     'their owners\' permission it would be copyright and trademark infringement. She could use her own designs, or '
     'pictures whose licence allows commercial use.'),
    ('A company asks: "May we use a library under CC BY-SA in our software?" What would you say?',
     'Creative Commons licences are made for creative works, not software; for a library a software licence such as the '
     'GPL or Apache states the conditions clearly. If the library is under CC BY-SA, its conditions (credit, share '
     'alike) still apply.'),
]


def main():
    seen = {norm(q) for q, *_ in T.MCQ + T.FILL + T.TF + T.SHORT + T.LONG + T.CASES}
    seen |= {norm(t) for t, *_ in T.RIGHTS + T.VIOL + T.LIC}
    printed = printed_questions()
    hw = ('# Homework sheets: Chapter 18\n\n*Chapter 18 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 18\n\n*Chapter 18 · Practice. The answers to the three sheets; '
           'other wordings with the same points earn the marks.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        ok(norm(q) not in seen, q)
        not_printed(q, printed)
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    ok(1980 + 1 + 60 - 1 == 2040)
    hw += '\n## Sheet B: sort and name (1 mark each)\n\n**Copyright, patent or trademark?**\n\n'
    key += '\n## Sheet B\n\n'
    n = 0
    for a, k in RIGHTS:
        n += 1
        ok(norm(a) not in seen, a)
        hw += f'{n}. {a}.\n'
        key += f'{n}. {k}.\n'
    hw += '\n**Name the violation.**\n\n'
    for a, k in VIOLS:
        n += 1
        ok(norm(a) not in seen, a)
        hw += f'{n}. {a}\n'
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
