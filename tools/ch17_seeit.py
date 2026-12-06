"""Chapter 17 "See it" pages (6 Dec 2026; online plan ch17-online-plan-v4-1.md, O4, O6, O7, O13; O-B approved).
  see-it-follow-a-packet.md          Follow a packet: 6 cities x 3 requests, six steps each, every step stored here
  see-it-active-or-passive.md        Active or passive?: 40 actions (20 of each), each with its reason
  see-it-what-a-website-can-see.md   What a website can see about you: read in the reader's own browser; nothing sent
  see-it-etiquette-check.md          Etiquette check: 30 messages and posts, the part of the etiquettes kept or broken
The logic is in book/assets/javascripts/ch17-footprints.js; the page test is tools/ch17_page_test.js (run at the end).
Run from the repository root:  python tools/ch17_seeit.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch17_common import ROOT, checks, head, ok, write  # noqa: E402


def script_block(prefix, data, call, controls):
    return (f'<div class="ch12-lab" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':'),
                                                                               ensure_ascii=False) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch17Footprints.{call}(JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n'
            '</script>\n\n')


# ============================================================== Follow a packet
CITIES = [('Noida', '198.51.100.23'), ('Chennai', '198.51.100.41'), ('Kolkata', '198.51.100.57'),
          ('Pune', '198.51.100.78'), ('Jaipur', '198.51.100.102'), ('Guwahati', '198.51.100.135')]
REQUESTS = [  # label, domain, server IP, data of the request, log path, data of the reply
    ('the weather', 'www.weather.example', '203.0.113.25', 'weather in {city}', '/weather?city={city}',
     "today's weather for {city}"),
    ('a search: "black jeans"', 'www.search.example', '203.0.113.60', 'search: black jeans', '/search?q=black+jeans',
     'a page of results'),
    ('a product page', 'www.store.example', '203.0.113.88', 'the page of a pair of black jeans', '/jeans/black-slim',
     'the page, with its photos and price'),
]


def run_of(city, ip, req, k):
    label, dom, sip, data, path, reply = req
    data, path, reply = data.format(city=city), path.format(city=city), reply.format(city=city)
    t = f'2026-12-06 20:{k:02d}:04'
    steps = [
        dict(title='You connect', text=f'Your phone in {city} joins the network. The **ISP** gives the connection the IP '
             f'address `{ip}`.', packet=None, log=None,
             adds=f'the ISP\'s record: which customer had `{ip}`, from what time.'),
        dict(title='The name becomes a number', text=f'Your phone asks the **DNS** for the IP address of `{dom}` and '
             f'gets `{sip}`.', packet=dict(src='', dst=sip, data='', srcCls='', dstCls='ch17-srv'), log=None,
             adds='the DNS server may note the name you asked for.'),
        dict(title='Your request is packed', text='The request is put into a **packet**: the **destination IP** (the '
             'server\'s) and the **source IP** (yours) are written on it, with the data.',
             packet=dict(src=ip, dst=sip, data=data, srcCls='ch17-you', dstCls='ch17-srv'), log=None,
             adds='your address is now written on the packet.'),
        dict(title='It travels', text='The packet goes through your ISP and from network to network towards '
             f'`{sip}`. Each network reads only the two addresses to pass it on.',
             packet=dict(src=ip, dst=sip, data=data, srcCls='ch17-you', dstCls='ch17-srv'), log=None,
             adds='the networks on the way see the two addresses.'),
        dict(title='The server writes it down', text=f'The server `{sip}` answers, and writes one line in its **log**: '
             'the time, your IP address and what you asked. You typed none of the first two.',
             packet=dict(src=ip, dst=sip, data=data, srcCls='ch17-you', dstCls='ch17-srv'),
             log=f'{t}  {ip}  GET {path}', adds='one log line: a piece of your **passive** footprint.'),
        dict(title='The reply comes back', text='The reply travels with the two addresses **swapped**: your address is '
             'now the destination, so it reaches your phone among thousands.',
             packet=dict(src=sip, dst=ip, data=reply, srcCls='ch17-srv', dstCls='ch17-you'),
             log=f'{t}  {ip}  GET {path}', adds='nothing new on the server; your browser may keep the page in its history.'),
    ]
    # checks: the request's source is the city's address, the reply's destination is it too, addresses swapped
    ok(steps[2]['packet']['src'] == ip and steps[5]['packet']['dst'] == ip)
    ok(steps[5]['packet']['src'] == steps[2]['packet']['dst'] == sip)
    ok(ip in steps[4]['log'] and path in steps[4]['log'])
    ok(ip.startswith('198.51.100.') and sip.startswith('203.0.113.') and dom.endswith('.example'))
    return dict(steps=steps)


def p_packet():
    data = dict(cities=[c for c, _ in CITIES], requests=[r[0] for r in REQUESTS],
                runs=[[run_of(c, ip, r, k * 3 + j) for j, r in enumerate(REQUESTS)] for k, (c, ip) in enumerate(CITIES)])
    ok(len(set(ip for _, ip in CITIES)) == len(CITIES))
    md = head('See it: Follow a packet', 'See it, section 17.1',
              'Choose a city and a request, then press Next to go through the six steps of Figure 17.1')
    md += ('**How it works.** Each step shows what happens and what it adds to your footprint; the packet is filled in '
           'cell by cell, and at step 5 the server writes its log line. **Nothing is sent anywhere:** every step was '
           'written when this page was made, with example addresses only (198.51.100.x for the phones, 203.0.113.x for '
           'the servers).\n\n')
    controls = ('<p><label>City: <select id="fp17-city"></select></label> <label>Request: <select id="fp17-req"></select>'
                '</label></p>\n<p><button id="fp17-back" class="md-button">Back</button> <button id="fp17-next" '
                'class="md-button md-button--primary">Next</button> <button id="fp17-again" class="md-button">Start '
                'again</button></p>')
    md += script_block('fp17', data, 'packetPage', controls)
    md += ('**What to look for.** Change the city: only the blue address changes. Change the request: the server\'s '
           'orange address and the data change. In every run, the reply\'s destination is the request\'s source: that is '
           'how the answer comes back. The whole story is in section 17.1 of the book; each step has its own picture on '
           '[Online for 17.1](more-17-1-your-footprint.md).\n\n')
    write('see-it-follow-a-packet.md', md)
    return data


# ============================================================== Active or passive?
ACTIVE = [
    ('You post a photo of your science project', 'you chose the photo and pressed post'),
    ('You type a question into a search box', 'you typed it on purpose'),
    ('You write a comment under a news story', 'you wrote it and sent it'),
    ('You fill in a delivery address while ordering', 'you typed it to get the parcel'),
    ('You send a voice note to a friend', 'you recorded it and sent it'),
    ('You change your profile picture', 'you chose a new picture'),
    ('You give a product three stars', 'you chose the rating'),
    ('You tag a friend in a photo', 'you chose to add the tag'),
    ('You join an online class and type your name', 'you typed your name'),
    ('You vote in an online poll', 'you chose an option and submitted it'),
    ('You upload your homework to the school portal', 'you chose the file and uploaded it'),
    ('You share a video link in a group', 'you pressed share'),
    ('You sign up for a newsletter with your email', 'you gave your email on purpose'),
    ('You write a post about your holiday', 'you wrote and published it'),
    ('You reply to an email', 'you wrote the reply'),
    ('You react with a heart to a message', 'you pressed the heart'),
    ('You type your city into a weather app', 'you typed the city'),
    ('You fill in a contest form with your phone number', 'you typed the number into the form'),
    ('You publish a short blog post on a study tip', 'you wrote and published it'),
    ('You forward a joke to your class group', 'you chose to forward it'),
]
PASSIVE = [
    ('A site notes how far down the page you scrolled', 'recorded while you read'),
    ('Your phone sends its IP address with a request', 'sent with every request without your doing anything'),
    ('A shopping app notes the items you looked at but did not buy', 'recorded while you browsed'),
    ('A video app notes the time of night you usually watch', 'recorded from your use'),
    ('A site places a cookie the first time you open it', 'the site did it; you only opened the page'),
    ('A map app saves the places you went to today', 'recorded as you moved'),
    ('Your browser keeps the history of the pages you opened', 'kept automatically'),
    ('A server writes your IP address and the time in its log', 'written without your typing either'),
    ('A music app notes which songs you skip', 'recorded while you listened'),
    ('An app notes your phone model and its operating system', 'sent by the phone, not typed by you'),
    ('Your camera stores the place in each photo it takes', 'stored automatically in the file'),
    ('A site notes the page you came from (the referrer)', 'sent by the browser when you followed a link'),
    ('A game records how many hours you played', 'recorded while you played'),
    ('An advertiser\'s box on a page reads its cookie in your browser', 'read without your knowing'),
    ('A fitness app counts the steps you walked', 'counted as you walked'),
    ('A keyboard app learns the words you type most often', 'learnt from your typing, not given on purpose'),
    ('A site guesses your city from your IP address', 'worked out from data you did not give it'),
    ('An app notes the time you open it every day', 'recorded from your use'),
    ('A messaging app shows when you were last online', 'recorded from your use'),
    ('Your browser saves what you typed into a form (autofill)', 'saved by the browser, not shared by you on purpose'),
]


def p_active():
    ok(len(ACTIVE) == 20 and len(PASSIVE) == 20)
    texts = [a for a, _ in ACTIVE + PASSIVE]
    ok(len(set(texts)) == 40, 'an action is repeated')
    items = []
    for (a, wa), (p, wp) in zip(ACTIVE, PASSIVE):   # interleaved, so the first view mixes the two kinds
        items.append(dict(text=a, answer='Active', rule='', why=f'Active: {wa}.'))
        items.append(dict(text=p, answer='Passive', rule='', why=f'Passive: {wp}.'))
    for it in items:
        ok(it['why'].startswith(it['answer'] + ':'))
    data = dict(choices=['Active', 'Passive'], items=items)
    md = head('See it: Active or passive?', 'See it, section 17.2',
              'Forty everyday actions, one at a time: choose active or passive, then read the reason')
    md += ('**The test is one question: did you mean to share it?** If you typed it, chose it or pressed a button to send '
           'it, it is **active**; if it was recorded about you while you did something else, it is **passive**. Press '
           '**Start again** for a new order.\n\n')
    controls = ('<p id="ap17-count" class="ch12-note"></p><div id="ap17-item"></div><p id="ap17-choices"></p>\n'
                '<p><button id="ap17-next" class="md-button md-button--primary">Next</button> <button id="ap17-again" '
                'class="md-button">Start again</button></p>')
    md += script_block('ap17', data, 'quizPage(\'ap17\', ', controls).replace("quizPage('ap17', (JSON", "quizPage('ap17', JSON")
    md += ('**One action often makes both kinds.** When you post a comment, the words are active; the time, your IP '
           'address and your phone, sent with it, are passive. The book (17.2) has twelve more examples and the evening '
           'in two lanes.\n\n')
    write('see-it-active-or-passive.md', md)
    return data


# ============================================================== Etiquette check
PARTS = ['Be ethical', 'Be respectful', 'Be responsible', 'Be precise', 'Be polite', 'Be credible', 'Be secure',
         'Be reliable']
GROUP = {'Be ethical': 'net', 'Be respectful': 'net', 'Be responsible': 'net', 'Be precise': 'communication',
         'Be polite': 'communication', 'Be credible': 'communication', 'Be secure': 'social media',
         'Be reliable': 'social media'}
ETQ = [  # text, part, kept?, rule, why
    ('"Downloaded the new film from a free site, here is the file for everyone!"', 'Be ethical', False,
     'no copyright violation', 'The film belongs to its makers; sharing a copy without their permission is wrong.'),
    ('Riya posts a careful, tested explanation of solving quadratic equations in a study forum.', 'Be ethical', True,
     'share the expertise', 'She shares what she knows well, and it is true and clear.'),
    ('Kunal copies a drawing from an artist\'s page and posts it as his own.', 'Be ethical', False,
     'no copyright violation', 'The drawing is the artist\'s work; posting it as his own is copying without credit.'),
    ('Tara answers a forum question about a phone fault with a guess she has not checked.', 'Be ethical', False,
     'share the expertise', 'Share only what you know well and have checked; a wrong answer can mislead people.'),
    ('Aman posts a screenshot of a friend\'s private message in the class group.', 'Be respectful', False,
     'respect privacy', 'The message was sent to him in private; it is not his to share without consent.'),
    ('Before posting the group photo, Neha asks everyone in it.', 'Be respectful', True, 'respect privacy',
     'Each person decides about their own photo.'),
    ('In a voice chat, Raj mocks a member\'s accent.', 'Be respectful', False, 'respect diversity',
     'People differ in language and background; never mock a person for who they are.'),
    ('"I disagree with your idea, but I can see why you think so."', 'Be respectful', True, 'respect diversity',
     'It disagrees with the idea, politely, and respects the person.'),
    ('A group keeps posting edited photos of one student for a week.', 'Be responsible', False, 'avoid cyber bullying',
     'Repeated posts to embarrass one person are cyber bullying.'),
    ('Sana ignores, reports and blocks an account that posts insults to start fights.', 'Be responsible', True,
     'don\'t feed the troll', 'No reply gives the troll nothing; reporting and blocking stops it.'),
    ('Vikram replies angrily to every provoking comment under his post.', 'Be responsible', False,
     'don\'t feed the troll', 'Every angry reply is the attention the troll wants.'),
    ('Someone sends threats to a classmate from a fake account.', 'Be responsible', False, 'avoid cyber bullying',
     'Threats are cyber bullying, and the fake account still leaves a footprint that can be traced.'),
    ('An email with the subject "Leave application, 12 December" and two clear lines.', 'Be precise', True,
     'respect time', 'The subject says what it is; the reader understands it at once.'),
    ('A 300 MB video attached to an email to the whole class.', 'Be precise', False, 'respect data limits',
     'It fills mailboxes and uses data; send a link to a shared copy.'),
    ('Sixty students each reply "ok" to one notice in the class group.', 'Be precise', False, 'respect time',
     'A notice needs no reply from everyone; sixty messages waste everyone\'s time.'),
    ('Instead of 40 photos, Isha sends one link to a shared folder.', 'Be precise', True, 'respect data limits',
     'One link instead of many large files saves everyone\'s data.'),
    ('"WHERE IS MY ORDER"', 'Be polite', False, 'no shouting', 'All capitals read as shouting, and there is no '
     'greeting or order number.'),
    ('"Thank you for your help, Sir. The notes were very useful."', 'Be polite', True, 'courteous words',
     'Polite and clear.'),
    ('"Your idea is stupid."', 'Be polite', False, 'polite even in disagreement',
     'Disagree with the idea in courteous words; do not insult.'),
    ('In a video class, Dev waits for his turn and unmutes only to speak.', 'Be polite', True,
     'polite in live (synchronous) talk', 'He does not talk over others.'),
    ('"I am 100% sure the exams are cancelled." (no source)', 'Be credible', False, 'say only what you can stand by',
     'Without a source, this can mislead the class and makes people trust him less.'),
    ('"I made a mistake yesterday: the test is on Friday, not Thursday."', 'Be credible', True, 'admit a mistake',
     'Correcting yourself makes people trust what you write.'),
    ('Meera writes a five-star review of a product she has never used.', 'Be credible', False,
     'say only what you can stand by', 'A review must be your own true experience.'),
    ('Arjun accepts a friend request from a stranger with no friends in common.', 'Be secure', False,
     'know who you befriend', 'The account may not be who it claims to be.'),
    ('Zoya uses the password 123456 for every account.', 'Be secure', False, 'choose your password wisely',
     'It is guessed at once, and one stolen password opens every account.'),
    ('Before forwarding a date sheet, Kabir checks the board\'s own website.', 'Be secure', True,
     'beware of fake information', 'He checks the source before forwarding.'),
    ('"Free data for all users, click here!" forwarded to every group.', 'Be secure', False,
     'beware of fake information', 'No source, a link to click: a typical fake; forwarding spreads it.'),
    ('Rohan posts a photo of his boarding pass with the booking number.', 'Be reliable', False,
     'think before you upload', 'The booking number lets anyone change or cancel his trip.'),
    ('Late at night Priya writes an angry post, waits till morning, reads it again and deletes it.', 'Be reliable', True,
     'think before you upload', 'Is it true? Is it kind? Is it necessary? She asked before posting.'),
    ('Kartik posts his home address in a public post to invite friends to a party.', 'Be reliable', False,
     'think before you upload', 'A public post can be seen by anyone; send the address to the friends privately.'),
]


def p_etiquette():
    ok(len(ETQ) == 30)
    ok(set(p for _, p, _, _, _ in ETQ) == set(PARTS), 'every part used')
    ok(len(set(t for t, *_ in ETQ)) == 30)
    items = []
    for t_, p, kept, rule, why in ETQ:
        ok(p in PARTS and why.endswith('.'))
        items.append(dict(text=t_, answer=p, rule=('kept: ' if kept else 'broken: ') + rule + ', a ' + GROUP[p] +
                          ' etiquette', why=why))
    order = []   # stored mixed: one of each part in turn
    by = {p: [it for it in items if it['answer'] == p] for p in PARTS}
    while any(by.values()):
        for p in PARTS:
            if by[p]:
                order.append(by[p].pop(0))
    data = dict(choices=PARTS, items=order)
    md = head('See it: Etiquette check', 'See it, sections 17.5–17.7',
              'Thirty messages, posts and emails: which part of the etiquettes does each one keep or break?')
    md += ('**The eight parts** (NCERT\'s headings): net etiquettes **be ethical, be respectful, be responsible**; '
           'communication etiquettes **be precise, be polite, be credible**; social media etiquettes **be secure, be '
           'reliable**. Choose one for each item; the answer says whether it was kept or broken, and the rule.\n\n')
    controls = ('<p id="ec17-count" class="ch12-note"></p><div id="ec17-item"></div><p id="ec17-choices"></p>\n'
                '<p><button id="ec17-next" class="md-button md-button--primary">Next</button> <button id="ec17-again" '
                'class="md-button">Start again</button></p>')
    md += script_block('ec17', data, 'quizPage(\'ec17\', ', controls).replace("quizPage('ec17', (JSON", "quizPage('ec17', JSON")
    md += ('**The rules in full** are in sections 17.5 (net), 17.6 (communication) and 17.7 (social media) of the book, '
           'and in Figure 17.4.\n\n')
    write('see-it-etiquette-check.md', md)
    return data


# ============================================================== What a website can see
def p_see():
    md = head('See it: What a website can see about you', 'See it, section 17.2',
              'What your own browser tells every website you open, read here in your own browser')
    md += ('**Nothing is sent from this page.** The table below is filled in by your own browser, on your own device, '
           'from what it already tells **every** site with every request. This page loads nothing from any other site and '
           'sends nothing anywhere. One honest note: this website, like every website, received your **IP address** when '
           'you opened this page (section 17.1 shows why: the reply must come back to you). This page does not look it '
           'up or show it.\n\n')
    controls = ('<div id="ws17-table"></div>\n<p class="ch12-note">The log line a server would write for this visit (your '
                'real IP address is replaced by an example address):</p>\n<div id="ws17-log"></div>\n'
                '<p class="ch12-note">A cookie of this page:</p>\n<div id="ws17-cookie"></div>\n<p><button id="ws17-set" '
                'class="md-button md-button--primary">Keep a cookie</button> <button id="ws17-del" class="md-button">Delete '
                'it</button></p>')
    md += (f'<div class="ch12-lab" markdown="0">\n{controls}\n</div>\n<script>\ndocument.addEventListener('
           '\'DOMContentLoaded\', function () {\n  Ch17Footprints.seePage(window);\n});\n</script>\n\n')
    md += ('**What it shows.** None of these facts is your name, yet together they describe your device closely: this is '
           'how a site can recognise a browser even without cookies (it is called *fingerprinting*; see [Beyond the '
           'syllabus](beyond-more-on-footprints.md)). The cookie buttons show how a site **keeps** something in your '
           'browser: press **Keep a cookie**, reload the page, and it is still there; **Delete it** removes it. Your '
           'browser\'s settings list every cookie kept by every site (17.2, "Where you can see your own footprint").\n\n'
           '**Words on this page:** the **user agent** is the line naming your browser and system; the **referrer** is '
           'the page you came from. Both are explained on [Cookies and private browsing]'
           '(sometimes-asked-cookies-and-private-browsing.md).\n\n')
    write('see-it-what-a-website-can-see.md', md)


packet = p_packet()
active = p_active()
etq = p_etiquette()
p_see()
r = subprocess.run(['node', 'tools/ch17_page_test.js'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
print(r.stdout.strip(), r.stderr.strip())
ok(r.returncode == 0 and 'bad 0' in r.stdout, 'page test failed')
print('see-it:', checks[0], 'checks, 0 wrong')
