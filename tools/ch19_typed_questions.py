"""Chapter 19 questions by type, online (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O19; Sumita Arora's
solved-problem ideas as new cases in our own settings; NCERT's exercises in our own words). About 200 questions on 9
pages in book/unit-3/019-ch19-cyber-crime-safety-and-it-act/questions/. Every question has its answer with the reason.
MCQ answers are placed by a seeded shuffle (spread over (a)-(d)); every option set is checked for repeats; true/false
about half true; assertion-reason answers use all four letters. None repeats a printed question (rule 6.37). No company,
brand or app names, and no section number of the IT Act (checked by ch19_common.page_check).
22 Dec 2026, book v7: 50 items that came to repeat a printed question replaced (V7 below; plan ch19-online-plan-v7-1.md).
Run from the repository root:  python tools/ch19_typed_questions.py"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch19_common import D, checks, not_printed, ok, page_check, printed_questions  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
PRINTED = printed_questions()
ok(len(PRINTED) >= 25, f'printed questions found: {len(PRINTED)}')
TITLE = 'Chapter 19: Cyber Crime, Cyber Safety, Malware and the IT Act'


def page(name, title, intro, body, n):
    head = (f'# {TITLE}: {title} ({n})\n\n*Chapter 19 · Questions (online). {intro} The difficulty (E easy, M medium, '
            'H hard) and the section of the book are given in brackets. None of these repeats a question printed in '
            'the book.*\n\n')
    text = head + body
    page_check(name, text)
    (Q / name).write_text(text, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


# ============================================================== 01 MCQ (40)
MCQ = [
    ('A crime in which a computer is used as the tool is', 'cheating a person out of money by phone calls and messages',
     ['a power cut in a city', 'a broken laptop screen', 'losing a pen drive by accident'],
     'The phone or computer is the means of the crime.', 'E', '19.1'),
    ('Getting into a computer or an account without the owner\'s permission is', 'hacking',
     ['ethical hacking', 'encryption', 'authentication'], 'Without permission it is hacking.', 'E', '19.1'),
    ('An ethical hacker differs from a cracker mainly in having', 'the owner\'s written permission',
     ['better tools', 'a faster computer', 'more followers'], 'Permission is the line between a job and a crime.', 'E',
     '19.1'),
    ('A hacker who breaks in without permission but then tells the owner is called a', 'grey hat',
     ['white hat', 'black hat', 'blue hat'], 'Still illegal: no permission was given before.', 'M', '19.1'),
    ('Reading the data a laptop sends over a café\'s open Wi-Fi, as it travels, is', 'eavesdropping',
     ['phishing', 'ransomware', 'trolling'], 'Listening in while the communication happens.', 'E', '19.1'),
    ('The best defence against eavesdropping is', 'encryption', ['a bigger screen', 'deleting cookies',
                                                                 'a faster network'],
     'Scrambled data means nothing to the listener.', 'E', '19.1'),
    ('Malware is short for', 'malicious software', ['mail software', 'main hardware', 'manual software'],
     'Software written on purpose to harm.', 'E', '19.2'),
    ('Which malware attaches itself to a file and spreads when the file is opened?', 'virus',
     ['worm', 'adware', 'spyware'], 'A virus needs a host file.', 'E', '19.2'),
    ('Which malware spreads over a network by itself, with no host file?', 'worm',
     ['virus', 'trojan', 'adware'], 'A worm crawls from computer to computer on its own.', 'E', '19.2'),
    ('A program that looks useful but hides a harmful one is a', 'trojan', ['worm', 'firewall', 'cookie'],
     'Named after the wooden horse of Troy.', 'E', '19.2'),
    ('Spyware that records every key pressed is a', 'keylogger', ['firewall', 'proxy', 'browser'],
     'It captures passwords as they are typed.', 'E', '19.2'),
    ('An antivirus is useful only if it is', 'updated regularly', ['installed twice', 'switched off at night',
                                                                   'kept on a pen drive'],
     'It knows only the malware in its last update.', 'E', '19.2'),
    ('A firewall checks', 'the traffic entering and leaving a computer or network', ['the spelling of emails',
                                                                                     'the battery of a phone',
                                                                                     'the size of files'],
     'It blocks what its rules do not allow.', 'M', '19.2'),
    ('An antivirus belongs to which kind of software?', 'utility (system software)',
     ['application software', 'a programming language', 'a compiler'], 'It looks after the computer (Chapter 2).', 'M',
     '19.2'),
    ('A message pretending to be from your bank, asking for your card number through a link, is', 'phishing',
     ['eavesdropping', 'ransomware', 'a worm'], 'A fake trusted sender with a hook.', 'E', '19.3'),
    ('Phishing by SMS is called', 'smishing', ['vishing', 'spoofing', 'pharming'], 'SMS + phishing.', 'M', '19.3'),
    ('Phishing by phone calls is called', 'vishing', ['smishing', 'snooping', 'spamming'], 'Voice + phishing.', 'M',
     '19.3'),
    ('Making a message look as if it came from someone else is called', 'spoofing', ['backing up', 'encrypting',
                                                                                     'authenticating'],
     'A false name, number or address.', 'M', '19.3'),
    ('An OTP should be shared with', 'no one', ['the bank\'s officer who calls', 'a delivery person',
                                                'a customer-care executive'],
     'No genuine person ever asks for it.', 'E', '19.3'),
    ('Using someone\'s details to take a loan in their name is', 'identity theft', ['trolling', 'adware',
                                                                                    'ethical hacking'],
     'Pretending to be them.', 'E', '19.3'),
    ('Malware that scrambles files and demands money is', 'ransomware', ['adware', 'a worm', 'a firewall'],
     'The money is the ransom.', 'E', '19.3'),
    ('The real cure for ransomware is', 'a disconnected backup made before the attack',
     ['paying quickly', 'restarting the computer', 'a bigger hard disk'],
     'Paying is no guarantee; a disconnected copy survives.', 'M', '19.3'),
    ('A person who posts provoking comments to get a reaction from anyone is a', 'cyber troll',
     ['cyber bully', 'white hat', 'cracker'], 'Attention from anyone.', 'E', '19.4'),
    ('Repeatedly sending threats to one particular person is', 'cyber bullying', ['trolling', 'phishing',
                                                                                  'eavesdropping'],
     'One target, again and again.', 'E', '19.4'),
    ('Following and watching one person online again and again so that they feel afraid is', 'cyber stalking',
     ['ethical hacking', 'spamming', 'encryption'], 'The book names it in 19.4.', 'M', '19.4'),
    ('The first thing to do when you are bullied online is to', 'keep the evidence (screenshots)',
     ['delete every message', 'reply angrily', 'share the messages in a group'],
     'Without evidence no one can act.', 'E', '19.4'),
    ('"https" and a lock in the address bar mean that', 'the connection is encrypted',
     ['the site is genuine', 'the site is free', 'the site has no ads'],
     'The lock does not prove who is at the other end.', 'M', '19.5'),
    ('Private (incognito) browsing hides your activity from', 'the next person who uses the same device',
     ['the websites you visit', 'your internet provider', 'your school\'s network'],
     'It keeps no history on the device; the network still sees it.', 'M', '19.5'),
    ('A proxy hides your IP address from', 'the website', ['the proxy itself', 'everyone', 'nobody'],
     'The proxy\'s own log still keeps you.', 'M', '19.5'),
    ('A VPN scrambles your traffic between your device and', 'the VPN server', ['the website\'s log', 'your screen',
                                                                                 'the keyboard'],
     'The café\'s Wi-Fi sees only scrambled data.', 'M', '19.5'),
    ('Which of these is the strongest password?', 'Tile7!River!Lamp', ['Rahul2008', 'password', 'P@ssw0rd'],
     'Long, unrelated words with a number and symbols; the others are on every cracking list.', 'E', '19.5'),
    ('A password and an OTP sent to your phone are an example of', 'two-factor authentication',
     ['one factor used twice', 'encryption', 'a firewall'], 'Know and have: two different kinds.', 'E', '19.5'),
    ('Your fingerprint is a factor of the kind', 'something you are', ['something you know', 'something you have',
                                                                       'something you share'],
     'Know, have, are.', 'E', '19.5'),
    ('Keeping information readable only by the people it is meant for is', 'confidentiality',
     ['availability', 'spamming', 'phishing'], 'The third part of cyber safety in the syllabus.', 'E', '19.5'),
    ('Scrambling data with a key so that only the right key can read it is', 'encryption',
     ['compression', 'backup', 'formatting'], 'It makes confidentiality possible on a network.', 'E', '19.5'),
    ('India\'s IT Act came into force in', '2000', ['1990', '2008', '2015'],
     'The Information Technology Act, 2000; amended in 2008.', 'E', '19.6'),
    ('The IT Act was amended in', '2008', ['2001', '2012', '2020'], 'The amendment added many offences.', 'E', '19.6'),
    ('A digital signature is checked with the signer\'s', 'public key', ['private key', 'password', 'OTP'],
     'The private key signs; anyone can check with the public key.', 'H', '19.6'),
    ('India\'s helpline for money lost to cyber fraud is', '1930', ['100', '112', '1098'],
     'Call it at once, with your bank.', 'E', '19.6'),
    ('India\'s National Cybercrime Reporting Portal is', 'cybercrime.gov.in', ['cyber-help.example', 'report.example',
                                                                              'police-portal.example'],
     'The official portal (the others are made-up names).', 'E', '19.6'),
]


def mcq():
    body = ''
    letters = 'abcd'
    spots = [0] * 4
    places = [0, 1, 2, 3] * (len(MCQ) // 4 + 1)
    random.Random(19).shuffle(places)
    for k, (q, right, wrong, why, d, s) in enumerate(MCQ, 1):
        ok(len(wrong) == 3 and len(set([right] + wrong)) == 4, q)
        pos = places[k - 1]
        opts = wrong[:]
        opts.insert(pos, right)
        spots[pos] += 1
        not_printed(q, PRINTED)
        body += (f'**Q{k}.** {q} ' + ' '.join(f'({letters[i]}) {o}' for i, o in enumerate(opts)) + tag(d, s) + '\n\n'
                 f'**Answer.** ({letters[pos]}) {right}. *Why:* {why}\n\n')
    ok(len(MCQ) == 40 and min(spots) >= 8, spots)
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, len(MCQ))


# ============================================================== 02 fill in (25)
FILL = [
    ('A crime in which a computer, phone or network is the target or the tool is a ______.', 'Cyber crime',
     'The book\'s definition.', 'E', '19.1'),
    ('A non-ethical hacker is also called a ______.', 'Cracker', 'Or a black hat.', 'E', '19.1'),
    ('Ethical hacking is done with the owner\'s ______ permission.', 'Written', 'Given before, in writing.', 'E', '19.1'),
    ('Looking through stored data without permission, rather than listening in as it happens, is called ______.',
     'Snooping', 'Eavesdropping is in real time; snooping is on stored data.', 'M', '19.1'),
    ('A ______ needs a host file; a ______ does not.', 'Virus; worm', 'A worm spreads by itself.', 'E', '19.2'),
    ('Malware that fills the screen with unwanted advertisements is ______.', 'Adware', 'It shouts ads.', 'E', '19.2'),
    ('Malware that secretly sends your activity to someone else is ______.', 'Spyware', 'It watches.', 'E', '19.2'),
    ('An antivirus compares files with a list of known malware patterns called ______.', 'Signatures',
     'Hence it must be updated.', 'M', '19.2'),
    ('A ______ can be a program on a computer or a separate device, often built into the router.', 'Firewall',
     'Software or hardware firewall.', 'M', '19.2'),
    ('Phishing comes from the word ______: a bait and a hook.', 'Fishing', 'The bait is the message, the hook the link.',
     'E', '19.3'),
    ('An OTP stands for ______.', 'One-time password', 'It works once, for a few minutes.', 'E', '19.3'),
    ('Ransomware demands money called a ______.', 'Ransom', 'To unlock the files.', 'E', '19.3'),
    ('A backup must be ______ after it is made, so that ransomware cannot reach it.', 'Disconnected',
     'Ransomware scrambles every connected drive.', 'E', '19.3'),
    ('Using a person\'s details to get treatment or insurance in their name is ______ identity theft.', 'Medical',
     'The three kinds: financial, criminal, medical.', 'M', '19.3'),
    ('"Do not feed the ______" means do not reply to provoking comments.', 'Troll', 'A reply is what a troll wants.',
     'E', '19.4'),
    ('A person who sees bullying happen but is not the target is a ______.', 'Bystander',
     'Most students meet bullying this way.', 'E', '19.4'),
    ('Cyber safety has three parts: safely browsing the web, identity protection and ______.', 'Confidentiality',
     'The syllabus\'s three parts.', 'E', '19.5'),
    ('HTTPS stands for HyperText Transfer Protocol ______.', 'Secure', 'The data is encrypted on the way.', 'E', '19.5'),
    ('Checking that you really are who you say you are is called ______.', 'Authentication',
     'It uses factors: know, have, are.', 'E', '19.5'),
    ('In two-factor authentication, the two proofs must be of ______ kinds.', 'Different',
     'A password and a PIN are both "know".', 'M', '19.5'),
    ('A ______ hides your IP address from the website but sees everything you ask for.', 'Proxy',
     'It moves your footprint to its own log.', 'M', '19.5'),
    ('A digital signature is made with the signer\'s ______ key.', 'Private', 'Checked with the public key.', 'M', '19.6'),
    ('The IT Act gives legal recognition to electronic records and ______.', 'Electronic transactions',
     'Its first job (electronic commerce).', 'E', '19.6'),
    ('A police unit that deals with cyber crime is called a cyber ______.', 'Cell', 'A complaint can be made there.',
     'E', '19.6'),
    ('After money is lost to a fraud, the first two calls are to ______ and your bank.', '1930',
     'At once; then the portal.', 'E', '19.6'),
]


def fill_in():
    body = ''
    for k, (q, a, why, d, s) in enumerate(FILL, 1):
        ok('______' in q, q)
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q}{tag(d, s)}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    ok(len(FILL) == 25)
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, len(FILL))


# ============================================================== 03 true or false (30)
TF = [
    ('A cyber crime can be committed from another country.', True, 'The criminal can sit anywhere.', 'E', '19.1'),
    ('Hacking with the owner\'s written permission is a crime.', False, 'That is ethical hacking, a profession.', 'E',
     '19.1'),
    ('A grey hat\'s break-in is legal if the weakness is reported afterwards.', False,
     'Permission must come before.', 'M', '19.1'),
    ('Eavesdropping happens while a communication is taking place.', True, 'That is what separates it from snooping.',
     'E', '19.1'),
    ('Encryption is a defence against eavesdropping.', True, 'The listener sees only scrambled data.', 'E', '19.1'),
    ('A worm needs a person to open a file before it can spread.', False, 'It spreads over the network by itself.', 'E',
     '19.2'),
    ('A virus can travel on a pen drive.', True, 'In an infected file that is copied.', 'E', '19.2'),
    ('Adware usually comes bundled with a free program.', True, 'As with the coupon finder in the book.', 'E', '19.2'),
    ('An antivirus with an old update can miss new malware.', True, 'It knows only the patterns in its list.', 'E',
     '19.2'),
    ('A firewall removes viruses from files you open.', False, 'It checks traffic; an antivirus checks files.', 'M',
     '19.2'),
    ('Every kind of malware copies itself.', False, 'A trojan, adware and spyware do not.', 'M', '19.2'),
    ('A genuine bank may ask you to read out an OTP on the phone.', False, 'No genuine person ever asks for it.', 'E',
     '19.3'),
    ('Phishing can arrive by SMS, email or a phone call.', True, 'Smishing, phishing, vishing.', 'E', '19.3'),
    ('Identity theft and phishing are the same thing.', False, 'Phishing steals the details; identity theft uses them.',
     'M', '19.3'),
    ('A backup drive that is always connected is safe from ransomware.', False,
     'Ransomware scrambles every connected drive.', 'E', '19.3'),
    ('Ransomware can arrive with a pirated program.', True, 'As at the shop next door in the book.', 'E', '19.3'),
    ('A troll usually targets one person again and again.', False, 'That is a bully; a troll wants anyone\'s reaction.',
     'E', '19.4'),
    ('Deleting a bully\'s messages at once is the best first step.', False, 'Keep the evidence first.', 'E', '19.4'),
    ('Liking or forwarding a mocking post helps the bully.', True, 'It spreads the post and the hurt.', 'E', '19.4'),
    ('Private browsing hides your activity from your internet provider.', False,
     'Only from the next person on the same device.', 'M', '19.5'),
    ('A proxy\'s own log can keep your IP address and what you asked for.', True, 'It hides you only from the website.',
     'M', '19.5'),
    ('A VPN company can see your traffic.', True, 'It takes the place of the café and your provider.', 'M', '19.5'),
    ('A long password of unrelated words is stronger than a short one full of symbols.', True,
     'Length does most of the work.', 'M', '19.5'),
    ('A password and a PIN together are two-factor authentication.', False, 'Both are "something you know".', 'M',
     '19.5'),
    ('Updates close weaknesses that hackers use.', True, 'That is why the book says update.', 'E', '19.5'),
    ('The IT Act applies only to offences committed inside India.', False,
     'It also applies to such an offence committed outside India, if it involves a computer or network in India.', 'M', '19.6'),
    ('The IT Act recognises digital signatures.', True, 'Electronic records are signed with a key pair.', 'E', '19.6'),
    ('A cyber crime can be reported only at a police station.', False,
     'Also on cybercrime.gov.in or at a cyber cell.', 'E', '19.6'),
    ('The sooner a fraud is reported, the better the chance of stopping the money.', True,
     'Hence 1930 and the bank at once.', 'E', '19.6'),
    ('Under the IT Act, using another person\'s password is an offence.', True, 'Identity theft.', 'E', '19.6'),
]


def true_false():
    ok(len(TF) == 30 and abs(sum(1 for _, t, *_ in TF if t) - 15) <= 1, 'about half true')
    body = ''
    for k, (q, t, why, d, s) in enumerate(TF, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q}{tag(d, s)}\n\n**Answer.** {"True" if t else "False"}. *Why:* {why}\n\n'
    return page('03-true-false.md', 'True or false', 'One mark each.', body, len(TF))


# ============================================================== 04 assertion and reason (15)
AR = [
    ('Ethical hacking is legal.', 'It is done with the owner\'s written permission.', 'a',
     'Permission is what makes it legal.', 'E', '19.1'),
    ('Eavesdropping is a cyber crime.', 'It needs a virus on the victim\'s computer.', 'c',
     'R is false: eavesdropping needs only access to the communication, for example an open Wi-Fi network.', 'M', '19.1'),
    ('A worm can slow down a whole network.', 'A worm copies itself from computer to computer by itself.', 'a',
     'Thousands of copies and their traffic slow the network.', 'M', '19.2'),
    ('A trojan is installed by the user.', 'A trojan copies itself into other files.', 'c',
     'R is false: that is a virus.', 'M', '19.2'),
    ('An antivirus must be updated regularly.', 'New malware appears every day.', 'a',
     'Its list must include the new patterns.', 'E', '19.2'),
    ('A firewall can be a separate device.', 'Spyware sends your activity to someone else.', 'b',
     'Both are true, but R says nothing about firewalls.', 'M', '19.2'),
    ('Phishing messages often create a sense of hurry.', 'People in a hurry do not stop to check.', 'a',
     'Hurry is a hook.', 'E', '19.3'),
    ('Paying the ransom always brings the files back.', 'The criminal may never send the key.', 'd',
     'A is false; R is true and is the reason A is false.', 'M', '19.3'),
    ('A disconnected backup survives ransomware.', 'Ransomware scrambles only drives connected when it strikes.', 'a',
     'The unplugged drive is out of its reach.', 'M', '19.3'),
    ('A troll wants a reaction.', 'Trolls target one person again and again.', 'c',
     'R is false: that is a bully.', 'E', '19.4'),
    ('A bystander should save the evidence.', 'Screenshots help the school, the platform or the police to act.', 'a',
     'Evidence makes action possible.', 'E', '19.4'),
    ('A site with a lock is always genuine.', 'HTTPS encrypts the connection.', 'd',
     'A is false (a phishing site can have a lock); R is true.', 'M', '19.5'),
    ('Two-factor authentication protects an account whose password has been stolen.',
     'The thief also needs the second factor, such as the phone.', 'a', 'One stolen factor is not enough.', 'E', '19.5'),
    ('Private browsing makes you anonymous on the internet.', 'It keeps no history on the device.', 'd',
     'A is false: the network and the websites still see you; R is true.', 'M', '19.5'),
    ('The IT Act gives legal recognition to electronic records.', 'It was amended in 2008.', 'b',
     'Both are true, but the amendment does not explain the recognition.', 'M', '19.6'),
]


def assertion_reason():
    ok(len(AR) == 15 and {x[2] for x in AR} == set('abcd'))
    body = ('*Choose: (a) both A and R are true, and R is the correct explanation of A; (b) both are true, but R is not '
            'the correct explanation; (c) A is true, R is false; (d) A is false, R is true.*\n\n')
    for k, (a, r, ans, why, d, s) in enumerate(AR, 1):
        not_printed(a, PRINTED)
        body += f'**Q{k}.** **A:** {a} **R:** {r}{tag(d, s)}\n\n**Answer.** ({ans}). *Why:* {why}\n\n'
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(AR))


# ============================================================== 05 short answer (20)
SHORT = [
    ('In what two ways can a computer be part of a cyber crime? Give an example of each.',
     'As the **target** (someone breaks into a store\'s system to steal customer details) or as the **tool** (someone '
     'uses a phone to cheat a person out of money).', 'E', '19.1', 2),
    ('Name the three ways a hacker usually gets in.', 'By guessing or stealing a password; through a weakness in a '
     'program that has not been updated; by tricking a person into letting them in.', 'E', '19.1', 2),
    ('Differentiate between eavesdropping and snooping.', 'Eavesdropping is listening in **while** a communication '
     'happens; snooping is looking through data that is **stored**, often later.', 'M', '19.1', 2),
    ('Write two signs that a phone may have malware.', 'Any two: it becomes slow; ads appear outside apps; new apps you '
     'did not install; the battery drains fast or it is warm when idle; data use rises; messages sent in your name.',
     'E', '19.2', 2),
    ('Differentiate between a virus and a trojan.', 'A virus attaches itself to files and copies itself when they are '
     'opened; a trojan looks like a useful program, is installed by the user, and does not copy itself.', 'E', '19.2', 2),
    ('What is adware? How does it usually arrive?', 'Malware that shows unwanted advertisements (pop-ups, a changed '
     'home page); it usually comes bundled with a free program.', 'E', '19.2', 2),
    ('What is a keylogger? Give one way to protect against it.', 'Spyware that records every key pressed, capturing '
     'passwords. Two-factor authentication (a stolen password alone is not enough), or not logging in on shared '
     'computers.', 'M', '19.2', 2),
    ('Differentiate between an antivirus and a firewall.', 'An antivirus finds and removes malware in files and '
     'programs; a firewall checks traffic entering and leaving a computer or network and blocks what its rules do not '
     'allow.', 'M', '19.2', 2),
    ('List the five warning signs of a phishing message.', 'An unknown sender using a trusted name; hurry; a link to a '
     'look-alike address; a request for a password, card number, PIN or OTP; an offer or a threat.', 'E', '19.3', 2),
    ('What should you do with an SMS that says your account will be blocked today unless you update your details '
     'through a link?', 'Do not click or reply; open the bank\'s own app or type its address yourself and check there; '
     'report the message.', 'E', '19.3', 2),
    ('Name the three kinds of identity theft with an example of each.', 'Financial (a loan in your name), criminal '
     '(your name given when someone is caught), medical (treatment claimed in your name).', 'M', '19.3', 2),
    ('Why should one not pay a ransom?', 'The criminal may never send the key, or may ask for more; paying also funds '
     'the next attack. Restore from a disconnected backup and report it.', 'E', '19.3', 2),
    ('What is cyber stalking? Give two things a stalker may do.', 'Following and watching one person online again and '
     'again so that they feel afraid. Any two: collect their details, follow them from site to site, send repeated '
     'messages, track where they are, threaten them.', 'M', '19.4', 2),
    ('Give two things a bystander should not do, and two things they should do, when a classmate is bullied online.',
     'Should not: join in, like, laugh at or forward. Should: save the evidence, support the person privately, tell a '
     'trusted adult or report it.', 'E', '19.4', 2),
    ('Why is a public Wi-Fi network risky? Give one precaution.', 'Anyone on an open network may see what devices on it '
     'send (eavesdropping). Do not log in to a bank or pay on it; use only https sites, or a VPN.', 'E', '19.5', 2),
    ('What is the difference between a proxy and a VPN?', 'Both hide your IP address from the website; a VPN also '
     'encrypts the traffic between your device and its server, so the local network sees only scrambled data.', 'M',
     '19.5', 2),
    ('Give three rules for a strong password.', 'Long (three or more unrelated words); not about you (no name or birth '
     'year); different for every important account; numbers and symbols help on top of length.', 'E', '19.5', 2),
    ('Explain the three factors of authentication with an example of each.', 'Something you know (a PIN), something '
     'you have (your phone, which receives an OTP), something you are (your fingerprint).', 'E', '19.5', 2),
    ('What is a digital signature, and what does the IT Act use it for?', 'An electronic signature made with the '
     'signer\'s private key and checked with the public key; the Act uses it to authenticate electronic records.', 'M',
     '19.6', 2),
    ('List the six steps of reporting a cyber crime.', 'Stop; save the evidence; money lost? If yes, call 1930 and the '
     'bank at once; report on cybercrime.gov.in (or a police station or cyber cell); change your passwords and tell a '
     'trusted adult.', 'E', '19.6', 2),
]


def short_answer():
    body = ''
    for k, (q, a, d, s, m) in enumerate(SHORT, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(SHORT) == 20)
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, len(SHORT))


# ============================================================== 06 long answer (8)
LONG = [
    ('What is hacking? Explain ethical and non-ethical hacking, and the hacker in between, with an example of each.',
     '**Hacking** is getting into a computer, account or network without permission. An **ethical hacker** (white hat) '
     'is hired by the owner, works with written permission and reports weaknesses (a school\'s expert testing its exam '
     'server). A **non-ethical hacker** (black hat, cracker) breaks in to steal, damage or show off and keeps the '
     'weakness (a stranger trying thousands of passwords). A **grey hat** breaks in without permission and tells the '
     'owner afterwards: still illegal, because permission must come first.', 'E', '19.1', 4),
    ('Explain virus, worm, trojan, adware and spyware, with how each arrives and what each does.',
     'Virus: attaches to a file, spreads when it is opened; corrupts files. Worm: spreads over a network by itself; '
     'slows networks. Trojan: disguised as a useful program, installed by the user; installs hidden malware. Adware: '
     'bundled with free programs; shows unwanted ads and may track you. Spyware: hidden in a program or link; secretly '
     'sends your activity to someone else (a keylogger records keys).', 'M', '19.2', 5),
    ('What is phishing? How do phishing, identity theft and ransomware differ? How can each be prevented?',
     '**Phishing** is a fake message from a trusted name that steals details or money; prevent it by not clicking, and '
     'going to the app yourself. **Identity theft** uses stolen details to pretend to be you; prevent it by guarding '
     'your details and using 2FA. **Ransomware** locks files for money; prevent harm with a disconnected backup, '
     'official software and an updated antivirus.', 'M', '19.3', 4),
    ('Compare trolling and bullying online by their target, aim and repetition, and explain what a target and a '
     'bystander should do.',
     'A troll provokes anyone for attention; a bully targets one person again and again. Target: do not reply, keep '
     'evidence, block, report, tell an adult, and report threats or private photos to the police. Bystander: do not '
     'join in, save evidence, support the person, tell an adult.', 'E', '19.4', 4),
    ('Explain the three parts of cyber safety in the syllabus, with two habits for each.',
     '**Safe browsing:** type addresses yourself; download only from official stores; update; check https. **Identity '
     'protection:** strong, different passwords; never share an OTP or PIN; 2FA. **Confidentiality:** lock devices; log '
     'out on shared computers; give apps only needed permissions; encryption.', 'E', '19.5', 4),
    ('Compare private browsing, anonymous browsing, a proxy and a VPN: what each hides and what it does not.',
     'Private browsing hides your activity only from the next user of the device. Anonymous browsing hides your IP from '
     'websites, not what you type or who you are if you log in. A proxy hides your IP from the website, not from the '
     'proxy. A VPN encrypts traffic to its server, hiding it from the local network and your provider, not from the VPN '
     'company.', 'H', '19.5', 4),
    ('What is the IT Act, 2000? State its two purposes and name four offences it covers.',
     'India\'s law for electronic records and cyber crime (amended 2008). Purposes: legal recognition of electronic '
     'records and transactions (with digital signatures), and defining and punishing cyber offences. Offences: getting '
     'into a computer or copying data without permission; using another\'s password or identification; cheating by '
     'pretending to be someone; sharing private images without consent; obscene material; cyber terrorism.', 'E',
     '19.6', 4),
    ('Your aunt receives a call from a "bank officer" and money leaves her account after she reads out a code. Explain '
     'what happened and what she should do, step by step.',
     'It was phishing by phone (vishing): the code was the OTP for a payment, and the Act calls this cheating by '
     'pretending to be someone. Steps: stop; save evidence (call log, SMS, transaction IDs); call 1930 and the bank at '
     'once to block the card or UPI; report on cybercrime.gov.in; change passwords; never share an OTP again.', 'M',
     '19.6', 5),
]


def long_answer():
    body = ''
    for k, (q, a, d, s, m) in enumerate(LONG, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(LONG) == 8)
    return page('06-long-answer.md', 'Long-answer questions', 'Four or five marks each, as shown.', body, len(LONG))


# ============================================================== 07 case studies (12)
CASES = [
    ('After Rohit searches for running shoes once, advertisements for shoes follow him on every site he visits. (i) '
     'How do sites know? (ii) Name two ways to reduce this. (Based on an idea in a reference book, in our words.)',
     '(i) Cookies and trackers in his browser (Chapter 17) tell advertisers what he searched. (ii) Reject cookies on '
     'unknown sites, clear cookies, use private browsing on a shared device.', 'E', '19.5'),
    ('Nisha\'s classmates mock her in the class group, and one of them messages her every night and follows all her '
     'accounts. (i) Name the two wrongs. (ii) What should Nisha do? (Based on an idea in a reference book, in our '
     'words.)', '(i) Cyber bullying and cyber stalking. (ii) Do not reply; keep screenshots; block and report; tell a '
     'trusted adult; report the stalking to the police.', 'M', '19.4'),
    ('Atharv leaves the school computer without logging out. A classmate posts rude messages from his account. (i) '
     'What wrong did the classmate commit? (ii) What should Atharv have done? (Based on NCERT\'s exercise, in our '
     'words.)', '(i) Using another\'s account without permission (identity theft and unauthorised access). (ii) Log '
     'out and lock the screen before leaving.', 'E', '19.5'),
    ('An SMS from "your bank" says your account will be frozen unless you update your details through a link. (i) Is it '
     'genuine? (ii) Give two clues. (Based on NCERT\'s exercise, in our words.)', '(i) No, it is phishing. (ii) Hurry '
     '("frozen"); a link asking for details; banks do not ask for details by SMS.', 'E', '19.3'),
    ('The Wi-Fi at Kabir\'s home still has the password printed on the router. (i) What could a neighbour do? (ii) What '
     'should Kabir do? (Based on NCERT\'s exercise, in our words.)', '(i) Use the internet in his name and try to see '
     'traffic from the family\'s devices. (ii) Set a long, new Wi-Fi password, change the router\'s settings password, '
     'and turn on updates.', 'M', '19.5'),
    ('A shop\'s computers suddenly show a message: "Your files are locked. Pay in 48 hours." (i) What is this? (ii) Give '
     'three things the owner should do.', '(i) Ransomware. (ii) Disconnect the computers from the network; do not pay; '
     'report it; restore from a disconnected backup after wiping the computers.', 'E', '19.3'),
    ('Five problems and five protections: match them. Problems: (1) a stolen password, (2) a café\'s open Wi-Fi, (3) a '
     'pirated program, (4) unknown cookies, (5) a lost phone. Protections: (A) a screen lock, (B) 2FA, (C) official '
     'stores, (D) a VPN or https only, (E) reject cookies. (Based on an idea in a reference book, in our words.)',
     '1–B, 2–D, 3–C, 4–E, 5–A.', 'M', '19.5'),
    ('A "customer-care executive" asks Ravi to install an app so he can "help with a refund". (i) What is the danger? '
     '(ii) What should Ravi do?', '(i) The app may let the cheat see or control his phone, like a trojan, and capture '
     'OTPs. (ii) Refuse, hang up, and contact the company only through its own app.', 'M', '19.6'),
    ('A college\'s network becomes very slow; a program is found on many computers that nobody installed. (i) Which '
     'malware is likely? (ii) Name two defences.', '(i) A worm. (ii) Updates on every computer, a firewall, an updated '
     'antivirus.', 'M', '19.2'),
    ('Priya finds that a loan has been taken in her name. She had once posted a photo of her identity card. (i) Name the '
     'crime. (ii) How did her post help it? (iii) What should she do?', '(i) Identity theft (financial). (ii) The card '
     'gave her details to anyone who saw it. (iii) Inform the lender and her bank, report on cybercrime.gov.in, and '
     'never post identity documents.', 'M', '19.3'),
    ('A school hires a company to test its result server. The company breaks in and gives a report. Another person breaks '
     'in the same week and changes marks. Compare the two.', 'The company is ethical hacking: written permission, '
     'weakness reported. The other is hacking, a crime: no permission, data changed.', 'E', '19.1'),
    ('Arun uses one password for his email, his bank and his games. A game site leaks its passwords. (i) What is the '
     'risk? (ii) Give two fixes.', '(i) Criminals try the leaked password on his email and bank. (ii) A different '
     'password for every important account; two-factor authentication.', 'E', '19.5'),
]


def case_study():
    body = ''
    for k, (q, a, d, s) in enumerate(CASES, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [3]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(CASES) == 12)
    return page('07-case-study.md', 'Case studies', 'Three marks each.', body, len(CASES))


# ============================================================== 08 name the crime (20)
NAME = [
    ('A message "your parcel is held, pay ₹30" with a link to parcel-help.example.', 'Phishing (smishing)', 'A fake trusted name, a link, money.'),
    ('A program on a shared computer records everything typed.', 'Spyware (a keylogger)', 'It watches and records keys.'),
    ('A stranger breaks into a hospital\'s records system.', 'Hacking', 'Getting in without permission.'),
    ('Someone reads the messages on your phone while you are away from your desk.', 'Snooping', 'Stored data, without permission.'),
    ('A free wallpaper app also installs a program that lets a hacker in.', 'Trojan', 'Disguised, installed by the user.'),
    ('Every document on a laptop is locked with a demand for money.', 'Ransomware', 'Locked files, a ransom.'),
    ('A person makes a fake profile of a classmate to mock her every day.', 'Cyber bullying', 'One target, again and again.'),
    ('Someone posts insults under a film review to make everyone angry.', 'Cyber trolling', 'Anyone, for attention.'),
    ('A call: "I am from the bank, tell me your PIN to stop a fraud."', 'Phishing (vishing)', 'A fake trusted name asking for a PIN.'),
    ('A program copies itself through a company\'s network overnight.', 'Worm', 'By itself, over the network.'),
    ('A file from a pen drive infects other files on the laptop.', 'Virus', 'Attaches to files and spreads.'),
    ('Pop-up ads after installing a free video player.', 'Adware', 'Bundled ads.'),
    ('A bank tester breaks into the bank\'s app with written permission.', 'Ethical hacking', 'Permission, weakness reported.'),
    ('A video call is recorded secretly as it happens.', 'Eavesdropping', 'In real time.'),
    ('Your photo and name are used to open an account in your name.', 'Identity theft', 'Pretending to be you.'),
    ('A person follows one girl from site to site and comments on where she goes.', 'Cyber stalking', 'Following and watching one person.'),
    ('An email that looks like the school\'s asks for your password through a link.', 'Phishing', 'A look-alike sender and a link.'),
    ('A grade-changing program is planted on the school server by an outsider.', 'Hacking (and malware)', 'Without permission, data changed.'),
    ('A website is flooded with requests from thousands of computers until it stops.', 'DDoS attack', 'Many computers, one target (Sometimes asked).'),
    ('Typing the store\'s right address still opens a fake site.', 'Pharming', 'The name-to-address step was tampered with (Sometimes asked).'),
]


def name_crime():
    ok(len(NAME) == 20)
    body = '*Which crime or malware? Then read the clue that decides.*\n\n'
    for k, (t, a, why) in enumerate(NAME, 1):
        body += f'**Q{k}.** {t}{tag("M", "19.1–19.4")}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    return page('08-name-the-crime.md', 'Name the crime or the malware', 'One mark each.', body, len(NAME))


# ============================================================== 09 which defence? (15)
DEF = [
    ('Your password was stolen in a data leak.', 'Two-factor authentication (and change the password)', 'The thief still needs your phone.'),
    ('You must use a café\'s open Wi-Fi.', 'Use only https sites, or a VPN; do not pay or log in to the bank', 'Scrambled data means nothing to a listener.'),
    ('Your laptop shows a ransom note.', 'A disconnected backup', 'Restore from it; do not pay.'),
    ('A new kind of malware appears.', 'An updated antivirus', 'Its list must have the new pattern.'),
    ('A free app asks for your contacts and messages.', 'Deny the permissions it does not need', 'Give apps only what they need.'),
    ('A message asks you to click a link to "verify" your account.', 'Open the app yourself; do not click', 'Stop. Check. Go to the app yourself.'),
    ('Strangers might join your home network.', 'A strong Wi-Fi password and a changed router password', 'Keeps them off your network.'),
    ('Someone might see your history on a shared computer.', 'Private browsing, and log out', 'No history or cookies left behind.'),
    ('A pen drive from a stranger.', 'Scan it before opening', 'It may carry a virus.'),
    ('Traffic from outside tries to connect to your computer.', 'A firewall', 'It blocks what its rules do not allow.'),
    ('You are being bullied in a group.', 'Keep the evidence, block, report, tell an adult', 'Evidence makes action possible.'),
    ('A caller asks for your OTP.', 'Refuse and hang up', 'No genuine person asks for it.'),
    ('Your phone is lost.', 'A screen lock (PIN or fingerprint)', 'Keeps the data confidential.'),
    ('You want your messages to be readable only by your friend.', 'Encryption', 'Only the right key reads it.'),
    ('Money has left your account after a fraud.', 'Call 1930 and your bank at once', 'The sooner, the better the chance.'),
]


def which_defence():
    ok(len(DEF) == 15)
    body = '*Which defence fits each danger? Then read why.*\n\n'
    for k, (t, a, why) in enumerate(DEF, 1):
        body += f'**Q{k}.** {t}{tag("E", "19.2–19.6")}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    return page('09-which-defence.md', 'Which defence?', 'One mark each.', body, len(DEF))


# ============================================================== book v7 (22 Dec 2026): repeats replaced
# Plan ch19-online-plan-v7-1.md, O-E and O-I ("approved as recommended"). Book v7 prints 54 questions (v6: 29), so 50
# items of these pages came to repeat a printed question (part 3 of the plan, read by hand). Each is replaced here by a
# new item of the same type and section; the old stem is named by its start, and must match exactly one item. Six of
# the new items practise the new printed shapes on other data (O-I): the discrepancy (C6), the match (C11), "would you
# share it with ...?" (C3), "what does the IT Act provide against it?" (L7), the four-mark case in parts (L8), and "four
# points you would tell" (C4).
V7 = {
    'MCQ': [
        ('An antivirus is useful only if it is',
         ('A program arrives as an email attachment named invoice.pdf.exe. It is most likely',
          'a trojan dressed up as a document', ['a genuine bill', 'a firewall update', 'a backup of your files'],
          'Its real ending is .exe: a program pretending to be a PDF, waiting for you to open it.', 'M', '19.2')),
        ('An antivirus belongs to which kind of software?',
         ('Malware most often gets into a phone through', 'an app installed from a link in a message',
          ['charging it with its own charger', 'turning on aeroplane mode', 'a new screen protector'],
          'Links and apps from outside the official store are among the ways in of Figure 19.1.', 'E', '19.2')),
        ('Malware that scrambles files and demands money is',
         ('Which of these is most likely to bring ransomware onto a laptop?',
          'a cracked copy of a paid game from an unknown site',
          ['an update from the laptop\'s maker', 'a photo taken with its camera', 'a video call with a friend'],
          'Pirated programs are one of the ways ransomware gets in.', 'E', '19.3')),
        ('"https" and a lock in the address bar mean that',
         ('Before typing a card number on a shopping site, the first thing to check is',
          'that the address is spelt exactly as the real one',
          ['the colour of the page', 'how many pictures it has', 'the time on the clock'],
          'A look-alike address can look real at a glance; read it letter by letter.', 'E', '19.5')),
        ('Private (incognito) browsing hides your activity from',
         ('Anonymous browsing differs from private browsing because it', 'hides your IP address from the sites you visit',
          ['keeps no history on the device', 'makes your passwords stronger', 'removes malware'],
          'Private browsing only leaves nothing on the device; anonymous browsing passes through other computers to '
          'hide your address.', 'M', '19.5')),
        ('A password and an OTP sent to your phone are an example of',
         ('Which pair is NOT two-factor authentication?', 'a password and a security question',
          ['a password and an OTP on your phone', 'a PIN and a fingerprint', 'a bank card and its PIN'],
          'A password and an answer are both things you know: one kind, used twice.', 'M', '19.5')),
        ('India\'s helpline for money lost to cyber fraud is',
         ('If money was lost, a complaint on the national cyber crime portal needs',
          'the transaction ID and the amount',
          ['the name of your school', 'your last exam marks', 'the colour of your phone'],
          'The portal\'s list: date and time, details, an ID, the bank, the transaction ID and the amount.', 'E',
          '19.6')),
    ],
    'FILL': [
        ('A non-ethical hacker is also called',
         ('A company\'s written rules that invite outsiders to find its weaknesses, for a reward, are called a ______ '
          'programme.', 'Bug bounty', 'The rules give the permission in advance.', 'M', '19.1')),
        ('A ______ needs a host file',
         ('An antivirus that watches what a program does, not only its signature, can catch malware that is ______.',
          'New (not yet in its list)', 'Signatures cover only known malware.', 'M', '19.2')),
        ('Malware that fills the screen',
         ('Before installing an app, check the ______ it asks for, and refuse those it does not need.', 'Permissions',
          'An app that wants your contacts for no reason may be spyware.', 'E', '19.2')),
        ('An OTP stands for',
         ('An OTP works for only a few ______ and for one use.', 'Minutes',
          'That is why a cheat calls and asks for it at once.', 'E', '19.3')),
        ('A backup must be ______ after it is made',
         ('Phishing through a QR code on a poster or in a message is called ______ phishing.', 'QR',
          'The code opens a payment or log-in page you did not expect.', 'M', '19.3')),
        ('HTTPS stands for',
         ('A ______ hides your IP address from a website and also scrambles your traffic up to its own server.',
          'VPN', 'A proxy only stands in for you; a VPN also scrambles.', 'E', '19.5')),
        ('The IT Act gives legal recognition to electronic records and',
         ('The IT Act applies also to an offence committed ______ India by any person.', 'Outside',
          'A criminal abroad who attacks a computer in India is covered.', 'E', '19.6')),
        ('After money is lost to a fraud, the first two calls',
         ('Before reporting, save ______ of the messages, numbers and links as evidence.', 'Screenshots',
          'A deleted message cannot be shown to the police.', 'E', '19.6')),
    ],
    'TF': [
        ('Hacking with the owner\'s written permission',
         ('Copying a few files from someone\'s laptop without permission is not hacking if nothing is deleted.', False,
          'Getting in and copying without permission is already the wrong.', 'E', '19.1')),
        ('A worm needs a person to open a file',
         ('Malware can reach a phone only through an email attachment.', False,
          'Also pirated apps, links in messages, pen drives and fake advertisements.', 'E', '19.2')),
        ('An antivirus with an old update',
         ('Spyware can work for weeks without the owner noticing anything.', True,
          'It watches quietly; not being noticed is its aim.', 'E', '19.2')),
        ('Private browsing hides your activity from your internet provider',
         ('A proxy scrambles everything you send to it.', False,
          'A proxy only stands in for you; a VPN scrambles.', 'M', '19.5')),
    ],
    'AR': [
        ('A trojan is installed by the user.',
         ('Adware is a kind of malware.', 'Adware always destroys the files on a computer.', 'c',
          'R is false: adware fills the screen with advertisements; it does not destroy files.', 'M', '19.2')),
        ('An antivirus must be updated regularly.',
         ('A hacker can get in through a program that has not been updated.',
          'Updates close the weaknesses that hackers use.', 'a',
          'An old program keeps a weakness that an update would have closed.', 'E', '19.1')),
        ('Paying the ransom always brings the files back.',
         ('Identity theft needs a hacker to break into a computer.',
          'Details can also come from what people post about themselves.', 'd',
          'A is false: details also come from posts, lost phones and data leaks; R is true.', 'M', '19.3')),
        ('A disconnected backup survives ransomware.',
         ('A QR code that says it will send you money is a fraud.', 'Scanning a QR code is only for making payments.',
          'a', 'To receive money you scan nothing; the code opens a payment out of your account.', 'E', '19.3')),
        ('A site with a lock is always genuine.',
         ('A VPN hides your traffic from the VPN company.',
          'A VPN scrambles the traffic between your device and the VPN server.', 'd',
          'A is false: the VPN company unscrambles your traffic and can see it; R is true.', 'M', '19.5')),
        ('Private browsing makes you anonymous on the internet.',
         ('A password of four common unrelated words is weak because it has no symbols.',
          'Length matters more than symbols.', 'd',
          'A is false: its length makes it strong; R is true.', 'M', '19.5')),
        ('The IT Act gives legal recognition to electronic records.',
         ('The IT Act recognises digital signatures.', 'The IT Act applies also to an offence committed outside India that involves a computer or network in India.',
          'b', 'Both are true, but where the Act applies does not explain what it recognises.', 'E', '19.6')),
    ],
    'SHORT': [
        ('What is adware? How does it usually arrive?',
         ('Why should you install apps only from the official store?',
          'Apps from links and unknown sites may carry a trojan, adware or spyware; the official store checks apps, '
          'removes harmful ones and sends their updates.', 'E', '19.2', 2)),
        ('Why should one not pay a ransom?',
         ('Give two differences between phishing and identity theft.',
          '**Phishing** is a trick to **steal** details (a fake message or page); **identity theft** is **using** stolen '
          'details to pretend to be the person (a loan in their name). Phishing is one way to get the details; identity '
          'theft can also follow a data leak or a lost phone.', 'M', '19.3', 2)),
        ('Why is a public Wi-Fi network risky?',
         ('Give two reasons why a password should be changed from time to time.',
          'It may have leaked in a data breach without your knowing; someone may have seen it typed or written down. '
          'If a site you use reports a leak, change it at once, and wherever you used it.', 'E', '19.5', 2)),
    ],
    'LONG': [
        ('What is hacking? Explain ethical and non-ethical hacking',
         ('What is eavesdropping? How is it different from snooping and from hacking? Give a case and one defence for '
          'each.',
          '**Eavesdropping** is secretly listening to or reading a communication **while it happens**: a person on a '
          'hotel\'s open Wi-Fi reads what other laptops send; defence: https sites or a VPN. **Snooping** is looking '
          'through **stored** data without permission: reading the messages on a phone left unlocked; defence: a screen '
          'lock. **Hacking** is **getting into** a computer or an account without permission: logging in to someone\'s '
          'email with a guessed password; defence: a strong password and two-factor authentication.', 'M', '19.1', 4)),
        ('Compare trolling and bullying online',
         ('What is cyber stalking? How is it different from cyber bullying, and what should the person being stalked do?',
          '**Cyber stalking** is following and watching one person online, again and again, so that they feel afraid: '
          'collecting their details, commenting on where they are, making new accounts when blocked. A bully **shames '
          'or hurts** one person; a stalker wants **control** over them, often with their movements. **What to do:** '
          'stop sharing live locations and make accounts private; keep screenshots with dates; block and report every '
          'account; tell the family; report it to the police on cybercrime.gov.in, because it can lead to harm.',
          'M', '19.4', 4)),
        ('What is the IT Act, 2000? State its two purposes',
         ('Give an example of each, and say what the IT Act provides against it: (a) hacking into a shop\'s billing '
          'computer (b) sharing a classmate\'s private photo that was taken secretly.',
          '(a) A stranger logs in to the shop\'s billing computer from outside and copies the customer list. The Act '
          'punishes getting into a computer and copying its data without the owner\'s permission (imprisonment, a fine '
          'or both), and the person must pay the owner compensation for the damage. (b) A photo taken secretly in a '
          'changing room is shared in a group. The Act punishes capturing or sharing private images of a person '
          'without consent, with imprisonment and a fine.', 'E', '19.6', 4)),
        ('Your aunt receives a call from a "bank officer"',
         ('Rehan downloads a game "mod" from a forum. A week later his game account and his email are taken over, and '
          'his friends get messages from "him" asking for money. (a) Which malware most likely came with the mod? [1] '
          '(b) How did it get his passwords? [1] (c) Which two cyber crimes followed? [1] (d) Give two things he should '
          'do now. [1]',
          '(a) A trojan carrying a **keylogger** (spyware). (b) It recorded the keys he typed when he logged in, and sent '
          'them to the criminal. (c) **Hacking** (getting into his accounts without permission) and **identity theft** '
          '(pretending to be him to cheat his friends). (d) Any two: from a clean device, change the passwords and turn '
          'on two-factor authentication; remove the mod and scan with an updated antivirus (or reset the computer); warn '
          'his friends not to pay; report on cybercrime.gov.in.', 'M', '19.2, 19.6', 4)),
    ],
    'CASES': [
        ('Atharv leaves the school computer',
         ('Ira\'s phone opens with a four-digit PIN. (i) Why should it not be 1234 or her year of birth? (ii) Would she '
          'share the PIN with her parents, her best friend, a phone-repair shop and a classmate? Justify. (iii) Name one '
          'more lock she can add.',
          '(i) Such PINs are guessed first. (ii) Her parents: yes, for her safety. Her best friend and a classmate: no, '
          'because a PIN opens all her accounts and messages. The repair shop: no; she can back up and take her accounts '
          'off the phone, or stay while it is repaired. (iii) A fingerprint or face lock.', 'E', '19.5')),
        ('An SMS from "your bank" says your account will be frozen',
         ('A message offers your cousin a job: "Work from home, ₹3,000 a day. Pay ₹999 to register: jobs-now.example." '
          'Write four points you would tell your cousin about such offers.',
          '1. A genuine employer does not ask you to pay to get a job. 2. A big promise and a hurry are the signs of a '
          'fraud. 3. Do not click the link or send money or documents; check the company yourself. 4. If money has gone, '
          'call 1930 at once and report on cybercrime.gov.in.', 'E', '19.3')),
        ('The Wi-Fi at Kabir\'s home',
         ('Your grandmother writes all her passwords in a notebook kept beside the computer. (i) What is the risk? (ii) '
          'Suggest a better way to remember them. (iii) Which one password matters most, and why?',
          '(i) Anyone in the house or a visitor can read them and open every account. (ii) A sentence-based password for '
          'each account, or a password manager locked with one strong password. (iii) Her email password: it can reset '
          'all the others.', 'E', '19.5')),
        ('A shop\'s computers suddenly show a message',
         ('A message says: "Your electricity will be cut tonight at 9:30 pm. Pay your bill now: power-bill-update.example." '
          'The power company\'s own site is power.example. (i) What is the discrepancy? (ii) What would the link probably '
          'do? (iii) Which cyber crime is it?',
          '(i) The link is not the power company\'s own address, though it uses its name. (ii) Open a fake payment page '
          'that takes the card details and the OTP. (iii) Phishing (smishing, by SMS).', 'E', '19.3')),
        ('A school hires a company to test its result server',
         ('Match each term with its meaning, and give one protection for any two of them: (1) trojan (2) troll (3) '
          'smishing (4) ransomware; (a) a person who posts provoking comments for a reaction (b) phishing by SMS (c) a '
          'program that looks useful but hides a harmful one (d) malware that locks files for money.',
          '1–(c), 2–(a), 3–(b), 4–(d). Protections, any two: a trojan: install only from the official store; a troll: '
          'do not reply, block and report; smishing: do not click links in messages, open the app yourself; ransomware: '
          'a disconnected backup.', 'E', '19.1–19.4')),
    ],
    'NAME': [
        ('Every document on a laptop is locked',
         ('An email shows the principal\'s name as the sender, but it came from a stranger\'s address.',
          'Spoofing (a part of phishing)', 'A faked sender.')),
        ('A call: "I am from the bank, tell me your PIN',
         ('A message from a friend\'s account, which a stranger has taken over, asks you to send ₹2,000 at once.',
          'Identity theft', 'Someone pretends to be your friend.')),
        ('Pop-up ads after installing a free video player',
         ('A program quietly sends the photos on a phone to a stranger\'s server.', 'Spyware', 'It watches and reports.')),
        ('A bank tester breaks into the bank\'s app',
         ('A student finds a weakness in the school website and, without asking, breaks in to "prove" it, then tells '
          'the principal.', 'Hacking (a grey hat)', 'No permission before.')),
        ('A video call is recorded secretly',
         ('A stranger connects to your home computer over the internet and opens your files.', 'PC intrusion (hacking)',
          'Getting into a personal computer without permission.')),
        ('An email that looks like the school\'s asks for your password',
         ('A poster in a mall has a QR code that promises a ₹100 gift but opens a payment page.', 'Phishing (QR phishing)',
          'A gift that needs a payment.')),
        ('A website is flooded with requests',
         ('Without its owner knowing, a home computer is one of thousands used to flood a website.',
          'Malware (the computer is part of a botnet)', 'Infected devices used in a DDoS attack (Sometimes asked).')),
    ],
    'DEF': [
        ('You must use a café\'s open Wi-Fi.',
         ('Someone at the next desk can see your screen as you type.', 'Cover the screen while typing, and lock it when '
          'you leave', 'What is seen need not be hacked.')),
        ('Your laptop shows a ransom note.',
         ('Your files must survive even if the laptop is stolen.', 'A backup kept in another place',
          'A copy beside the laptop is stolen with it.')),
        ('A message asks you to click a link to "verify"',
         ('A pop-up says your phone has five viruses and to install a cleaner now.',
          'Close it; install nothing; scan with your own updated antivirus', 'The pop-up itself may be the malware.')),
        ('Strangers might join your home network.',
         ('An email attachment named results.zip comes from an unknown sender.',
          'Do not open it; delete it, or scan it first with an updated antivirus', 'Attachments are a way in for malware.')),
        ('Money has left your account after a fraud.',
         ('Your email account shows a log-in from a city you have never visited.',
          'Change the password at once, log out of all devices and turn on two-factor authentication',
          'Someone else has your password.')),
    ],
}


def _swap(lst, name):
    for start, new in V7[name]:
        hits = [i for i, item in enumerate(lst) if item[0].startswith(start)]
        ok(len(hits) == 1, f'{name}: {start!r} matches {len(hits)} items')
        lst[hits[0]] = new


for _name, _lst in (('MCQ', MCQ), ('FILL', FILL), ('TF', TF), ('AR', AR), ('SHORT', SHORT), ('LONG', LONG),
                    ('CASES', CASES), ('NAME', NAME), ('DEF', DEF)):
    _swap(_lst, _name)
ok(sum(len(v) for v in V7.values()) == 50, 'fifty items replaced')


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-name-the-crime.md', 'Name the crime or the malware'),
            ('09-which-defence.md', 'Which defence?')]
    t = (f'# {TITLE}: questions\n\n*Chapter 19 · Questions (online). {sum(counts)} questions with answers, by type. '
         'None repeats a question printed in the book. Three are based on ideas in a reference book, rewritten in our own '
         'words; NCERT\'s exercises for these lines are printed in the book.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n\n'
         'Also: the [Name the crime](../see-it-name-the-crime.md), [Spot the phish](../see-it-spot-the-phish.md) and '
         '[How strong is this password?](../see-it-how-strong-is-this-password.md) pages.\n')
    page_check('questions/index.md', t)
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              name_crime(), which_defence()]
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
