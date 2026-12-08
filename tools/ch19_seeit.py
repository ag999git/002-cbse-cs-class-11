"""Chapter 19 "See it" pages (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O11-O13; O-B approved).
  see-it-name-the-crime.md               Name the crime or the malware: 30 cases (Table 19.7's eleven, then nineteen
                                         more), each term at least twice, never the same answer twice in a row
  see-it-spot-the-phish.md               Spot the phish: 24 messages (12 real, 12 fake) by SMS, email, call and QR code,
                                         every warning sign of a fake one listed, and why a real one is real
  see-it-how-strong-is-this-password.md  How strong is this password?: the estimate is worked out in the visitor's
                                         browser; estimate() below is the Python model of the same rules, and the page
                                         test compares the two on thousands of passwords
The logic is in book/assets/javascripts/ch19-safety.js; the page test is tools/ch19_page_test.js (run at the end).
Run from the repository root:  python tools/ch19_seeit.py"""
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch19_common import ROOT, chapter_md, checks, head, ok, write  # noqa: E402


def script_block(prefix, data, call, controls):
    return (f'<div class="ch12-lab" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':'),
                                                                               ensure_ascii=False) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch19Safety.{call}JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n'
            '</script>\n\n')


def quiz_controls(p):
    return (f'<p id="{p}-count" class="ch12-note"></p><div id="{p}-item"></div><p id="{p}-choices"></p>\n'
            f'<p><button id="{p}-next" class="md-button md-button--primary">Next</button> '
            f'<button id="{p}-again" class="md-button">Start again</button></p>')


# ============================================================== Name the crime or the malware
HK, EH, EV, PH, IT, RW, VI, WO, TR, AD, SP, TL, BU, ST = (
    'Hacking', 'Ethical hacking', 'Eavesdropping', 'Phishing', 'Identity theft', 'Ransomware', 'Virus', 'Worm',
    'Trojan', 'Adware', 'Spyware', 'Cyber troll', 'Cyber bullying', 'Cyber stalking')
CHOICES = [HK, EH, EV, PH, IT, RW, VI, WO, TR, AD, SP, TL, BU, ST]
CASES = [  # the first eleven are Table 19.7's rows of the book, in the book's order
    ('A stranger tries passwords on the store\'s log-in page.', HK, 'Getting in without permission.'),
    ('A security company tests the same page with a signed letter.', EH, 'Written permission, weakness reported.'),
    ('Someone reads what Neha\'s phone sends on the café\'s open Wi-Fi.', EV, 'Listening in while it happens.'),
    ('An SMS "order on hold, pay ₹25" with a look-alike link.', PH, 'A fake trusted sender, a link, an OTP.'),
    ('Asha\'s details are used to apply for a loan.', IT, 'Pretending to be someone.'),
    ('The shop\'s files are scrambled and money is demanded.', RW, 'Locked files, a ransom.'),
    ('A pen drive spreads into more files.', VI, 'Attaches to a file, copies itself.'),
    ('A useful-looking program installs another one.', TR, 'A disguise, installed by the user.'),
    ('Pop-up ads after a free program.', AD, 'Unwanted ads, bundled.'),
    ('Mocking comments to get a reaction.', TL, 'Attention from anyone.'),
    ('Daily threats to one customer.', BU, 'One target, again and again.'),
    ('An app on a phone quietly sends every message and location to a stranger.', SP,
     'Watching in secret and reporting to someone else.'),
    ('Overnight, a program copies itself to every computer of a college network; nobody opened a file.', WO,
     'It spreads over the network by itself.'),
    ('A person keeps making new accounts to follow one girl from site to site, and comments on where she is.', ST,
     'One person followed and watched again and again, so that she feels afraid.'),
    ('A "free match-streaming" app is installed; it streams, and also opens a door for a hacker.', TR,
     'It looked useful and did its job, but hid something harmful.'),
    ('A caller says he is from the bank and asks you to read out the code just sent to you.', PH,
     'A fake trusted name asking for an OTP: phishing by phone (vishing).'),
    ('A school hires an expert to break into its exam server and report the weaknesses.', EH,
     'With written permission, to make the system safer.'),
    ('A college\'s computers show a demand for money; every file is locked.', RW, 'Locked files and a ransom.'),
    ('A document from a pen drive copies itself into every document on the laptop.', VI,
     'Attaches to files and spreads when they are opened.'),
    ('A stranger logs in to your email with a guessed password and reads old mails.', HK,
     'Getting into an account without permission (afterwards, where the mails are stored).'),
    ('A free game shows an advertisement every thirty seconds and has changed the browser\'s home page.', AD,
     'Unwanted advertisements, bundled with a free program.'),
    ('Someone records a video call between two friends as it happens.', EV,
     'Secretly listening in while the communication happens.'),
    ('A fake profile in Kabir\'s name posts embarrassing things to hurt him, every week.', BU,
     'One person targeted again and again (and pretending to be him is an offence too).'),
    ('Strangers post rude jokes under a cricket score to start fights with anyone.', TL,
     'Provoking anyone for attention.'),
    ('A card is applied for in Ravi\'s name with a photo of his identity card he had posted.', IT,
     'His details are used to pretend to be him.'),
    ('A program records every key pressed on a shared computer, passwords included.', SP,
     'A keylogger is spyware: it watches what you type.'),
    ('An email "from the school" asks you to confirm your password through a link to school-support.example.', PH,
     'A sender that only looks like the school\'s, a link, a request for a password.'),
    ('Messages arrive every hour from one person who tracks where you go and threatens your family.', ST,
     'Following and watching one person so that they feel afraid.'),
    ('A new kind of malware spreads from computer to computer through an office network with no help.', WO,
     'No host file and no person needed.'),
    ('Someone breaks into the store\'s server at night and copies the stored orders.', HK,
     'Getting in without permission and copying stored data.'),
]


def crime_page():
    ok(len(CASES) == 30 and len({c[0] for c in CASES}) == 30)
    t = chapter_md()
    for c in CASES[:11]:
        row = '| ' + c[0].rstrip('.') + ' | ' + c[2].rstrip('.') + ' | ' + c[1] + ' |'
        ok(row in t, 'not Table 19.7: ' + row)
    for a in CHOICES:
        ok(sum(1 for c in CASES if c[1] == a) >= 2, f'{a} at least twice')
    for i in range(len(CASES) - 1):
        ok(CASES[i][1] != CASES[i + 1][1], 'no two answers in a row the same')
    data = {'noun': 'Case', 'choices': CHOICES, 'items': [{'text': t_, 'answer': a, 'why': w} for t_, a, w in CASES]}
    md = head('See it: Name the crime or the malware', 'See it, the whole chapter',
              'Thirty short cases. The first eleven are the rows of Table 19.7 of the book; nineteen more follow. '
              'Choose the term, then read the clue that decides')
    md += ('**How to decide.** Ask: *Is it a program?* (then which: does it spread by itself, through files, hide in a '
           'useful program, show ads, watch, or lock?) *Is someone getting in, or listening in?* (hacking, ethical '
           'hacking, eavesdropping) *Is it a fake message, or someone using your details?* (phishing, identity theft) '
           '*Is it about hurting people?* (troll: anyone, for attention; bully: one target; stalker: following one '
           'person).\n\n')
    md += script_block('nc19', data, "quizPage('nc19', ", quiz_controls('nc19'))
    md += '**Press Start again** for the cases in a new order.\n\n'
    write('see-it-name-the-crime.md', md)


# ============================================================== Spot the phish
REAL, FAKE = 'Real', 'Fake'
MSGS = [  # channel, from, text, answer, signs (fake) or why it is real
    ('SMS', 'AX-STORE', 'Your order 4821 has been shipped. Track it in the store\'s app.', REAL, [],
     'No link to tap, no request for details or money: it only tells you to open the app you already have.'),
    ('SMS', 'VK-ST0RE', 'URGENT: Your order is on hold. Pay ₹25 within 30 minutes at store-orders.example or it '
     'will be cancelled.', FAKE, ['A sender that only looks like the store (a zero for the O)',
                                  'Hurry: "within 30 minutes"', 'A look-alike link', 'A small payment to "release" an order'],
     'This is the SMS of Figure 19.2 of the book.'),
    ('SMS', 'AD-BANK', '482913 is your OTP to log in. Do not share it with anyone, including bank staff.', REAL, [],
     'You asked for it by logging in, and it tells you never to share it.'),
    ('Phone call', 'a number you do not know', '"Sir, I am calling from your bank. A fraud is happening on your card. '
     'Read me the code we just sent so that I can block it."', FAKE,
     ['A caller asking for an OTP: no bank ever does', 'Fear ("a fraud is happening")', 'Hurry'],
     'The "code" is the OTP for a payment out of your account.'),
    ('Email', 'results@school.example', 'The Class XI results are now on the school website. Log in from the school\'s '
     'own site as usual.', REAL, [], 'It sends you to the site you already use, and asks for nothing.'),
    ('Email', 'support@school-portal.example', 'Your school account expires today. Click here and enter your password '
     'to keep it.', FAKE, ['A sender address that only looks like the school\'s', 'Hurry: "today"',
                           'A link that asks for your password'],
     'A real school never asks you to send your password by a link.'),
    ('SMS', 'a ten-digit number', 'Congratulations! You have won a phone in our lucky draw. Pay ₹199 delivery at '
     'prize-claim.example.', FAKE, ['A prize for a draw you never entered', 'A fee to receive a prize',
                                    'A link from an unknown number'],
     'You cannot win a draw you did not enter.'),
    ('SMS', 'AX-STORE', 'Refund of ₹499 for order 4821 has been sent to your original payment method. No action '
     'needed.', REAL, [], 'A refund needs no action, no PIN and no OTP from you.'),
    ('QR code on a poster', 'a poster in a market', 'Scan to receive your ₹500 cashback!', FAKE,
     ['A QR code that promises money to you', 'Scanning a payment code and entering a PIN sends money out, not in'],
     'Receiving money never needs your PIN or OTP.'),
    ('Email', 'no-reply@store.example', 'Thank you for your order. Your bill is attached as a PDF. Questions? Use '
     'Help in the store\'s app.', REAL, [],
     'It is from the store\'s own address, asks for nothing, and points to the app.'),
    ('Phone call', 'a number you do not know', '"Your parcel is held at customs. Pay ₹4,500 duty today or a case will '
     'be filed against you."', FAKE, ['A parcel you did not order', 'A threat ("a case will be filed")',
                                     'Hurry: "today"', 'Payment by phone'],
     'Officials do not demand payment by a phone call.'),
    ('SMS', 'AD-BANK', '₹1,200 debited from your account at a shop. Not you? Call the number on the back of your card.',
     REAL, [], 'It sends you to the number on your own card, not to a number or link in the message.'),
    ('Email', 'hr@jobs-fast.example', 'Work from home: ₹2,000 a day for liking videos. Pay ₹999 registration to '
     'start.', FAKE, ['A job that asks you to pay', 'Easy money for little work', 'An unknown sender'],
     'Real employers do not charge to hire you.'),
    ('SMS', 'VM-SCHOOL', 'School will remain closed tomorrow due to heavy rain. Classes resume on Monday.', REAL, [],
     'Information only: no link, no request.'),
    ('SMS', 'a ten-digit number', 'Your electricity will be cut tonight at 9:30 as your last bill is not updated. Call '
     'our officer at once on this number.', FAKE,
     ['A threat with a deadline: "tonight"', 'An unknown number instead of the official app or bill',
      'A call to a number in the message'],
     'Check your bill on the official app or website yourself.'),
    ('Email', 'security@bank.example', 'You logged in from a new device today at 10:42. If this was you, ignore this '
     'message. If not, open the bank\'s app and change your password.', REAL, [],
     'It sends you to the app you already have, with no link to tap.'),
    ('SMS', 'AX-BANKK', 'Your KYC has expired. Your account will be blocked today. Update now: kyc-update.example',
     FAKE, ['A sender name with a letter added', 'Fear: "will be blocked"', 'Hurry: "today"', 'A look-alike link'],
     'Banks ask you to update details in their own app or branch, not through a link in an SMS.'),
    ('Phone call', 'your bank\'s number saved in your phone, which you called yourself', '"How can I help you?" You '
     'ask about a charge; the officer asks for the date and amount of the charge.', REAL, [],
     'You called the number you trust, and you were asked only about the charge, not for an OTP, PIN or password.'),
    ('Email', 'friend.name@mail.example', 'I am stuck abroad and lost my wallet. Please send ₹20,000 at once to this '
     'account; I cannot call.', FAKE, ['A friend\'s name, but a request you cannot check by a call',
                                      'Hurry and a sad story', 'Money to an unknown account'],
     'Call your friend on the number you already have before doing anything: the account may be hacked.'),
    ('SMS', 'AX-STORE', 'Your OTP to confirm the order of ₹1,499 is 739204. Do not share it.', REAL, [],
     'It came because you placed the order, and it tells you not to share it.'),
    ('SMS', 'a ten-digit number', 'Instant loan of ₹50,000 approved! No documents. Install the app: quick-loan.example',
     FAKE, ['An instant loan without checks', 'An app from a link, not the official store', 'An unknown number'],
     'Such apps often take your contacts and photos and then threaten you.'),
    ('Email', 'library@school.example', 'The book you borrowed is due back on Friday. You can renew it at the library '
     'desk.', REAL, [], 'It asks you to act in person, at the library, and asks for nothing.'),
    ('QR code in a message', 'an unknown buyer on a selling site', '"I want your old bicycle. Scan this QR code and '
     'enter your PIN to receive ₹3,000."', FAKE,
     ['A PIN to receive money', 'A QR code sent by a stranger'],
     'Scanning a code and entering your PIN pays money out.'),
    ('SMS', 'VM-SCHOOL', 'The parent-teacher meeting is on Saturday at 10 a.m. in the school hall.', REAL, [],
     'Information only: no link, no request.'),
]


def phish_page():
    ok(len(MSGS) == 24 and len({m[2] for m in MSGS}) == 24)
    ok(sum(1 for m in MSGS if m[3] == FAKE) == 12 and sum(1 for m in MSGS if m[3] == REAL) == 12)
    for m in MSGS:
        ok((m[3] == FAKE) == bool(m[4]), 'a fake message lists its signs; a real one has none: ' + m[2][:40])
        ok(m[3] == REAL or len(m[4]) >= 2, 'at least two signs: ' + m[2][:40])
        ok(not re.search(r'https?://', m[2]), 'no live link in a message')
        for addr in re.findall(r'[a-z0-9.-]+\.[a-z]{2,}', re.sub(r'[\w.]+@', '', m[2] + ' ' + m[1])):
            ok(addr.endswith('.example'), addr)
    ok(len({m[0] for m in MSGS}) == 5)
    items = [{'channel': c, 'from': f, 'text': t, 'answer': a, 'signs': s or None, 'why': w} for c, f, t, a, s, w in MSGS]
    for it in items:
        if it['signs'] is None:
            del it['signs']
    data = {'noun': 'Message', 'choices': [REAL, FAKE], 'items': items}
    md = head('See it: Spot the phish', 'See it, section 19.3',
              'Twenty-four messages by SMS, email, phone call and QR code: half are real, half are fake. Decide, then '
              'see every warning sign')
    md += ('**The five warning signs** (Figure 19.2 of the book): an unknown sender using a trusted name; **hurry**; a '
           '**link** to a look-alike address; a request for a **password, card number, PIN or OTP**; an **offer or a '
           'threat**. A real message usually sends you to the app or the number you already have, and asks for '
           'nothing.\n\n*All the senders, numbers and addresses are made up; every web address ends in `.example`.*\n\n')
    md += script_block('sp19', data, "quizPage('sp19', ", quiz_controls('sp19'))
    md += ('**Remember it:** *Stop. Check. Go to the app yourself.* And: **hurry + link + OTP = fraud.**\n\n')
    write('see-it-spot-the-phish.md', md)


# ============================================================== How strong is this password? (the Python model)
COMMON = ['password', 'qwerty', '123456', '12345678', '123456789', 'iloveyou', 'admin', 'welcome', 'letmein', 'india',
          'cricket', 'monkey', 'dragon', 'football', 'sunshine', 'princess', 'abc123', 'abcdef', 'qwerty123', '111111',
          '000000', 'password1', 'baseball', 'master', 'shadow', 'superman', 'hello', 'freedom', 'whatever', 'mango',
          'krishna', 'ganesh', 'sachin', 'love', 'secret', 'computer', 'school', 'family', 'mobile', 'student']
SWAPS = {'@': 'a', '4': 'a', '3': 'e', '1': 'i', '!': 'i', '0': 'o', '$': 's', '5': 's', '7': 't'}
TAIL = re.compile(r'[0-9!@#$%^&*.?_-]+$')
RATE = 10                     # 10**10 guesses a second: a fast computer cracking a stolen list of passwords
RATE_WORDS = 'ten thousand million guesses a second'
EXAMPLES = ['mango', 'm@ng0', 'MetroMangoChess', 'M3tro7!Mang0!Che$$', 'Rahul2008', 'tecnnology']


def unswap(s):
    return ''.join(SWAPS.get(c, c) for c in s)


def label(L):
    return ('Very weak' if L < 10 else 'Weak' if L < 16 else 'Fair' if L < 19 else 'Strong' if L < 22
            else 'Very strong')


def time_words(ls):
    s = 10 ** ls

    def r(x):
        return math.floor(x + 0.5)
    if s < 1:
        return 'less than a second'
    if s < 60:
        return f'about {r(s)} seconds'
    if s < 3600:
        return f'about {r(s / 60)} minutes'
    if s < 86400:
        return f'about {r(s / 3600)} hours'
    if s < 31536000:
        return f'about {r(s / 86400)} days'
    y = s / 31536000
    if y < 1000:
        return f'about {r(y)} years'
    if y < 1e6:
        return 'thousands of years'
    return 'more than a million years'


def estimate(pw):
    n = len(pw)
    lower = bool(re.search('[a-z]', pw))
    upper = bool(re.search('[A-Z]', pw))
    digit = bool(re.search('[0-9]', pw))
    symbol = any(not re.fullmatch('[A-Za-z0-9]', c) for c in pw)
    pool = 26 * lower + 26 * upper + 10 * digit + 33 * symbol
    L = n * math.log10(pool) if n > 0 else 0
    notes = []
    low = pw.lower()
    m = TAIL.search(low)
    tail = m.group(0) if m else ''
    stem = low[:len(low) - len(tail)]
    word = unswap(stem)
    full = unswap(low)
    hit = None
    if low in COMMON or full in COMMON:
        hit = (0, full != low and low not in COMMON)
    elif stem != '' and word in COMMON:
        hit = (len(tail), word != stem)
    if hit:
        Ld = math.log10(len(COMMON)) + math.log10(50) + hit[0] * math.log10(43)
        L = min(L, Ld)
        notes.append('A common word with common swaps: cracking programs try the swaps too.'
                     if hit[1] else 'A common password or word: it is among the first guesses.')
    elif re.fullmatch(r'[a-z]+(19|20)[0-9]{2}[^a-z0-9]?', low):
        Ln = 5 + 2 + (math.log10(33) if re.search(r'[^a-z0-9]$', low) else 0)
        L = min(L, Ln)
        notes.append('A name or word followed by a year: one of the first patterns tried.')
    if 0 < n < 8:
        notes.append('Shorter than 8 characters.')
    if n >= 15:
        notes.append('Long: length does most of the work.')
    kinds = sum([lower, upper, digit, symbol])
    if n > 0 and kinds == 1:
        notes.append('Only one kind of character.')
    return {'length': n, 'kinds': kinds, 'log10': round(L * 1e6) / 1e6, 'time': time_words(L - RATE),
            'label': label(L), 'notes': notes}


def password_page():
    want = {'mango': 'Very weak', 'm@ng0': 'Very weak', 'MetroMangoChess': 'Very strong',
            'M3tro7!Mang0!Che$$': 'Very strong', 'Rahul2008': 'Very weak', 'tecnnology': 'Weak'}
    for p, lab in want.items():
        ok(estimate(p)['label'] == lab, (p, estimate(p)))
    ok('common swaps' in estimate('m@ng0')['notes'][0])
    ok('year' in estimate('Rahul2008')['notes'][0])
    ok(estimate('P@ssw0rd')['label'] == 'Very weak')
    # the book's Table 19.6 grows stronger at every step
    steps = ['Rahul2008', 'metromango', 'MetroMangoChess', 'Metro7!Mango!Chess']
    ok(steps[0] + ' | ' in chapter_md().replace('`', ''))
    Ls = [estimate(p)['log10'] for p in steps]
    ok(Ls == sorted(Ls) and len(set(Ls)) == 4, Ls)
    data = {'common': COMMON, 'rate': RATE, 'rateWords': RATE_WORDS, 'examples': EXAMPLES}
    md = head('See it: How strong is this password?', 'See it, section 19.5',
              'Type a made-up password: the page counts its length and kinds of character, looks for common words, '
              'swaps and years, and estimates how long a fast cracking computer would need')
    md += ('!!! warning "Type a made-up password, never your real one"\n\n    The estimate is worked out by this page '
           'inside your own browser: nothing you type is stored or sent anywhere. Even so, a real password should never '
           'be typed into any page except the one it belongs to.\n\n')
    buttons = ' '.join(f'<button id="pw19-ex{i}" class="md-button">{e}</button>' for i, e in enumerate(EXAMPLES))
    controls = ('<p><label>Password: <input type="text" id="pw19-input" autocomplete="off" spellcheck="false" '
                'size="32"></label></p>\n<p>Try: ' + buttons + '</p>')
    md += script_block('pw19', data, 'passwordPage(', controls)
    md += ('## How the estimate is made\n\n1. **The kinds of character** give the size of the "alphabet" a cracking '
           'program must try: 26 small letters, 26 capitals, 10 digits, 33 symbols. A password of *n* characters from an '
           'alphabet of *p* has p<sup>n</sup> possibilities.\n'
           '2. **But cracking programs try the likely ones first:** common passwords and words, the same words with the '
           'common swaps (`@` for `a`, `0` for `o`, `$` for `s` …) and with digits or a symbol added, and a name followed '
           'by a year. If the password is one of these, the estimate drops to the few thousand or few million guesses '
           'such a list needs.\n'
           f'3. **The time** assumes a fast computer trying {RATE_WORDS} against a stolen list of scrambled passwords. A '
           'website that locks the account after a few wrong tries is far slower to attack, which is why the store\'s '
           'log-in page of section 19.1 had to be fixed.\n\n'
           'The estimate is a guide, not a guarantee: a password you have used on another site, or written down, can '
           'leak however long it is. **Use a different password for each important account, and turn on two-factor '
           'authentication.**\n\n')
    write('see-it-how-strong-is-this-password.md', md)
    return data


def sample_passwords(k=5000):
    rnd = random.Random(19)
    alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*.?_- ~'
    out = list(EXAMPLES) + COMMON + [w.capitalize() + y for w in COMMON[:20] for y in ('2008', '1999!', '123')]
    out += [unswap(w)[::-1] for w in COMMON] + ['', ' ', 'a', 'अ', 'पासवर्ड123', 'Rahul2008!', 'p@ssw0rd', '1234']
    for _ in range(k):
        kind = rnd.random()
        if kind < 0.4:
            pw = ''.join(rnd.choice(alphabet) for _ in range(rnd.randint(1, 24)))
        elif kind < 0.7:
            w = rnd.choice(COMMON)
            w = ''.join(rnd.choice([c, {v: k_ for k_, v in SWAPS.items()}.get(c, c)]) for c in w)
            pw = w + ''.join(rnd.choice('0123456789!@#$') for _ in range(rnd.randint(0, 4)))
            if rnd.random() < 0.3:
                pw = pw.capitalize()
        else:
            pw = rnd.choice(['rahul', 'neha', 'asha', 'kabir']) + str(rnd.randint(1950, 2030)) + rnd.choice(['', '!', '#', 'x'])
        out.append(pw)
    return out


crime_page()
phish_page()
pdata = password_page()
pws = sample_passwords()
model = [estimate(p) for p in pws]
(ROOT / 'tools' / 'ch19_pw_cases.json').write_text(json.dumps({'data': pdata, 'cases': pws, 'want': model},
                                                              ensure_ascii=False), encoding='utf-8')
r = subprocess.run(['node', 'tools/ch19_page_test.js'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
(ROOT / 'tools' / 'ch19_pw_cases.json').unlink()
print(r.stdout.strip(), r.stderr.strip()[-600:])
ok(r.returncode == 0 and 'bad 0' in r.stdout, 'page test failed')
print('see-it:', checks[0], 'checks, 0 wrong')
