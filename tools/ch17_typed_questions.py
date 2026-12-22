"""Chapter 17 questions by type, online (6 Dec 2026; online plan ch17-online-plan-v4-1.md, O19; NCERT exercise Q4, Q8,
Q17 rewritten in our own words, O-H; the note on searches).
About 200 questions on 10 pages in book/unit-3/017-ch17-digital-footprints-and-netiquette/questions/.
Every question has its answer with the reason. MCQ options are written right answer first and then placed by program
(rotated, so the answers are spread over (a)-(d)); every option set is checked for repeats. True/false: half true.
None repeats a printed question of the chapter (rule 6.37; checked against the printed text by ch17_common.not_printed).
No company, app or browser names; example addresses only (checked by ch17_common.write's page check).
Run from the repository root:  python tools/ch17_typed_questions.py"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch17_common import D, checks, not_printed, ok, page_check, printed_questions  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
PRINTED = printed_questions()
ok(len(PRINTED) >= 25, 'printed questions found')


def page(name, title, intro, body, n):
    head = (f'# Chapter 17: Digital Footprints and Netiquette: {title} ({n})\n\n*Chapter 17 · Questions (online). {intro} '
            'The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None of these '
            'repeats a question printed in the book.*\n\n')
    text = head + body
    page_check(name, text)
    (Q / name).write_text(text, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


# ============================================================== 01 MCQ (40): question, right, three wrong, why, d, s
MCQ = [
    ('A digital footprint is', 'the trail of data you leave when you use the internet',
     ['a mark left by your shoe on a phone screen', 'the size of a file you download', 'the speed of your connection'],
     'It is the record of what you do online, kept on devices and servers.', 'E', '17.1'),
    ('Which of these leaves a digital footprint?', 'reading a news site without posting anything',
     ['switching the phone off', 'writing in a paper notebook', 'none of these'],
     'Even reading is recorded: the pages, the time and your IP address.', 'E', '17.1'),
    ('An IP address identifies', 'a connection to the internet', ['one person for life', 'a website\'s name',
                                                                   'the owner of a phone'],
     'All devices on one home Wi-Fi share the address; it belongs to the connection.', 'M', '17.1'),
    ('The DNS turns', 'a domain name into an IP address', ['an IP address into a password', 'a packet into a file',
                                                           'a cookie into a log'],
     'Packets travel by numbers; the DNS finds the number for a name.', 'E', '17.1'),
    ('In a request packet, the source IP is', 'the address of the device that sent it',
     ['the address of the server', 'the address of the DNS', 'the name of the website'],
     'It tells the server where the reply must go back.', 'E', '17.1'),
    ('In the reply packet, the destination IP is', 'your device\'s address', ['the server\'s address', 'the ISP\'s name',
                                                                               'empty'],
     'The two addresses are swapped, so the reply comes back to you.', 'M', '17.1'),
    ('A server\'s log records', 'the time, the IP address and what was asked',
     ['only what you typed', 'your password', 'nothing unless you post'],
     'It is written for every request, whether you post or not.', 'E', '17.1'),
    ('The company that connects you to the internet is the', 'ISP', ['DNS', 'server', 'cookie'],
     'ISP: Internet Service Provider.', 'E', '17.1'),
    ('The number that identifies your phone\'s connection, so that a website\'s reply can come back to it, is its',
     'IP address', ['domain name', 'cookie', 'log'],
     'Every request carries it as the source IP; it belongs to the connection and may change next time.', 'E', '17.1'),
    ('Where is most of your digital footprint kept?', 'on the servers of the sites and apps you use',
     ['only on your phone', 'only in your memory', 'on paper'],
     'You can clear your phone, not the companies\' servers.', 'E', '17.1'),
    ('Which is an active digital footprint?', 'a review you write of a product',
     ['the time you spent on a page', 'your IP address in a log', 'a cookie placed by a site'],
     'You wrote it on purpose.', 'E', '17.2'),
    ('Which is a passive digital footprint?', 'the location an app records as you move',
     ['a comment you post', 'a form you fill in', 'a photo you upload'],
     'It is recorded about you, not shared on purpose.', 'E', '17.2'),
    ('The test for active or passive is:', 'did you mean to share it?', ['was it long?', 'was it at night?',
                                                                         'was it on a phone?'],
     'Shared on purpose: active; recorded as you went: passive.', 'E', '17.2'),
    ('Clearing your browser\'s cookies', 'signs you out of sites and empties their carts in that browser',
     ['deletes your posts from the sites', 'changes your IP address', 'deletes the sites\' logs of your visits'],
     'Only the copies in your browser go; the sites keep their own records.', 'M', '17.2'),
    ('A third-party cookie is kept by', 'another site whose box (often an advertisement) is on the page',
     ['the site you are using', 'your ISP', 'the DNS'],
     'It can follow you from site to site.', 'M', '17.2'),
    ('A first-party cookie is kept by', 'the website you are using', ['an advertiser', 'your school', 'the government'],
     'For example, the store remembering your cart.', 'E', '17.2'),
    ('Your cart is still full the next day because of', 'a cookie', ['the DNS', 'a troll', 'spam'],
     'The site recognises your browser by its cookie.', 'E', '17.2'),
    ('A photo can carry, hidden in it,', 'the place where it was taken', ['your password', 'your IP address',
                                                                          'your search history'],
     'A phone\'s camera can store the location in the photo file.', 'M', '17.2'),
    ('Advertisements chosen by your footprint are called', 'targeted advertising', ['spam', 'trolling', 'netiquette'],
     'Each person is shown what their footprint suggests.', 'E', '17.3'),
    ('Your online reputation is', 'the picture others form of you from what they find online',
     ['the number of your followers', 'your internet speed', 'your password strength'],
     'It is built from your footprint.', 'E', '17.3'),
    ('You close a private window after visiting a store\'s site. Which of these is still kept?',
     'the store\'s log of your visit', ['the session\'s history on your device', 'the session\'s cookies on your device',
                                        'what you typed into the store\'s forms, on your device'],
     'Private browsing deletes only your own device\'s copies; the site\'s server keeps its log.', 'M', '17.3'),
    ('Which is the best way to manage your footprint?', 'set your privacy settings yourself',
     ['accept every friend request', 'post your birthday publicly', 'use one password everywhere'],
     'You decide who sees your posts.', 'E', '17.3'),
    ('A company reads a candidate\'s old public posts before an interview. This shows that a digital footprint is',
     'judged by others', ['erased after one year', 'kept only on your own phone', 'seen only by your friends'],
     'Colleges and employers form a picture of you from what they find (your online reputation).', 'E', '17.3'),
    ('Which detail is the riskiest to share in a public post?', 'a photo of your debit card',
     ['your favourite colour', 'a photo of a sunset', 'a book you liked'],
     'It gives criminals the card number.', 'E', '17.3'),
    ('To report money lost in a cyber fraud in India, call', '1930', ['100', '112', '1098'],
     '1930 is the cyber fraud helpline; also cybercrime.gov.in.', 'E', '17.3'),
    ('A netizen is', 'anyone who uses digital technology and the internet',
     ['only a programmer', 'a government officer', 'a website'],
     'Net + citizen.', 'E', '17.4'),
    ('A good netizen uses technology', 'safely, ethically and legally', ['quickly, cheaply and secretly',
                                                                           'only at school', 'only for games'],
     'The three words of the book.', 'E', '17.4'),
    ('Netiquette means', 'the rules of good behaviour online', ['a network cable', 'a kind of cookie',
                                                                 'a search engine'],
     'Net + etiquette.', 'E', '17.4'),
    ('Sharing a paid e-book for free breaks', 'no copyright violation (be ethical)',
     ['respect time', 'be polite', 'know who you befriend'],
     'The book belongs to its author and publisher.', 'E', '17.5'),
    ('Mocking a classmate\'s accent in a group breaks', 'respect diversity', ['respect data limits',
                                                                                'choose your password wisely',
                                                                                'share the expertise'],
     'People differ; never mock a person for who they are.', 'E', '17.5'),
    ('The best response to a troll is', 'ignore, report and block', ['reply angrily', 'reply with a joke',
                                                                       'forward the post to friends'],
     'A troll lives on attention.', 'E', '17.5'),
    ('Cyber bullying is', 'repeatedly targeting someone online to hurt or embarrass them',
     ['sending one email', 'disagreeing politely', 'blocking a stranger'],
     'Repeated and aimed at one person.', 'E', '17.5'),
    ('An email is', 'asynchronous communication', ['synchronous communication', 'spam', 'a cookie'],
     'The reply comes later.', 'E', '17.6'),
    ('A video call is', 'synchronous communication', ['asynchronous communication', 'a forum post', 'spam'],
     'It happens in real time.', 'E', '17.6'),
    ('A link to a shared folder instead of a 500 MB attachment keeps the rule', 'respect data limits',
     ['respect diversity', 'be credible', 'be secure'],
     'It saves the readers\' mailbox space and data.', 'E', '17.6'),
    ('Unwanted messages sent in bulk are called', 'spam', ['cookies', 'packets', 'logs'],
     'Usually advertisements or frauds.', 'E', '17.6'),
    ('"Be credible" means', 'say only what you can stand by', ['write in capital letters', 'reply instantly',
                                                                'use many emojis'],
     'Your words build or break trust.', 'E', '17.6'),
    ('Before forwarding a message, check', 'who wrote it, when, and whether a reliable source reports it',
     ['how many times it was forwarded', 'whether it is funny', 'how long it is'],
     'The book\'s three checks.', 'E', '17.7'),
    ('"Is it true? Is it kind? Is it necessary?" is a test for', 'deciding whether to post something',
     ['choosing a password', 'finding an IP address', 'clearing cookies'],
     'If any answer is no, do not post.', 'E', '17.7'),
    ('Under every post of a cricket page, one account writes rude remarks about whichever team is winning, only to start '
     'arguments. This account is',
     'a troll', ['a cyber bully', 'a netizen keeping net etiquettes', 'a hacker'],
     'It provokes anyone, for attention; a bully targets one person again and again.', 'M', '17.5'),
]


def mcq():
    body = ''
    letters = 'abcd'
    spots = [0] * 4
    places = [0, 1, 2, 3] * (len(MCQ) // 4 + 1)
    random.Random(17).shuffle(places)              # the right answer's place, spread evenly, fixed by a seed
    for k, (q, right, wrong, why, d, s) in enumerate(MCQ, 1):
        ok(len(wrong) == 3 and len(set([right] + wrong)) == 4, q)
        pos = places[k - 1]
        opts = wrong[:]
        opts.insert(pos, right)
        spots[pos] += 1
        not_printed(q, PRINTED)
        body += (f'**Q{k}.** {q} ' + ' '.join(f'({letters[i]}) {o}' for i, o in enumerate(opts)) + tag(d, s) + '\n\n'
                 f'**Answer.** ({letters[pos]}) {right}. *Why:* {why}\n\n')
    ok(min(spots) >= 8, spots)
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, len(MCQ))


# ============================================================== 02 fill in (25): sentence with ____, answer, why
FILL = [
    ('The number that identifies a device\'s connection to the internet is its ______.', 'IP address',
     'Every request carries it.', 'E', '17.1'),
    ('The ______ turns www.weather.example into 203.0.113.25.', 'DNS', 'The Domain Name System.', 'E', '17.1'),
    ('A small unit of data sent over the internet, labelled with two addresses, is a ______.', 'packet',
     'Destination IP and source IP.', 'E', '17.1'),
    ('A server\'s record of the requests it receives is its ______.', 'log', 'Time, IP address, what was asked.',
     'E', '17.1'),
    ('The device or program that asks a server for something is the ______.', 'client', 'Your phone, in Figure 17.1.',
     'E', '17.1'),
    ('The name of a website, such as www.store.example, is its ______ name.', 'domain', 'The DNS turns it into a number.',
     'E', '17.1'),
    ('In the reply packet, the two addresses are ______.', 'swapped', 'Your address becomes the destination.', 'M',
     '17.1'),
    ('Data recorded about you as you use a site makes your ______ footprint.', 'passive', 'Often without your noticing.',
     'E', '17.2'),
    ('A cookie kept by the site you are using is a ______ cookie.', 'first-party', 'Your login, your cart.', 'E', '17.2'),
    ('A cookie kept by an advertiser whose box is on many sites is a ______ cookie.', 'third-party',
     'It can follow you from site to site.', 'M', '17.2'),
    ('The browser\'s list of the pages you opened is its ______.', 'history', 'Kept on your device.', 'E', '17.2'),
    ('Showing each person the advertisements their footprint suggests is ______ advertising.', 'targeted',
     'The black jeans of the next morning.', 'E', '17.3'),
    ('The picture others form of you from what they find online is your online ______.', 'reputation',
     'Built from your footprint.', 'E', '17.3'),
    ('The settings that decide who can see your posts are ______ settings.', 'privacy', 'Set them yourself.', 'E',
     '17.3'),
    ('Bank accounts used by criminals in the names of others are called ______ accounts.', 'mule',
     'From the Police Files.', 'M', '17.3'),
    ('A society in which everyday tasks are done through digital technology is a ______ society.', 'digital',
     'Shopping, banking, learning, travel.', 'E', '17.4'),
    ('Netizen is made of the words net and ______.', 'citizen', 'A citizen of the internet.', 'E', '17.4'),
    ('The accepted rules of polite behaviour are called ______.', 'etiquette', 'Online: netiquette.', 'E', '17.4'),
    ('"Share the expertise" is part of being ______ online.', 'ethical', 'Net etiquettes: be ethical.', 'M', '17.5'),
    ('"Respect privacy" and "respect diversity" are parts of being ______.', 'respectful', 'Net etiquettes.', 'M',
     '17.5'),
    ('Repeatedly targeting someone online to hurt them is cyber ______.', 'bullying', 'Chapter 19 treats it as a crime.',
     'E', '17.5'),
    ('A live chat is ______ communication.', 'synchronous', 'Real time.', 'E', '17.6'),
    ('Online, a message in ALL CAPS reads as ______.', 'shouting', 'Be polite.', 'E', '17.6'),
    ('A profile with a new photo, no old posts and many friend requests to strangers is likely a ______ profile.', 'fake',
     'Accept requests only from people you know (be secure).', 'E', '17.7'),
    ('Before forwarding a message, ask who wrote it, when, and whether a ______ source reports it.', 'reliable',
     'The three checks before forwarding.', 'E', '17.7'),
]


def fill_in():
    body = ''
    for k, (q, a, why, d, s) in enumerate(FILL, 1):
        ok('______' in q, q)
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q}{tag(d, s)}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, len(FILL))


# ============================================================== 03 true or false (30)
TF = [
    ('An IP address is the same as a person\'s name.', False, 'It identifies a connection; one address can be shared.',
     'E', '17.1'),
    ('All the phones on one home Wi-Fi can go out with the same public IP address.', True,
     'The router shares one public address.', 'M', '17.1'),
    ('A server writes a log line only when you post something.', False, 'It writes one for every request, even reading.',
     'E', '17.1'),
    ('Your IP address may change the next time you connect.', True, 'The ISP may give a different one.', 'M', '17.1'),
    ('A request packet carries both the source and the destination IP address.', True,
     'The destination to deliver it, the source for the reply.', 'E', '17.1'),
    ('You can delete the copies of your data kept on a company\'s servers by clearing your phone.', False,
     'Clearing your phone removes only your device\'s copies.', 'E', '17.1'),
    ('A website can usually guess your city from your IP address.', True, 'Public lists show where address blocks are used.',
     'M', '17.1'),
    ('A website can find your house from your IP address alone.', False, 'Only the ISP\'s records link an address to a '
     'customer.', 'M', '17.1'),
    ('Liking a post adds to your active footprint.', True, 'You pressed like on purpose.', 'E', '17.2'),
    ('The time you spend watching a video is part of your active footprint.', False, 'It is recorded, not shared on '
     'purpose: passive.', 'E', '17.2'),
    ('A cookie lets a website recognise your browser the next time.', True, 'That is its purpose.', 'E', '17.2'),
    ('A third-party cookie belongs to the site you are using.', False, 'That is a first-party cookie.', 'E', '17.2'),
    ('A photo shared as a file may carry the place where it was taken.', True, 'The location is stored in the file.',
     'M', '17.2'),
    ('A search you type is active by NCERT\'s definition.', True, 'You submitted it intentionally.', 'M', '17.2'),
    ('Your digital footprint can only harm you.', False, 'A good project or helpful answer speaks for you.', 'E', '17.3'),
    ('Colleges and employers may look at a person\'s online reputation.', True, 'It is part of being judged by your '
     'footprint.', 'E', '17.3'),
    ('Giving apps only the permissions they need helps manage your footprint.', True, 'Less data is collected.', 'E',
     '17.3'),
    ('"Digital arrest" is a legal procedure in India.', False, 'There is no such thing in Indian law; it is a fraud.',
     'E', '17.3'),
    ('A complaint about money lost to a fraud should be made as soon as possible.', True,
     'The banks can hold money still in the accounts.', 'E', '17.3'),
    ('A netizen has rights but no duties.', False, 'Every right is also a duty towards others.', 'E', '17.4'),
    ('Etiquette means the accepted rules of polite behaviour.', True, 'Online, netiquette.', 'E', '17.4'),
    ('Using a song from the internet in your video without permission is always allowed.', False,
     'It may break copyright (Chapter 18).', 'E', '17.5'),
    ('Respecting diversity means you may not disagree with anyone.', False, 'Disagree with ideas politely; do not mock '
     'people.', 'M', '17.5'),
    ('Replying angrily to a troll is the best way to stop it.', False, 'Attention is what a troll wants.', 'E', '17.5'),
    ('A voice note is synchronous communication.', False, 'It is heard later: asynchronous.', 'M', '17.6'),
    ('Respecting the reader\'s time includes writing a clear subject line.', True, 'Be precise.', 'E', '17.6'),
    ('Replying to spam tells the sender your address is real.', True, 'So do not reply.', 'M', '17.6'),
    ('You should accept friend requests from everyone to be friendly.', False, 'Know who you befriend.', 'E', '17.7'),
    ('An old photo can be passed off as news of today.', True, 'So check the date before forwarding.', 'E', '17.7'),
    ('If you meet an online-only friend, go alone to a quiet place.', False, 'Tell your parents and meet with them in a '
     'public place.', 'E', '17.7'),
]


def true_false():
    ok(abs(sum(1 for _, t, *_ in TF if t) - len(TF) / 2) <= 1, 'about half true')
    body = ''
    for k, (q, t, why, d, s) in enumerate(TF, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q}{tag(d, s)}\n\n**Answer.** {"True" if t else "False"}. *Why:* {why}\n\n'
    return page('03-true-false.md', 'True or false', 'One mark each.', body, len(TF))


# ============================================================== 04 assertion and reason (15)
AR = [
    ('A reply reaches your phone among thousands.', 'The reply\'s destination IP is your phone\'s address.', 'a',
     'R is why A happens.', 'E', '17.1'),
    ('You have a digital footprint even if you never post.', 'Servers log every request with your IP address.', 'a',
     'The log lines are made by reading alone.', 'E', '17.1'),
    ('An IP address always identifies one person.', 'A mobile network may share one address among many customers.', 'd',
     'A is false; R is true and shows why.', 'M', '17.1'),
    ('The DNS is needed to open a website by its name.', 'Packets travel by IP addresses, not names.', 'a',
     'The DNS turns the name into the address the packet needs.', 'M', '17.1'),
    ('A typed search is an active footprint.', 'A cookie is a small file kept in your browser.', 'b',
     'Both true, but R is not about searches.', 'M', '17.2'),
    ('An advertisement can follow you from site to site.', 'A third-party cookie is sent back from every site that has '
     'the advertiser\'s box.', 'a', 'The same cookie joins your visits.', 'M', '17.2'),
    ('Clearing your browser\'s cookies signs you out of websites.', 'Sites recognise your browser by their cookies.', 'a',
     'Without the cookie the site does not know you.', 'M', '17.2'),
    ('Private browsing makes you invisible online.', 'Private browsing keeps no history of the session on your device.',
     'd', 'A is false: sites still log your visits; R is true.', 'M', '17.3'),
    ('Deleting a post may not remove it from the internet.', 'Others may have saved, screenshotted or forwarded it.', 'a',
     'R explains A.', 'E', '17.3'),
    ('A quick complaint after a cyber fraud can save money.', 'Banks can hold money still in the accounts.', 'a',
     'R explains A.', 'E', '17.3'),
    ('Every netizen has duties.', 'Others online have the same rights as you.', 'a',
     'Your right is their right too, so you must respect it.', 'M', '17.4'),
    ('Posting a friend\'s private photo without asking is wrong.', 'Respecting privacy is a net etiquette.', 'a',
     'R gives the rule A breaks.', 'E', '17.5'),
    ('An email should have a clear subject.', 'Emails are synchronous communication.', 'c',
     'A is true; R is false: email is asynchronous.', 'M', '17.6'),
    ('Writing in capital letters is polite in emails.', 'Online, ALL CAPS reads as shouting.', 'd',
     'A is false; R is true.', 'E', '17.6'),
    ('Fake news spreads fast.', 'People forward messages without checking them.', 'a', 'R explains A.', 'E', '17.7'),
]


def assertion_reason():
    ok({x[2] for x in AR} == set('abcd'))
    body = ('*Choose: (a) both A and R are true, and R is the correct explanation of A; (b) both are true, but R is not '
            'the correct explanation; (c) A is true, R is false; (d) A is false, R is true.*\n\n')
    for k, (a, r, ans, why, d, s) in enumerate(AR, 1):
        not_printed(a, PRINTED)
        body += f'**Q{k}.** **A:** {a} **R:** {r}{tag(d, s)}\n\n**Answer.** ({ans}). *Why:* {why}\n\n'
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(AR))


# ============================================================== 05 short answer (20)
SHORT = [
    ('What does an ISP do? Give two examples of an ISP (kinds, not names).',
     'An ISP (Internet Service Provider) connects you to the internet and gives your connection an IP address. '
     'Examples: a mobile network; a broadband company.', 'E', '17.1', 2),
    ('What is the DNS, and why is it needed?',
     'The Domain Name System turns a domain name (such as www.weather.example) into the server\'s IP address. It is '
     'needed because packets travel by numbers, while people remember names.', 'E', '17.1', 2),
    ('What are the source IP and destination IP of a packet? What happens to them in the reply?',
     'The destination IP is where the packet must go (the server); the source IP is where it came from (your device), '
     'so the reply can come back. In the reply they are swapped.', 'M', '17.1', 2),
    ('What does a server write in its log? Why is that part of your passive footprint?',
     'The time, your IP address and what you asked. You typed only the request; the time and address were recorded '
     'without your typing them.', 'M', '17.1', 2),
    ('Your phone and your brother\'s laptop use the same home Wi-Fi. Why may a website\'s log show the same IP address '
     'for both?',
     'The ISP gives the home connection one address on the internet, and every device on that Wi-Fi goes out with it. '
     'So the log identifies the connection, not the device or the person; only the ISP\'s records say which customer '
     'had the address.', 'M', '17.1', 2),
    ('Give two places on your own phone where you can see part of your footprint.',
     'Any two: the browser\'s history; the cookies list in the browser\'s settings; the location settings; app '
     'permissions; advertisement settings; a photo\'s details.', 'E', '17.2', 1),
    ('A quiz app asks for your name, school, birthday and location before it shows your result. Which of these does it '
     'need, and what do the others add?',
     'At most a name (a nickname will do). The school, the birthday and the location are not needed: they only add to '
     'your active footprint, and together they can be used to guess passwords or to find you. Give only what is '
     'needed.', 'M', '17.2', 2),
    ('Match each habit with its communication etiquette, (a) be precise, (b) be polite, (c) be credible: (i) write a '
     'subject that says what the email is about; (ii) say "thank you" even when you disagree; (iii) do not pass on a '
     'claim you cannot check; (iv) send a link instead of a very large file.',
     '(i) (a); (ii) (b); (iii) (c); (iv) (a). Precise is about the reader\'s time and data, polite about the words, '
     'credible about saying only what you can stand by.', 'E', '17.6', 2),
    ('Give two differences between a first-party and a third-party cookie.',
     'A first-party cookie is kept by the site you are using; a third-party cookie by another site whose box is on the '
     'page. A first-party cookie keeps your login or cart; a third-party cookie is mostly used to follow you for '
     'advertising.', 'M', '17.2', 2),
    ('Name two ways in which your footprint can be misused.',
     'Criminals can use shared details (birthday, school, phone number) to guess passwords or to make a believable '
     'fraud call; a photo of a card or ticket can be used to steal from you or pretend to be you.', 'E', '17.3', 2),
    ('What does private browsing hide, and from whom does it not hide your visits?',
     'It keeps no history, cookies or form entries of the session on your device. It does not hide your visits from '
     'the websites, the network you use or your ISP.', 'M', '17.3', 2),
    ('Give three ways to keep your digital footprint small.',
     'Any three: think before you post; set privacy settings yourself; give apps only the permissions they need; sign '
     'out on shared computers; share less in public; search your own name now and then.', 'E', '17.3', 2),
    ('Why do investigators ask the ISP for the exact time with an IP address?',
     'An address may be shared or given to another customer later; only the time tells which customer had it.', 'H',
     '17.3', 2),
    ('What is a digital society? Give two examples of everyday tasks in it.',
     'A society in which everyday tasks are done more and more through digital technology. Examples: paying with a '
     'phone; attending an online class; booking a ticket.', 'E', '17.4', 2),
    ('What does "be ethical" mean in net etiquettes?',
     'No copyright violation (use others\' work only with permission) and share the expertise (share only what you '
     'know well and is true).', 'E', '17.5', 2),
    ('Differentiate between a troll and a cyber bully.',
     'A troll posts insulting or provoking messages to start quarrels, for amusement, at anyone. A cyber bully targets '
     'one person again and again to hurt, frighten or embarrass them.', 'M', '17.5', 2),
    ('Differentiate between synchronous and asynchronous communication with one example each.',
     'Synchronous: in real time (a video call). Asynchronous: the reply comes later (an email).', 'E', '17.6', 2),
    ('"Forward this to ten friends or bad luck will follow you." Why is such a chain message a kind of spam, and why is '
     'it a problem?',
     'It is an unwanted message sent in bulk: each reader is pushed to send it to many more. It wastes everyone\'s '
     'time and data, fills groups so that real messages are missed, and the same trick is used to spread fraud links. '
     'Do not forward it; delete it.', 'M', '17.6', 2),
    ('Why should you not accept friend requests from strangers?',
     'The person may not be who the profile says; a fake profile may be used to cheat, bully or collect your '
     'details.', 'E', '17.7', 1),
    ('What is the "publicity test" for a post?',
     'Ask: would I be happy to see this on a large board by the road, tomorrow or ten years from now? If not, do not '
     'post it.', 'M', '17.7', 1),
]


def short_answer():
    body = ''
    for k, (q, a, d, s, m) in enumerate(SHORT, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('05-short-answer.md', 'Short-answer questions', 'One or two marks each, as shown.', body, len(SHORT))


# ============================================================== 06 long answer (8)
LONG = [
    ('Describe, in six steps, how a request for a web page reaches a server and how the reply comes back. Say what '
     'each step adds to your footprint.',
     '(1) The ISP gives your connection an IP address (the ISP records which customer had it). (2) The DNS turns the '
     'domain name into the server\'s IP address. (3) The request is packed with the destination IP (the server) and '
     'the source IP (yours). (4) It travels through the ISP and other networks (they see the two addresses). (5) The '
     'server writes a log line: the time, your IP address and what you asked (passive footprint). (6) The reply comes '
     'back with the two addresses swapped.', 'M', '17.1', 4),
    ('Explain active and passive digital footprints with three examples each, and say why the passive one is usually '
     'larger.',
     'Active: data shared on purpose, such as a post, a review, a sign-up form. Passive: data recorded about you as you '
     'go, such as the pages you open, your location, your IP address. Every active action also makes passive data, and '
     'passive data is made even when you only read or watch, so it grows faster.', 'E', '17.2', 3),
    ('Explain session and persistent cookies with an example each, and say how they differ from the first-party and '
     'third-party kinds.',
     'A cookie is a small file a website keeps in your browser to recognise it next time. First-party: kept by the '
     'site you use (your cart). Third-party: kept by another site whose box is on the page (an advertiser following '
     'you). Session: deleted when the browser closes. Persistent: kept until a set date ("remember me").', 'M', '17.2',
     4),
    ('A college looks up the students who apply to it. Give two ways in which a student\'s footprint can help, two ways '
     'in which it can harm, and one habit that keeps the helpful kind growing.',
     'Help: a science project or a well-made video the student shared; helpful answers in a study forum. Harm: rude or '
     'mocking comments from years ago; photos or posts that show careless behaviour. Habit: before posting, ask '
     '"would I be happy for a college to see this?", and share good work publicly.', 'M', '17.3', 3),
    ('How do investigators follow the footprints of an online fraud back to the people? Give the records used at each '
     'step.',
     'The complaint (1930, cybercrime.gov.in); the money trail through the banks\' records of every transfer and the '
     'documents of each account; the cash (ATM time and camera); the phones (the numbers\' registration and the '
     'devices); the internet (IP addresses and times in the services\' logs, and the ISP\'s records of which customer '
     'had the address). Together they lead from the money to the people.', 'H', '17.3', 4),
    ('Explain the three parts of net etiquettes with an example of each being broken.',
     'Be ethical (no copyright violation, share the expertise): sharing a paid film. Be respectful (privacy, '
     'diversity): posting a friend\'s private photo. Be responsible (avoid cyber bullying, don\'t feed the troll): '
     'replying angrily to a troll.', 'E', '17.5', 3),
    ('Write a short, correct email to your teacher asking for an extension for a project, and label which '
     'communication etiquettes it keeps.',
     'Subject: "Request for two more days: Science project". "Good morning, Ma\'am. I was unwell on Monday and Tuesday. '
     'Could I please submit my project on Friday instead of Wednesday? Thank you, Rahul, XI A." Precise (clear subject, '
     'to the point), polite (greeting, please, thank you), credible (a true reason, a definite date).', 'M', '17.6', 3),
    ('Explain the two parts of social media etiquettes, with two rules each.',
     'Be secure: choose your password wisely; know who you befriend (also beware of fake information). Be reliable: '
     'think before you upload; never meet an online-only friend alone.', 'E', '17.7', 3),
]


def long_answer():
    body = ''
    for k, (q, a, d, s, m) in enumerate(LONG, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('06-long-answer.md', 'Long-answer questions', 'Three or four marks each, as shown.', body, len(LONG))


# ============================================================== 07 case studies (12)
CASES = [
    ('Sneha posts a photo of her new phone with the box and the bill, showing her name, address and the phone\'s serial '
     'number. (i) What risk does this create? (ii) What should she have done?',
     '(i) Anyone who sees it has her name, address and the serial number: material for fraud or for pretending to be '
     'her. (ii) Cover or crop the bill, post only the phone, and post to friends only.', 'E', '17.3'),
    ('Meher shares her live location in a public story every evening on her way to coaching. (i) What risk does this '
     'create? (ii) Which reason why a footprint matters does it show? (iii) Which settings should she change?',
     '(i) Anyone can learn where she will be, at what time, every day. (ii) A footprint can be misused (and it can '
     'trace a person). (iii) Turn location off in posts, share stories with close friends only, and give the app '
     'location only while using it, if at all.', 'M', '17.3'),
    ('After looking at running shoes on a store\'s site, Dev sees running-shoe advertisements on a news site and in a '
     'game. (i) What made this possible? (ii) Name the kind of advertising. (iii) How can he reduce it?',
     '(i) A third-party cookie (and his footprint on the store\'s site). (ii) Targeted advertising. (iii) Block '
     'third-party cookies, clear cookies, and check his advertisement settings.', 'M', '17.2'),
    ('In a school lab, Riya checks her email and leaves without signing out. (i) What can the next user do? (ii) Which '
     'habit would have prevented it? (iii) Would private browsing alone have been enough?',
     '(i) Read and send her emails, see her details. (ii) Sign out on shared computers. (iii) It would have deleted the '
     'session\'s cookies when the window was closed, but signing out is still the habit to keep.', 'M', '17.3'),
    ('A caller says Meera\'s parcel contained drugs and that she is under "digital arrest" until she pays a fine by '
     'transfer. (i) Is this real? (ii) What should she do? (iii) Where should she report it?',
     '(i) No: there is no "digital arrest" in Indian law; it is a fraud. (ii) Hang up; pay nothing; tell an adult. '
     '(iii) The suspicious call on Chakshu (Sanchar Saathi portal); if money was lost, 1930 at once and '
     'cybercrime.gov.in.', 'E', '17.3'),
    ('Two people use the same home Wi-Fi. A threatening message was sent from that connection\'s IP address at 9:12 pm. '
     '(i) Does the IP address alone tell who sent it? (ii) What else is needed?',
     '(i) No: both devices go out with the same public address. (ii) The ISP\'s records (which connection had the '
     'address at that time), then the devices and accounts used at 9:12 pm.', 'H', '17.1'),
    ('Kabir posts insulting comments on every post of a new student, every day, from a fake account. (i) What is this '
     'called? (ii) Why is the fake account no protection? (iii) What should the new student\'s friends do?',
     '(i) Cyber bullying. (ii) Every comment carries his IP address, device and time, kept in the site\'s logs. (iii) '
     'Support the student, keep screenshots, report the account, and tell a teacher.', 'E', '17.5'),
    ('In a class group, Aisha writes "WHO TOOK MY NOTEBOOK???", Rohan replies with ten laughing emojis, and Tara sends '
     'a 150 MB video of the class trip. Name the etiquette each breaks.',
     'Aisha: be polite (capitals read as shouting). Rohan: respect time (needless replies). Tara: respect data limits '
     '(send a link instead).', 'E', '17.6'),
    ('A forwarded message says a well-known actor has died, with no date and no source. Many classmates have forwarded '
     'it. (i) What should you check? (ii) Which etiquette applies?',
     '(i) Who wrote it, when, and whether a reliable news source or an official account reports it. (ii) Be secure: '
     'beware of fake information.', 'E', '17.7'),
    ('Neha\'s friend asks her to post the answer key of a paid online test, which Neha had bought, in the class group. '
     '(i) Should she? (ii) Which etiquette is involved?',
     '(i) No: the key belongs to the test\'s makers, and she bought it for her own use. (ii) Be ethical: no copyright '
     'violation.', 'M', '17.5'),
    ('Vivek has accepted a request from someone he met in a game, who now asks for his school\'s name and a photo in '
     'his uniform. (i) What is the danger? (ii) What should he do?',
     '(i) The person may not be who they say, and the details tell where to find him. (ii) Do not share; block and '
     'report; tell his parents.', 'E', '17.7'),
    ('The store receives a review: "Rude staff on the phone. Never again." Write a reply that keeps the communication '
     'etiquettes.',
     '"We are sorry about your call; that is not how we want to treat anyone. Please reply with your order number and a '
     'convenient time, and our customer care head will call you." Polite, precise (what is needed, what will be done), '
     'credible (a promise the store can keep).', 'M', '17.6'),
]


def case_study():
    body = ''
    for k, (q, a, d, s) in enumerate(CASES, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [3]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('07-case-study.md', 'Case studies', 'Three marks each.', body, len(CASES))


# ============================================================== 08 sort the actions (20, in 4 groups of 5)
SORT = [
    ['you send an email to your teacher', 'the email server notes the time it was sent', 'you post a birthday photo',
     'the photo stores where it was taken', 'an app notes how long you used it'],
    ['the quiz app notes your phone model', 'you sign up for a quiz app', 'a site guesses your city from your IP address',
     'the quiz app notes your score and time', 'you answer ten questions'],
    ['the site places a cookie in your browser', 'you comment "great video!"', 'your browser keeps the page in its history',
     'you subscribe to the channel', 'the video site notes you watched it twice'],
    ['you type "cheap headphones" into a search box', 'the search site keeps which results you clicked',
     'you add headphones to a cart', 'an advertiser\'s cookie is read on another site', 'you write a review'],
]
SORT_KIND = [['A', 'P', 'A', 'P', 'P'], ['P', 'A', 'P', 'P', 'A'], ['P', 'A', 'P', 'A', 'P'], ['A', 'P', 'A', 'P', 'A']]


def sort_actions():
    body = ('*Sort each list into **active** (shared on purpose) and **passive** (recorded about you). The test: did you '
            'mean to share it?*\n\n')
    n = 0
    for k, (acts, kinds) in enumerate(zip(SORT, SORT_KIND), 1):
        ok(len(acts) == len(kinds) == 5)
        body += f'**Q{k}.** Sort: ' + '; '.join(f'({chr(97 + i)}) {a}' for i, a in enumerate(acts)) + f'. [2]{tag("E", "17.2")}\n\n'
        act = [f'({chr(97 + i)})' for i, x in enumerate(kinds) if x == 'A']
        pas = [f'({chr(97 + i)})' for i, x in enumerate(kinds) if x == 'P']
        body += f'**Answer.** Active: {", ".join(act)}. Passive: {", ".join(pas)}. *Why:* the active ones were typed, ' \
                'chosen or sent by you; the passive ones were recorded while you did something else.\n\n'
        n += 1
    single = [
        ('You rate an app five stars.', 'Active', 'you chose the rating'),
        ('An app notes the battery level of your phone.', 'Passive', 'sent by the phone'),
        ('You fill in your age to join a game.', 'Active', 'you typed it'),
        ('A site notes the page you came from.', 'Passive', 'the referrer is sent by the browser'),
        ('You upload a video of your dance.', 'Active', 'you chose to upload it'),
        ('A smartwatch records your heart rate.', 'Passive', 'recorded as you wear it'),
        ('You type your phone number to get an OTP.', 'Active', 'you typed it'),
        ('A shopping site notes that you came back three times to one shirt.', 'Passive', 'recorded while you browsed'),
        ('You accept a friend request.', 'Active', 'you pressed accept'),
        ('A map app saves your home and school as "frequent places".', 'Passive', 'worked out from your movements'),
        ('You choose your interests when you join a news app.', 'Active', 'you chose them'),
        ('The news app notes which stories you open.', 'Passive', 'recorded as you read'),
        ('You type a reply to a classmate\'s question in a study forum.', 'Active', 'you wrote it'),
        ('The forum notes your IP address with the reply.', 'Passive', 'sent with the request'),
        ('You share your live location with your parents.', 'Active', 'you chose to share it'),
        ('A weather app reads your location to show the local weather.', 'Passive', 'read by the app, not typed'),
    ]
    ok(sum(1 for *_, in single) == 16)
    for k, (q, kind, why) in enumerate(single, n + 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** Active or passive? {q} [1]{tag("E", "17.2")}\n\n**Answer.** {kind}. *Why:* {why}.\n\n'
    total = n + len(single)
    body += ('**A note on searches.** A typed search is **active** by NCERT\'s definition (you submitted it on purpose). '
             'Some books call searches passive; in the exam give NCERT\'s answer, with the reason.\n\n')
    return page('08-sort-the-actions.md', 'Sort the actions: active or passive?', 'One or two marks each.', body, total)


# ============================================================== 09 which etiquette? (15)
WHICH = [
    ('Posting a classmate\'s report card in a group "as a joke".', 'Net etiquette, be respectful: respect privacy'),
    ('Copying an article from a website and submitting it as your project.', 'Net etiquette, be ethical: no copyright '
     'violation (and plagiarism, Chapter 18)'),
    ('Writing three pages of "ok, noted, thanks" replies to a single notice.', 'Communication etiquette, be precise: '
     'respect time'),
    ('Calling someone "stupid" in a disagreement.', 'Communication etiquette, be polite'),
    ('Forwarding "Bank holiday all week!" without checking.', 'Social media etiquette, be secure: beware of fake '
     'information'),
    ('Making fun of a member\'s religion in a public group.', 'Net etiquette, be respectful: respect diversity'),
    ('Sending a 1 GB folder of photos as an attachment.', 'Communication etiquette, be precise: respect data limits'),
    ('Keeping on posting mean memes about one classmate.', 'Net etiquette, be responsible: avoid cyber bullying'),
    ('Telling the group the test is cancelled without checking.', 'Communication etiquette, be credible'),
    ('Arguing for an hour with an account that posts only to provoke.', 'Net etiquette, be responsible: don\'t feed the '
     'troll'),
    ('Using your pet\'s name as the password for every app.', 'Social media etiquette, be secure: choose your password '
     'wisely'),
    ('Posting your exact location every time you go out.', 'Social media etiquette, be reliable: think before you '
     'upload'),
    ('Accepting a request from an account with no photo and no friends in common.', 'Social media etiquette, be '
     'secure: know who you befriend'),
    ('Answering a classmate\'s question about a topic you have not studied, with a guess presented as fact.',
     'Net etiquette, be ethical: share the expertise (share only what you know well)'),
    ('Going alone to meet a person known only from a game chat.', 'Social media etiquette, be reliable: never meet an '
     'online-only friend alone'),
]


def which_etiquette():
    body = '*Name the etiquette broken: the kind (net, communication, social media), the part and the rule.*\n\n'
    for k, (q, a) in enumerate(WHICH, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [1]{tag("E", "17.5–17.7")}\n\n**Answer.** {a}.\n\n'
    return page('09-which-etiquette.md', 'Which etiquette is broken?', 'One mark each.', body, len(WHICH))


# ============================================================== 10 correct the message (10)
CORRECT = [
    ('To the principal. Subject: (empty). "sir i want leave tomorow" (no name)',
     'No subject, no greeting, no reason, no name, spelling slips. Better: subject "Leave application for 12 December"; '
     '"Respected Sir, I request leave on 12 December as I have a medical appointment. Thank you, Aman Verma, XI C."'),
    ('In the class group: "ANYONE HAS PHYSICS NOTES SEND NOW"',
     'Capitals read as shouting; it orders instead of asking. Better: "Does anyone have the Physics notes of Chapter 3? '
     'Could you share a photo, please? Thanks!"'),
    ('An email with a 250 MB video attached to the whole class, subject "video"',
     'Respect data limits and time. Better: upload the video to a shared folder and send the link, with the subject '
     '"Annual day video (link inside)".'),
    ('A reply to a customer: "That is your problem, not ours."',
     'Not polite or credible. Better: "We are sorry for the trouble. Please share your order number and we will look '
     'into it today."'),
    ('"Guys exam postponed 100% my brother said" in the class group',
     'Not credible: no reliable source. Better: "I heard the exam may be postponed. Let us wait for the school\'s '
     'notice."'),
    ('A comment under a classmate\'s singing video: "worst singer ever lol"',
     'Not kind and not necessary: it hurts and may start bullying. Better: say nothing, or "Nice try! The second song '
     'was great."'),
    ('A message to a teacher at 11:50 pm: "??"',
     'Not precise and not polite (at midnight, with no question). Better, in the morning: "Good morning, Sir. I did not '
     'understand question 4 of the worksheet. Could you explain it in class? Thank you."'),
    ('An email with the subject "Hi" asking a company for an internship, in one line, with no details',
     'Not precise or credible. Better: subject "Internship request: Class XI student, Python"; a greeting, two lines on '
     'who you are and what you can do, a polite request, your name and contact.'),
    ('A post in a public forum: "Here is my phone number 98xxxxxx, call me for notes"',
     'Think before you upload: a public post shows your number to everyone. Better: "I have the notes; message me in '
     'private if you need them."'),
    ('"Forward this to 10 groups or you will have bad luck!!!"',
     'A chain message: spam. Do not forward it; delete it.'),
]


def correct_message():
    body = '*Each message breaks one or more communication or social media etiquettes. Say what is wrong and write a ' \
           'better version.*\n\n'
    for k, (q, a) in enumerate(CORRECT, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [2]{tag("M", "17.6–17.7")}\n\n**Answer.** {a}\n\n'
    return page('10-correct-the-message.md', 'Correct the message', 'Two marks each.', body, len(CORRECT))


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-sort-the-actions.md', 'Sort the actions: active or passive?'),
            ('09-which-etiquette.md', 'Which etiquette is broken?'), ('10-correct-the-message.md', 'Correct the message')]
    t = (f'# Chapter 17: Digital Footprints and Netiquette: questions\n\n*Chapter 17 · Questions (online). '
         f'{sum(counts)} questions with answers, by type. None repeats a question printed in the book. Three are based '
         'on NCERT\'s exercises, rewritten in our own words.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n\n'
         'Also: the [Active or passive?](../see-it-active-or-passive.md) and [Etiquette check](../see-it-etiquette-check.md) '
         'pages, which ask one item at a time and keep the score.\n')
    page_check('questions/index.md', t)
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              sort_actions(), which_etiquette(), correct_message()]
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
