"""Chapter 19 homework sheets and their answer key (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O20), as Chapter 18:
three sheets without answers (A short answers; B sort and name: which crime or malware, which defence; C apply: advise
in a real case), and the key on its own page. None repeats a question of the question pages or of the printed chapter.
22 Dec 2026, book v7: B2, B4, B10, B12 and C1 replaced (they repeated printed questions; plan ch19-online-plan-v7-1.md).
Run from the repository root:  python tools/ch19_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch19_typed_questions as T  # noqa: E402
from ch19_common import D, checks, norm, not_printed, ok, page_check, printed_questions  # noqa: E402

SHORT = [
    ('Why is a cyber crime often harder to catch than a theft from a shop?',
     'The criminal can sit in another city or country, hide behind other computers and false names, and the evidence '
     'is digital and easily deleted.', '19.1'),
    ('Why does a grey hat\'s break-in remain illegal even when the weakness is reported?',
     'Permission must be given before the break-in; reporting afterwards does not give it.', '19.1'),
    ('Why does a worm spread faster than a virus?',
     'A virus waits for a person to open an infected file; a worm copies itself over the network by itself.', '19.2'),
    ('Why should you not install a "cleaner" app that a pop-up says you need?',
     'The pop-up may itself be adware or a trojan; the "cleaner" may be malware. Install only from the official store, '
     'when you chose to.', '19.2'),
    ('A message has no link but asks you to reply with your card\'s last four digits and the code you will receive. Is it '
     'safe? Why?', 'No: it asks for an OTP, which no genuine sender ever asks for; with the card details it lets the '
     'criminal pay in your name.', '19.3'),
    ('Why is posting a photo of your boarding pass or identity card risky?',
     'Its details (name, number, barcode) can be used for identity theft.', '19.3'),
    ('Why is "do not feed the troll" good advice, but not enough for bullying?',
     'A troll wants a reaction, so silence starves it; a bully targets one person and goes on, so the target must keep '
     'evidence, block, report and tell an adult.', '19.4'),
    ('Why does a long password beat a short one full of symbols?',
     'Each extra character multiplies the number of guesses; a short password has few characters to guess, and common '
     'swaps are tried by cracking programs.', '19.5'),
]
CRIMES = [('A fake app that looks like a game but sends your contacts to a stranger', 'Trojan (and spyware)'),
          ('A program that came with a free font quietly records the websites you visit', 'Spyware'),
          ('A call from "customer care" asking you to read out a code', 'Phishing (vishing)'),
          ('A person watches one girl\'s posts, finds out her tuition timings and messages her about where she is', 'Cyber stalking'),
          ('A stranger logs in to your email with your leaked password and writes to your friends', 'Hacking and '
           'identity theft'),
          ('Comments under a cricket video posted only to make people angry', 'Trolling')]
DEFS = [('Someone may read your messages on a shared laptop', 'Log out and lock the screen'),
        ('A new kind of malware is spreading', 'Update the antivirus and the operating system'),
        ('A stolen password', 'Two-factor authentication'),
        ('A strange app has appeared on your phone that you never installed', 'Remove it and scan with an updated antivirus'),
        ('A link in an SMS about your bank', 'Do not click; open the bank\'s own app'),
        ('Your younger brother downloads games from any site he finds', 'Install apps only from the official store, with an adult')]
APPLY = [
    ('Your aunt\'s social media account has been taken over, and her friends are getting messages from "her" asking '
     'for money. Advise her, step by step.',
     'From a clean device, recover the account through the platform\'s help for hacked accounts and change the '
     'password; log out of all devices and turn on two-factor authentication; warn her friends by another way not to '
     'pay; save screenshots and report on cybercrime.gov.in; check that the email linked to the account is still '
     'hers.'),
    ('A classmate shows you a group where someone posts a morphed photo of another student. What should you do, and what '
     'should you not do?',
     'Do not like, laugh at or forward it. Save the evidence, support the student privately, and tell a trusted adult; '
     'a morphed private photo is a matter for the police, and can be reported on cybercrime.gov.in.'),
    ('Your cousin uses one password, her name and birth year, for her email, her bank and her games. Write her a better '
     'plan in three steps.',
     'Make a long password from three unrelated words with a number and a symbol, and add swaps she will remember; use '
     'a different password for every important account; turn on two-factor authentication.'),
    ('A small shop asks how to protect its billing computer from ransomware. Give four measures.',
     'A disconnected backup every day; official, updated software (no pirated copies); an updated antivirus and a '
     'firewall; staff told not to open unknown attachments or links.'),
]


def main():
    seen = {norm(q) for q, *_ in T.MCQ + T.FILL + T.TF + T.SHORT + T.LONG + T.CASES}
    seen |= {norm(t) for t, *_ in T.NAME + T.DEF}
    printed = printed_questions()
    hw = ('# Homework sheets: Chapter 19\n\n*Chapter 19 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 19\n\n*Chapter 19 · Practice. The answers to the three sheets; '
           'other wordings with the same points earn the marks.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        ok(norm(q) not in seen, q)
        not_printed(q, printed)
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    hw += '\n## Sheet B: sort and name (1 mark each)\n\n**Which crime or malware?**\n\n'
    key += '\n## Sheet B\n\n'
    n = 0
    for a, k in CRIMES:
        n += 1
        ok(norm(a) not in seen, a)
        hw += f'{n}. {a}.\n'
        key += f'{n}. {k}.\n'
    hw += '\n**Which defence?**\n\n'
    for a, k in DEFS:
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
