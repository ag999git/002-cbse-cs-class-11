"""Chapter 17 online pages (6 Dec 2026; online plan ch17-online-plan-v4-1.md, approved "O-A to O-H approved, build the
online pages").
  more-17-1-your-footprint.md                     O3  the six steps one picture each; what goes in; where it is kept;
                                                      the rough location from an IP address; Try it: NCERT Activity 11.1
  more-17-2-active-and-passive.md                 O5  more examples with the one-question test; the note on searches
  sometimes-asked-cookies-and-private-browsing.md O8  cookies in full; super cookies, referrer, user agent; history and
                                                      cookies cleared; private browsing in full; proxy and VPN (Ch 19)
  more-17-3-why-it-matters.md                     O9  the five reasons on more cases; privacy settings; NCERT Q8 as a case
  practice-police-files-in-full.md                O10 the Police Files in full, the reporting line checked on the day
  more-17-4-netizen.md                            O11 digital society; rights and duties; a reflection
  more-17-5-net-etiquettes.md                     O12 the three parts on more cases; cyber bullying; trolls; Try it:
                                                      NCERT Activity 11.2 (how to report a post)
  more-17-6-communication.md                      O14 emails to correct; synchronous or asynchronous; spam; reviews
  more-17-7-social-media.md                       O15 be secure and be reliable on more cases; five forwards checked;
                                                      more rules for social media (Sometimes asked)
  beyond-more-on-footprints.md                    O16 fingerprinting; a photo's location read by Python (run here);
                                                      shared and private addresses, IPv6, many servers, HTTPS; a log line
                                                      to a customer
  bridge-to-class-xii.md                          O18 the Class XII networks unit from Figure 17.1
  index.md                                        O1  every page in three groups, NCERT's order, the two lanes in colour
  practise-and-revise.md                          O23 the end page
The Data Protection Act page (O17), beyond-data-protection-law.md, is written by tools/ch17_law.py from the Act's
official text (saved by Anurag on 6 Dec 2026); run it first, as this script's index links it.
Run from the repository root (after ch17_pictures.py and ch17_law.py):  python tools/ch17_pages.py"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch17_common import (CHECKED, D, IMG, PYV, answer_box, checks, further_box, head, links, ok, pic,  # noqa: E402
                         page_note, sometimes_box, three_parts, try_it, write)

YOU, SRV, NAME = '198.51.100.23', '203.0.113.25', 'www.weather.example'


# ============================================================== O3 17.1
def p_17_1():
    steps = [
        ('You connect', f'Your phone joins the mobile network or the home Wi-Fi. The **ISP** (Internet Service Provider) '
         f'gives the connection an **IP address**, here `{YOU}`: four numbers, each from 0 to 255, joined by dots (the older form, IPv4; the newer IPv6 '
         'addresses are longer). '
         'Nothing has been asked yet, but the ISP has already noted which customer got which address, and when.',
         'The ISP\'s record: this customer, this address, from this time.'),
        ('The name becomes a number', f'You typed a name, `{NAME}`, but packets travel by numbers. Your phone asks the '
         f'**DNS** (Domain Name System) for the IP address of that name and gets back `{SRV}`. Your phone\'s contacts '
         'do the same job for phone numbers.',
         'The DNS server that answered may also keep a record of the name you asked for.'),
        ('Your request is packed', f'The request "the weather in Noida" is put into a **packet** with two labels: the '
         f'**destination IP** `{SRV}` (where it must go) and the **source IP** `{YOU}` (where the reply must come back). '
         'Without the source address the server could not answer.',
         'Your address is now written on the packet itself.'),
        ('It travels', 'The packet goes through your ISP and from network to network, each one passing it on towards '
         'the destination address. Large data is cut into many packets that may take different paths and are joined '
         'again at the end.',
         'The networks on the way see the two addresses (they need them to pass the packet on).'),
        ('The server writes it down', f'The server answers, and also writes one line in its **log**: the time, your IP '
         f'address `{YOU}` and what you asked. You typed only the city; the time and the address were recorded without '
         'your typing them. That line is a piece of your **passive footprint**.',
         'The log line: `2026-12-06 20:00:04  198.51.100.23  weather?city=Noida`.'),
        ('The reply comes back', f'The reply "28 °C, clear" travels in packets with the two addresses **swapped**: the '
         f'server\'s `{SRV}` is now the source and your `{YOU}` the destination. That is how it reaches your phone among '
         'thousands of phones asking at the same moment.',
         'Nothing new is recorded about you, but your phone\'s browser or app may keep the page in its history.'),
    ]
    md = head('Online for 17.1: your digital footprint', 'section 17.1',
              'The book shows a request and its reply in one figure (Figure 17.1) with six steps. This page takes the six '
              'steps one at a time, each with its own picture and what it adds to your footprint; then what goes into a '
              'footprint, where it is kept, what a website can tell from your IP address, and a task for you')
    md += ('**See it moving:** [Follow a packet](see-it-follow-a-packet.md) lets you choose a city and a request and go '
           'through the six steps yourself, one press at a time.\n\n')
    md += pic('c17-col-request.png', 'Figure 17.1 in colour: the phone, the ISP, the DNS, the request and the reply as '
              'packets of three cells, the server and its log line', 760)
    md += '## The six steps, one at a time\n\n'
    for k, (title, text, adds) in enumerate(steps, 1):
        md += f'### Step {k}: {title}\n\n'
        md += pic(f'c17-col-step-{k}.png', f'Figure 17.1 with step {k} lit: {title.lower()}', 620)
        md += f'{text}\n\n*What this step adds to your footprint:* {adds}\n\n'
    ok(len(steps) == 6)
    md += ('**Why this matters for the chapter.** Steps 1 and 5 are the two records that matter most: the ISP knows which '
           'customer had which address at which time, and every server keeps the address with what was asked. Neither '
           'needs you to type your name. That is why a footprint is made even when you only read or watch, and why a '
           'person can be traced (section 17.3).\n\n')
    md += three_parts('thinking that an IP address names a person', 'my IP address is my identity, like my name.',
                      'an IP address belongs to a **connection** at a time. All the phones on one home Wi-Fi go out with '
                      'the same address, a mobile network may share one address among many customers, and the address '
                      'may change the next time you connect.',
                      'an IP address identifies a connection; only the ISP\'s records, with the exact time, say which '
                      'customer had it.')
    md += '## What goes into a footprint: more examples\n\n'
    md += ('| You do this | What is recorded | Where it is kept |\n|---|---|---|\n'
           '| Open a news site and read one story | The page, the time spent on it, your IP address, your phone model | The news site\'s server |\n'
           '| Watch three videos | Which videos, how long you watched each, what you skipped | The video site\'s server |\n'
           '| Ask a map app for the way to school | Where you started, where you went, the time | The map app\'s server, and your phone |\n'
           '| Pay for a snack with your phone | The amount, the shop, the time, the place | Your bank and the payment app |\n'
           '| Type a question to a homework-help site | The question you typed, and everything above | The site\'s server |\n'
           '| Play an online game | Your playing hours, your scores, your chat | The game company\'s server |\n\n')
    md += ('**Where it is kept: two places.** Some of it stays on your own device: the browser\'s history, the photos and '
           'their details, saved passwords. You can clear these yourself. Most of it is kept on **servers**: the '
           'computers of the companies whose sites and apps you use. You cannot reach those copies; only the company '
           'can delete them, and it may also keep backups.\n\n')
    md += '## What a website can tell from your IP address\n\n'
    md += ('Every website receives your IP address (step 3 above). Public lists show which ISP was given which blocks of '
           'addresses and in which area they are mostly used. So, from the address alone, a website can usually guess '
           '**your country, your state and often your city, and your ISP**. It cannot tell your house or your name: '
           'for that it would need the ISP\'s records, which the ISP gives only to the police with a legal request '
           '(section 17.3, From the Police Files).\n\n'
           'This is why a shopping site may show prices in rupees and suggest the nearest store before you have typed '
           'anything. It is also why the guess is sometimes wrong: a mobile network may route your connection through '
           'another city, and the site then thinks you are there.\n\n')
    md += try_it('list your own footprint (based on NCERT Activity 11.1)',
                 '1. Make a list of every online service you used in the last two days: apps, websites, games, payments, '
                 'messages.\n'
                 '2. For each, write one thing you gave it on purpose (active) and one thing it recorded about you (passive).\n'
                 '3. Mark the ones that know your location, and the ones that know your phone number.\n\n'
                 'Most students find ten or more services, and more passive entries than active ones.')
    md += ('## Check yourself\n\n**(1)** You open a website once and do nothing on it. Name two things its server has '
           'recorded.\n\n')
    md += answer_box('Your IP address and the time (in its log), and usually your browser and phone model and the page you '
                     'came from. You typed nothing; all of it is passive.')
    md += '**(2)** Why does the reply packet carry your IP address as its destination?\n\n'
    md += answer_box('Because the server copied it from the request\'s source label: without it the reply could not find '
                     'your phone among thousands.')
    write('more-17-1-your-footprint.md', md)


# ============================================================== O5 17.2
ACTIONS_MORE = [
    ('You type a comment under a video', 'Active', 'you wrote it and pressed send'),
    ('The video site notes that you watched for 40 seconds', 'Passive', 'recorded while you watched'),
    ('You upload a profile photo', 'Active', 'you chose it and uploaded it'),
    ('Your phone sends its model with every request', 'Passive', 'sent without your doing anything'),
    ('You rate a delivery five stars', 'Active', 'you chose the rating'),
    ('A shopping site notes which items you looked at', 'Passive', 'recorded while you browsed'),
    ('You join a class group with your phone number', 'Active', 'you gave the number to join'),
    ('A map app records where you went', 'Passive', 'recorded as you moved'),
]


def p_17_2():
    md = head('Online for 17.2: active and passive footprints', 'section 17.2',
              'The book gives twelve examples and one test, Figure 17.3 (how a third-party cookie follows you) and, in '
              'the Exam Corner, the 4-mark answer on how websites track you. This page gives eight more examples, a note '
              'on how other books sort a search, Figure 17.3 again with a link to it in colour, and the interactive pages '
              'for this section')
    md += links([('see-it-active-or-passive.md', 'Active or passive?', 'Forty everyday actions to sort, each answer with its reason'),
                 ('see-it-what-a-website-can-see.md', 'What a website can see about you',
                  'What your own browser tells every site you open, read in your own browser'),
                 ('sometimes-asked-cookies-and-private-browsing.md', 'Cookies and private browsing (Sometimes asked)',
                  'First-party and third-party cookies, super cookies, the referrer, the user agent, private browsing')])
    md += ('## The test, once more\n\n**Did you mean to share it?** If you typed it, chose it or pressed a button to send '
           'it, it is **active**. If it was recorded about you while you did something else, it is **passive**. Most '
           'actions make both: the comment you type is active; the time, the address and the phone it came from are '
           'passive.\n\n')
    md += pic('c17-col-two-lanes.png', 'The evening on the store\'s app in two lanes: active above the time line, '
              'passive below it, and the advertisement the next morning', 760)
    md += '| What happens | Kind | Why |\n|---|---|---|\n'
    for a, k, w in ACTIONS_MORE:
        md += f'| {a} | {k} | {w[0].upper() + w[1:]} |\n'
    ok(sum(1 for _, k, _ in ACTIONS_MORE if k == 'Active') == 4)
    ok(len(ACTIONS_MORE) == 8, 'the book promises eight more actions')
    md += '\n'
    md += ('## A note: some books sort a search differently\n\nThe book (17.2, Check yourself) says a search you type is '
           '**active**: you typed it on purpose. One well-known book lists "your searches" among **passive** footprints, '
           'because the search is stored without your being told. The exam follows NCERT, whose definition is that an '
           'active footprint is the data you **intentionally** submit online. So write: *"A typed search is active, '
           'because I submitted it on purpose; the record of which results I clicked, and when, is passive."* Giving '
           'the reason is what earns the mark.\n\n')
    md += ('## More places to see your own footprint\n\nThe book\'s table gives six. Two more, on most phones:\n\n'
           '- **Your account\'s activity page** (in the account settings of a search engine or a shopping site): the '
           'searches, the views and the orders it has kept, often with the date and the device.\n'
           '- **Download your data**: many large sites let you download a copy of everything they keep about you. '
           'People are often surprised by its size.\n\n')
    md += ('## How a third-party cookie follows you\n\nThe book\'s Figure 17.3, larger. The same story is drawn in colour, '
           'with a third site, on [Cookies and private browsing](sometimes-asked-cookies-and-private-browsing.md).\n\n')
    md += pic('c17-third-party-line.png', 'How a third-party cookie follows you: the advertiser\'s box on the store\'s '
              'page leaves cookie no. 4417 at 8 pm; the next morning a news site shows a box from the same company, the '
              'cookie goes back, and the company shows black jeans', 760)
    md += ('**Reading the figure.** Follow cookie no. 4417. (1) At 8 pm the store\'s page shows a box of advertisements '
           'that comes from another company, ads.example; that box, not the store, leaves the cookie in your browser. '
           '(2) The next morning a news site shows a box from the same company, and your browser sends the same cookie '
           'back to it. (3) The company now has one cookie with two visits, so it shows you black jeans on the news '
           'site. The store\'s own cookie, the one that keeps your cart, is a **first-party** cookie: only the store '
           'reads it. Clearing your cookies breaks the chain, and the next visit gets a new number.\n\n')
    md += ('## Check yourself\n\n**(1)** Sort these: (a) you like a photo; (b) the app records that you liked it at 10:42 '
           'pm from your phone; (c) you fill in a quiz form; (d) the quiz site notes your IP address.\n\n')
    md += answer_box('(a) active (you pressed like); (b) passive (the time and the device were recorded); (c) active '
                     '(you typed the answers); (d) passive (sent with every request).')
    write('more-17-2-active-and-passive.md', md)


# ============================================================== O8 Sometimes asked
def p_cookies():
    md = head('Sometimes asked: cookies and private browsing', 'Sometimes asked, section 17.2 and 17.3',
              'The book names first-party and third-party cookies and says what private browsing does not hide. Some '
              'papers ask more: the kinds of cookies, super cookies, how a site knows your browser and the page you came '
              'from, and "why is private browsing a better way?"')
    md += page_note('Questions on these points appear in some school papers (cookies in nine of the 93 papers '
                        'searched; private browsing in four older ones). Learn the definitions and one example each.')
    md += ('**In the book now.** The 4-mark question "how do websites track you, and what are cookies?" is answered in '
           'full in the book\'s Exam Corner, with first-party and third-party cookies and Figure 17.3. This page keeps '
           'what the book does not print: the four kinds of cookie in a table, super cookies, the referrer, the user '
           'agent, clearing your data and private browsing in full.\n\n')
    md += ('## What a cookie is, and what it is for\n\nA **cookie** is a small file that a website keeps in your browser. '
           'Each time your browser asks the same site for a page, it sends the site\'s cookie back with the request. '
           'So the site recognises your browser: you stay signed in, your cart keeps its items, your language choice is '
           'remembered. A cookie holds only what the site wrote into it, usually an identity number such as `id=7F3A`; '
           'the site keeps the rest on its own server, filed under that number.\n\n')
    md += ('| Kind | Kept by | How long | Example |\n|---|---|---|---|\n'
           '| **First-party cookie** | The site you are using | Any | The store remembers your cart |\n'
           '| **Third-party cookie** | Another site whose box (often an advertisement) is on the page | Any | An advertiser sees you on many sites |\n'
           '| **Session cookie** | Any site | Deleted when you close the browser | You stay signed in while you shop |\n'
           '| **Persistent cookie** | Any site | Kept until a date the site chose | "Remember me" on a sign-in page |\n\n')
    md += pic('c17-col-third-party.png', 'A third-party cookie: an advertiser\'s box on three sites, one cookie id sent '
              'back from all three, and the advertisement for black jeans the next morning', 760)
    md += ('**How a third-party cookie follows you.** The advertiser\'s box sits on the store\'s page, on a news site and '
           'on a recipe site. Each time a page with the box opens, your browser asks the advertiser for the box and sends '
           'the advertiser\'s own cookie, the same `id=7F3A` every time. The advertiser can now join your visits into one '
           'list: jeans at 8:05 pm, cricket at 9:10 pm, a recipe the next morning. That is the advertisement for black '
           'jeans in the book\'s story. Many browsers now block third-party cookies by default or let you block them.\n\n')
    md += ('## Super cookies, the referrer and the user agent\n\n'
           '- A **super cookie** is tracking data kept somewhere other than the normal cookie store (for example added by a '
           'network to your requests, or hidden in other files the browser keeps). Deleting your cookies does **not** '
           'remove it, which is why it is called "super".\n'
           '- The **referrer** is the address of the page you came from, sent with your request when you click a link. '
           'A site can see that you came from a search results page or from a particular post.\n'
           '- The **user agent** is a line your browser sends with every request, naming the browser, its version, the '
           'operating system and often the phone model.\n\n'
           'You can see your own browser\'s user agent and referrer on [What a website can see about you]'
           '(see-it-what-a-website-can-see.md).\n\n')
    md += ('## Clearing history and cookies\n\nIn most browsers: open the menu, then **Settings**, then **Privacy** (or '
           '**History**), then **Clear browsing data**. Choose the time range and tick *history*, *cookies and site '
           'data*, and *cached files*. After this, sites will not recognise your browser: you are signed out and your '
           'carts are empty. It clears **your device\'s** copies only; the sites\' servers keep their own records.\n\n')
    md += ('## Private browsing, in full\n\n**Private browsing** is a mode of the browser (it opens a separate, usually '
           'dark, window) that keeps **no history, cookies or form entries of that session on your device**. When you '
           'close the window, they are deleted.\n\n'
           '| Private browsing hides | Private browsing does **not** hide |\n|---|---|\n'
           '| The pages you opened, from the next person who uses your device | Your visits from the websites themselves (their logs) |\n'
           '| The cookies of the session, after you close the window | Your IP address, sent with every request |\n'
           '| What you typed into forms | What your school\'s, office\'s or home network records |\n'
           '| Your searches, from your own device\'s history | Your ISP\'s records |\n\n'
           '**"Why is private browsing a better way of browsing?"** (as some papers ask). Answer: *it keeps no history, '
           'cookies or form data of the session on the device, so it is useful on a shared or public computer and it '
           'stops sites from recognising you through old cookies; but it does not make you anonymous, because websites, '
           'the network and the ISP can still see your visits and your IP address.*\n\n')
    md += three_parts('thinking that private browsing makes you anonymous',
                      'in a private window nobody can know what I do.',
                      'the browser only stops keeping its own copies. Every request still carries your IP address to the '
                      'site, which writes it in its log, and the network you use can still see where you go.',
                      'private browsing keeps your device clean; it does not hide you from the internet.')
    md += ('**Anonymous browsing, proxy and VPN.** Ways that hide your IP address from the sites you visit, by sending your '
           'requests through another computer first, are explained in **Chapter 19** (safe browsing). They do not make '
           'a person untraceable either: the other computer keeps records too.\n\n')
    write('sometimes-asked-cookies-and-private-browsing.md', md)


# ============================================================== O9 17.3
def p_17_3():
    md = head('Online for 17.3: why your footprint matters', 'section 17.3',
              'The book gives five reasons (it cannot be erased, it is used, judged, misused, and it traces a person) and '
              'six rules for managing it, Figure 17.4 (where a deleted photo may remain) and NCERT\'s case of a deleted '
              'photo as Q12. This page shows Figure 17.4 in colour, takes each reason through one more case, gives '
              'privacy settings step by step, and works through one more case of a deleted post')
    md += links([('practice-police-files-in-full.md', 'From the Police Files, in full',
                  'How investigators follow the footprints back, step by step, and where to report')])
    cases = [
        ('It cannot be fully erased', 'Karan posts a joke about a teacher in a class group and deletes it two minutes '
         'later.', 'In those two minutes, 40 phones received it; two students took screenshots; one forwarded it to '
         'another group. Karan deleted one copy.'),
        ('It is used', 'Meena searches for a cricket bat once.', 'For a week, cricket bats appear in advertisements on '
         'other sites and in her video suggestions: her search and her visits were used to choose what she is shown.'),
        ('It is judged', 'A company checks the public profile of a candidate before an interview.', 'It finds both a '
         'school science project she shared and, five years earlier, a string of rude comments. Both speak for her.'),
        ('It can be misused', 'Rohan posts a photo of his new debit card "to show it off", with the number visible.',
         'Anyone who saw the post now has the card number and his name: half of what a fraudster needs.'),
        ('It can trace a person', 'An account with a made-up name sends threats to a student.', 'The platform\'s log '
         'kept the IP address and time of every message; the ISP\'s records, asked for by the police, lead to a home '
         'connection.'),
    ]
    md += ('## Why deleting is not enough\n\n')
    md += pic('c17-col-deleted.png', 'Your review photo after you delete your post: the copy on the store\'s page is '
              'gone; the store\'s backup, a screenshot on a shopper\'s phone and a copy in a search engine may remain', 760)
    md += ('*The book\'s Figure 17.4. Deleting your post removes the one copy that is yours (orange). The other three '
           'belong to other people: you cannot reach them, so they may remain. The first case below is the same idea in a '
           'class group.*\n\n')
    md += '## The five reasons, one case each\n\n| Reason | The case | What happened |\n|---|---|---|\n'
    for r, c_, w in cases:
        md += f'| **{r}** | {c_} | {w} |\n'
    md += '\n'
    md += ('## Privacy settings, step by step\n\nThe words differ from app to app, but the places are nearly always the '
           'same: your **profile picture or menu → Settings → Privacy** (sometimes *Account privacy*). Then go through '
           'these one by one:\n\n'
           '1. **Who can see your posts:** choose *Friends* or *Only me*, not *Public*.\n'
           '2. **Who can find you** by your phone number or email: turn it off, or *Friends of friends*.\n'
           '3. **Who can send you messages or requests:** limit it to people you know.\n'
           '4. **Who can tag you, and whether tags need your approval:** ask for approval.\n'
           '5. **Location in posts:** turn it off.\n'
           '6. **Old posts:** many apps can limit all old posts to friends in one step.\n'
           '7. **Apps and sites connected to the account:** remove the ones you do not use.\n\n'
           'Do this once on every account, and again after a big app update: an update can bring new settings with '
           'open defaults.\n\n')
    ok(len(re.findall(r'^\d\. \*\*', md, re.M)) == 7, 'the book promises seven settings')
    md += ('## One more case: a deleted review\n\n*Ishaan was angry about a late delivery and wrote a rude review on the '
           'store\'s page, with a photo of the delivery slip showing the delivery person\'s name and phone number. The '
           'next morning he felt sorry and deleted the review. A month later he found the same review, photo and all, '
           'as a screenshot on another shop\'s page about "customers who shout".* (i) Where did the copy come from? '
           '(ii) Which parts of the slip should never have been in the photo, and why? (iii) What can Ishaan do now?\n\n')
    md += answer_box('(i) While the review was up, another shopper (or the other shop) took a screenshot of it; deleting '
                     'the review removed only Ishaan\'s copy on the store\'s page (the orange copy in Figure 17.4), not the '
                     'screenshot. (ii) The delivery person\'s name and phone number: they are someone else\'s personal '
                     'data, and posting them breaks that person\'s privacy (be respectful, 17.5). (iii) Ask the other shop '
                     'to remove the screenshot, report it to the site if it does not, and write a short, polite review '
                     'about the late delivery instead: precise, polite and credible (17.6).')
    md += ('## Check yourself\n\n**(1)** Give one way in which a digital footprint can help you, not harm you.\n\n')
    md += answer_box('A good footprint speaks for you: a project you shared, a helpful answer in a forum, or a well-made '
                     'video can be found by a college or an employer.')
    write('more-17-3-why-it-matters.md', md)


# ============================================================== O10 Police Files in full
def p_police():
    md = head('From the Police Files, in full: following the footprints', 'section 17.3',
              'The book\'s box tells, in one paragraph, how investigators follow the footprints of a "digital arrest" '
              'fraud back to the people. Here are the five steps in full: what is recorded at each, who holds it, and '
              'why speed matters')
    md += ('## The fraud, in short\n\nA caller, pretending to be a police officer or another official, tells the victim '
           'that a parcel or a bank account in their name is linked to a crime. The victim is kept on a video call, '
           'frightened, told not to tell anyone, and made to send money "for verification" to accounts the caller '
           'names. These are **mule accounts**: bank accounts opened in the names of poor people, who are paid a little '
           'while criminals use them. Chapter 2 tells the story; this page follows the footprints.\n\n')
    md += ('| Step | What investigators look at | What is recorded | Who holds it |\n|---|---|---|---|\n'
           '| 1. The complaint | The victim\'s account of the calls and payments | The time of each call and payment, '
           'the numbers, the accounts | The victim; the complaint on the national portal |\n'
           '| 2. The money trail | Every transfer, from the victim to the first mule account and onwards | Accounts, '
           'amounts, times; the documents and phone number used to open each account | The banks |\n'
           '| 3. The cash | Where the money left the bank | The ATM, the time, the camera recording | The banks |\n'
           '| 4. The phones | The numbers that called, and the phones that used them | Who the numbers are registered '
           'to; which phone (device) used the number, and where | The phone companies |\n'
           '| 5. The internet | The video calls, messages and logins | The IP address and time of each, in the '
           'services\' logs; which customer had that address at that time | The services; the ISP |\n\n')
    md += ('**Why speed matters.** In step 2 the money moves from account to account within hours, and is then taken '
           'out in cash. A complaint made at once lets the banks **hold** the money still in the accounts. A complaint '
           'made a week later finds the accounts empty. That is why the helpline exists: call first, then write the '
           'full complaint.\n\n'
           '**Why no single footprint is enough.** An IP address leads to a connection, not a person; a bank account to '
           'a mule who may not know the callers; a phone number to a name that may be false. Put together, with the '
           'times matching, they lead from the money to the people.\n\n')
    md += ('## What to do: the reporting line\n\n'
           '| If | Do this |\n|---|---|\n'
           '| You get a call or message you suspect is a fraud (no money lost) | Hang up. Report it on **Chakshu**, on the '
           'Sanchar Saathi portal (sancharsaathi.gov.in) |\n'
           '| Money has been lost | Call **1930** at once, and file a complaint on **cybercrime.gov.in** |\n'
           '| Anyone says you are under "digital arrest" | It is a fraud: there is no such thing in Indian law. Hang up and '
           'tell an adult |\n\n')
    md += ('**Checked on ' + CHECKED + ' against the official pages.** The Sanchar Saathi portal describes Chakshu as the '
           'place to report *suspected fraud communication* received by call, SMS or messaging, and says it is **not** '
           'the place to report financial fraud or cyber crime: for those, 1930 and cybercrime.gov.in. The Indian Cyber '
           'Crime Coordination Centre\'s advisory on the "digital arrest" scam (06 March 2025) says: *"There is no '
           'concept of Digital Arrest under any Indian Laws"*, *"Real law enforcement won\'t arrest you digitally"*, '
           'and *"Report cyber frauds immediately at www.cybercrime.gov.in or by calling 1930."*\n\n')
    md += ('## Check yourself\n\n**(1)** A victim lost money yesterday and wants to wait until Monday to report it. What '
           'would you tell them, and why?\n\n')
    md += answer_box('Call 1930 now and file a complaint on cybercrime.gov.in: the money moves through mule accounts within '
                     'hours, and only a quick complaint lets the banks hold what is still there.')
    write('practice-police-files-in-full.md', md)


# ============================================================== O11 17.4
def p_17_4():
    md = head('Online for 17.4: digital society and the netizen', 'section 17.4',
              'The book defines a digital society and a netizen, and gives four rights that are also duties. This page '
              'gives more examples of each, and a short reflection')
    md += ('## A digital society: one day, counted\n\n| Part of the day | Done digitally | Done before without a phone |\n'
           '|---|---|---|\n'
           '| Morning | Check the school bus on an app | Wait at the stop |\n'
           '| School | Submit homework online; a quiz on the class tablet | Notebook, paper test |\n'
           '| Afternoon | Pay for a snack by scanning a code | Cash |\n'
           '| Evening | A video lesson; messages with friends | A tuition class; a phone call |\n'
           '| Night | Order a shirt; book a train ticket | A shop; a queue at the station |\n\n'
           'Each line in the middle column leaves a footprint, and each is done among other people: that is why '
           'behaviour online matters as much as behaviour in a classroom.\n\n')
    md += ('## Safely, ethically, legally: one example each\n\n'
           '- **Safely:** you do not share your OTP with anyone, not even a caller who says he is from your bank.\n'
           '- **Ethically:** you do not pass off a classmate\'s project, found online, as your own.\n'
           '- **Legally:** you do not download a new film from a site that has no right to share it (Chapter 18).\n\n')
    md += ('## Rights and duties, on more cases\n\n| Right | It is broken when … | The duty that matches it |\n|---|---|---|\n'
           '| Privacy | Someone posts your marks list in a public group | Do not post others\' details or photos without consent |\n'
           '| Free expression | You are shouted down for a polite opinion | Let others disagree; argue with the idea, not the person |\n'
           '| Safety | You get threatening messages | Never threaten or bully; report what you see |\n'
           '| Your own work | Your drawing is posted by someone else as theirs | Credit others\' work; ask before using it |\n\n')
    md += try_it('which duties do you keep?', 'Look at your last ten messages or posts. For each, ask: did it respect '
                 'someone\'s privacy, let them disagree, keep them safe, and credit their work? Write one thing you '
                 'would now do differently.')
    md += ('## Check yourself\n\n**(1)** Why is "netizen" a good word for a user of the internet?\n\n')
    md += answer_box('It joins **net** and **citizen**: like a citizen of a country, a user of the internet has rights and '
                     'duties towards the others who share it.')
    write('more-17-4-netizen.md', md)


# ============================================================== O12 17.5
def p_17_5():
    md = head('Online for 17.5: net etiquettes', 'section 17.5',
              'The book gives the three parts (be ethical, respectful, responsible) with NCERT\'s six headings. This page '
              'takes them through more cases, shows how to recognise cyber bullying and help, and how to report a post')
    md += links([('see-it-etiquette-check.md', 'Etiquette check',
                  'Thirty messages and posts: choose the etiquette kept or broken, and see why')])
    cases = [
        ('Sana downloads a paid e-book from a free site and shares it in her group', 'Be ethical: no copyright violation',
         'The book belongs to its author and publisher; sharing it without permission is wrong even if it is easy'),
        ('Dev answers a question in a coding forum with a tested program and explains it', 'Be ethical: share the expertise',
         'He shares what he knows, true and clear'),
        ('Ishaan posts a classmate\'s phone number in a public group "so people can call her"',
         'Be respectful: respect privacy', 'The number was hers to share, not his'),
        ('In a debate group, Arjun mocks the way a member writes English', 'Be respectful: respect diversity',
         'People differ in language and background; disagree with ideas, never mock the person'),
        ('A group keeps posting edited photos of one student for a week', 'Be responsible: avoid cyber bullying',
         'Repeated posts to hurt and embarrass one person are cyber bullying'),
        ('Someone posts insults under every comment to start fights; Nisha replies angrily each time',
         'Be responsible: don\'t feed the troll', 'Every reply gives the troll the attention it wants'),
    ]
    md += '## The six headings, one case each\n\n| What happened | The etiquette | Why |\n|---|---|---|\n'
    for a, b, c_ in cases:
        md += f'| {a} | {b} | {c_} |\n'
    md += '\n'
    md += ('## Cyber bullying: how to recognise it\n\nIt is cyber bullying when **one person is targeted again and again** '
           'to be hurt, frightened or embarrassed. Signs in a friend: they become upset, quiet or angry after using the '
           'phone; they stop going to a group or to school; hurtful posts, edited photos or "jokes" about them keep '
           'appearing. Signs in a group: one name keeps coming up in the jokes; people "like" hurtful posts; a fake '
           'account posts about one person.\n\n'
           '**How to help.** Stay with your friend and tell them it is not their fault. Do not forward or "like" the '
           'posts. Keep screenshots, with the dates, as evidence. Report the posts and the account to the platform. Tell '
           'a parent or teacher; if there are threats, the police (Chapter 19).\n\n')
    md += ('**A troll is not always a bully.** A troll posts to provoke anyone, for fun; a bully targets one person again '
           'and again. The cure for a troll is no reply; a bully must be reported. When in doubt, report and block.\n\n')
    md += try_it('find out how to report a post (based on NCERT Activity 11.2)',
                 'On an app you use, find out how to report an abusive post, comment or account. In most apps it is the '
                 'same:\n\n'
                 '1. Press the three dots (⋮ or ⋯) beside the post, comment or profile.\n'
                 '2. Choose **Report**.\n'
                 '3. Choose the reason: *bullying or harassment*, *hate speech*, *false information*, *nudity*, '
                 '*scam*.\n'
                 '4. Add details if asked, and send. The person is not told who reported them.\n'
                 '5. Then **Block** the account, so it cannot reach you again.\n\n'
                 'Write down where the Report option was in your app, and which reasons it offered.')
    md += ('## Check yourself\n\n**(1)** Is one rude reply in an argument cyber bullying? Explain.\n\n')
    md += answer_box('Usually not by itself: it is impolite (it breaks the etiquettes). Cyber bullying is repeated '
                     'targeting of one person to hurt, frighten or embarrass them.')
    write('more-17-5-net-etiquettes.md', md)


# ============================================================== O14 17.6
def p_17_6():
    md = head('Online for 17.6: communication etiquettes', 'section 17.6',
              'The book gives the three parts (be precise, polite, credible), a good email, two replies to a review and, '
              'as Q10, what spam is and why it is a problem. This page gives emails and messages to correct, more examples of synchronous and asynchronous '
              'communication, spam, and three more reviews to answer')
    md += '## Correct these\n\n'
    items = [
        ('A message to a teacher at 11:40 pm: "hw??"',
         'Not precise (which homework?) and not polite (no greeting, at midnight). Better, in the morning: "Good morning, '
         'Ma\'am. Could you tell me the homework for Chapter 6 in Maths? Thank you, Aisha, XI B."'),
        ('An email with the subject "URGENT!!!!" and the message "SEND THE FORM"',
         'All capitals read as shouting; the subject says nothing. Better: subject "Admission form for the coding club"; '
         '"Could you please send me the admission form? Thank you."'),
        ('Twelve replies of "ok" and "👍" in a class group to one notice',
         'Respect time: a notice needs no reply from everyone. One reply from the class monitor is enough.'),
        ('A 200 MB folder of photos attached to an email to the whole class',
         'Respect data limits: upload them to a shared folder and send the link.'),
        ('"The test is definitely postponed, my cousin said so"',
         'Not credible: say only what you can stand by. "I heard the test may be postponed; let us wait for the '
         'teacher\'s notice."'),
    ]
    ok(len(items) == 5, 'the book promises five emails and messages')
    for k, (a, b) in enumerate(items, 1):
        md += f'**({k})** {a}\n\n' + answer_box(b, 'What is wrong, and a better version')
    md += ('## Synchronous or asynchronous?\n\n| Communication | Kind | Why |\n|---|---|---|\n'
           '| A phone call | Synchronous | Both speak at the same time |\n'
           '| A video meeting of the class | Synchronous | Live, in real time |\n'
           '| A live chat with a store\'s helpdesk | Synchronous | The answer comes while you wait |\n'
           '| An email to the principal | Asynchronous | The reply comes later |\n'
           '| A comment under a video | Asynchronous | Read and answered later |\n'
           '| A voice note | Asynchronous | Recorded now, heard later |\n'
           '| A post on a discussion forum | Asynchronous | Answered over hours or days |\n\n'
           '**Why the difference matters for etiquette.** In synchronous talk, wait for your turn and keep your '
           'microphone off when you are not speaking. In asynchronous talk, do not expect an instant answer, and '
           'write the message so that it can be understood without a conversation: a subject, the point, your name.\n\n')
    md += ('## Spam\n\nSpam is unwanted messages sent in bulk, usually advertisements or frauds: "You have won a phone!", '
           '"Your account will be blocked, click here", "Earn 5,000 a day from home". **Do not reply** (a reply tells '
           'the sender your address is real), **do not open attachments or links**, mark it as spam (the filter '
           'learns), and delete it. Never forward chain messages: forwarding is how spam spreads.\n\n')
    md += '## Three more reviews to answer\n\n'
    reviews = [
        ('"Delivery took 9 days. Useless."',
         '"We are sorry your order took 9 days; that is longer than we promise. Please share your order number and we '
         'will find out what went wrong and refund the delivery charge."'),
        ('"The shirt colour is different from the photo."',
         '"Thank you for telling us. Screens show colours a little differently, but this should not have happened. You '
         'can return the shirt free of cost; reply with your order number and we will arrange a pickup."'),
        ('"Great jeans, but the size chart is confusing."',
         '"Thank you for the kind words and the suggestion! We are adding measurements in centimetres to the size chart '
         'this week."'),
    ]
    ok(len(reviews) == 3, 'the book promises three reviews')
    ok(md.split('## Synchronous or asynchronous?')[1].split('**Why the difference')[0].count('\n|') - 2 == 7,
       'the book promises seven kinds of communication')
    for r, a in reviews:
        md += f'**Review:** {r}\n\n' + answer_box(a + ' *Polite, precise (what will be done) and credible (only what the '
                                                 'store can do).*', 'A good reply')
    write('more-17-6-communication.md', md)


# ============================================================== O15 17.7
def p_17_7():
    md = head('Online for 17.7: social media etiquettes', 'section 17.7',
              'The book gives NCERT\'s two parts (be secure, be reliable) with three checks before forwarding and the '
              'test "Is it true? Is it kind? Is it necessary?". This page checks five made-up forwards, gives more cases, '
              'and, for papers that ask more, further rules for social media')
    md += ('## Should I forward this? The three checks as a flowchart\n\nTable 17.5 of the book gives three checks '
           'before you forward anything. Here they are in the order you ask them. A "No" at any check, or "I am not '
           'sure", leads to the same box: hold the message and check with someone who knows.\n\n')
    md += pic('c17-col-forward-flow.png', 'Flowchart: a message says forward to all; box 2 asks who wrote it, box 3 '
              'when, box 4 whether anyone reliable reports it; any No leads to box 6, hold it and ask the school; three '
              'Yes answers lead to box 5, forward it or better the official notice', 560)
    md += ('**The class-group message, through the boxes.** "Schools closed tomorrow, forward to all" (Check yourself '
           'in 17.7 of the book). **Box 2:** who wrote it? No name, no office: it only says "forward to all". That is '
           'a **No**, so the message goes to **box 6**: do not forward it; look for the school\'s own notice or ask a '
           'teacher. If the school\'s notice is there, the message is true, and the best thing to forward is the notice '
           'itself (**box 5**), because it carries its source with it.\n\n'
           '**Why "not sure" counts as No.** A forward you hold back costs nothing; a false one reaches every member of '
           'the group in a minute and cannot be taken back (section 17.3).\n\n')
    md += ('## Five forwards, checked\n\nEach of these was made up for this page. Apply the three checks: **who wrote it, '
           'when, and does anyone reliable report it?**\n\n')
    fw = [
        ('"Government giving free laptops to all Class XI students. Register at this link before Sunday!"',
         'No named source; a link that asks for details; "before Sunday" to hurry you. Official schemes are announced on '
         'official websites. **Do not forward; do not click.**'),
        ('A photo of a flooded road with "Today in our city!!"', 'No date or source. Old photos are often passed off as '
         'new; a search for the photo may show it is from another year or another country. **Check first.**'),
        ('"School closed tomorrow due to heavy rain" in the class group',
         'Check the school\'s own notice or a teacher. If it is not there, it is not true yet.'),
        ('"Drinking hot water every hour cures all fevers, doctors say"', '"Doctors say" names no one. Health claims need '
         'a reliable source; false ones can hurt people. **Do not forward.**'),
        ('The board\'s date sheet as a PDF, with the board\'s official address in the message',
         'A named, reliable source with a date: still, open the board\'s own website to confirm before sharing.'),
    ]
    ok(len(fw) == 5, 'the book promises five forwards')
    for k, (a, b) in enumerate(fw, 1):
        md += f'**({k})** {a}\n\n' + answer_box(b, 'The checks')
    md += ('## Be secure and be reliable: more cases\n\n| What happened | The etiquette | What to do |\n|---|---|---|\n'
           '| A stranger with a famous actor\'s photo sends a friend request | Know who you befriend | Do not accept; it may be a fake profile |\n'
           '| Your friend uses the same password on every app | Choose your password wisely | A different strong password for each (Chapter 19) |\n'
           '| You want to post a photo of your new phone bill | Think before you upload | It shows your name, number and address: do not |\n'
           '| An online friend of six months wants to meet alone | Never meet an online-only friend alone | Tell your parents; meet only with them, in a public place |\n\n')
    md += '## More rules for social media\n\n'
    md += sometimes_box(
        'The syllabus names only NCERT\'s two parts, and the papers ask those. Some books add these rules; learn them for '
        'a longer answer.\n\n'
        '| Rule | What it means | An example |\n|---|---|---|\n'
        '| Be authentic | Be yourself; do not pretend to be someone else | Use your real name with friends, not a made-up profile |\n'
        '| Don\'t pick fights online | Disagree calmly or not at all | Leave a heated thread instead of adding to it |\n'
        '| A fake name does not hide you | Every post carries the passive footprint | A fake account that threatens someone can be traced (17.1, 17.3) |\n'
        '| Protect your identity | Keep personal details out of public posts | No birthday, school, address or phone number in a public profile |\n'
        '| The publicity test | Would you be happy to see this on a large board by the road, tomorrow or in ten years? | If not, do not post it |\n'
        '| Respect your audience | Write for everyone who may read it | No slang, insults or private jokes in a public post |\n'
        '| Respect others\' feelings | Care with religion, politics and other beliefs | Do not post jokes that mock a faith or a community |\n'
        '| Say when a view is your own | If you belong to a school or a club, do not seem to speak for it | "In my own view …" in a post about a school decision |\n'
        '| Look after your own page | You are responsible for the comments under your posts | Remove abusive comments; block the people who post them |')
    md += ('## Check yourself\n\n**(1)** Apply "Is it true? Is it kind? Is it necessary?" to this post: a joke about a '
           'classmate\'s haircut, with her photo.\n\n')
    md += answer_box('It may be true, but it is not kind and not necessary: do not post it. It also posts her photo '
                     'without consent (privacy).')
    write('more-17-7-social-media.md', md)


# ============================================================== O16 Beyond (with the photo program, run here)
PHOTO_PROG = '''from PIL import Image                     # box 2: Pillow, a library (pip install pillow)

photo = Image.open("jeans.jpg")           # box 2: open the photo
gps = photo.getexif().get_ifd(0x8825)     # box 3: 0x8825 is the part that keeps the location
if len(gps) == 0:                         # box 4: any location in it?
    print("This photo carries no location.")         # box 5
else:
    d, m, s = gps[2]                      # box 6: latitude in degrees, minutes, seconds
    lat = float(d + m / 60 + s / 3600)
    d, m, s = gps[4]                      # box 6: longitude
    lon = float(d + m / 60 + s / 3600)
    print("Taken at", round(lat, 4), gps[1], round(lon, 4), gps[3])   # box 7
'''


def make_photos():
    """Two photos for the page: one with location data (a public place: India Gate, New Delhi), one without."""
    from PIL import Image, ImageDraw
    from PIL.ExifTags import GPS, IFD
    im = Image.new('RGB', (480, 320), '#DCE8F7')
    dr = ImageDraw.Draw(im)
    dr.rectangle((170, 60, 310, 280), fill='#1F2A44')          # a pair of jeans, very simply
    dr.rectangle((170, 60, 310, 95), fill='#2B3A5E')
    dr.polygon([(240, 120), (225, 280), (255, 280)], fill='#DCE8F7')
    dr.text((10, 10), 'A photo made for this page', fill='#222222')
    ex = Image.Exif()
    ex[0x010F] = 'Example camera'
    g = ex.get_ifd(IFD.GPSInfo)
    g[GPS.GPSLatitudeRef], g[GPS.GPSLatitude] = 'N', (28.0, 36.0, 46.44)
    g[GPS.GPSLongitudeRef], g[GPS.GPSLongitude] = 'E', (77.0, 13.0, 46.2)
    im.save(IMG / 'c17-photo-with-location.jpg', exif=ex, quality=90)
    im.save(IMG / 'c17-photo-without-location.jpg', quality=90)


def run_photo(name):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'jeans.jpg').write_bytes((IMG / name).read_bytes())
        (Path(d) / 'photo.py').write_text(PHOTO_PROG, encoding='utf-8')
        r = subprocess.run([sys.executable, '-X', 'utf8', 'photo.py'], cwd=d, capture_output=True, text=True,
                           encoding='utf-8', timeout=60)
    ok(r.returncode == 0, r.stderr)
    return r.stdout


def p_beyond():
    make_photos()
    with_loc = run_photo('c17-photo-with-location.jpg')
    without = run_photo('c17-photo-without-location.jpg')
    ok(with_loc.strip() == 'Taken at 28.6129 N 77.2295 E', with_loc)
    ok(without.strip() == 'This photo carries no location.', without)
    md = head('Beyond the syllabus: more on footprints', 'further study, sections 17.1–17.3',
              'For readers who want to know more: how a browser can be recognised without cookies, a photo\'s hidden '
              'location read by a short Python program, and more about IP addresses and what a secure connection hides')
    md += page_note('Nothing on this page is asked in the Class XI exam. The IP-address part is the start of the Class XII '
                      'networks unit.')
    md += ('## Browser fingerprinting\n\nEven with cookies blocked, a site can often recognise a browser by putting '
           'together the many small facts it sends anyway: the user agent, the screen size, the time zone, the '
           'language, the fonts and features it supports. Each fact is shared by millions; together they may be shared '
           'by very few. This combination is called a **browser fingerprint**. It is passive (you send it without '
           'knowing), and clearing your cookies does not change it. See which of these facts your own browser sends on '
           '[What a website can see about you](see-it-what-a-website-can-see.md).\n\n')
    md += ('## A photo\'s hidden location, read by Python\n\nA phone\'s camera can store, inside each photo, the date, '
           'the phone\'s model and the place where it was taken, as latitude and longitude. This hidden part of the file '
           'is called **EXIF data**. The book (17.2) says a photo shared as a file can carry that place with it; here a '
           'short program reads it. It uses **Pillow**, a library for pictures (install it with `pip install pillow`; '
           'Chapter 16 explains libraries).\n\n')
    md += pic('c17-col-photo-flow.png', 'Flowchart of the photo program: open the photo, read the location part, and '
              'either print the latitude and longitude or print that there is no location', 520)
    md += '```python\n' + PHOTO_PROG + '```\n\n'
    md += (f'*Run by Python {PYV} on [the photo with location data]({"../../assets/images/ch17/c17-photo-with-location.jpg"}), '
           'saved as `jeans.jpg`:*\n\n```text\n' + with_loc + '```\n\n'
           f'*Run on [the same photo without it]({"../../assets/images/ch17/c17-photo-without-location.jpg"}):*\n\n'
           '```text\n' + without + '```\n\n')
    md += ('**Reading the program.** Box 3 takes the part of the EXIF data that keeps the location (its number is '
           '`0x8825`); it is a dictionary (Chapter 15) whose keys are numbers. Key 2 holds the latitude as three values, '
           'degrees, minutes and seconds, and key 1 its letter, N or S; keys 4 and 3 do the same for the longitude. A '
           'degree has 60 minutes and a minute 60 seconds, so `d + m / 60 + s / 3600` turns the three into one number of '
           'degrees; Pillow keeps the three as exact fractions, so `float()` turns the result into an ordinary float. The place, 28.6129 N 77.2295 E, is India Gate in New Delhi: a public place chosen for this page.\n\n'
           '**What this means for you.** Many apps remove the location when you post a photo, but a photo sent **as a '
           'file** (as a document, by email, or copied) usually keeps it. Turn off *location tags* (or *save location*) '
           'in your camera\'s settings if you do not want your photos to carry it.\n\n')
    md += ('## More about IP addresses\n\n'
           '- **Shared and private addresses.** Your home router gets one public address from the ISP and gives each '
           'device at home a **private address**, such as `192.168.1.5`, which works only inside the home. Every device '
           'goes out to the internet with the one public address: that is why the book says an IP address identifies a '
           'connection, not a person. A mobile network goes further and shares one public address among many '
           'customers.\n'
           '- **IPv6.** The addresses in the book (four numbers from 0 to 255) are **IPv4**: about 4.3 billion of them, '
           'too few for every device in the world. The newer **IPv6** has addresses of eight groups of four hexadecimal '
           'digits (Chapter 4), such as `2001:db8::25` (also from a range kept for examples), enough for every device '
           'many times over.\n'
           '- **Many servers behind one name.** A busy site such as a large store may answer from hundreds of servers. The '
           'DNS may give different people different addresses for the same name, often the address of a server near '
           'them.\n'
           '- **What HTTPS hides, and what it does not.** When the address starts with `https://` (often shown with a '
           'lock), the **data** of each packet is scrambled (encrypted) between your browser and the server: the networks '
           'on the way cannot read what you typed or the page you got. The **two addresses** on each packet are not '
           'hidden (they are needed to deliver it), and the site\'s own server still sees and logs everything.\n'
           '- **From a log line to a customer.** A server\'s log gives an address and a time. The ISP\'s records say '
           'which customer had that address at that second. A difference of a few minutes, or a wrong time zone, may '
           'point to a different customer: that is why investigators ask for the exact time with the time zone.\n\n')
    write('beyond-more-on-footprints.md', md)


# ============================================================== O18 Bridge
def p_bridge():
    md = head('Bridge to Class XII: computer networks', 'further study, section 17.1',
              'Figure 17.1 of the book is the first page of the Class XII unit on computer networks. Here is what that '
              'unit builds on it, one paragraph each')
    md += page_note('Not asked in Class XI. In Class XII the "Computer Networks" unit is examined.')
    md += pic('c17-col-request.png', 'Figure 17.1 in colour: the start of the Class XII networks unit', 680)
    rows = [
        ('IP address', 'In Class XI, the number of a connection. In Class XII you learn its two versions (IPv4 and IPv6) '
         'and that it, with the **MAC address** of the network card, finds a device on a network.'),
        ('DNS and the URL', f'In Class XI, the DNS turns `{NAME}` into a number. In Class XII the whole web address, the '
         '**URL** (such as `https://www.weather.example/today`), is taken apart: the protocol, the domain name and the '
         'path.'),
        ('Packet switching', 'In Class XI, a request travels in a packet. In Class XII, **packet switching**: a long '
         'message is cut into packets that may travel by different routes and are joined at the end; compared with '
         '**circuit switching**, as in an old telephone call.'),
        ('TCP/IP', 'The rules (protocols) every packet follows: **IP** delivers each packet by its addresses; **TCP** '
         'numbers the packets, asks again for lost ones and puts them back in order. Also HTTP, FTP, SMTP and others.'),
        ('Web servers and the web', 'In Class XI, a server keeps a log. In Class XII: a **web server**, a **web page** '
         'and a **website**, a web browser and its add-ons, and cookies (Sometimes asked here).'),
        ('Networks and devices', 'Your ISP and "the internet" of Figure 17.1 become **LAN, MAN, WAN**, topologies, and '
         'the devices that pass packets on: modem, switch, router, gateway.'),
    ]
    md += '| Class XI (this chapter) | What Class XII builds on it |\n|---|---|\n'
    for a, b in rows:
        md += f'| **{a}** | {b} |\n'
    md += '\n'
    write('bridge-to-class-xii.md', '---\nsyllabus: further\n---\n\n' + md)   # the markers hook: further study


# ============================================================== O1 index, O23 end page
EXAM = [
    ('revise-chapter-map.md', 'The whole chapter map', 'the whole chapter'),
    ('more-17-1-your-footprint.md', 'Online for 17.1: the six steps one at a time, your location from an IP address', '17.1'),
    ('see-it-follow-a-packet.md', 'Follow a packet', '17.1'),
    ('more-17-2-active-and-passive.md', 'Online for 17.2: more examples, a note on searches', '17.2'),
    ('see-it-active-or-passive.md', 'Active or passive? Forty actions to sort', '17.2'),
    ('see-it-what-a-website-can-see.md', 'What a website can see about you', '17.2'),
    ('more-17-3-why-it-matters.md', 'Online for 17.3: five reasons on five cases, privacy settings', '17.3'),
    ('practice-police-files-in-full.md', 'From the Police Files, in full', '17.3'),
    ('more-17-4-netizen.md', 'Online for 17.4: digital society, rights and duties', '17.4'),
    ('more-17-5-net-etiquettes.md', 'Online for 17.5: six cases, cyber bullying, how to report a post', '17.5'),
    ('see-it-etiquette-check.md', 'Etiquette check: thirty messages', '17.5–17.7'),
    ('more-17-6-communication.md', 'Online for 17.6: emails to correct, spam, three reviews', '17.6'),
    ('more-17-7-social-media.md', 'Online for 17.7: five forwards checked, more cases', '17.7'),
    ('questions/index.md', 'Questions with answers, by type', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 17 cheat sheet (printable A4)', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 7 exam tips of the chapter', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'end of the chapter'),
]
SOMETIMES = [
    ('sometimes-asked-cookies-and-private-browsing.md', 'Cookies in full, super cookies, the referrer, the user agent, '
     'private browsing', '17.2, 17.3'),
    ('more-17-7-social-media.md#more-rules-for-social-media', 'More rules for social media (the publicity test and others)',
     '17.7'),
]
FURTHER = [
    ('beyond-more-on-footprints.md', 'Fingerprinting, a photo\'s location read by Python, more about IP addresses, HTTPS',
     '17.1–17.3'),
    ('beyond-data-protection-law.md', 'India\'s data protection law: the Digital Personal Data Protection Act, 2023',
     '17.2, 17.3'),
    ('bridge-to-class-xii.md', 'Bridge to Class XII: computer networks', '17.1'),
]


def p_index():
    def table(rows, cls, label):
        s = '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, t_, sec in rows:
            ok(f.split('#')[0] == 'questions/index.md' or (D / f.split('#')[0]).exists() or f.split('#')[0] in GENERATED_LATER,
               f'index links a missing page {f}')
            s += f'| [{t_}]({f}) | <span class="syl-tag syl-tag--{cls}">{label}</span> | {sec} |\n'
        return s + '\n'
    md = ('# Chapter 17: Digital Footprints and Netiquette\n\nThe online pages of Chapter 17 of *Computer Science with '
          'Python, CBSE Class XI*, in three groups. The tag says whether a page is for the exam.\n\n')
    md += pic('c17-col-two-lanes.png', 'One evening on the store\'s app in two lanes: what you gave on purpose above the '
              'time line, what was recorded as you went below it, and the advertisement the next morning', 760)
    md += ('*The book\'s Figure 17.2 in colour. Every action in the top lane made something in the bottom lane too; the '
           'next morning, another site shows an advertisement for black jeans.*\n\n')
    md += '## <span class="syl-head syl-head--syllabus"></span>For the exam\n\n' + table(EXAM, 'syllabus', 'In syllabus')
    md += ('## <span class="syl-head syl-head--sometimes"></span>Sometimes asked\n\n'
           + table(SOMETIMES, 'sometimes', 'Sometimes asked'))
    md += ('## <span class="syl-head syl-head--further"></span>Further study (not in syllabus)\n\n'
           + table(FURTHER, 'further', 'Not in syllabus'))
    md += ('## For teachers: this chapter in NCERT\'s order\n\nNCERT teaches these lines in its chapter 11 (Societal '
           'Impact), sections 11.2 and 11.3. This book follows the same order and adds how a footprint is made (Figure '
           '17.1, with the IP address, the DNS and the server\'s log), the evening in two lanes, how a third-party cookie '
           'follows you (Figure 17.3), where to see your own '
           'footprint, and the Police Files.\n\n'
           '| NCERT Class XI | This book |\n|---|---|\n'
           '| 11.2 Digital footprints (active and passive; Figure 11.2) | 17.1, 17.2, 17.3 |\n'
           '| 11.3 Digital society and netizen | 17.4 |\n'
           '| 11.3.1 Net etiquettes (be ethical, be respectful, be responsible) | 17.5 |\n'
           '| 11.3.2 Communication etiquettes (be precise, be polite, be credible) | 17.6 |\n'
           '| 11.3.3 Social media etiquettes (be secure, be reliable) | 17.7 |\n'
           '| Activities 11.1 and 11.2 | Try it on the 17.1 and 17.5 pages |\n'
           '| Activity 11.3 (a stronger password) | Chapter 19 |\n\n')
    write('index.md', md, foot=False)


GENERATED_LATER = {'revise-chapter-map.md', 'see-it-follow-a-packet.md', 'see-it-active-or-passive.md',
                   'see-it-what-a-website-can-see.md', 'see-it-etiquette-check.md', 'homework-sheets.md',
                   'homework-answer-key.md', 'revise-cheat-sheet.md', 'practise-and-revise.md',
                   'revise-exam-bytes.md'}


def p_end():
    md = head('Practise and revise: Chapter 17', 'the end of the chapter',
              'Questions, homework, revision sheets and flashcards for the whole chapter, and the four See-it pages')
    md = md.replace('# Practise and revise: Chapter 17\n\n*Chapter 17 · the end of the chapter.',
                    '# Practise and revise: Chapter 17\n\n*Chapter 17 · the end of the chapter.')
    md += links([
        ('questions/index.md', 'Questions with answers', 'By type: multiple choice, fill in the blanks, true or false, '
         'assertion and reason, short and long answers, case studies, sort the actions, which etiquette?, correct the '
         'message'),
        ('see-it-what-a-website-can-see.md', 'What a website can see about you', 'Your own browser, read in your own '
         'browser; nothing is sent'),
        ('see-it-follow-a-packet.md', 'Follow a packet', 'Choose a city and a request; go through the six steps'),
        ('see-it-active-or-passive.md', 'Active or passive?', 'Forty actions to sort, each with its reason'),
        ('see-it-etiquette-check.md', 'Etiquette check', 'Thirty messages and posts: which etiquette is kept or broken?'),
        ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
        ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
        ('revise-exam-bytes.md', 'Exam Bytes', 'The 7 exam tips printed in the chapter, in one place'),
        ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
        ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
        ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common '
         'mistakes'),
    ])
    write('practise-and-revise.md', md, foot=False)


def flow_picture():
    """The photo program's flowchart, boxes numbered as in the program's comments."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
    plt.rcParams['font.family'] = 'Segoe UI'
    W, H = 6.4, 6.0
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
    cx = 2.2
    box(cx, 5.6, 1.4, 0.45, 'Start', 1, PO, OR, 'pill')
    box(cx, 4.85, 2.6, 0.55, 'Open the photo\n(Pillow)', 2)
    box(cx, 4.0, 2.6, 0.55, 'Take the location part\n(EXIF 0x8825)', 3)
    box(cx, 2.95, 2.4, 0.95, 'Any location\nin it?', 4, 'white', INK, 'diamond')
    box(5.0, 2.95, 2.3, 0.65, 'Print "This photo\ncarries no location."', 5)
    box(cx, 1.85, 2.9, 0.65, 'Turn degrees, minutes, seconds\ninto degrees (lat, lon)', 6)
    box(cx, 1.0, 2.9, 0.55, 'Print the latitude\nand the longitude', 7)
    box(cx, 0.3, 1.4, 0.4, 'Stop', 8, PO, OR, 'pill')
    arr((cx, 5.37), (cx, 5.13))
    arr((cx, 4.57), (cx, 4.28))
    arr((cx, 3.72), (cx, 3.43))
    arr((cx, 2.47), (cx, 2.18))
    ax.text(cx + 0.1, 2.32, 'Yes', fontsize=9.5, color=INK)
    arr((cx + 1.2, 2.95), (3.85, 2.95))
    ax.text(3.45, 3.03, 'No', fontsize=9.5, color=INK)
    arr((cx, 1.52), (cx, 1.28))
    arr((cx, 0.72), (cx, 0.5))
    ax.plot([5.0, 5.0], [2.62, 0.3], color=INK, lw=1.3)
    arr((5.0, 0.3), (cx + 0.7, 0.3))
    f.savefig(IMG / 'c17-col-photo-flow.png', dpi=200, facecolor='white')
    plt.close(f)
    ok((IMG / 'c17-col-photo-flow.png').stat().st_size > 10000)


def forward_picture():
    """Idea 2 (another AI's notes, approved online 6 Dec): "Should I forward this?" as a flowchart of the book's three
    checks (Table 17.5: who wrote it, when, does anyone reliable report it); every "No" goes to one box: hold it."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
    plt.rcParams['font.family'] = 'Segoe UI'
    W, H = 6.4, 7.0
    f = plt.figure(figsize=(W, H))
    ax = f.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    INK, OR, BL, PO, PB, GR, GB = '#222222', '#E8730C', '#2F6DB5', '#FDE6CF', '#DCE8F7', '#2E7D32', '#E3F1E4'

    def box(x, y, w, h, s, n, fc=PB, ec=BL, shape='round'):
        if shape == 'diamond':
            ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)], fc=fc, ec=ec, lw=1.4))
        else:
            r = 0.25 if shape == 'pill' else 0.06
            ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc,
                                        ec=ec, lw=1.4))
        ax.text(x, y, s, ha='center', va='center', fontsize=9.5, color=INK, linespacing=1.15)
        dx = 0 if shape == 'diamond' else -w / 2 + 0.02
        dy = h / 2 + 0.02 if shape == 'diamond' else h / 2 - 0.02
        ax.add_patch(plt.Circle((x + dx - (0.45 if shape == 'diamond' else 0), y + dy - (0.12 if shape == 'diamond' else 0)),
                                0.13, color=OR, zorder=5))
        ax.text(x + dx - (0.45 if shape == 'diamond' else 0), y + dy - (0.125 if shape == 'diamond' else 0.005), str(n),
                ha='center', va='center', fontsize=9, color='white', fontweight='bold', zorder=6)

    def arr(a, b):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=12, color=INK, lw=1.3))
    cx, rx = 2.1, 5.15
    box(cx, 6.65, 2.2, 0.45, 'A message says\n"forward to all"', 1, PO, OR, 'pill')
    ys = [5.6, 4.3, 3.0]
    qs = ['Who wrote it?\nIs a person or office\nnamed?', 'When? Is the date\nclear, and is it\nabout now?',
          'Does anyone reliable\nreport it? (the school\'s\nnotice, an official site)']
    for k, (y, s) in enumerate(zip(ys, qs)):
        box(cx, y, 2.9, 1.05, s, k + 2, 'white', INK, 'diamond')
        arr((cx + 1.45, y), (rx - 1.0, y))
        ax.text(cx + 1.6, y + 0.07, 'No', fontsize=9.5, color=INK)
    arr((cx, 6.42), (cx, ys[0] + 0.53))
    for a, b in ((ys[0], ys[1]), (ys[1], ys[2])):
        arr((cx, a - 0.53), (cx, b + 0.53))
        ax.text(cx + 0.1, a - 0.72, 'Yes', fontsize=9.5, color=INK)
    box(cx, 1.75, 2.9, 0.65, 'Forward it, or better:\nforward the official notice', 5, GB, GR)
    arr((cx, ys[2] - 0.53), (cx, 2.08))
    ax.text(cx + 0.1, 2.27, 'Yes', fontsize=9.5, color=INK)
    box(rx, 4.3, 2.0, 3.2, 'Hold it.\nDo not forward.\n\nAsk the school\nor a teacher,\nor open the\nofficial site.', 6,
        PO, OR)
    box(cx, 0.6, 1.4, 0.45, 'Stop', 7, PO, OR, 'pill')
    arr((cx, 1.42), (cx, 0.83))
    ax.plot([rx, rx], [2.7, 0.6], color=INK, lw=1.3)
    arr((rx, 0.6), (cx + 0.7, 0.6))
    f.savefig(IMG / 'c17-col-forward-flow.png', dpi=200, facecolor='white')
    plt.close(f)
    ok((IMG / 'c17-col-forward-flow.png').stat().st_size > 10000)


def deleted_picture():
    """The book's new Figure 17.3 (v6, the deleted review photo), copied for the 17.3 page."""
    import shutil
    from ch17_common import CH
    src = CH / 'images' / 'c17-deleted-v6.png'
    ok(src.exists(), 'run the chapter\'s tools/figures_v6.py first')
    shutil.copy(src, IMG / 'c17-col-deleted.png')


def third_party_picture():
    """The book's Figure 17.3 (v8, W1: how a third-party cookie follows you), copied for the 17.2 page."""
    import shutil
    from ch17_common import CH
    src = CH / 'images' / 'c17-third-party-v7-2.png'
    ok(src.exists(), 'run the chapter\'s tools/figures_v7_2.py first')
    shutil.copy(src, IMG / 'c17-third-party-line.png')


# ============================================================== book v8 (online plan ch17-online-plan-v8-1.md)
def book_v8():
    from ch17_common import CH
    return (CH / 'ch17-digital-footprints-and-netiquette-v8.md').read_text(encoding='utf-8')


def exam_bytes():
    """O-H of plan v8-1: the 8 Exam Bytes of book v8, in the order of the book, with their sections."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(17)
    md8 = book_v8()
    t = ('# Revise: Exam Bytes of Chapter 17\n\n*Chapter 17 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all 8 of them, with their places in the book.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', md8, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 8, len(blocks))
    rows = md8.split('Table: Question map')[1].split('\n\n')[1]
    ok(len([r for r in rows.splitlines() if r.startswith('|')]) - 2 == 9, 'the question map has nine rows')
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt, b[:40])
        where = (f'Section {sec.split()[0]}' if re.match(r'17\.\d+ ', sec) else
                 'Questions' if sec.startswith(('Exam Corner', 'Questions', 'Quick practice')) else
                 'Start of the chapter')
        title, body = mt.group(1).rstrip('.:,?'), mt.group(2).strip()
        if 'Seven of the nine rows above' in body:
            body = body.replace('Seven of the nine rows above', 'Seven of the nine rows of the book\'s table *What the '
                                'exam asks from this chapter*')
        t += f'## {where}: {title}\n\n{body}\n\n'
    ok([w.split(':')[0] for w in re.findall(r'(?m)^## (.*)$', t)][:2] == ['Start of the chapter'] * 2)
    t += 'Each Exam Byte is also a card on the [flashcards page](flashcards.md).\n\n'
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-A and O-J of plan v8-1): every "Online for 17.x" paragraph of book v8 names the headings of its page
    in italics after "has:", in the printed order; the pages it says it opens are linked from the page."""
    md8 = book_v8()
    pages = {'17.1': 'more-17-1-your-footprint.md', '17.2': 'more-17-2-active-and-passive.md',
             '17.3': 'more-17-3-why-it-matters.md', '17.4': 'more-17-4-netizen.md', '17.5': 'more-17-5-net-etiquettes.md',
             '17.6': 'more-17-6-communication.md', '17.7': 'more-17-7-social-media.md'}
    n = 0
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* The page \*More on ' + re.escape(sec)
                      + r'\* has: (.*)', md8)
        ok(m, sec)
        par = m.group(1)
        has = re.split(r'\. (?:It also opens|Scan it)', par)[0]
        named = [x.rstrip(':., ') for x in re.findall(r'\*([^*]+)\*', has)]
        page = (D / f).read_text(encoding='utf-8')
        heads = re.findall(r'(?m)^## (.*?)\s*$', page)
        pos = [heads.index(x) if x in heads else -1 for x in named]
        ok(-1 not in pos, f'{sec}: {[x for x, q in zip(named, pos) if q == -1]} not headings of {f}')
        ok(pos == sorted(pos), f'{sec}: headings not in the printed order')
        opens = re.search(r'It also opens (.*?)(?:\. Scan|$)', par)
        if opens:
            for title in ('Follow a packet', 'Active or passive?', 'What a website can see about you',
                          'Cookies and private browsing', 'From the Police Files, in full', 'Etiquette check'):
                if title in opens.group(1):
                    ok(f'[{title}' in page, f'{sec}: the page does not link {title}')
        n += len(named)
    print(f'promises: {len(pages)} paragraphs, {n} headings, all on their pages')


flow_picture()
forward_picture()
deleted_picture()
third_party_picture()
p_17_1()
p_17_2()
p_cookies()
p_17_3()
p_police()
p_17_4()
p_17_5()
p_17_6()
p_17_7()
p_beyond()
p_bridge()
p_index()
p_end()
exam_bytes()
promises()
print('pages:', checks[0], 'checks, 0 wrong')
