"""Chapter 18 online pages (7 Dec 2026; online plan ch18-online-plan-v4-1.md, "O-A to O-H approved"; 22 Dec 2026: book v8,
online plan ch18-online-plan-v8-1.md, "approved, build the chapter 18 online pages": intros, W1 and W2 on the 18.4 page,
"Quote, reword or copy?", figure numbers 18.4 and 18.5, two Check yourself items, the Exam Bytes page, the promises).
  index.md                                   O1  every page in three groups; NCERT's order; the cake strip in colour
  more-18-1-data-and-ipr.md                  O3  sensitive data on more examples; why IPR, three cases; the store's property
  more-18-2-copyright.md                     O4  the four rights; idea and expression; how long; registration; public domain
  more-18-3-patent-and-trademark.md          O5  Figure 18.1 in colour; which right?; TM and R; unrelated goods (BM7)
  more-18-4-violations.md                    O6  Figure 18.2 in colour; cases; what piracy does (BM9); citing (BM2)
  practice-police-files-in-full.md           O7  the raid, step by step, with the sections of the Acts
  more-18-5-the-cake-and-its-recipe.md       O9  the cake strip; six kinds in the cake picture; the two groups
  more-18-6-licences.md                      O10 Figure 18.4 in colour; cases; the store's libraries; Try it (BM10)
  sometimes-asked-open-source-words.md       O13 shareware, copyleft, public domain, expansions, the OSD (BM4, BM5),
                                                 industrial design and GI
  beyond-ipr-law-and-licences.md             O14 the Acts in more detail (BM11), MIT, BSD, LGPL, digital property
                                                 (BM3), Python reads licences (run here, with its flowchart)
  practise-and-revise.md                     O19 the end page
Every law quoted is checked against the Act's PDF in the chapter folder (in_source); web facts against the facts files.
Run from the repository root (after ch18_pictures.py):  python tools/ch18_pages.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_common import (CHECKED, D, IMG, PYV, answer_box, checks, head, in_source, links, ok, page_note, pic,  # noqa: E402
                         sometimes_box, three_parts, try_it, write)

CH17 = '../017-ch17-digital-footprints-and-netiquette'


def q(key, phrase):
    return '"' + in_source(key, phrase) + '"'


# ============================================================== O3 18.1
def p_18_1():
    md = head('Online for 18.1: data protection and intellectual property', 'section 18.1',
              'The book defines data protection, sensitive data, intellectual property and IPR, names authentication and '
              'encryption, and gives the ways to protect data in its Q8. This page shows them on more examples, and why '
              'the law gives creators their rights')
    md += links([(f'{CH17}/beyond-data-protection-law.md', 'India\'s data protection law',
                  'The Digital Personal Data Protection Act, 2023: consent, your rights, what a company must do '
                  '(Chapter 17\'s online page)')])
    md += ('## Sensitive data, kind by kind\n\nThe book says some data needs more care than the rest. Here is why, kind '
           'by kind.\n\n| Kind of data | Example | What can happen if it leaks |\n|---|---|---|\n'
           '| Biometric | A fingerprint, a face scan | It cannot be changed like a password; it can be used to pretend to be you |\n'
           '| Health | A medical report | Embarrassment; unfair treatment by others |\n'
           '| Financial | A bank account number, a card number, an OTP | Money stolen; frauds in your name |\n'
           '| Identity documents | A photo of an identity card or a passport | Accounts or SIM cards opened in your name |\n'
           '| Private photos and messages | A photo shared with one friend | Shame, bullying, blackmail (Chapter 19) |\n'
           '| Location | Where you are now; where you live | Someone can find you, or know that your home is empty |\n\n')
    md += ('## Why the law protects intellectual property: three cases\n\n'
           '| What was made | What it cost to make | What IPR gives the maker | What everyone gets |\n|---|---|---|---|\n'
           '| A song | Months of writing, recording and studio time | Copyright: only the owner decides who may copy or play it in public, so each use can earn money | The song itself; and, after the rights end, the song for free |\n'
           '| A new medicine | Years of research and tests | A patent for 20 years from filing | How the medicine is made is published; after 20 years anyone may make it |\n'
           '| A brand | Years of good products and service | A trademark, renewed for as long as the brand lives | Buyers can trust that a product with the brand\'s mark is the brand\'s |\n\n')
    md += ('## The store\'s intellectual property\n\n| What the store has | Which right | Whose right |\n|---|---|---|\n'
           '| Its name and its logo (a needle and thread in a circle) | Trademark | The store\'s |\n'
           '| The photos of its products, the text of its catalogue | Copyright | The store\'s (it had them made) |\n'
           '| The code of its app | Copyright | The store\'s |\n'
           '| The stretch fabric of its new jeans | Patent | The mill\'s, which invented it |\n'
           '| The open-source libraries in its app | Copyright, shared under public licences | The libraries\' authors; the store follows their licences |\n\n')
    md += '## Check yourself\n\n'
    md += ('**1.** Why is a fingerprint more dangerous to lose than a password?\n\n'
           + answer_box('A password can be changed after a leak; a fingerprint cannot. So biometric data needs the most '
                        'care.'))
    md += ('**2.** The store uses an open-source library in its app. Does the store own the library\'s copyright?\n\n'
           + answer_box('No. The library\'s authors keep their copyright; the store may use the library only as its '
                        'licence allows (18.6 of the book).'))
    write('more-18-1-data-and-ipr.md', md)


# ============================================================== O4 18.2
def p_18_2():
    md = head('Online for 18.2: copyright', 'section 18.2',
              'The book explains what copyright protects and why it is automatic. This page shows the four rights on '
              'the store\'s work, three pairs of works that share an idea, and the public domain')
    md += ('## The four rights, on the store\'s work\n\n| The owner alone may | On the store\'s catalogue photo | Anyone else needs |\n|---|---|---|\n'
           '| **Copy** (reproduce) the work | Print it on posters, save copies | A licence |\n'
           '| **Adapt** it (make a new work from it) | Turn it into a drawing, add text to it, crop it into an advertisement | A licence |\n'
           '| **Distribute** copies to the public | Put it on another website, send it to a printer for leaflets | A licence |\n'
           '| **Show or perform** it in public | Show it on a screen in a mall | A licence |\n\n')
    md += ('## Idea and expression: three pairs\n\nCopyright protects the way an idea is expressed, not the idea. In '
           'each pair below the idea is the same and both works are allowed, as long as neither copied the other.\n\n'
           '| The idea | Work 1 | Work 2 | Allowed? |\n|---|---|---|---|\n'
           '| A program that adds GST to a bill | Riya\'s own code | Kabir\'s own code, written separately | Both: copyright protects each one\'s code |\n'
           '| A story of a boy raised by animals in a forest | One author\'s novel | Another author\'s new novel with its own characters and words | Both |\n'
           '| A photo of the Taj Mahal at sunrise | Your photo | A friend\'s photo from the same spot | Both: each photo is its taker\'s |\n\n'
           'Copying the code of Riya\'s program, changing the names of its variables, and handing it in would **not** '
           'be a new expression: it is a copy, with small changes.\n\n')
    md += ('## How long, and registration\n\n'
           '- **Automatic.** The office that registers copyrights says so itself: '
           + q('facts', 'Acquisition of copyright is automatic and it does not require any formality.') +
           ' A registration certificate is useful as evidence if there is a dispute.\n'
           '- **How long.** For a literary, dramatic, musical or artistic work published in the author\'s lifetime, '
           'the Copyright Act, 1957 (section 22) keeps the copyright '
           + q('copyright', 'until sixty years from the beginning of the calendar year next following the year in which the author dies') +
           '. So a song by a writer who dies in 2030 stays protected until the end of 2090.\n\n')
    ok(2030 + 1 + 60 - 1 == 2090)
    md += ('## The public domain\n\nWhen a copyright ends, the work enters the **public domain**: anyone may copy, adapt, '
           'share and show it, even for money. Works can also enter the public domain earlier, when their owners give up '
           'their rights (with CC0, 18.6). Being in the public domain is about rights, not about price: a public-domain '
           'book may still be sold in a shop.\n\n')
    md += '## Check yourself\n\n'
    md += ('**1.** You add a caption to a photo you downloaded and post it. Which of the four rights did you use?\n\n'
           + answer_box('Adapting (you made a new work from it) and distributing (you shared it with the public). Both '
                        'need the owner\'s licence.'))
    md += ('**2.** A novel\'s author died in 1960. Is the novel in the public domain in India today?\n\n'
           + answer_box('Yes, if it was published in the author\'s lifetime: the copyright lasted until 60 years from '
                        'the start of 1961, that is, to the end of 2020.'))
    ok(1960 + 1 + 60 - 1 == 2020)
    write('more-18-2-copyright.md', md)


# ============================================================== O5 18.3
def p_18_3():
    md = head('Online for 18.3: patent and trademark', 'section 18.3',
              'The book compares copyright, patent and trademark in Table 18.2, and prints NCERT\'s one program with three '
              'rights and the same name on other goods. This page has Figure 18.1 in colour, ten things to sort, the two '
              'trademark symbols, look-alike marks, and the same name on different goods in the Act\'s own words')
    md += pic('c18-col-three-rights.png', 'One product page, three rights: the photo, the description and the app\'s '
              'code (copyright, the store\'s), the stretch fabric (patent, the mill\'s), the logo and name (trademark, the '
              'store\'s)', 760)
    rows = [('A new kind of water filter that needs no electricity', 'Patent', 'an invention'),
            ('The words of a film\'s songs', 'Copyright', 'a creative work'),
            ('A clothing brand\'s logo', 'Trademark', 'it tells whose goods they are'),
            ('The code of a mobile game', 'Copyright', 'code is written work'),
            ('A new way of making a medicine', 'Patent', 'a new process'),
            ('A shop\'s slogan on its bags', 'Trademark', 'it identifies the shop'),
            ('A photo in a newspaper', 'Copyright', 'a creative work'),
            ('A machine that folds clothes', 'Patent', 'an invention'),
            ('The colours and name on a biscuit packet', 'Trademark', 'they tell customers whose biscuits these are'),
            ('Your own Class XI project report', 'Copyright', 'it is yours from the moment you write it')]
    md += ('## Which right? Ten things to sort\n\n| Thing | Right | Why |\n|---|---|---|\n'
           + ''.join(f'| {a} | **{b}** | {c} |\n' for a, b, c in rows) + '\n')
    ok(len(rows) == 10 and {r[1] for r in rows} == {'Patent', 'Copyright', 'Trademark'})
    md += ('## ™ and ®\n\n**™** next to a name or logo says that the maker claims it as a trademark; **®** says that it is '
           '**registered**. A brand may use ™ while its application is being decided, and ® only after registration.\n\n')
    md += ('## Look-alike marks\n\nThe law protects a trademark not only from exact copies but from marks that are '
           + q('trademarks', 'identical with, or deceptively similar to the trade mark') +
           ' (the Trade Marks Act, 1999, section 29(1)): a logo with one detail changed, a name with one letter '
           'changed, the same colours on a similar packet. What counts is whether an ordinary buyer could be '
           'confused.\n\n')
    md += ('## The same name on different goods\n\nTrademarks are registered **by class of goods and services**: the Act '
           'says the Registrar shall classify them '
           + q('trademarks', 'in accordance with the international classification of goods and services for the purposes of registration of Trade Marks') +
           ' (section 7). So a name registered for clothes is protected first of all on clothes, and another maker '
           'may sometimes register the same word for something quite different. But this has a limit: a mark with '
           + q('trademarks', 'a reputation in India') + ' is infringed even on goods '
           + q('trademarks', 'which are not similar to those for which the trade mark is registered') +
           ', when the use takes unfair advantage of its name or harms it (section 29(4)). A famous clothing brand\'s '
           'name on a stranger\'s notebooks would usually be such a case.\n\n')
    md += '## Check yourself\n\n'
    md += ('**1.** A shop sells shoes under the name of a famous brand with its last letter doubled. Which right does '
           'this break, and why?\n\n' + answer_box('A trademark: the name is deceptively similar to the registered '
                                                    'mark, so buyers may think the shoes are the brand\'s.'))
    md += ('**2.** A brand registers its trademark in 2026 and renews it each time on time. For how many years is the '
           'mark protected by 2056, and could it go on after that?\n\n'
           + answer_box('30 years: the registration of 2026 and two renewals, of 10 years each (the Trade Marks Act, '
                        'section 25). Yes: it can be renewed again and again, for as long as the brand wants.'))
    ok(2026 + 3 * 10 == 2056)
    write('more-18-3-patent-and-trademark.md', md)


# ============================================================== O6 18.4
def p_18_4():
    md = head('Online for 18.4: violation of IPR', 'section 18.4',
              'The book defines plagiarism, copyright infringement, trademark infringement and software piracy, with '
              'Figure 18.2 (credit and permission) and Figure 18.3 (may I use this picture or song?), and shows the four '
              'parts of a credit. This page has Figure 18.2 in colour, more cases, what piracy does, how to cite sources '
              'in your project report, Figure 18.3, and three cases of quoting, rewording and copying')
    md += links([('see-it-name-the-violation.md', 'Name the violation', 'Thirty short cases: choose the violation, see '
                  'why'), ('practice-police-files-in-full.md', 'From the Police Files, in full',
                           'The raid on fake branded clothes, step by step, with the sections of the law')])
    md += pic('c18-col-credit.png', 'Credit and permission: the four cases', 760)
    cases = [('Ananya copies a paragraph from a website into her report and lists the website at the end of the report.',
              'Nothing wrong with the credit; but if the paragraph is long and copied word for word, she must also put it in quotation marks, or it still reads as her own writing.'),
             ('Dev uses a cartoon from a magazine in his class presentation, with the magazine\'s name under it.',
              'Copyright infringement unless the magazine allows such use; the credit avoids plagiarism only.'),
             ('A shop sells phone covers printed with a famous sports club\'s logo, without the club\'s permission.',
              'Trademark infringement.'),
             ('Meera installs a paid design program from a friend\'s copy without buying a licence.',
              'Software piracy (a copyright infringement).'),
             ('Arun downloads a CC BY photo, uses it in his poster and writes the photographer\'s name and the licence.',
              'Nothing wrong: CC BY allows it, with credit.')]
    md += '## Five more cases\n\n'
    for i, (a, b) in enumerate(cases, 1):
        md += f'**({i})** {a}\n\n' + answer_box(b, 'What is it?')
    md += ('## What piracy does\n\n- **To the maker:** the work that should have paid for the next version earns '
           'nothing; small makers can be put out of business.\n'
           '- **To you:** a pirated copy gets no updates or fixes from its maker, and copies passed around on websites '
           'and drives are a common way for malware to get into a computer (Chapter 19).\n'
           '- **In law:** knowingly infringing a copyright is an offence under the Copyright Act (section 63); the '
           'penalty is on the Beyond page.\n\n')
    md += ('## Citing your sources in a project report\n\nWrite each source so that a reader could find it again. The book '
           'takes one credit apart into its four parts:\n\n'
           + pic('c18-credit-line.png', 'A credit line taken apart: author, title of the page, web address, date you saw '
                 'it', 760) +
           'The same parts, for three kinds of source:\n\n'
           '| Kind of source | What to write | Example |\n|---|---|---|\n'
           '| A web page | Author or organisation, "title of the page", web address, date you saw it | S. Rao, "Saving water at home", www.water.example/home-tips, seen on 6 December 2026 |\n'
           '| A book | Author, *title*, publisher, year, page | A. Kumar, *Water for All*, Example Press, 2024, p. 37 |\n'
           '| A picture under a CC licence | "title" by creator, licence | "Rain on a window" by P. Das, CC BY 4.0 |\n\n'
           '**Three rules:** put words you copy in quotation marks; credit ideas and pictures too, not only words; and '
           'keep a list of sources while you work, not at the end.\n\n')
    md += ('## May I use this picture (or song)?\n\nThe book\'s Figure 18.3 asks three questions in order and stops at the '
           'first Yes. (The flowchart on the [Remember it](revise-remember-it.md) page asks another question: *which* '
           'violation a case is.)\n\n'
           + pic('c18-may-i-use.png', 'May I use this picture (or song)? Did you make it yourself? Is it in the public '
                 'domain or CC0? Does a CC licence allow your use? If every answer is No: ask the owner\'s permission or '
                 'buy a licence, or leave it', 760) +
           '**Reading the figure.** A work you made is yours (5); a public-domain or CC0 work may be used freely (6); a '
           'CC work may be used as its licence allows, with the credit it asks for (7). If every answer is No, the work '
           'is someone else\'s and all rights are reserved: ask the owner\'s permission or buy a licence, or leave it '
           '(8). Giving credit is never one of the ways out.\n\n')
    quote = [('For the store\'s blog, Farah copies one line from a fashion magazine\'s article, in quotation marks, and '
              'names the magazine, the article and the date.',
              'Nothing wrong: a short quotation, marked and credited, is the usual way to use another\'s words in a '
              'review or a report (the Copyright Act allows fair dealing for ' + q('copyright', 'criticism or review') +
              '). A long passage would need the owner\'s permission.'),
             ('Kabir rewrites a whole paragraph of a travel website in his own words for his project, and names no '
              'source.',
              'Plagiarism: the words are his, but the ideas and their order are the website\'s. Naming the website '
              'cures it.'),
             ('Tara copies a chart from a market report into her project and writes "Source: the report" under it.',
              'No plagiarism, because of the credit; but the chart is the report maker\'s work, so copying it needs the '
              'owner\'s permission unless the report\'s licence allows it. Better: take the few figures she needs and '
              'draw her own chart, with the credit (facts themselves are not protected, the drawing is).')]
    md += '## Quote, reword or copy? Three cases\n\n'
    for i, (a, b) in enumerate(quote, 1):
        md += f'**({i})** {a}\n\n' + answer_box(b, 'Right or wrong?')
    md += three_parts('thinking that rewording a paragraph makes it your own',
                      'if I change the words, I need not say where it came from.',
                      'the ideas are still someone else\'s; presenting them as yours is plagiarism.',
                      'reword it and name the source.')
    write('more-18-4-violations.md', md)


# ============================================================== O7 Police Files
def p_police():
    md = head('From the Police Files, in full: a raid on fake branded clothes', 'practice, section 18.4',
              'The book tells the case in one box. Here are the five steps again, each with the words of the law it '
              'rests on, and what the same steps look like for pirated films and software. A typical case, without '
              'names')
    rows = [
        ('1. The complaint', 'A clothing brand finds fake jeans with its logo in a market and complains to the police.',
         'Selling goods with a false trade mark is an offence: section 104 covers anyone who '
         + q('trademarks', 'sells, lets for hire or exposes for sale') + ' such goods; section 103 covers falsifying the mark itself.'),
        ('2. Police may act', 'The police need not wait for a court order.',
         'The offences under sections 103, 104 and 105 are cognizable: "'
         + in_source('trademarks', 'The offences under section 103 or section 104 or section 105 shall be')   # a margin note
         + ' ' + in_source('trademarks', 'cognizable') + '." (section 115(3))'),                       # splits the line
        ('3. The Registrar\'s opinion', 'A senior officer checks with the trade marks registry first.',
         'An officer ' + q('trademarks', 'not below the rank of deputy superintendent of police') + ' may search and seize without warrant, but must first ' + q('trademarks', 'obtain the opinion of the Registrar on facts involved in the offence relating to trade mark') + '.'),
        ('4. The search and seizure', 'The fake jeans, labels, and the blocks and machines used to print the logo are seized and produced before a magistrate.',
         'Section 115(4): the goods and the instruments '
         + q('trademarks', 'shall, as soon as practicable, be produced before a Judicial Magistrate of the first class or Metropolitan Magistrate') + '.'),
        ('5. The court', 'The seized labels and bills lead to the workshop; the case goes to court.',
         'Falsifying a trade mark: ' + q('trademarks', 'imprisonment for a term which shall not be less than six months but which may extend to three years') + ', with a fine from fifty thousand to two lakh rupees (section 103).'),
    ]
    md += '| Step | What happens | The law |\n|---|---|---|\n' + ''.join(f'| **{a}** | {b} | {c} |\n' for a, b, c in rows) + '\n'
    md += ('## Pirated films and software: the same pattern, another Act\n\nFor copies of films, books or software made '
           'without a licence, the Copyright Act, 1957 works the same way: knowingly infringing is an offence (section '
           '63), and a police officer ' + q('copyright', 'not below the rank of a sub-inspector') +
           ' may seize the copies without a warrant (section 64). The punishment is the same range as for falsifying a '
           'trade mark: '
           + q('copyright', 'imprisonment for a term which shall not be less than six months but which may extend to three years') +
           ', with a fine from fifty thousand to two lakh rupees.\n\n')
    md += ('## What you can do\n\n- Buy from the brand\'s own shops or its official online store.\n'
           '- If you find fakes of a brand, tell the brand: it is the brand that complains.\n'
           '- If you are cheated online (paid for a branded product and got a fake, or nothing), report it on '
           '**cybercrime.gov.in** or call **1930**, as in Chapters 2 and 17.\n\n')
    md += (f'*The sections are quoted from the Trade Marks Act, 1999 and the Copyright Act, 1957 as published by the '
           f'Office of the Controller General of Patents, Designs and Trade Marks (IP India), read on {CHECKED}.*\n\n')
    write('practice-police-files-in-full.md', md)


# ============================================================== O9 the cake and its recipe
def p_cake():
    md = head('Online for 18.5: the cake and its recipe', 'section 18.5',
              'The book compares a program with a cake and its source code with the recipe, in Figure 18.4. Here are '
              'the three cases in full colour, every kind of software in the same picture, and the two groups behind '
              'free and open-source software')
    md += pic('c18-col-cake.png', 'The cake and its recipe: (a) paid software, the girl pays and the recipe stays '
              'locked; (b) freeware, the cake is free and the recipe stays locked; (c) open source, she gets the recipe '
              'and writes her own change on it', 900)
    md += ('**In the three pictures**, the girl always gets a cake. What changes is the recipe: locked away in (a) and '
           '(b), handed to her in (c), with the drawer unlocked and her own change written on the card. Price does not '
           'decide whether software is open; the recipe does.\n\n')
    rows = [('Proprietary (paid)', 'You buy the cake; the recipe stays secret', 'An office suite you buy'),
            ('Freeware', 'A free cake, no recipe', 'A free PDF reader'),
            ('Shareware', 'A free slice; pay for the rest', 'A program with a 30-day trial'),
            ('Open source', 'The recipe, with permission to change it and share it, free or paid', 'Python, LibreOffice'),
            ('Under the GPL', 'Whoever gets your changed cake may also have its recipe, on the same terms', 'Linux'),
            ('Under Apache', 'You may sell your changed cake and keep your changes; the original recipe card, with its cook\'s name, goes with it', 'A library that many companies use in their own apps')]
    md += ('## Every kind of software in the cake picture\n\n| Kind | In the cake picture | Example |\n|---|---|---|\n'
           + ''.join(f'| **{a}** | {b} | {c} |\n' for a, b, c in rows) + '\n')
    md += ('## Two groups, one kind of software\n\n'
           '- The **Free Software Foundation** (FSF), started in 1985, speaks of **freedom**: the four freedoms of the '
           'book (run, study and change, share, share your changes). Its GNU project, begun in 1983, set out to build a '
           'completely free operating system.\n'
           '- The **Open Source Initiative** (OSI), formed in 1998, the year the term "open source" was created, speaks '
           'of **better software made together** in the open, and checks which licences meet its Open Source Definition '
           '(Sometimes asked page).\n'
           '- Most programs meet both, so they are called **FOSS** or **FLOSS**.\n\n')
    for s in ('The Free Software Foundation (FSF) is incorporated with Richard Stallman as president',
              'OSI was formed in 1998 as an educational, advocacy, and stewardship organization',
              'GNU … was launched by Richard Stallman (rms) in 1983, as an operating system'):
        in_source('facts', s)
    md += ('## Where the comparison stops\n\nA cake is eaten once; a program can be copied a million times at no '
           'cost. And a recipe written in a book is not the same as source code: a recipe tells a person what to do, '
           'source code tells a computer, which then does it the same way every time.\n\n')
    md += '## Check yourself\n\n'
    md += ('**1.** A program is sold, and its buyers get its source code with permission to change and share it. Is it '
           'open source?\n\n' + answer_box('Yes: open source is about the recipe (the source code with permission to '
                                            'change and share it), not about the price.'))
    md += ('**2.** In the cake picture, what is freeware?\n\n'
           + answer_box('A free cake without its recipe: free of cost, but closed.'))
    write('more-18-5-the-cake-and-its-recipe.md', md)


# ============================================================== O10 18.6
def p_18_6():
    md = head('Online for 18.6: licences', 'section 18.6',
              'The book explains Creative Commons, the GPL and Apache, with Figure 18.5 and Table 18.6. This page has the '
              'figure in colour, more cases, the store\'s two libraries in detail, and a Try it')
    md += links([('see-it-build-a-cc-licence.md', 'Build a Creative Commons licence', 'Tick BY, SA, NC, ND and see the '
                  'licence, and which combinations do not exist'),
                 ('see-it-which-licence.md', 'Which licence?', 'Answer three questions about your own work')])
    md += pic('c18-col-two-paths.png', 'A changed program under the GPL must stay open; under Apache it may become '
              'closed, with the licence and notices kept', 760)
    cases = [('A singer puts a song online under CC BY-NC. A shop wants to play it in an advertisement.',
              'Not allowed without asking: NC permits only non-commercial use, and an advertisement is commercial.'),
             ('A student changes a GPL program and gives the changed version to the whole class, without the source code.',
              'Not allowed: under the GPL, a shared changed version must come with its source code, under the GPL.'),
             ('A company puts an Apache-licensed library inside its closed app, keeps the licence and notices, and marks the files it changed.',
              'Allowed: Apache is permissive.'),
             ('A photographer releases a photo under CC0. A magazine prints it on its cover without asking.',
              'Allowed: under CC0 the photographer gave up all rights, as far as the law allows.'),
             ('A student uses a CC BY-ND picture, crops it and adds a caption.',
              'Not allowed: ND means no changes; she may share the picture only as it is.')]
    md += '## Five more cases\n\n'
    for i, (a, b) in enumerate(cases, 1):
        md += f'**({i})** {a}\n\n' + answer_box(b, 'Allowed?')
    md += ('## The store\'s two libraries, in detail\n\n'
           '| | The Apache library | The GPL library |\n|---|---|---|\n'
           '| May the store use it inside its app? | Yes | Yes |\n'
           '| May the app stay closed when customers get it? | Yes | No: if the store gives customers an app built on the GPL library, the app\'s source code must be available under the GPL |\n'
           '| What must the store keep? | The Apache licence, the original notices, a mark on the files it changed | The GPL, the notices, and the source code for whoever gets the app |\n\n'
           'This is why companies read a library\'s licence before they use it: it decides whether their own code can '
           'stay closed.\n\n')
    md += try_it('the licences on their own sites (from the textbook\'s activity)',
                 'Open **creativecommons.org** and find the page about its licences, and open **gnu.org** and find the '
                 'GNU GPL. Then answer: (1) Which CC licence is the most open? (2) Which CC element would stop a shop '
                 'from using your photo in an advertisement? (3) What does the GPL ask of someone who shares a changed '
                 'version?\n\n*Answers:* (1) CC BY. (2) NC (NonCommercial). (3) To share it under the GPL, with its '
                 'source code.')
    md += '## Check yourself\n\n'
    md += ('**1.** CC BY-SA and the GNU GPL both ask that shared changed versions keep the same terms. What are the two '
           'differences between them?\n\n'
           + answer_box('CC BY-SA is made for creative works (pictures, music, text), the GPL for software; and the GPL '
                        'asks for the source code to go with every shared changed version, which a picture or a song '
                        'does not have.'))
    md += ('**2.** What does an Apache licence ask of a company that sells a closed product built on Apache code?\n\n'
           + answer_box('To give the licence, keep the original notices and mark the files it changed.'))
    write('more-18-6-licences.md', md)


# ============================================================== O13 Sometimes asked
def p_sometimes():
    md = head('Sometimes asked: open-source words, other IP rights', 'Sometimes asked, sections 18.3, 18.5, 18.6',
              'Words and ideas that some papers and books ask for, beyond the syllabus line: shareware, copylefted '
              'software, public domain software, the expansions, the Open Source Definition, industrial designs and '
              'geographical indications')
    md += page_note('Some school papers and books ask these; the syllabus does not name them. Learn them for a '
                    'longer answer or an MCQ.')
    md += ('## Words\n\n| Word | What it means |\n|---|---|\n'
           '| **Shareware** | Software you may try free for a time, then must pay for; its code is closed |\n'
           '| **Copylefted software** | Free software whose licence makes every shared changed version carry the same freedoms (the GNU GPL) |\n'
           '| **Permissive licence** | An open licence that lets changed versions be shared on any terms, even closed (Apache, MIT, BSD) |\n'
           '| **Public domain software** | Software free of copyright: its rights have ended, or its author gave them up (for example with CC0); anyone may do anything with it |\n'
           '| **Proprietary software** | Software whose maker keeps the source code and the rights; used only under the maker\'s licence |\n\n')
    md += ('## The expansions\n\n| Short form | In full | What it is |\n|---|---|---|\n'
           '| IPR | Intellectual Property Rights | The rights over creations of the mind |\n'
           '| OSS | Open Source Software | Software with open source code under an open licence |\n'
           '| FOSS | Free and Open Source Software | Software that is both free and open source |\n'
           '| FLOSS | Free/Libre and Open Source Software | The same, with "libre" (freedom) |\n'
           '| GNU | GNU\'s Not Unix | A project, begun in 1983, to build a completely free, Unix-like operating system |\n'
           '| GPL | (GNU) General Public License | The free-software licence of the GNU project |\n'
           '| FSF | Free Software Foundation | Started in 1985; speaks for free software |\n'
           '| OSI | Open Source Initiative | Formed in 1998; checks licences against the Open Source Definition |\n'
           '| CC | Creative Commons | Licences for sharing creative works |\n\n')
    in_source('facts', '"GNU\'s Not Unix"; GNU is a project (since 1983) to build a completely free, Unix-like operating system')
    md += ('## The Open Source Definition, in our words\n\nThe OSI calls a licence open source only if it meets ten '
           'conditions. In short:\n\n')
    osd = [('Free Redistribution', 'anyone may give the software away or sell it as part of a collection'),
           ('Source Code', 'the source code comes with the program, or can be had easily'),
           ('Derived Works', 'changes are allowed, and changed versions may be shared'),
           ('Integrity of The Author\'s Source Code', 'a licence may ask that changed versions carry a new name or version number'),
           ('No Discrimination Against Persons or Groups', 'anyone may use it'),
           ('No Discrimination Against Fields of Endeavor', 'it may be used for any purpose, in business or research'),
           ('Distribution of License', 'everyone who gets it gets the same rights'),
           ('License Must Not Be Specific to a Product', 'the rights do not depend on its being part of one product'),
           ('License Must Not Restrict Other Software', 'it may not dictate what other software comes with it'),
           ('License Must Be Technology-Neutral', 'it may not depend on one technology or one kind of screen')]
    for name, _ in osd:
        in_source('facts', name)
    md += ''.join(f'{i}. **{n}**: {w}.\n' for i, (n, w) in enumerate(osd, 1)) + '\n'
    md += ('## Two more intellectual property rights in India\n\n'
           '- **Industrial design.** The Designs Act, 2000 protects the look of a product: a design means '
           + q('designs', 'the features of shape, configuration, pattern, ornament or composition of lines or colours applied to any article') +
           ' that ' + q('designs', 'appeal to and are judged solely by the eye') + ' (section 2). A registered design is '
           'protected ' + q('designs', 'during ten years from the date of registration') + ', and can be extended for '
           + q('designs', 'a second period of five years') + ' (section 11). The shape of a new phone or a bottle is an example.\n'
           '- **Geographical indication (GI).** The Geographical Indications of Goods Act, 1999 protects the name of '
           'goods whose quality comes from their place: a GI identifies goods '
           + q('gi', 'where a given quality, reputation or other characteristic of such goods is essentially attributable to its geographical origin') +
           ' (section 2). Teas, handwoven saris and fruits named after their regions are well-known Indian examples. '
           'Registration is ' + q('gi', 'for a period of ten years, but may be renewed from time to time') + ' (section 18).\n\n')
    md += (f'*Checked on {CHECKED} against the Designs Act, 2000 and the Geographical Indications of Goods Act, 1999 '
           f'(PDFs from IP India), and the Open Source Definition on opensource.org.*\n\n')
    write('sometimes-asked-open-source-words.md', md)


# ============================================================== O14 Beyond
PROG = '''import sys
from importlib.metadata import metadata        # box 2: Python's tool for a library's details

print(sys.copyright.splitlines()[0])           # box 3: Python's own copyright line
for name in ["pip", "requests"]:               # box 4: each library in the list
    m = metadata(name)                         # box 5: read its details
    lic = m.get("License-Expression") or m.get("License")   # box 6: the licence, in one of two fields
    print(name, "is under the", lic, "licence")             # box 7
'''


def run_prog():
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / 'licences.py'
        p.write_text(PROG, encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', str(p)], capture_output=True, text=True, cwd=td, timeout=60)
    ok(r.returncode == 0, r.stderr)
    return r.stdout


def p_beyond():
    out = run_prog()
    lines = out.strip().split('\n')
    ok(len(lines) == 3 and 'Python Software Foundation' in lines[0], out)
    ok(lines[1] == 'pip is under the MIT licence' and lines[2] == 'requests is under the Apache-2.0 licence', out)
    md = head('Beyond the syllabus: the law in more detail, other licences, digital property', 'further study, sections 18.2–18.6',
              'For readers who want to know more: what the Copyright Act allows and punishes, the MIT, BSD and LGPL '
              'licences, how makers protect their own software, and a short program in which Python reads licences')
    md += page_note('Nothing on this page is asked in the Class XI exam.')
    md += ('## The Copyright Act, 1957: four more sections\n\n'
           '- **Fair dealing (section 52).** Some uses are not infringement: '
           + q('copyright', 'a fair dealing with any work, not being a computer programme, for the purposes of') +
           ' ' + q('copyright', 'private or personal use, including research') + ', '
           + q('copyright', 'criticism or review, whether of that work or of any other work') + ', and '
           + q('copyright', 'the reporting of current events and current affairs') +
           '. Note the words "not being a computer programme": fair dealing does not cover copying software.\n'
           '- **The author\'s special rights (section 57).** Even after selling the copyright, the author keeps the '
           'right ' + q('copyright', 'to claim authorship of the work') + ', and to stop a distortion that harms the '
           'author\'s honour or reputation. Passing someone\'s work off as your own runs against this right.\n'
           '- **Infringement is an offence (section 63).** ' + q('copyright', 'Any person who knowingly infringes or abets the infringement of') +
           ' a copyright can be punished with prison from six months to three years and a fine from fifty thousand to '
           'two lakh rupees.\n'
           '- **Police powers (section 64).** A police officer ' + q('copyright', 'not below the rank of a sub-inspector') +
           ' may seize infringing copies without a warrant.\n\n'
           '**Plagiarism and the law.** The Act punishes knowing **infringement**; it does not name plagiarism as an '
           'offence. Plagiarism of a work you were allowed to use is a matter of honesty and of school, university and '
           'workplace rules, which treat it seriously; when it also copies a work without permission, it is '
           'infringement too. The book\'s Q9 gives the exam answer in these terms: plagiarism takes away the author\'s '
           'right to be named (section 57), and copying without permission, done knowingly, is the offence of section '
           '63.\n\n')
    md += ('## Three more open-source licences\n\n| Licence | Kind | What it asks |\n|---|---|---|\n'
           '| **MIT** | Permissive | Anyone may use, copy, change and sell the software, ' + q('facts', 'free of charge') +
           '; the copyright notice and the licence text must be kept in all copies |\n'
           '| **BSD** (2-clause) | Permissive | Copies of the source code must keep the copyright notice and conditions; copies of the ready-to-run program must show them in their documentation |\n'
           '| **LGPL** (Lesser GPL) | A weaker copyleft, for libraries | Changes to the library itself stay under the LGPL; a program that is combined with the library may be shared on other terms, if those terms meet the LGPL\'s conditions |\n\n'
           'Before code under two licences is put together in one program, check that both licences allow it: some '
           'combinations are not allowed.\n\n')
    in_source('facts', 'Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.')
    in_source('facts', 'You may convey a Combined Work under terms of your choice that, taken together, effectively do not restrict')
    md += ('## Digital property and how makers protect it\n\nEverything you own in digital form is your **digital '
           'property**: your accounts, your website or blog, your photos and videos, the programs and games you write. '
           'Software makers face two common threats: programs that get around a program\'s licence check so that it '
           'can be used without paying, and people who copy a program\'s source code into their own product. They '
           'protect themselves with terms of use that forbid copying, with tools that make the program hard to tamper '
           'with, and by sharing source code only with those who need it.\n\n')
    md += ('## Python reads licences\n\nEvery library you install with pip carries its licence in its details, and '
           'Python can read them. This program prints Python\'s own copyright line and the licences of two libraries: '
           'pip (the installer) and requests (a library for fetching web pages).\n\n')
    md += pic('c18-col-licence-flow.png', 'Flowchart of the program: print Python\'s copyright line, then for each '
              'library read its details and print its licence', 520)
    md += '```python\n' + PROG + '```\n\n'
    md += (f'*Run by Python {PYV} on the computer where this page was made:*\n\n```text\n' + out + '```\n\n'
           '**Reading the program.** `sys.copyright` is the copyright text of the Python you are running; its first line '
           'names the Python Software Foundation. `metadata(name)` reads the details of an installed library; a '
           'library states its licence in one of two fields, `License-Expression` (the newer one) or `License`, so the '
           'program tries the first and, if it is empty, the second (`or`). pip is under the permissive MIT licence, '
           'requests under Apache 2.0. On your computer the libraries may be other versions, and a library you have '
           'not installed gives an error: install it with `pip install requests`.\n\n')
    md += (f'*The sections are quoted from the Copyright Act, 1957 (IP India\'s PDF); the licences from opensource.org; '
           f'checked on {CHECKED}.*\n\n')
    write('beyond-ipr-law-and-licences.md', md)


# ============================================================== O1 index, O19 end page
EXAM = [
    ('revise-chapter-map.md', 'The whole chapter map', 'the whole chapter'),
    ('revise-remember-it.md', 'Remember it: nine memory aids for the facts you must learn', 'the whole chapter'),
    ('more-18-1-data-and-ipr.md', 'Online for 18.1: sensitive data, why IPR exists, the store\'s property', '18.1'),
    ('more-18-2-copyright.md', 'Online for 18.2: the four rights, idea and expression, the public domain', '18.2'),
    ('more-18-3-patent-and-trademark.md', 'Online for 18.3: ten things to sort, look-alike marks, the same name on other goods', '18.3'),
    ('more-18-4-violations.md', 'Online for 18.4: more cases, what piracy does, citing your sources, may I use it?', '18.4'),
    ('see-it-name-the-violation.md', 'Name the violation: thirty cases', '18.4'),
    ('practice-police-files-in-full.md', 'From the Police Files, in full', '18.4'),
    ('more-18-5-the-cake-and-its-recipe.md', 'Online for 18.5: the cake and its recipe, in colour', '18.5'),
    ('more-18-6-licences.md', 'Online for 18.6: more cases, the store\'s two libraries, Try it', '18.6'),
    ('see-it-build-a-cc-licence.md', 'Build a Creative Commons licence', '18.6'),
    ('see-it-which-licence.md', 'Which licence?', '18.6'),
    ('questions/index.md', 'Questions with answers, by type', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 18 cheat sheet (printable A4)', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 4 exam tips of the chapter', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'end of the chapter'),
]
SOMETIMES = [('sometimes-asked-open-source-words.md', 'Shareware, copyleft, public domain, the expansions, the Open '
              'Source Definition, industrial designs and GIs', '18.3, 18.5, 18.6')]
FURTHER = [('beyond-ipr-law-and-licences.md', 'The Acts in more detail, MIT, BSD and LGPL, digital property, Python '
            'reads licences', '18.2–18.6')]
GENERATED_LATER = {'revise-chapter-map.md', 'revise-remember-it.md', 'see-it-name-the-violation.md', 'see-it-build-a-cc-licence.md',
                   'see-it-which-licence.md', 'homework-sheets.md', 'homework-answer-key.md', 'revise-cheat-sheet.md',
                   'practise-and-revise.md', 'revise-exam-bytes.md'}


def p_index():
    def table(rows, cls, label):
        s = '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, t_, sec in rows:
            ok(f == 'questions/index.md' or (D / f).exists() or f in GENERATED_LATER, f'index links a missing page {f}')
            s += f'| [{t_}]({f}) | <span class="syl-tag syl-tag--{cls}">{label}</span> | {sec} |\n'
        return s + '\n'
    md = ('# Chapter 18: Intellectual Property and Open Source\n\nThe online pages of Chapter 18 of *Computer Science '
          'with Python, CBSE Class XI*, in three groups. The tag says whether a page is for the exam.\n\n')
    md += pic('c18-col-cake.png', 'The cake and its recipe: paid software, freeware and open source', 900)
    md += ('*The book\'s Figure 18.4 in colour. In all three the girl gets a cake; only in (c) does she get the recipe, '
           'with permission to change it.*\n\n')
    md += '## <span class="syl-head syl-head--syllabus"></span>For the exam\n\n' + table(EXAM, 'syllabus', 'In syllabus')
    md += ('## <span class="syl-head syl-head--sometimes"></span>Sometimes asked\n\n'
           + table(SOMETIMES, 'sometimes', 'Sometimes asked'))
    md += ('## <span class="syl-head syl-head--further"></span>Further study (not in syllabus)\n\n'
           + table(FURTHER, 'further', 'Not in syllabus'))
    md += ('## For teachers: this chapter in NCERT\'s order\n\nNCERT teaches these lines in its chapter 11 (Societal '
           'Impact), section 11.4, and free and open-source software in 1.7.5. This book follows the same order, and '
           'adds the Apache licence (named in the syllabus, not in NCERT), the Indian terms of each right from the Acts, '
           'and the cake-and-recipe picture.\n\n'
           '| NCERT Class XI | This book |\n|---|---|\n'
           '| 11.4 Data protection (sensitive data) | 18.1 |\n'
           '| 11.4.1 Intellectual property right: copyright, patent, trademark | 18.1, 18.2, 18.3 |\n'
           '| 11.4.2 Violation of IPR: plagiarism, copyright infringement, trademark infringement | 18.4 |\n'
           '| 1.7.5 Proprietary or free and open source software | 18.5 |\n'
           '| 11.4.3 Public access and open source software (CC, GPL; piracy) | 18.5, 18.6 (and Apache) |\n'
           '| Activity 11.4 (creativecommons.org, gnu.org) | Try it on the 18.6 page |\n'
           '| Exercises 9, 13 and 14 | Q12, Q13 and Q14 of the book |\n'
           '| Exercise 6 (match plagiarism, hacking, credit card fraud and digital footprint) | Chapter 19 of the book |\n\n')
    write('index.md', md, foot=False)


def p_end():
    md = head('Practise and revise: Chapter 18', 'the end of the chapter',
              'Questions, homework, revision sheets and flashcards for the whole chapter, and the three See-it pages')
    md += links([
        ('questions/index.md', 'Questions with answers', 'By type: multiple choice, fill in the blanks, true or false, '
         'assertion and reason, short and long answers, case studies, which right protects it?, name the violation, '
         'which licence?'),
        ('see-it-build-a-cc-licence.md', 'Build a Creative Commons licence', 'Tick the elements; see the licence'),
        ('see-it-name-the-violation.md', 'Name the violation', 'Thirty cases, each with its reason'),
        ('see-it-which-licence.md', 'Which licence?', 'Three questions about your own work'),
        ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
        ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
        ('revise-exam-bytes.md', 'Exam Bytes', 'The 4 exam tips printed in the chapter, in one place'),
        ('revise-remember-it.md', 'Remember it', 'Nine memory aids: 60-20-10, the software grid, the six CC licences …'),
        ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
        ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
        ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes'),
    ])
    write('practise-and-revise.md', md, foot=False)


def flow_picture():
    """The licence program's flowchart, boxes numbered as in its comments."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
    plt.rcParams['font.family'] = 'Segoe UI'
    W, H = 6.4, 6.2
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
    cx = 2.4
    box(cx, 5.8, 1.4, 0.45, 'Start', 1, PO, OR, 'pill')
    box(cx, 5.05, 2.8, 0.55, 'Get the tool for a\nlibrary\'s details', 2)
    box(cx, 4.2, 2.8, 0.55, 'Print Python\'s\ncopyright line', 3)
    box(cx, 3.15, 2.6, 0.95, 'Another library\nin the list?', 4, 'white', INK, 'diamond')
    box(cx, 2.05, 2.8, 0.55, 'Read its details', 5)
    box(cx, 1.25, 2.8, 0.55, 'Take the licence from\none of two fields', 6)
    box(cx, 0.45, 2.8, 0.5, 'Print the name\nand the licence', 7)
    box(5.3, 3.15, 1.3, 0.45, 'Stop', 8, PO, OR, 'pill')
    arr((cx, 5.57), (cx, 5.33))
    arr((cx, 4.77), (cx, 4.48))
    arr((cx, 3.92), (cx, 3.63))
    arr((cx, 2.67), (cx, 2.33))
    ax.text(cx + 0.1, 2.48, 'Yes', fontsize=9.5, color=INK)
    arr((cx, 1.77), (cx, 1.53))
    arr((cx, 0.97), (cx, 0.71))
    arr((cx + 1.3, 3.15), (4.65, 3.15))
    ax.text(3.95, 3.23, 'No', fontsize=9.5, color=INK)
    ax.plot([cx - 1.4, 0.55, 0.55, cx - 1.3], [0.45, 0.45, 3.15, 3.15], color=INK, lw=1.3)
    arr((0.55, 3.15), (cx - 1.3, 3.15))
    f.savefig(IMG / 'c18-col-licence-flow.png', dpi=200, facecolor='white')
    plt.close(f)
    ok((IMG / 'c18-col-licence-flow.png').stat().st_size > 10000)



def book_v8():
    from ch18_common import CH
    return (CH / 'ch18-intellectual-property-and-open-source-v8.md').read_text(encoding='utf-8')


def exam_bytes():
    """O-H of plan v8-1: the 4 Exam Bytes of book v8, in the order of the book, with their sections."""
    import re
    md8 = book_v8()
    t = ('# Revise: Exam Bytes of Chapter 18\n\n*Chapter 18 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all 4 of them, with their places in the book.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', md8, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 4, len(blocks))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt and re.match(r'18\.\d ', sec), b[:40])
        t += f'## Section {sec.split()[0]}: {mt.group(1).rstrip(".:,?")}\n\n{mt.group(2).strip()}\n\n'
    t += 'Each Exam Byte is also a card on the [flashcards page](flashcards.md).\n\n'
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-A, O-J of plan v8-1): every "Online for 18.x" paragraph of book v8 names the headings of its page in
    italics after "has:", in the printed order; the pages it says it opens are linked from the page."""
    import re
    md8 = book_v8()
    pages = {'18.1': 'more-18-1-data-and-ipr.md', '18.2': 'more-18-2-copyright.md',
             '18.3': 'more-18-3-patent-and-trademark.md', '18.4': 'more-18-4-violations.md',
             '18.5': 'more-18-5-the-cake-and-its-recipe.md', '18.6': 'more-18-6-licences.md'}
    opens = {'18.1': [('India\'s data protection law', f'{CH17}/beyond-data-protection-law.md')],
             '18.4': [('Name the violation', 'see-it-name-the-violation.md'),
                      ('From the Police Files, in full', 'practice-police-files-in-full.md')],
             '18.6': [('Build a Creative Commons licence', 'see-it-build-a-cc-licence.md'),
                      ('Which licence?', 'see-it-which-licence.md')]}
    for n, page in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(n) + r'\.\*\* (.*)', md8)
        ok(m, n)
        par = m.group(1)
        text = (D / page).read_text(encoding='utf-8')
        heads = [h.strip() for h in re.findall(r'(?m)^## (.+)$', text)]
        items = re.findall(r'\*([^*]+)\*', par.split('has:')[1].split('It also opens')[0])
        pos = [heads.index(i) if i in heads else -1 for i in items]
        ok(-1 not in pos and pos == sorted(pos), f'{n}: {items} against {heads}')
        for name, link in opens.get(n, []):
            ok(name in par and f']({link})' in text, f'{n}: {name}')
        fig = re.findall(r'Figure (18\.\d)', par)
        for f in fig:
            ok(f'Figure {f}' in text, f'{n}: {f} not on the page')
    print('promises of the six "Online for 18.x" paragraphs: kept')


flow_picture()
p_18_1()
p_18_2()
p_18_3()
p_18_4()
p_police()
p_cake()
p_18_6()
p_sometimes()
p_beyond()
p_index()
p_end()
exam_bytes()
promises()
print('pages:', checks[0], 'checks, 0 wrong')
