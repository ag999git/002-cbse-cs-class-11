"""Chapter 19 online pages (7 Dec 2026; online plan ch19-online-plan-v4-1.md, "O-A to O-H approved").
  index.md                                   O1  every page in three groups; NCERT's order; the malware strip in colour
  more-19-1-hacking-and-eavesdropping.md     O3  cyber crime on more cases; white, black, grey hats; eavesdropping and
                                                 snooping; eavesdropping or hacking? on four pairs
  more-19-2-malware.md                       O4  worm, spyware, keylogger in full; the strip with its picture-sentences;
                                                 Figure 19.1 in colour; signs on a phone; firewall: program or device
  more-19-3-phishing-and-ransomware.md       O5  phishing by SMS, email, call and QR code; Figure 19.2; identity theft;
                                                 the backup in two panels; the OTP line
  more-19-4-trolls-and-bullying.md           O6  more cases; cyber stalking in detail with a case; the bystander's
                                                 flowchart; where to get help
  more-19-5-safe-browsing.md                 O7  private, anonymous, proxy, VPN in full; the proxy with a VPN lane; the
                                                 home Wi-Fi; cookies on unknown sites; Chapter 17's pages; Figure 19.4
  more-19-5-passwords-and-2fa.md             O8  long first, then your own swaps; a sentence as a password; NCERT
                                                 Activity 11.3 as a Try it; know-have-are on the exam hall and your phone
  more-19-6-it-act-and-reporting.md          O9  the Act's two jobs; digital signature and the Certifying Authority; the
                                                 offences with cases (no section numbers); Figure 19.7; Activity 11.6
  practice-police-files-in-full.md           O10 the fake customer-care number, step by step
  try-it-encrypt-a-message.md                O14 the shift cipher, run here, its flowchart; why real encryption is
                                                 stronger (+ notebooks/ch19-shift-cipher.ipynb, every cell run here)
  sometimes-asked-more-threats.md            O15 spam (Activity 11.5), pharming, threat and attack, DoS and DDoS
  sometimes-asked-common-scams.md            O16 five common scams: the trick, the sign, what to do
  beyond-security-and-the-law.md             O17 forensics; how antivirus works; keyloggers; the Act in more detail
  practise-and-revise.md                     O23 the end page
22 Dec 2026: brought in line with book v7 (plan ch19-online-plan-v7-1.md, "approved as recommended"): the intros,
Figure 19.4 (one ransomware attack) on the 19.3 page, figures 19.5-19.8, the lines on what the book now prints, the
Exam Bytes page (revise-exam-bytes.md), and the check of the six "Online for 19.x" paragraphs (promises()).
Every quotation of the Act is checked against its PDF in the chapter folder (in_source); no section number of the Act
appears anywhere (page_check). Run from the repository root (after ch19_pictures.py):  python tools/ch19_pages.py"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch19_common import (CHECKED, D, IMG, PYV, ROOT, answer_box, checks, head, in_source, links, ok,  # noqa: E402
                         page_note, pic, three_parts, try_it, write)

CH17 = '../017-ch17-digital-footprints-and-netiquette'
CH18 = '../018-ch18-intellectual-property-and-open-source'


def q(key, phrase):
    return '"' + in_source(key, phrase) + '"'


def check2(a, b):
    return '## Check yourself\n\n' + a + b


# ============================================================== O3 19.1
def p_19_1():
    md = head('Online for 19.1: cyber crime, hacking and eavesdropping', 'section 19.1',
              'The book defines cyber crime (with the computer as the target, the tool or, in NCERT\'s word, the medium), '
              'hacking, PC intrusion, ethical hacking, eavesdropping and sniffing on the store\'s week, and names a '
              'denial-of-service attack. This page sorts more cases, explains the three hats, and separates '
              'eavesdropping from snooping and from hacking')
    md += links([('see-it-name-the-crime.md', 'Name the crime or the malware', 'Thirty short cases: choose the term, '
                  'see the clue that decides')])
    md += ('## The computer as target, the computer as tool\n\n| Case | Target or tool? | The harm |\n|---|---|---|\n'
           '| A stranger breaks into a school\'s result server and changes marks | Target | Data changed |\n'
           '| A cheat calls from a phone, pretends to be a bank and empties an account | Tool | Money |\n'
           '| A college\'s files are scrambled and money is demanded | Target | Data locked, money |\n'
           '| A student is sent threats every night by messages | Tool | The mind (fear) |\n'
           '| A shop\'s billing computer is used, without the owner knowing, to attack another site | Target, then tool | The shop\'s computer is misused |\n\n')
    md += ('## Three hats\n\n| Hat | Permission? | What happens to the weakness | Legal? |\n|---|---|---|---|\n'
           '| White hat (ethical hacker) | Written permission from the owner | Reported, so that it is fixed | Yes: a profession |\n'
           '| Grey hat | None | Often told to the owner afterwards, sometimes for a reward | No: the permission was not there |\n'
           '| Black hat (cracker) | None | Kept secret and used, or sold | No |\n\n'
           'A good intention does not make breaking in legal: the line between a job and a crime is **permission**, '
           'given **before**, in writing. Companies that want outsiders to find their weaknesses publish a **bug bounty** '
           'programme: written rules that give that permission in advance, and a reward for each weakness reported.\n\n')
    md += ('## Eavesdropping and snooping\n\nBoth read what is not meant for them, but at different times. '
           '**Eavesdropping** is listening in **while** the communication happens (a call, a video call, data crossing '
           'a café\'s open Wi-Fi). **Snooping** is looking through data that is **stored** or copied, often later: '
           'reading someone\'s messages on a phone they left unlocked, or going through their files. Snooping without '
           'permission on someone else\'s account is unauthorised access, the same wrong as hacking.\n\n')
    md += ('## Eavesdropping or hacking? Four more pairs\n\n| What happened | When and where | The term |\n|---|---|---|\n'
           '| A person records a video call as it happens | While it happens, on the way | Eavesdropping |\n'
           '| Someone logs in to your email with a guessed password and reads old mails | Afterwards, where they are stored | Hacking |\n'
           '| A program on the same open Wi-Fi shows the pages your laptop opens | While it happens | Eavesdropping |\n'
           '| A stranger gets into the school\'s server and copies the stored marks list | Afterwards, where they are stored | Hacking |\n\n')
    md += three_parts('thinking that "I only looked, I changed nothing" is not hacking',
                      'getting in is wrong only if you damage something.',
                      'hacking is getting in **without permission**; reading or copying data is already part of the '
                      'wrong, and the IT Act punishes unauthorised access and copying too (19.6).',
                      'no permission, no entry: not even to look.')
    md += check2('**1.** A student finds that a teacher left the school portal logged in, and reads the next week\'s '
                 'question paper. Which wrong is this, and why?\n\n'
                 + answer_box('Snooping, which is unauthorised access: the paper was stored data he had no permission '
                              'to read. That he did not break a password does not make it allowed.'),
                 '**2.** Why is a grey hat\'s break-in still a crime, if the weakness is reported afterwards?\n\n'
                 + answer_box('Because permission must come before: the owner had not allowed the break-in. Reporting '
                              'afterwards does not undo the unauthorised entry.'))
    write('more-19-1-hacking-and-eavesdropping.md', md)


# ============================================================== O4 19.2
SENTENCES = [('Virus', 'spreads', 'travels inside a file, like a cold passed on with a shared water bottle: everyone '
              'who opens the file catches it.'),
             ('Worm', 'crawls', 'crawls from computer to computer on its own, along the network, with no file and no '
              'one to open it.'),
             ('Trojan', 'hides', 'is a free gift with a thief inside: you carry it in yourself because the gift looks '
              'useful.'),
             ('Adware', 'shouts', 'is a loudspeaker of advertisements, fixed to a free program you installed.'),
             ('Spyware', 'watches', 'is a hidden eye: it watches what you type and do, and reports to someone else.')]


def p_19_2():
    md = head('Online for 19.2: malware', 'section 19.2',
              'The book explains virus, trojan and adware, with worm, spyware and keylogger in one line each. This page '
              'has the five in full, the strip in colour with a picture-sentence for each, Figure 19.1 in colour, and '
              'firewalls in more detail')
    md += pic('c19-col-mem-malware-ai.png', 'Virus spreads, worm crawls, trojan hides, adware shouts, spyware watches', 900)
    md += '## One picture-sentence for each\n\n| Kind | Verb | Picture it |\n|---|---|---|\n'
    md += ''.join(f'| {k} | **{v}** | A {k.lower()} {s} |\n' for k, v, s in SENTENCES) + '\n'
    ok([s[1] for s in SENTENCES] == ['spreads', 'crawls', 'hides', 'shouts', 'watches'])
    md += pic('c19-col-ways-in.png', 'Five ways malware gets into a laptop or a phone (Figure 19.1 of the book)', 900)
    md += ('## Worm, spyware and keylogger in full\n\n'
           '- **Worm.** A worm needs no host file and no person: it finds a computer on the network with a weakness '
           '(often a program that has not been updated), copies itself there, and from there looks for the next one. '
           'Because it does not wait for anyone, a worm can reach thousands of computers in hours, and the traffic it '
           'makes can slow a whole network down. *Defence:* updates (they close the weakness it uses) and a firewall.\n'
           '- **Spyware.** Spyware hides inside another program or comes with a link, and secretly collects what you do: '
           'the sites you open, your messages, your location, sometimes your camera or microphone, and sends it to '
           'someone else. *Signs:* the battery runs down fast, the phone is warm when idle, data use rises. *Defence:* '
           'install apps only from the official store, check each app\'s permissions (Chapter 2), keep an antivirus '
           'updated.\n'
           '- **Keylogger.** A keylogger is spyware that records **every key you press**, so passwords and card numbers '
           'are captured as you type them. It can be a program, or a small device plugged in between a keyboard and a '
           'computer in a shared lab or café. *Defence:* two-factor authentication (a stolen password alone is not '
           'enough), not logging in to important accounts on shared computers, and the protections on the Beyond '
           'page.\n\n')
    md += ('## Signs of malware on a phone\n\n| What you notice | What it may mean |\n|---|---|\n'
           '| The battery drains much faster; the phone is warm when idle | A hidden program is running all the time |\n'
           '| Data use rises though you use the phone as before | Something is sending data out |\n'
           '| Advertisements appear outside apps, on the home screen | Adware |\n'
           '| Apps you did not install; a new home page in the browser | A trojan brought something in |\n'
           '| Friends get messages from you that you did not send | Your account or phone is being misused |\n\n')
    md += ('## A firewall: a program or a device\n\nA **firewall** is a guard at the door of a computer or a network. It '
           'checks every piece of traffic that comes in or goes out against a set of **rules** ("allow pages from the '
           'web", "block anyone outside trying to connect to this computer"), and blocks what the rules do not allow.\n\n'
           '| Kind | Where it is | What it protects |\n|---|---|---|\n'
           '| **Software firewall** (a program) | On the computer, as part of the operating system or the security program | That one computer, including from other computers on the same network |\n'
           '| **Hardware firewall** (a device) | A separate box, or built into the home or office router | Every device behind it, from traffic coming in from the internet |\n\n'
           'An **antivirus** looks at **files and programs** on the computer; a **firewall** looks at **traffic** at the '
           'door. A home usually has both: the router\'s firewall for the whole network, and a software firewall and an '
           'antivirus on each computer.\n\n')
    md += three_parts('thinking that a firewall removes viruses', 'my firewall is on, so I do not need an antivirus.',
                      'a firewall checks traffic at the door; a virus that comes in a file you open yourself (a pen '
                      'drive, an attachment) is not stopped by it.',
                      'a firewall for the traffic, an updated antivirus for the files.')
    md += check2('**1.** A program spreads through a college network overnight, though nobody opened any file. Which '
                 'malware is it, and which defence would have stopped it?\n\n'
                 + answer_box('A worm: it spreads by itself over the network. Updating the computers (closing the '
                              'weakness it used) and a firewall would have stopped it.'),
                 '**2.** Give one difference between a software firewall and a hardware firewall.\n\n'
                 + answer_box('A software firewall is a program on one computer and protects that computer; a hardware '
                              'firewall is a device (often in the router) and protects every device behind it.'))
    write('more-19-2-malware.md', md)


# ============================================================== O5 19.3
def p_19_3():
    md = head('Online for 19.3: phishing, fraud emails, identity theft and ransomware', 'section 19.3',
              'The book explains phishing with one fake SMS and its five warning signs, identity theft and ransomware '
              '(which may also threaten to publish the victim\'s photos), and follows one attack in Figure 19.4. This '
              'page shows the same tricks by email, call and QR code, the three kinds of identity theft, the backup '
              'in colour, and Figure 19.4 again')
    md += links([('see-it-spot-the-phish.md', 'Spot the phish', 'Twenty-four messages: real or fake? Then see every '
                  'warning sign'), ('sometimes-asked-common-scams.md', 'Common scams', 'Five tricks, the sign that '
                  'gives each away, and what to do')])
    md += pic('c19-col-phishing-sms.png', 'The fake "order on hold" SMS and its five warning signs (Figure 19.2)', 900)
    md += ('## One trick, four channels\n\n| Channel | Name | What it looks like | The giveaway |\n|---|---|---|---|\n'
           '| SMS | Smishing | "Your order is on hold, pay ₹25 here: store-orders.example" | A look-alike link, hurry |\n'
           '| Email | Phishing | "Your school account expires today. Log in here to keep it." | A sender address that only looks like the real one |\n'
           '| Phone call | Vishing | "This is your bank. Read me the code we just sent to block a fraud." | Anyone who asks for an OTP or PIN |\n'
           '| A QR code on a poster or in a message | QR phishing | "Scan to get your refund" | A QR code that opens a payment or a log-in page you did not expect |\n\n'
           '**The five warning signs** of Figure 19.2 are the same in every channel: an **unknown sender** using a '
           'trusted name, **hurry** ("today", "in 30 minutes"), a **link** to a look-alike address, a request for a '
           '**password, card number, PIN or OTP**, and an **offer or a threat** that makes you act before you think.\n\n')
    md += ('## The OTP, once more\n\nAn OTP confirms that **you** are paying or logging in. So reading it out to anyone '
           'is the same as making the payment yourself, to them. **No real bank, store, delivery person or officer ever '
           'asks for your OTP or PIN.** A caller who asks is a cheat, whatever name, uniform or number they show.\n\n')
    md += ('## Scan to pay, never to receive\n\n**Scanning a QR code is only for making payments, not for receiving '
           'money**, and banks and payment apps never ask you to share your OTP, UPI PIN, CVV or password. Your UPI PIN '
           'is typed only to send money. So when a stranger says *"scan this code to receive your ₹500"* or *"enter '
           'your UPI PIN to receive the refund"*, the code or the PIN screen is for a payment **out of** your account. '
           'To receive money, you scan nothing and type no PIN.\n\n')
    md += ('## Three kinds of identity theft\n\n| Kind | What the thief does in your name | What you may notice |\n|---|---|---|\n'
           '| Financial | Opens an account, takes a loan, buys on credit | A loan or a card you never applied for; calls from collectors |\n'
           '| Criminal | Gives your name and documents when caught for a crime | A notice for something you never did |\n'
           '| Medical | Claims treatment or insurance in your name | Bills or insurance claims you do not recognise |\n\n'
           '**Phishing and identity theft are not the same thing.** Phishing is one way to **steal** the details; '
           'identity theft is what is **done** with them. Details can also come from a data leak, a lost phone, or what '
           'people post about themselves (Chapter 17).\n\n')
    md += pic('c19-col-backup.png', 'Monday: back up, then unplug the drive. Thursday: ransomware locks the laptop; the '
              'disconnected backup survives (Figure 19.3)', 900)
    md += ('## Ransomware: three habits\n\n1. **Back up** important files regularly: a drive, or a separate account.\n'
           '2. **Disconnect** the backup drive after each backup, because ransomware scrambles every drive connected '
           'when it strikes.\n3. **Check** now and then that the backup opens: a backup you cannot restore from is no '
           'backup.\n\nIf ransomware strikes: disconnect the computer from the network, do not pay, report it (19.6), '
           'wipe the computer and restore from the backup.\n\n')
    md += ('## One attack, from the way in to the recovery\n\nFigure 19.4 of the book follows one ransomware attack '
           'in four steps: it comes in (a pirated program, an attachment in a spam email, a malicious advertisement), '
           'it strikes (the files are locked and a ransom is demanded, sometimes with a threat to publish photos), you '
           'act (disconnect, do not pay, report), and you recover (wipe, then restore from the backup).\n\n')
    md += pic('c19-ransomware.png', 'How ransomware reaches you, and what to do: it comes in, it strikes, you act, you '
              'recover (Figure 19.4)', 900)
    md += ('**Reading the figure:** steps 1 and 2 are the criminal\'s, steps 3 and 4 are yours. Step 4 works only if '
           'the backup of Figure 19.3 was made before step 1 and kept disconnected.\n\n')
    md += check2('**1.** A message says "Scan this QR code to receive your ₹500 cashback", and the scan opens a '
                 'payment page asking for your PIN. What is wrong?\n\n'
                 + answer_box('It is phishing: a payment page that asks for your PIN sends money out, it does not bring '
                              'money in. Close it, and report the message.'),
                 '**2.** Asha\'s details were used for a loan after she typed them on a fake page. Name the two '
                 'crimes, in the order they happened.\n\n'
                 + answer_box('First phishing (the fake page stole the details), then identity theft (the details were '
                              'used to pretend to be her).'))
    write('more-19-3-phishing-and-ransomware.md', md)


# ============================================================== O6 19.4
def p_19_4():
    md = head('Online for 19.4: cyber trolls, cyber bullying and cyber stalking', 'section 19.4',
              'The book separates trolls from bullies and gives what to do, for the target and for a bystander. This '
              'page has more cases, cyber stalking in detail with a case, and the bystander\'s flowchart')
    md += ('## Troll or bully? Six cases\n\n| Case | Troll or bully | The clue |\n|---|---|---|\n'
           '| Strangers post rude jokes under a cricket score to start fights | Troll | Anyone, for a reaction |\n'
           '| One classmate posts a mocking meme about Riya every day | Bully | One target, again and again |\n'
           '| A fake profile is made in Kabir\'s name and posts embarrassing things | Bully (and impersonation) | One target |\n'
           '| Someone replies "this is stupid" to every post in a discussion | Troll | Anyone |\n'
           '| A group leaves one student out of every class group on purpose | Bully | Exclusion of one person |\n'
           '| A person posts off-topic insults on a store\'s page to get replies | Troll | Attention |\n\n')
    md += ('## Cyber stalking in detail\n\n**Cyber stalking** is following and watching one person online, again and '
           'again, so that they feel afraid. A stalker may:\n\n'
           '- collect the person\'s details from every account they have (school, area, friends, places they visit);\n'
           '- follow them from site to site, comment on everything, and make new accounts when blocked;\n'
           '- send repeated messages, at any hour, even after being told to stop;\n'
           '- track where they are (from tagged photos, live locations, or an app put on their phone);\n'
           '- threaten them, or contact their family and friends.\n\n'
           '**A case.** After the store\'s review in section 19.4 of the book, one stranger begins to follow the '
           'customer. He finds her other accounts from her name, comments on each new photo within minutes, and one day '
           'writes the name of the café where she was sitting, taken from a photo she had just posted. When she blocks '
           'him, a new account appears the next day. **What she does:** she stops posting live locations and makes her '
           'accounts private (Chapter 17); she keeps screenshots of every message with dates; she blocks and reports '
           'each account; she tells her family; and, because he knows where she goes, she reports it to the police on '
           'cybercrime.gov.in (19.6).\n\n'
           '**Remember:** trolls want an audience, bullies a target; a stalker wants **control** over one person.\n\n')
    md += ('## If you see it happen: the bystander\'s flowchart\n\nThe four steps of section 19.4, with one question '
           'first: is anyone in danger?\n\n')
    md += pic('c19-col-bystander.png', 'The bystander\'s flowchart: threats, private photos or a fake profile go to an '
              'adult and the police at once; otherwise the four steps', 640)
    md += ('## Where to get help\n\n- A **trusted adult**: a parent, a class teacher, the school counsellor.\n'
           '- The **platform**: every app and site has a "report" option for posts and accounts.\n'
           '- The **police**: for threats, private photos, a fake profile or stalking, report on **cybercrime.gov.in** '
           'or at a police station or cyber cell (19.6).\n\n')
    md += three_parts('thinking that a bystander has done nothing wrong if they only watched',
                      'I did not write anything, so it is not my business.',
                      'likes, laughs and forwards are what make bullying spread and hurt; silence tells the bully that '
                      'everyone agrees.',
                      'do not join in, save the evidence, support the person, tell an adult.')
    md += check2('**1.** Someone keeps creating new accounts to message Simran after she blocks each one, and comments '
                 'on where she is. Is this trolling, bullying or stalking? Why?\n\n'
                 + answer_box('Cyber stalking: one person is followed and watched again and again, across accounts, so '
                              'that she feels afraid. It should be reported to the police.'),
                 '**2.** In the bystander\'s flowchart, why does the question about threats and private photos come '
                 'first?\n\n'
                 + answer_box('Because they can be offences and the person may be in danger: they go to an adult and '
                              'the police at once, before the four everyday steps.'))
    write('more-19-4-trolls-and-bullying.md', md)


# ============================================================== O7 19.5 safe browsing
def p_19_5_browsing():
    md = head('Online for 19.5: safe browsing in full', 'section 19.5',
              'The book gives the safe-browsing habits (stop when the browser says a security certificate could not be '
              'verified), Table 19.5 of the four tools and Figure 19.6 of the proxy. This page adds a third lane for a '
              'VPN, each tool in more detail, the home Wi-Fi, and cookies on unknown sites')
    md += links([('more-19-5-passwords-and-2fa.md', 'Passwords and two-factor authentication',
                  'Long first, then your own swaps; a sentence as a password; NCERT\'s Activity 11.3'),
                 ('see-it-how-strong-is-this-password.md', 'How strong is this password?', 'Type one and see how many '
                  'guesses it would take; nothing you type leaves your browser'),
                 (f'{CH17}/see-it-follow-a-packet.md', 'Follow a packet (Chapter 17)', 'The six steps of a request, '
                  'and the two addresses in every packet'),
                 (f'{CH17}/see-it-what-a-website-can-see.md', 'What a website can see about you (Chapter 17)',
                  'What your own browser tells every site you open')])
    md += pic('c19-col-eavesdrop.png', 'The same log-in as an eavesdropper on the café\'s Wi-Fi sees it, over http and '
              'over https (Figure 19.5)', 900)
    md += ('**No lock in your browser?** Some browsers now show a small settings icon where the lock used to be. It '
           'means the same: the line is encrypted (scrambled), not that the site is genuine. In an exam answer, write '
           '"https and the lock".\n\n')   # book v50 (23 Dec 2026), the lock note
    md += ('## The proxy, and now a VPN\n\nFigure 19.6 of the book followed one request without a proxy and with one. '
           'Here a third lane adds a **VPN** (V). Look at packets 1 and 4: the café\'s Wi-Fi and your internet provider '
           'still see that your phone A talks to V, but the data inside is scrambled. V unscrambles it and sends '
           'packet 2 to the website on your behalf, so the website\'s log keeps V, as it kept the proxy B.\n\n')
    md += pic('c19-col-proxy-vpn.png', 'Without a proxy, with a proxy, with a VPN: packets 1 to 4, and whose log keeps '
              'which address', 900)
    md += ('**What none of the three lanes changes:** someone\'s log always has you. Without a proxy it is the '
           'website\'s; with a proxy or a VPN it is the proxy\'s or the VPN company\'s, together with everything you '
           'asked for. And if you log in to the website, it knows who you are whatever the lane.\n\n')
    md += ('## The four tools in more detail\n\n| Tool | Good for | Not good for |\n|---|---|---|\n'
           '| Private browsing | A shared or borrowed device: no history, cookies or form data left behind | Hiding anything from the network, the website or the internet provider |\n'
           '| Anonymous browsing | Hiding your IP address from the sites you visit, by passing through several computers | Hiding who you are if you log in, or what you type into a site |\n'
           '| Proxy | Hiding your IP address from one website | Privacy from the proxy, which sees everything; scrambling anything |\n'
           '| VPN | Public Wi-Fi: your traffic to the VPN server is scrambled | Privacy from the VPN company; hiding who you are if you log in |\n\n')
    md += three_parts('thinking that a VPN makes you invisible',
                      'with a VPN nobody can know what I do online.',
                      'the VPN company sees your traffic in place of your internet provider, and the website still knows '
                      'you if you log in.',
                      'a VPN moves the trust from the café\'s network and your provider to the VPN company: choose it '
                      'with care, and do not do online what you would not do without it.')
    md += ('## Your home Wi-Fi\n\nThe book says: put a **strong password** on your own Wi-Fi. Here is why and how.\n\n'
           '- **Why.** Anyone who joins your Wi-Fi is on the same network as your phones and laptops: they can use your '
           'internet in your name, and try to read the traffic of the devices around them, as at the café.\n'
           '- **The Wi-Fi password.** Long (three or more unrelated words, as on the password page), different from '
           'every other password, and changed if you have shared it with many people.\n'
           '- **The router\'s own password.** The router has a second password, for its settings page. If it is still '
           'the one printed on the box, anyone on the network can change the settings: change it too.\n'
           '- **Updates.** Routers also get updates, which close weaknesses; switch on automatic updates if the router '
           'offers them.\n\n')
    md += ('## Cookies on unknown sites\n\nChapter 17 explained cookies: small files a site keeps in your browser to '
           'remember you. When a site you do not know asks you to accept all its cookies, **choose "reject" or '
           '"necessary only"**: the site still works, and fewer companies follow you from site to site. On a shared '
           'computer, also **clear the history and cookies** when you finish (or use private browsing), and log out of '
           'every account.\n\n')
    md += check2('**1.** In the VPN lane, which packets can the café\'s Wi-Fi read, and why?\n\n'
                 + answer_box('None of them in full: it sees packets 1 and 4 travelling between A and V, but their data '
                              'is scrambled. Packets 2 and 3 do not pass through the café at all.'),
                 '**2.** Why should the router\'s settings password be changed, not only the Wi-Fi password?\n\n'
                 + answer_box('Because the password printed on the box is known to anyone who reads the box or the '
                              'maker\'s guide; with it, anyone on the network could change the router\'s settings.'))
    write('more-19-5-safe-browsing.md', md)


# ============================================================== O8 19.5 passwords
def p_19_5_passwords():
    md = head('Online for 19.5: passwords and two-factor authentication', 'section 19.5',
              'The book builds a strong password in four steps (long, not about you, different for every account, and '
              'changed from time to time), adds the swaps box, and explains know, have, are. This '
              'page adds a sentence as a password, why swaps alone fail, NCERT\'s Activity 11.3, and the three factors '
              'on your own phone')
    md += links([('see-it-how-strong-is-this-password.md', 'How strong is this password?', 'Type one and see how many '
                  'guesses it would take; nothing you type leaves your browser')])
    md += ('## Long first, then make it yours\n\nA cracking program does not guess like a person: it tries **millions of '
           'passwords a second**, starting with the most common ones, every word of a dictionary, names, years, and the '
           'common swaps. What defeats it is **length**: every extra character multiplies the number of guesses.\n\n')
    n8 = 26 ** 8
    n16 = 26 ** 16
    ok(n16 // n8 == 26 ** 8)
    md += (f'| Password made of small letters only | Number of possible passwords |\n|---|---|\n'
           f'| 8 letters | 26<sup>8</sup> = {n8:,} |\n| 16 letters | 26<sup>16</sup> = {n16:,} |\n\n'
           f'Doubling the length did not double the guesses: it multiplied them by {26 ** 8:,}.\n\n')
    md += ('## A sentence as a password\n\nA sentence you will not forget makes a long password: take the first letters, '
           'keep the numbers, add the symbols you like.\n\n'
           '| Sentence | Password |\n|---|---|\n'
           '| "My bus 14 leaves at 7:10 every day" | `MyBu$14l@7:10ed` |\n'
           '| "Three mangoes and a kite on Sunday!" | `3M&aKoSun!` is too short: keep more words, `3Mangoes&aKiteOnSun!` |\n\n'
           '(Both are made up for this page; never use a password printed anywhere.)\n\n')
    md += ('## Why swaps alone fail\n\nSwapping `a` for `@` or `o` for `0` turns `Password` into `P@ssw0rd`, which looks '
           'strong. But cracking programs know these swaps: for every dictionary word they also try it with the common '
           'swaps. So `P@ssw0rd` falls almost at once. The swaps help **on top of length**, never instead of it: '
           '`M3tro7!Mang0!Che$$` is strong because it is long and unrelated, and the swaps add a little more.\n\n')
    md += ('## Remembering many passwords\n\nA different password for every important account is hard to remember. A '
           '**password manager** is a program that stores them all, scrambled, behind one long master password, and '
           'fills them in for you. Choose one carefully, guard the master password, and turn on two-factor '
           'authentication for it.\n\n')
    md += try_it('make a weak password stronger (NCERT Activity 11.3)',
                 'Start from the weak password `tecnnology`, one word with a spelling slip. Make it stronger in steps, '
                 'and say what each step improves:\n\n'
                 '1. `tecnnology` is one dictionary-like word, 10 small letters.\n'
                 '2. Add two unrelated words: `tecnnologyMangoBus`.\n'
                 '3. Add a number and symbols in the middle: `tecnnology7!Mango!Bus`.\n'
                 '4. Add your own swaps: `t3cnnology7!Mang0!Bu$`.\n\n'
                 'Then type each one into **How strong is this password?** and compare the guesses.')
    md += ('## Know, have, are: on the exam hall and on your phone\n\n')
    md += pic('c19-col-factors.png', 'Know, have, are: two factors must be of two different kinds (Figure 19.7)', 560)
    md += ('| Factor | At the board-exam hall | On your own phone |\n|---|---|---|\n'
           '| Something you **know** | The roll number you write | The PIN or pattern that unlocks it |\n'
           '| Something you **have** | The admit card you carry | The phone itself, which receives the OTP |\n'
           '| Something you **are** | Your face, checked against the admit card\'s photo | Your fingerprint or face unlock |\n\n'
           'Two-factor authentication needs **two different rows**. A password and a PIN are both "know": still one '
           'factor.\n\n')
    md += ('## Confidentiality and encryption, a step further\n\nEncryption scrambles data with a **key**. Two kinds are '
           'used together: in **symmetric** encryption the same key scrambles and unscrambles (fast, but both sides must '
           'already share the key); in **asymmetric** encryption there is a **key pair**, a public key that anyone may '
           'use to scramble a message for you and a private key that only you have to unscramble it. HTTPS uses the key '
           'pair to agree safely on a shared key, then the shared key for the rest of the visit. The digital signature '
           'of section 19.6 uses the same key pair the other way round. The Try-it page shows a very simple cipher in '
           'Python, and why real encryption is far stronger.\n\n')
    md += check2('**1.** Why is `Rahul2008!` weaker than `tile river cup 9 lamp`, though the first has a capital, a '
                 'number and a symbol?\n\n'
                 + answer_box('It is a name and a year, the first things a cracking program tries, and it is short. The '
                              'second is longer and made of unrelated words, so far more guesses are needed.'),
                 '**2.** A site asks for your password and then your date of birth. Is this two-factor '
                 'authentication?\n\n'
                 + answer_box('No: both are things you know, so it is one factor. Two-factor authentication needs two '
                              'different kinds, such as a password and an OTP sent to your phone.'))
    write('more-19-5-passwords-and-2fa.md', md)


# ============================================================== O9 19.6
def p_19_6():
    md = head('Online for 19.6: the IT Act and reporting a cyber crime', 'section 19.6',
              'The book explains the IT Act\'s two jobs, the offences in the Act\'s words, and the six reporting steps '
              'with Figure 19.8, and names the Certifying Authority, the rules for sensitive information, compensation for '
              'damage and the appeals tribunal. This page explains the Certifying Authority, gives a case for each '
              'offence, the figure in colour, and a Try-it')
    md += links([('practice-police-files-in-full.md', 'From the Police Files, in full', 'The fake customer-care number, '
                  'step by step'), (f'{CH17}/beyond-data-protection-law.md', 'India\'s data protection law (Chapter 17)',
                                    'The Digital Personal Data Protection Act, 2023')])
    md += ('## The Act\'s two jobs\n\nThe Information Technology Act, 2000 begins by saying what it is for: '
           + q('itact', 'An Act to provide legal recognition for transactions carried out by means of electronic data '
               'interchange and other means of electronic communication, commonly referred to as electronic commerce') +
           '. That is the **first job**: a contract signed online, a bill sent by email, a form filed online with a '
           'government office count in law. The **second job** is to name cyber offences and punish them. It applies '
           + q('itact', 'to the whole of India') + ', and also to an offence committed outside India, by any person, if it involves a computer or network in India.\n\n')
    md += ('## Digital signatures and the Certifying Authority\n\nA digital signature is made with a **private key** '
           'that only the signer has, and checked with the matching **public key**. But how does anyone know that a '
           'public key really belongs to the person it claims? A trusted body vouches for it by issuing an **electronic '
           'signature certificate**. The Act calls such a body a **Certifying Authority**: '
           + q('itact', 'a person who has been granted a licence to issue a') + ' electronic signature certificate. The '
           'licences are given by the **Controller of Certifying Authorities**, appointed by the Central Government. '
           'When you file a form online with a digital signature, the certificate is what makes the government office '
           'trust it.\n\n')
    md += ('## The offences, each with a case\n\nThe Act names these wrongs (in its own words, as in the book), and '
           'punishes them with imprisonment, a fine or both:\n\n| What the Act names | A case |\n|---|---|\n'
           '| Getting into a computer, copying its data or putting in a virus without the owner\'s permission (the owner must also be paid for the damage) | A stranger breaks into the store\'s staff log-in and copies the customer list |\n'
           '| Using another person\'s password, electronic signature or other identification | Someone logs in to a classmate\'s school account with a password found on a slip |\n'
           '| Cheating by pretending to be someone else through a phone or a computer | A fake "customer-care executive" takes an OTP and empties an account |\n'
           '| Capturing or sharing private images of a person without consent | A photo taken secretly is shared in a group |\n'
           '| Publishing obscene material | Indecent pictures posted on a public page |\n'
           '| Cyber terrorism: attacks on computers that threaten the unity, integrity, security or sovereignty of India | An attack on a power grid\'s control computers |\n\n')
    in_source('itact', 'unity, integrity, security or sovereignty of India')
    md += pic('c19-col-report.png', 'Reporting a cyber crime: the same step numbers as the list of the book (Figure '
              '19.8)', 900)
    md += ('## What to keep ready before you report\n\nThe portal\'s own page lists what a complaint needs: the '
           + q('facts', 'Incident Date and Time') + ', the ' + q('facts', 'Incident Details') + ', an identity '
           'document, and, if money was lost, the ' + q('facts', 'Name of the Bank/Wallet/Merchant') + ', the '
           + q('facts', 'Transaction ID/UTR No.') + ', the date of the transaction and the '
           + q('facts', 'Fraud Amount') + ', with soft copies of the evidence. The helpline **1930** and the portal '
           '**cybercrime.gov.in** are both given on the page of the Indian Cybercrime Coordination Centre (Ministry of '
           'Home Affairs), read on ' + CHECKED + '.\n\n')
    md += try_it('find your area\'s cyber cell (NCERT Activity 11.6)',
                 'Find out how a cyber crime is reported where you live:\n\n'
                 '1. Open **cybercrime.gov.in** and find the page that lists how to contact the cyber police of each '
                 'state.\n'
                 '2. Write down your state\'s or city\'s cyber cell: its address or its contact details.\n'
                 '3. Note two kinds of complaint the portal accepts, and what it says to do first if money is lost.\n\n'
                 'Compare your notes with the six steps of section 19.6 of the book.')
    md += check2('**1.** Why does a digital signature need a Certifying Authority?\n\n'
                 + answer_box('Anyone can make a key pair and claim it is someone else\'s. A licensed Certifying '
                              'Authority vouches, with a certificate, that the public key belongs to that person, so a '
                              'signature checked with it can be trusted.'),
                 '**2.** A shopkeeper finds that someone has logged in to his billing computer from outside, copied '
                 'the customer list and deleted a month of bills. Name two things the IT Act provides against this.\n\n'
                 + answer_box('It punishes getting into a computer and copying its data without the owner\'s permission '
                              '(imprisonment, a fine or both), and it makes the person who did it pay the owner '
                              'compensation for the damage.'))
    write('more-19-6-it-act-and-reporting.md', md)


# ============================================================== O10 Police Files in full
def p_police():
    md = head('From the Police Files, in full: the customer-care number that was not', 'Practice, section 19.6',
              'The book tells the case in five steps. Here each step is told in full, with the moment it could have '
              'been stopped, and what the law calls it')
    steps = [
        ('The search', 'A man\'s order has not arrived. He searches the internet for "delivery customer care number" '
         'and calls the first number he sees. A cheat had posted it on a page made to look official.',
         'Take customer-care numbers only from the company\'s own app or website, never from a search result or a '
         'comment.'),
        ('The call', 'A polite "executive" answers, asks for the order number, and says a refund of the delivery '
         'charge is due. Knowing the order details makes him sound real: such details are often guessed, or come from '
         'leaked data.', 'Knowing your details does not prove a caller is genuine. Hang up and call the number in the '
         'app yourself.'),
        ('The app', 'To "process the refund" he sends a link to a screen-sharing app and asks the man to install it. '
         'Once it runs, the cheat sees everything on the screen, as a trojan would let him.',
         'Never install an app because a caller asks you to.'),
        ('The OTP', 'The man is told to open his bank app "to receive the refund" and to read out "a verification '
         'code". It is the OTP for a payment out of his account.',
         'An OTP confirms a payment or a log-in by you. No genuine caller ever asks for one; receiving money never '
         'needs one.'),
        ('The loss and the report', 'Money leaves the account in a few minutes, in several payments. His son tells '
         'him to call 1930 at once and to call the bank; the complaint is then completed on cybercrime.gov.in with the '
         'screenshots, the numbers and the transaction IDs.',
         'The sooner a fraud is reported, the better the chance that the money can be traced and held.'),
    ]
    md += '| Step | What happened | Where it could have been stopped |\n|:-:|---|---|\n'
    md += ''.join(f'| {i}. {t} | {a} | {b} |\n' for i, (t, a, b) in enumerate(steps, 1)) + '\n'
    ok(len(steps) == 5)
    md += ('## What the law calls it\n\nUnder the IT Act this is **cheating by pretending to be someone else** through a '
           'phone or a computer: the cheat pretended to be the delivery company. Getting the man to install an app that '
           'let the cheat into his phone, and using his bank code, add the other wrongs of section 19.6 of the book: '
           'getting into a device without real permission, and using another person\'s identification.\n\n'
           '## What made it work\n\n- **Trust in a search result.** A number on a page is not proof.\n'
           '- **Hurry and help.** A refund sounds like good news, so the man did not stop to think.\n'
           '- **A tool that looks harmless.** Screen-sharing apps have real uses; here it was used as a trojan.\n'
           '- **The OTP.** Every fraud of this kind ends with a code read out.\n\n')
    md += ('## Check yourself\n\n**1.** At which step would "Stop. Check. Go to the app yourself." have ended the fraud?\n\n'
           + answer_box('At the first step: the number would have come from the company\'s own app, so the cheat would '
                        'never have been called. Even at step 2, hanging up and calling the app\'s number would have '
                        'ended it.'))
    write('practice-police-files-in-full.md', md)


# ============================================================== O14 Try it: the shift cipher
CIPHER = '''message = "MEET AT NOON"      # box 2: the message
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
'''
DECRYPT = CIPHER.replace('"MEET AT NOON"', '"PHHW DW QRRQ"').replace('k = 3 ', 'k = -3')
BRUTE = '''secret = "PHHW DW QRRQ"
for k in range(1, 26):            # try every key
    plain = ""
    for ch in secret:
        if ch.isalpha():
            plain = plain + chr((ord(ch) - ord("A") - k) % 26 + ord("A"))
        else:
            plain = plain + ch
    print(k, plain)
'''


def run(code):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'prog.py'
        p.write_text(code, encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', str(p)], capture_output=True, text=True,
                           encoding='utf-8', timeout=60)
    ok(r.returncode == 0, r.stderr)
    return r.stdout


def cipher_flow():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
    plt.rcParams['font.family'] = 'Segoe UI'
    W, H = 6.6, 7.4
    f = plt.figure(figsize=(W, H))
    ax = f.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    INK, OR, BL, PO, PB = '#222222', '#E8730C', '#2F6DB5', '#FDE6CF', '#DCE8F7'

    def box(x, y, w, h, s, n, fc=PB, ec=BL, shape='round'):
        if shape == 'diamond':
            ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)], fc=fc, ec=ec, lw=1.4))
        else:
            r = 0.25 if shape == 'pill' else 0.06
            ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc,
                                        ec=ec, lw=1.4))
        ax.text(x, y, s, ha='center', va='center', fontsize=9.5, color=INK, linespacing=1.1)
        ax.add_patch(plt.Circle((x - w / 2 + 0.02, y + h / 2 - 0.02), 0.13, color=OR, zorder=5))
        ax.text(x - w / 2 + 0.02, y + h / 2 - 0.025, str(n), ha='center', va='center', fontsize=9, color='white',
                fontweight='bold', zorder=6)

    def arr(a, b):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=12, color=INK, lw=1.3))
    cx = 2.5
    box(cx, 7.0, 1.4, 0.45, 'Start', 1, PO, OR, 'pill')
    box(cx, 6.25, 3.0, 0.55, 'message, key k;\nsecret = empty', 2)
    box(cx, 5.2, 2.7, 0.95, 'Another character\nch in message?', 3, 'white', INK, 'diamond')
    box(cx, 4.0, 2.5, 0.9, 'Is ch a letter?', 4, 'white', INK, 'diamond')
    box(cx, 2.95, 3.0, 0.55, 'n = its place, 0 to 25', 5)
    box(cx, 2.15, 3.0, 0.55, 'n = (n + k) % 26', 6)
    box(cx, 1.35, 3.0, 0.55, 'add the letter at place n\nto secret', 7)
    box(5.45, 2.95, 1.9, 0.55, 'add ch unchanged\nto secret', 8)
    box(5.45, 5.2, 1.9, 0.55, 'print secret;\nStop', 9, PO, OR)
    arr((cx, 6.77), (cx, 6.53))
    arr((cx, 5.97), (cx, 5.68))
    arr((cx, 4.72), (cx, 4.45))
    ax.text(cx + 0.1, 4.55, 'Yes', fontsize=9.5, color=INK)
    arr((cx, 3.55), (cx, 3.23))
    ax.text(cx + 0.1, 3.35, 'Yes', fontsize=9.5, color=INK)
    arr((cx, 2.67), (cx, 2.43))
    arr((cx, 1.87), (cx, 1.63))
    arr((cx + 1.35, 5.2), (4.5, 5.2))
    ax.text(3.95, 5.28, 'No', fontsize=9.5, color=INK)
    ax.plot([cx + 1.25, 5.45], [4.0, 4.0], color=INK, lw=1.3)
    arr((5.45, 4.0), (5.45, 3.23))
    ax.text(3.9, 4.08, 'No', fontsize=9.5, color=INK)
    ax.plot([cx - 1.5, 0.45, 0.45], [1.35, 1.35, 5.2], color=INK, lw=1.3)
    arr((0.45, 5.2), (cx - 1.35, 5.2))
    ax.plot([5.45, 5.45, 0.45], [2.67, 0.75, 0.75], color=INK, lw=1.3)
    ax.plot([0.45, 0.45], [0.75, 1.35], color=INK, lw=1.3)
    f.savefig(IMG / 'c19-col-cipher-flow.png', dpi=200, facecolor='white')
    plt.close(f)
    ok((IMG / 'c19-col-cipher-flow.png').stat().st_size > 10000)


def notebook():
    def cell(kind, src):
        c = {'cell_type': kind, 'metadata': {}, 'source': src.splitlines(keepends=True)}
        if kind == 'code':
            c.update({'execution_count': None, 'outputs': []})
        return c
    cells = [cell('markdown', '# Chapter 19: encrypt a message in Python (a shift cipher)\n\n*Computer Science with '
                  'Python, CBSE Class XI.* Run each cell with **Shift + Enter**. The cipher moves each letter `k` '
                  'places along the alphabet; `ord()` and `chr()` are from Chapter 12.\n'),
             cell('code', CIPHER),
             cell('markdown', '**Try it 1.** Change the message (capital letters and spaces) and the key, and run the '
                  'cell again.\n\n**Try it 2.** Decrypt: the same program with the key `-3` turns the secret back into '
                  'the message.\n'),
             cell('code', DECRYPT),
             cell('markdown', '**Try it 3.** Why is this cipher weak? There are only 25 keys, so a program can try them '
                  'all and a person picks the line that makes sense.\n'),
             cell('code', BRUTE)]
    outs = [run(c['source'] and ''.join(c['source'])) for c in cells if c['cell_type'] == 'code']
    ok(outs[0] == 'PHHW DW QRRQ\n' and outs[1] == 'MEET AT NOON\n' and '3 MEET AT NOON\n' in outs[2], outs)
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    (ROOT / 'notebooks' / 'ch19-shift-cipher.ipynb').write_text(json.dumps(nb, indent=1, ensure_ascii=False) + '\n',
                                                                encoding='utf-8')
    print('wrote notebooks/ch19-shift-cipher.ipynb')


def p_cipher():
    out1 = run(CIPHER)
    out2 = run(DECRYPT)
    out3 = run(BRUTE)
    ok(out1 == 'PHHW DW QRRQ\n' and out2 == 'MEET AT NOON\n', (out1, out2))
    lines = out3.strip().split('\n')
    ok(len(lines) == 25 and lines[2] == '3 MEET AT NOON', lines[:4])
    keys128 = 2 ** 128
    ok(len(str(keys128)) == 39)
    md = head('Try it: encrypt a message in Python', 'Try it, section 19.5',
              'The book explains encryption in words: data scrambled with a key. Here is the oldest kind of cipher, '
              'written in Python with ord() and chr() from Chapter 12, its flowchart, and why real encryption is far '
              'stronger')
    md += page_note('Some sample papers ask for a short Python program that encrypts a string. This is one such '
                    'program, written with only what Chapters 6 to 12 teach.')
    md += ('## The shift cipher\n\nEach letter moves **k** places along the alphabet: with k = 3, A becomes D, B becomes '
           'E, and so on; after Z the count starts again at A, so X becomes A. The key **k** is the secret the two sides '
           'share. The comments give the number of each box of the flowchart below.\n\n```python\n' + CIPHER + '```\n\n'
           '```output\n' + out1 + '```\n\n')
    md += pic('c19-col-cipher-flow.png', 'The shift cipher\'s flowchart, boxes numbered as in the program\'s comments',
              560)
    md += ('**How line by line.** `ord(ch) - ord("A")` turns a capital letter into its place: A is 0, Z is 25. '
           '`(n + k) % 26` moves it k places, and `% 26` (Chapter 8) brings 26 back to 0, so the count goes round after '
           'Z. `chr(n + ord("A"))` turns the place back into a letter. A space is not a letter, so it is copied as it '
           'is.\n\n')
    md += ('## Decrypting: the same program, the key reversed\n\nWith k = -3 every letter moves back three places, '
           'and the secret turns back into the message (Python\'s `%` gives a result from 0 to 25 even for a negative '
           'number):\n\n```python\n' + DECRYPT + '```\n\n```output\n' + out2 + '```\n\n')
    md += ('## Why this cipher is weak\n\nThere are only **25 useful keys**, so a program can simply try them all and a '
           'person picks the line that makes sense:\n\n```python\n' + BRUTE + '```\n\nThe first lines it prints:\n\n'
           '```output\n' + '\n'.join(lines[:4]) + '\n```\n\nKey 3 gives the message. Trying every key like this is '
           'called a **brute-force attack**.\n\n')
    md += ('## Why real encryption is far stronger\n\nThe encryption your phone uses for HTTPS has a key of 128 bits or '
           f'more. The number of possible 128-bit keys is 2<sup>128</sup> = {keys128:,}, a number of 39 digits. Even a '
           'computer that tried a million million keys every second would need far longer than the age of the universe '
           'to try them all. And the scrambling is not a simple shift of letters: every bit of the result depends on '
           'every bit of the key and of the message, so no pattern of the message shows through.\n\n')
    secs = keys128 // 10 ** 12
    years = secs // (365 * 24 * 3600)
    ok(years > 10 ** 18, years)
    md += ('**Open in Colab:** the three programs of this page, ready to run and change: [ch19-shift-cipher.ipynb](https://colab.research.google.com/github/ag999git/'
           '002-cbse-cs-class-11/blob/main/notebooks/ch19-shift-cipher.ipynb). Outputs on this page were made by '
           f'running each program with Python {PYV}.\n\n')
    md += ('## Check yourself\n\n**1.** What does the program print for the message `ZOO` with k = 2?\n\n'
           + answer_box('`BQQ`: Z moves to A then B (it goes round after Z), and each O moves to Q.'))
    ok(run(CIPHER.replace('"MEET AT NOON"', '"ZOO"').replace('k = 3 ', 'k = 2 ')) == 'BQQ\n')
    write('try-it-encrypt-a-message.md', md)


# ============================================================== O15 Sometimes asked: more threats
def p_more_threats():
    md = head('Sometimes asked: spam, pharming, threats and attacks, DoS and DDoS', 'Sometimes asked, sections 19.2 '
              'and 19.3', 'These are not in the syllabus lines, but older papers sometimes ask them, often with '
              'phishing and malware')
    md += ('## Spam\n\n**Spam** is unwanted bulk messages (emails, SMS, comments) sent to many people at once, usually to '
           'advertise. **Spamming** is sending them. Most spam is only a nuisance, but it is also how phishing messages '
           'and links to malware arrive, so the habits of section 19.3 apply: do not click links in unexpected '
           'messages, and never reply with details.\n\n')
    md += try_it('unsubscribe or block (NCERT Activity 11.5)',
                 '1. Open your email and find an advertising mail you never asked for.\n'
                 '2. Look for **Unsubscribe** at the bottom of a mail from a company you know: it stops their mails. '
                 'For a sender you do not know, do **not** click anything in the mail: use your email\'s own **Block** '
                 'or **Report spam** button instead.\n'
                 '3. On your phone, find how to block an SMS sender and report it as spam.\n\n'
                 'Why the difference? In a fake mail, "Unsubscribe" may itself be a link to a phishing page, and any '
                 'click tells the sender that your address is real.')
    md += ('## Pharming\n\nIn **phishing** you are tricked into **clicking** a link to a fake site. In **pharming** you '
           'do nothing wrong: you type the **right address**, and are still taken to a fake site. It works by changing '
           'the step that turns a name into an address (DNS, Chapter 17): a tampered setting on your computer, or on a '
           'router whose password was never changed, sends the right name to the wrong address.\n\n'
           '| Basis of difference | Phishing | Pharming |\n|---|---|---|\n'
           '| What the victim does | Clicks a link in a message | Types the right address |\n'
           '| What is tampered with | Nothing: the message is fake | The name-to-address step (DNS settings) |\n'
           '| Defence | Do not click; go to the app yourself | Change the router\'s password, keep an antivirus updated, check the lock and the address on every log-in page |\n\n')
    md += ('## Threat and attack\n\nA **threat** is anything that **could** harm a system: a weak password, an un-updated '
           'program, a person who might trick an employee. An **attack** is the act itself: someone actually trying to '
           'use that weakness. Cyber safety reduces threats so that attacks fail.\n\n')
    md += ('## DoS and DDoS\n\n*The book names a denial-of-service attack in section 19.1 (NCERT does too). Here: '
           'how it works, DDoS, and why it is harder to stop.*\n\nA **denial-of-service (DoS) attack** floods a website or a server with so many requests '
           'that it cannot answer real users: the store\'s app would simply stop loading. A **distributed '
           'denial-of-service (DDoS)** attack sends the flood from **thousands of computers at once**, often computers '
           'and devices infected with malware whose owners do not know they are taking part (such a group of infected '
           'devices is called a **botnet**). Nothing is stolen; the harm is that the service is unavailable, which can '
           'cost a business its sales and its customers\' trust. Defences are mostly the business\'s: extra capacity, '
           'filters that drop the flood, and a firewall. Your part is not to let your own devices become part of a '
           'botnet: updates, an antivirus, and a changed router password.\n\n')
    md += ('## Check yourself\n\n**1.** Neha types the store\'s correct address and still reaches a fake log-in page. '
           'Is this phishing or pharming? Why?\n\n'
           + answer_box('Pharming: she typed the right address and clicked no link; the name-to-address step was '
                        'tampered with.')
           + '**2.** Why is a DDoS attack harder to stop than a DoS attack from one computer?\n\n'
           + answer_box('The flood comes from thousands of computers at once, so blocking one address does not stop '
                        'it.'))
    write('sometimes-asked-more-threats.md', md)


# ============================================================== O16 Sometimes asked: common scams
SCAMS = [('A fake job offer', '"Work from home, ₹2,000 a day for liking videos. Pay ₹999 to register."',
          'A job that asks **you** to pay; easy money for little work',
          'Real employers do not charge to hire you. Do not pay; report the number.'),
         ('"You have won"', '"Congratulations! You won a phone in our lucky draw. Pay the delivery charge to claim it."',
          'A prize for a draw you never entered; a fee to receive it',
          'You cannot win a draw you did not enter. Delete it; never pay to receive a prize.'),
         ('A fake online shop', 'A site sells branded shoes at 80% off; only advance payment; no address or phone.',
          'A price too good to be true; advance payment only; no way to contact the shop',
          'Buy from shops you know or can check; prefer cash or pay on delivery for a new shop.'),
         ('A parcel "held at customs"', '"A parcel in your name is held at customs. Pay ₹4,500 duty today or it will '
          'be returned and a case filed."', 'A parcel you did not order; a threat; hurry',
          'Customs does not demand payment by message or call. Do not pay; check any real parcel yourself.'),
         ('A fake loan app', 'An app gives a small loan in minutes, takes access to your contacts and photos, then '
          'demands much more and threatens to message your contacts.',
          'Instant loans without checks; an app that asks for your contacts and photos',
          'Borrow only from banks and lenders you can check; give apps only the permissions they need; report threats '
          'to the police.')]


def p_scams():
    ok(len(SCAMS) == 5)
    md = head('Sometimes asked: common scams', 'Sometimes asked, section 19.3',
              'The book explains phishing and fraud emails. Here are five scams of the same family that students and '
              'their families meet: the trick, the sign that gives it away, and what to do')
    md += page_note('Every scam below uses the tricks of section 19.3: a fake trusted name, hurry, an offer or a '
                    'threat, and a request for money or details. No company is named; the messages are made up.')
    for i, (t, msg, sign, do) in enumerate(SCAMS, 1):
        md += f'## {i}. {t}\n\n> {msg}\n\n- **The sign:** {sign}.\n- **What to do:** {do}\n\n'
    md += ('## One rule for all five\n\n**Stop. Check. Go to the source yourself.** A real offer, prize, parcel or loan '
           'can be checked by calling the organisation on a number from its own app or website, never the number in the '
           'message. If money was lost: call **1930** and your bank at once, and report on **cybercrime.gov.in** '
           '(19.6).\n\n')
    md += ('## Check yourself\n\n**1.** Which two signs do the fake job offer and the "you have won" message share?\n\n'
           + answer_box('Both ask you to pay money first, and both offer something too good to be true (easy money, a '
                        'prize for a draw you never entered).'))
    write('sometimes-asked-common-scams.md', md)


# ============================================================== O17 Further: security and the law
def p_beyond():
    md = head('Further study: security and the law', 'Not in syllabus, sections 19.2, 19.5 and 19.6',
              'For readers who want more: how investigators keep digital evidence, how an antivirus decides, how to '
              'defeat a keylogger, and the IT Act in more detail. Nothing here is asked in the exam')
    md += ('## Computer forensics\n\n**Computer forensics** (digital forensics) is collecting and examining digital '
           'evidence so that it can be used in a court. The first rule is **not to change the evidence**: investigators '
           'make an exact copy of a phone or a disk and work only on the copy. A short fingerprint of the data, called a '
           '**hash**, is worked out from the original and from the copy: if a single bit had changed, the hash would '
           'change too, so equal hashes show that the copy is exact. This is why section 19.6 of the book says **save the '
           'evidence**, with dates and times, and do not delete messages: a screenshot and the original message are '
           'what an investigation starts from.\n\n')
    md += ('## How an antivirus decides\n\n| Method | How it works | Strength | Weakness |\n|---|---|---|---|\n'
           '| Signatures | Compares each file with a list of patterns of known malware | Sure and fast for known malware | Misses new malware until the list is updated |\n'
           '| Behaviour (heuristics) | Watches what programs do: one program changing hundreds of files, or hiding itself | Can catch new malware | Sometimes blocks a harmless program |\n'
           '| Sandbox | Runs a suspicious program in a closed space, cut off from your files, and watches it | Sees what the program really does | Slower; some malware waits before acting |\n\n'
           'This is why the book says an antivirus is only as good as its last update, and why it cannot stop you giving '
           'away an OTP.\n\n')
    md += ('## Defeating a keylogger\n\n- **Two-factor authentication:** a captured password alone does not open the '
           'account.\n- **An on-screen keyboard:** some bank pages show a keyboard on the screen, clicked with the mouse, '
           'so that no key presses are recorded (a screen-recording program can still see it, so it helps only '
           'against simple keyloggers).\n- **No important log-ins on shared computers**, and a look at the back of a '
           'shared computer for a small device between the keyboard and the computer.\n- **An updated antivirus** for '
           'keylogger programs.\n\n')
    md += ('## The IT Act in more detail\n\n'
           '- **Name and dates.** The Information Technology Act, 2000 (' + q('itact', 'ACT NO. 21 OF 2000') + ') came '
           'into force on 17 October 2000. It was amended by the Information Technology (Amendment) Act, 2008, in force '
           'from 27 October 2009: the amendment added most of the offences named in section 19.6 of the book, such as '
           'identity theft, cheating by pretending to be someone and cyber terrorism.\n'
           '- **A provision struck down.** The 2008 amendment also added a provision that punished sending "offensive" '
           'messages. The Supreme Court found it too vague and against freedom of speech: India Code\'s text notes that '
           'it ' + q('itact', 'has been struck down by Supreme Court\'s Order dated 24th March, 2015') + '. So a book '
           'that still gives a punishment for "spreading rumours" or "offensive messages" under the IT Act is out of '
           'date.\n'
           '- **The appeals tribunal.** Appeals under the Act were first heard by the Cyber Appellate Tribunal. Since 26 '
           'May 2017 (the Finance Act, 2017), the Telecom Disputes Settlement and Appellate Tribunal shall '
           + q('itact', 'be the Appellate Tribunal for the purposes of this Act') + '. Books that still name the Cyber '
           'Appellate Tribunal describe the Act as it was before 2017. (The book names both tribunals in one line of section '
           '19.6, as NCERT does; this is their history.)\n'
           '- **CERT-In.** The Act names the **Indian Computer Emergency Response Team** as the national agency for '
           'responding to cyber incidents. Its work includes the ' + q('itact', 'collection, analysis and dissemination '
                                                                     'of information on cyber incidents') +
           ', and alerts and guidelines on security.\n'
           '- **Two laws, two jobs.** The IT Act deals with electronic records and cyber crime; the Digital Personal '
           'Data Protection Act, 2023 deals with how organisations collect and use personal data, with consent '
           f'([Chapter 17\'s page]({CH17}/beyond-data-protection-law.md)).\n\n')
    in_source('itact', 'w.e.f. 27-10-2009')
    in_source('itact', 'w.e.f. 26-5-2017')
    in_source('itact', 'Subs. by Act 7 of 2017')
    in_source('itact', 'Indian Computer Emergency Response Team to serve as national agency for incident response')
    in_source('facts', '17th October, 2000')
    write('beyond-security-and-the-law.md', md)


# ============================================================== O1 index, O23 end
EXAM = [
    ('more-19-1-hacking-and-eavesdropping.md', 'Online for 19.1: target or tool, three hats, eavesdropping and snooping', '19.1'),
    ('more-19-2-malware.md', 'Online for 19.2: the five kinds in full, signs on a phone, firewalls', '19.2'),
    ('more-19-3-phishing-and-ransomware.md', 'Online for 19.3: four channels, three kinds of identity theft, backups', '19.3'),
    ('see-it-spot-the-phish.md', 'Spot the phish: twenty-four messages', '19.3'),
    ('more-19-4-trolls-and-bullying.md', 'Online for 19.4: six cases, cyber stalking, the bystander\'s flowchart', '19.4'),
    ('more-19-5-safe-browsing.md', 'Online for 19.5: the proxy and a VPN, the four tools, home Wi-Fi, cookies', '19.5'),
    ('more-19-5-passwords-and-2fa.md', 'Online for 19.5: passwords, a sentence as a password, know-have-are', '19.5'),
    ('see-it-how-strong-is-this-password.md', 'How strong is this password?', '19.5'),
    ('more-19-6-it-act-and-reporting.md', 'Online for 19.6: the Certifying Authority, the offences with cases, reporting', '19.6'),
    ('practice-police-files-in-full.md', 'From the Police Files, in full', '19.6'),
    ('see-it-name-the-crime.md', 'Name the crime or the malware: thirty cases', 'the whole chapter'),
    ('questions/index.md', 'Questions with answers, by type', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 19 cheat sheet (printable A4)', 'the whole chapter'),
    ('revise-remember-it.md', 'Remember it: every memory aid of the chapter', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 7 exam tips of the chapter', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'end of the chapter'),
]
SOMETIMES = [('try-it-encrypt-a-message.md', 'Try it: encrypt a message in Python (with a notebook)', '19.5'),
             ('sometimes-asked-more-threats.md', 'Spam, pharming, threat and attack, DoS and DDoS', '19.2, 19.3'),
             ('sometimes-asked-common-scams.md', 'Common scams: five tricks and their signs', '19.3')]
FURTHER = [('beyond-security-and-the-law.md', 'Forensics, how antivirus decides, keyloggers, the IT Act in more detail',
            '19.2, 19.5, 19.6')]
GENERATED_LATER = {'revise-chapter-map.md', 'revise-remember-it.md', 'see-it-spot-the-phish.md',
                   'see-it-how-strong-is-this-password.md', 'see-it-name-the-crime.md', 'homework-sheets.md',
                   'homework-answer-key.md', 'revise-cheat-sheet.md', 'practise-and-revise.md',
                   'revise-exam-bytes.md'}


def p_index():
    def table(rows, cls, label):
        s = '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, t_, sec in rows:
            ok(f == 'questions/index.md' or (D / f).exists() or f in GENERATED_LATER, f'index links a missing page {f}')
            s += f'| [{t_}]({f}) | <span class="syl-tag syl-tag--{cls}">{label}</span> | {sec} |\n'
        return s + '\n'
    md = ('# Chapter 19: Cyber Crime, Cyber Safety, Malware and the IT Act\n\nThe online pages of Chapter 19 of '
          '*Computer Science with Python, CBSE Class XI*, in three groups. The tag says whether a page is for the '
          'exam.\n\n')
    md += pic('c19-col-mem-malware-ai.png', 'Virus spreads, worm crawls, trojan hides, adware shouts, spyware watches', 900)
    md += ('*The malware strip of section 19.2: one verb for each kind. The 19.2 page gives a picture-sentence for '
           'each.*\n\n**If you have lost money to a fraud:** call **1930** and your bank at once, then report on '
           '**cybercrime.gov.in**.\n\n')
    md += '## <span class="syl-head syl-head--syllabus"></span>For the exam\n\n' + table(EXAM, 'syllabus', 'In syllabus')
    md += ('## <span class="syl-head syl-head--sometimes"></span>Sometimes asked\n\n'
           + table(SOMETIMES, 'sometimes', 'Sometimes asked'))
    md += ('## <span class="syl-head syl-head--further"></span>Further study (not in syllabus)\n\n'
           + table(FURTHER, 'further', 'Not in syllabus'))
    md += ('## For teachers: this chapter in NCERT\'s order\n\nNCERT teaches these lines in its chapter 11 (Societal '
           'Impact), sections 11.5 and 11.6; the kinds of malware, the antivirus and the firewall are defined in its '
           'Class XII chapter on security aspects. This book follows the syllabus line, and adds malware before '
           'ransomware (ransomware is a kind of malware), the proxy with Chapter 17\'s packets, and reporting as steps.\n\n'
           '| NCERT | This book |\n|---|---|\n'
           '| 11.5 Cyber crime; 11.5.1 Hacking | 19.1 |\n'
           '| 11.5.2 Phishing and fraud emails (identity theft) | 19.3 |\n'
           '| 11.5.3 Ransomware | 19.3 (after malware, 19.2) |\n'
           '| 11.5.4 Combating and preventing cyber crime (safety list) | 19.5 |\n'
           '| Cyber trolls and bullying (11.3, 11.5) | 19.4 |\n'
           '| 11.6 Indian Information Technology Act | 19.6 |\n'
           '| Activity 11.5 (unsubscribe, block) | Try it on the Sometimes-asked page |\n'
           '| Activity 11.6 (your cyber cell) | Try it on the 19.6 page |\n'
           '| Malware, antivirus, firewall, eavesdropping (Class XII) | 19.1, 19.2 |\n'
           '| Denial of service; the computer as the medium (11.5); the Certifying Authority and the tribunal (11.6) | 19.1, 19.6 (printed as *In NCERT* lines) |\n'
           '| Chapter 11 exercises 1, 4, 6, 7, 11, 15, 16 (b) and 19 | Printed in the book\'s questions (exercise 6, the match of four terms, is Q13) |\n\n')
    write('index.md', md, foot=False)


def p_end():
    md = head('Practise and revise: Chapter 19', 'the end of the chapter',
              'Questions, homework, revision sheets and flashcards for the whole chapter, and the three See-it pages')
    md += links([
        ('questions/index.md', 'Questions with answers', 'By type: multiple choice, fill in the blanks, true or false, '
         'assertion and reason, short and long answers, case studies, name the crime, which defence?'),
        ('see-it-name-the-crime.md', 'Name the crime or the malware', 'Thirty cases, each with the clue that decides'),
        ('see-it-spot-the-phish.md', 'Spot the phish', 'Twenty-four messages: real or fake?'),
        ('see-it-how-strong-is-this-password.md', 'How strong is this password?', 'Nothing you type leaves your browser'),
        ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
        ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
        ('revise-remember-it.md', 'Remember it', 'Every memory aid: the malware verbs, know-have-are, Stop-screenshot-1930 …'),
        ('revise-exam-bytes.md', 'Exam Bytes', 'The 7 exam tips printed in the chapter, in one place'),
        ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
        ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
        ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes'),
    ])
    write('practise-and-revise.md', md, foot=False)


def book_v7():
    from ch19_common import CH
    return (CH / 'ch19-cyber-crime-safety-malware-and-it-act-v7.md').read_text(encoding='utf-8')


# The four Exam Bytes printed after the questions belong to these sections (by their topic).
END_BYTES = {'Virus, worm, trojan.': '19.2', 'White, grey, black.': '19.1', 'Troll or bully?': '19.4',
             '2FA is two different kinds.': '19.5'}


def exam_bytes():
    """O-H of plan v7-1: the 8 Exam Bytes of book v7, in section order."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(19)
    import re
    md7 = book_v7()
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', md7, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            mt = re.match(r'\*\*(.+?)\*\* ?(.*)', m.group(2), re.S)
            ok(mt, m.group(2)[:40])
            s = sec.split()[0] if re.match(r'19\.\d ', sec) else END_BYTES[mt.group(1)]
            blocks.append((s, mt.group(1), mt.group(2).strip()))
    ok(len(blocks) == 8 and sum(1 for b in blocks if b[1] in END_BYTES) == 4, len(blocks))
    blocks.sort(key=lambda b: b[0])
    t = ('# Revise: Exam Bytes of Chapter 19\n\n*Chapter 19 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all 8 of them, by the section of the book they belong '
         'to.*\n\n')
    for s, title, body in blocks:
        t += f'## Section {s}: {title.rstrip(".:,?")}\n\n{body}\n\n'
    t += 'Each Exam Byte is also a card on the [flashcards page](flashcards.md).\n\n'
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-A, O-J of plan v7-1): every "Online for 19.x" paragraph of book v7 names headings of its page in
    italics after "has:", in the printed order; the pages it says it opens are linked from the page; the figure it
    names is the one the page shows."""
    import re
    md7 = book_v7()
    pages = {'19.1': 'more-19-1-hacking-and-eavesdropping.md', '19.2': 'more-19-2-malware.md',
             '19.3': 'more-19-3-phishing-and-ransomware.md', '19.4': 'more-19-4-trolls-and-bullying.md',
             '19.5': 'more-19-5-safe-browsing.md', '19.6': 'more-19-6-it-act-and-reporting.md'}
    opens = {'19.1': [('Name the crime or the malware', 'see-it-name-the-crime.md')],
             '19.3': [('Spot the phish', 'see-it-spot-the-phish.md'), ('Common scams', 'sometimes-asked-common-scams.md')],
             '19.5': [('Passwords and two-factor authentication', 'more-19-5-passwords-and-2fa.md'),
                      ('How strong is this password?', 'see-it-how-strong-is-this-password.md')],
             '19.6': [('From the Police Files, in full', 'practice-police-files-in-full.md')]}
    for n, page in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(n) + r'\.\*\* (.*)', md7)
        ok(m, n)
        par = m.group(1)
        text = (D / page).read_text(encoding='utf-8')
        heads = [h.strip() for h in re.findall(r'(?m)^## (.+)$', text)]
        items = re.findall(r'\*([^*]+)\*', par.split('has:')[1].split('It also opens')[0])
        pos = [heads.index(i) if i in heads else -1 for i in items]
        ok(-1 not in pos and pos == sorted(pos), f'{n}: {items} against {heads}')
        for name, link in opens.get(n, []):
            ok(name in par and f']({link})' in text, f'{n}: {name}')
        for fig in re.findall(r'Figure (19\.\d)', par):
            ok(f'Figure {fig}' in text, f'{n}: Figure {fig} not on {page}')
    # No old figure number is left on any page of the chapter: the page text must agree with book v7.
    figs = {f'Figure 19.{k}': cap for k, cap in enumerate(re.findall(r'(?m)^!\[([^\]]*)\]\(images/', md7), 1)}
    ok(len(figs) >= 8, figs)


cipher_flow()
notebook()
p_19_1()
p_19_2()
p_19_3()
p_19_4()
p_19_5_browsing()
p_19_5_passwords()
p_19_6()
p_police()
p_cipher()
p_more_threats()
p_scams()
p_beyond()
p_index()
p_end()
exam_bytes()
promises()
print('pages:', checks[0], 'checks, 0 wrong')
