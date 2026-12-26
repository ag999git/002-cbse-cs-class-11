"""Chapter 18 questions by type, online (7 Dec 2026; online plan ch18-online-plan-v4-1.md, O15; NCERT exercise Q6 in our
own words, BM10). About 200 questions on 10 pages in book/unit-3/018-ch18-intellectual-property-and-open-source/questions/.
Every question has its answer with the reason. MCQ answers are placed by a seeded shuffle (spread over (a)-(d)); every
option set is checked for repeats; true/false about half true. None repeats a printed question (rule 6.37). No
company, brand or app names (checked by ch18_common.page_check). The Indian terms used are the ones checked against the
Acts (20 years from filing; 10 years, renewable; 60 years after the year of the author's death).
22 Dec 2026 (book v8, online plan ch18-online-plan-v8-1.md, O-E and O-I): 11 items that repeated v8's printed questions
replaced in our words, four of them in the new printed shapes (SP4, SE383, YTF, SP2) on other data; still 195.
Run from the repository root:  python tools/ch18_typed_questions.py"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_common import D, checks, not_printed, ok, page_check, printed_questions  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
PRINTED = printed_questions()
ok(len(PRINTED) >= 25, f'printed questions found: {len(PRINTED)}')


def page(name, title, intro, body, n):
    head = (f'# Chapter 18: Intellectual Property and Open Source: {title} ({n})\n\n*Chapter 18 · Questions (online). '
            f'{intro} The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None '
            'of these repeats a question printed in the book.*\n\n')
    text = head + body
    page_check(name, text)
    (Q / name).write_text(text, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


# ============================================================== 01 MCQ (40)
MCQ = [
    ('Data that can harm a person if it leaks is called', 'sensitive data', ['open data', 'public data', 'backup data'],
     'Biometric, health and financial data are examples.', 'E', '18.1'),
    ('Data-protection laws tell organisations how to', 'collect, store and share personal data',
     ['price their products', 'design their logos', 'write their programs'],
     'They are about personal data: what may be collected, how it is kept and with whom it is shared.', 'E', '18.1'),
    ('Intellectual property is', 'a creation of the mind', ['a house or a plot of land', 'a library\'s collection of books',
                                                            'a company\'s furniture'],
     'A work, an invention or a brand: something made by a mind, not an object.', 'E', '18.1'),
    ('IPR stands for', 'Intellectual Property Rights', ['International Patent Register', 'Internet Protocol Rules',
                                                        'Indian Publishing Rights'],
     'The rights the law gives the owner of intellectual property.', 'E', '18.1'),
    ('Which right protects the code of an app?', 'copyright', ['patent', 'trademark', 'geographical indication'],
     'Code is written work; in India a program as such cannot be patented.', 'M', '18.2'),
    ('Copyright comes into being', 'as soon as the work is created', ['only after registration', 'only after 20 years',
                                                                      'only when the work is sold'],
     'It is automatic; registration is optional.', 'E', '18.2'),
    ('Copyright protects', 'the expression of an idea', ['the idea itself', 'only inventions', 'only brand names'],
     'Two people may write their own programs for the same idea.', 'M', '18.2'),
    ('Making a film from a novel is an example of the copyright owner\'s right to', 'adapt the work',
     ['register the work', 'patent the work', 'trademark the work'], 'A film is a new work made from the novel.', 'M',
     '18.2'),
    ('A work whose copyright has ended is in the', 'public domain', ['private domain', 'trademark register',
                                                                     'patent office'],
     'Anyone may use it freely.', 'E', '18.2'),
    ('For a work published in the author\'s lifetime, Indian copyright lasts until', '60 years after the year of the author\'s death',
     ['10 years after publication', '20 years after the year of filing', 'the author\'s death'],
     'The Copyright Act, 1957.', 'M', '18.2'),
    ('A patent is granted for', 'an invention', ['a song', 'a logo', 'a novel'],
     'New products and processes; songs and novels have copyright, logos are trademarks.', 'E', '18.3'),
    ('Which right in India must be renewed to last more than 10 years?', 'a trademark',
     ['a copyright', 'a patent', 'an idea'],
     'A trademark is registered for 10 years at a time; copyright needs no renewal, a patent cannot be '
     'renewed, and an idea is not protected.', 'E', '18.3'),
    ('To get a patent the inventor must', 'apply and publish how the invention works',
     ['do nothing: it is automatic', 'keep the invention secret', 'sell the invention first'],
     'Protection is given in return for the invention becoming known.', 'M', '18.3'),
    ('A trademark is', 'a name or logo that tells whose goods they are', ['a new machine', 'a book', 'a recipe'],
     'It identifies a maker\'s goods or services.', 'E', '18.3'),
    ('The symbol ® next to a mark means that it is', 'registered', ['patented', 'copyrighted', 'free to use'],
     '™ claims a mark; ® says it is registered.', 'M', '18.3'),
    ('A trademark registration in India lasts', '10 years at a time, and can be renewed', ['20 years only', 'for ever without renewal',
                                                                                          '60 years after the owner\'s death'],
     'The Trade Marks Act, 1999.', 'E', '18.3'),
    ('Presenting someone else\'s work as your own is', 'plagiarism', ['piracy', 'trademark infringement', 'fair use'],
     'It is about credit, even when the work is free.', 'E', '18.4'),
    ('Using a photo with a credit but without permission is', 'copyright infringement', ['plagiarism', 'nothing wrong',
                                                                                        'trademark infringement'],
     'Credit avoids plagiarism; only permission avoids infringement.', 'M', '18.4'),
    ('Selling fake goods with a brand\'s logo is', 'trademark infringement', ['plagiarism', 'software piracy',
                                                                             'fair dealing'],
     'The logo is the brand\'s mark.', 'E', '18.4'),
    ('Installing a paid program on many computers with a licence for one is', 'software piracy',
     ['plagiarism', 'trademark infringement', 'open source'], 'Each copy needs a licence.', 'E', '18.4'),
    ('Which of these avoids plagiarism in a project report?', 'naming every source you used',
     ['changing a few words of the copied text', 'using only free websites', 'copying from many sources at once'],
     'Credit is what avoids plagiarism.', 'E', '18.4'),
    ('Pictures you may use in a project without asking include', 'pictures under a suitable Creative Commons licence',
     ['any picture found on a search page', 'a brand\'s logo', 'photos from a newspaper'],
     'The licence gives the permission in advance; credit them as asked.', 'M', '18.4'),
    ('Software whose source code is kept secret and which is used under the maker\'s licence is', 'proprietary software',
     ['open source software', 'free software', 'public domain software'], 'Most bought software is proprietary.', 'E', '18.5'),
    ('Software that costs nothing but whose code is closed is', 'freeware', ['open source software', 'free software',
                                                                             'copylefted software'],
     'Free of cost, not free to change.', 'E', '18.5'),
    ('In "free software", free means', 'freedom', ['no price', 'no licence', 'no source code'],
     'Free as in free speech, not as in a free cake.', 'M', '18.5'),
    ('Software that anyone may use, study, change and share, because its source code is open to all, is called',
     'open source software', ['shareware', 'freeware', 'proprietary software'],
     'Shareware and freeware keep their code closed, whatever they cost; proprietary software is closed too.', 'E', '18.5'),
    ('FOSS stands for', 'Free and Open Source Software', ['Free Online Software Service', 'File Open Source System',
                                                          'Fast Open Software Store'],
     'Software that is both free and open source.', 'E', '18.5'),
    ('In the cake picture, the source code is the', 'recipe', ['cake', 'oven', 'price'],
     'The program you install is the cake; its source code is the recipe.', 'E', '18.5'),
    ('Shareware is software that', 'you may try free for a time, then must pay for',
     ['is always free', 'has open source code', 'cannot be shared at all'], 'Try first, pay later.', 'M', '18.5'),
    ('Creative Commons licences are mainly used for', 'pictures, music, writing and videos',
     ['computer programs only', 'patents', 'brand names'], 'The GPL and Apache are for software.', 'E', '18.6'),
    ('Every Creative Commons licence includes', 'BY (credit the creator)', ['NC', 'SA', 'ND'],
     'BY is part of all six licences.', 'M', '18.6'),
    ('The CC element that forbids changes is', 'ND', ['BY', 'SA', 'NC'], 'NoDerivatives.', 'E', '18.6'),
    ('The CC element that forbids use for money is', 'NC', ['ND', 'SA', 'BY'], 'NonCommercial.', 'E', '18.6'),
    ('The most open of the six CC licences is', 'CC BY', ['CC BY-NC-ND', 'CC BY-SA', 'CC BY-ND'],
     'It asks only for credit.', 'M', '18.6'),
    ('A creator who wants to give up all rights uses', 'CC0', ['CC BY', 'the GPL', 'CC BY-ND'],
     'CC0 puts the work in the public domain.', 'M', '18.6'),
    ('Copyleft means that', 'shared changed versions must keep the same freedoms',
     ['the author gives up all rights', 'the software cannot be changed', 'the software may be closed'],
     'It is how the GPL keeps software free.', 'M', '18.6'),
    ('The GNU in GNU GPL stands for', 'GNU\'s Not Unix', ['General Network Utility', 'Global New Unix',
                                                          'Government Network of Users'],
     'A project, announced in 1983, to build a completely free operating system.', 'M', '18.6'),
    ('A permissive licence lets a changed version be shared', 'on any terms, even closed', ['only under the same licence',
                                                                                           'only free of cost', 'never'],
     'Apache is permissive.', 'M', '18.6'),
    ('Under the Apache licence, a company that shares a changed version must', 'keep the licence and notices and mark its changes',
     ['share all its own source code', 'give the product away free', 'ask the authors each time'],
     'That is all the licence asks; closed versions are allowed.', 'H', '18.6'),
    ('Which licence also gives users a licence to the contributors\' patents?', 'Apache', ['CC BY', 'CC BY-NC', 'CC0'],
     'Section 3 of the Apache licence grants a patent licence.', 'H', '18.6'),
]


def mcq():
    body = ''
    letters = 'abcd'
    spots = [0] * 4
    places = [0, 1, 2, 3] * (len(MCQ) // 4 + 1)
    random.Random(18).shuffle(places)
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
    ('Fingerprints and face scans are ______ data.', 'biometric', 'A kind of sensitive data.', 'E', '18.1'),
    ('Keeping personal data safe from misuse is called data ______.', 'protection', 'The syllabus line\'s heading.', 'E', '18.1'),
    ('A creation of the mind, such as a song or an invention, is ______ property.', 'intellectual', 'IPR protects it.', 'E', '18.1'),
    ('Copyright is ______: no application is needed.', 'automatic', 'It begins when the work is created.', 'E', '18.2'),
    ('The owner\'s permission to use a work is called a ______.', 'licence', 'It can come with conditions.', 'E', '18.2'),
    ('Copyright protects the ______ of an idea, not the idea.', 'expression', 'The words, the picture, the code.', 'M', '18.2'),
    ('A work whose rights have ended is in the ______ domain.', 'public', 'Anyone may use it.', 'E', '18.2'),
    ('Making a translation of a book uses the right to ______ the work.', 'adapt', 'A new work made from the old one.', 'M', '18.2'),
    ('An inventor must ______ for a patent.', 'apply', 'A patent is not automatic.', 'E', '18.3'),
    ('After 20 years, a patented invention may be used by ______.', 'anyone', 'The patent ends.', 'E', '18.3'),
    ('The symbol ™ means a mark is ______ as a trademark.', 'claimed', '® means registered.', 'M', '18.3'),
    ('A mark that is deceptively ______ to a registered one is not allowed.', 'similar', 'Buyers could be confused.', 'M', '18.3'),
    ('Presenting another\'s idea as your own is ______.', 'plagiarism', 'Even if you reword it.', 'E', '18.4'),
    ('Using software without a licence is software ______.', 'piracy', 'A kind of copyright infringement.', 'E', '18.4'),
    ('Words copied from a source should be put in ______ marks.', 'quotation', 'And the source named.', 'E', '18.4'),
    ('Software whose maker keeps the source code secret is ______ software.', 'proprietary', 'Used under the maker\'s licence.', 'E', '18.5'),
    ('A free cake without its recipe is like ______.', 'freeware', 'Free of cost, but closed.', 'E', '18.5'),
    ('Software you may run, study, change and share is ______ software.', 'free', 'Free as in freedom.', 'M', '18.5'),
    ('FLOSS adds the word "______", meaning freedom.', 'libre', 'Free/Libre and Open Source Software.', 'M', '18.5'),
    ('Python is ______ software.', 'open source', 'Its source code is open to all.', 'E', '18.5'),
    ('CC stands for Creative ______.', 'Commons', 'Licences for creative works.', 'E', '18.6'),
    ('The CC element SA stands for ______.', 'ShareAlike', 'Share adaptations under the same terms.', 'M', '18.6'),
    ('The GPL\'s rule that shared changes must stay free is called ______.', 'copyleft', 'Copyright used to keep work free.', 'M', '18.6'),
    ('The Apache licence is a ______ licence.', 'permissive', 'Changed versions may be closed.', 'M', '18.6'),
    ('A creator gives up all rights to a work with ______.', 'CC0', 'The public domain.', 'M', '18.6'),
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
    ('A health report is sensitive data.', True, 'Its leak can cause harm or embarrassment.', 'E', '18.1'),
    ('Intellectual property is something you can touch.', False, 'It is a creation of the mind.', 'E', '18.1'),
    ('IPR lets an owner decide, for a time, how a work is used.', True, 'That is what the rights are.', 'E', '18.1'),
    ('Copyright protects computer code.', True, 'Code is written work.', 'E', '18.2'),
    ('Two students who write their own programs for the same task break each other\'s copyright.', False,
     'Copyright protects code, not the idea.', 'M', '18.2'),
    ('A copyright can be registered, though registration is not needed.', True, 'Registration helps as evidence.', 'M', '18.2'),
    ('A book in the public domain may still be sold.', True, 'Public domain is about rights, not price.', 'M', '18.2'),
    ('A patent lasts for ever.', False, '20 years from filing.', 'E', '18.3'),
    ('A patent is granted automatically when an invention is made.', False, 'The inventor must apply.', 'E', '18.3'),
    ('In India a computer program as such cannot be patented.', True, 'The Patents Act, 1970 says so.', 'H', '18.3'),
    ('A trademark registration can be renewed again and again.', True, 'For 10 years at a time.', 'E', '18.3'),
    ('A logo that looks almost like a famous one may be used freely.', False, 'Deceptively similar marks are not allowed.', 'M', '18.3'),
    ('A slogan can be a trademark.', True, 'Names, logos and slogans can be marks.', 'E', '18.3'),
    ('Rewording a paragraph without naming the source avoids plagiarism.', False, 'The ideas are still someone else\'s.', 'E', '18.4'),
    ('Using a public-domain poem as your own is plagiarism.', True, 'Free to use, but not to claim.', 'M', '18.4'),
    ('Software piracy is a kind of copyright infringement.', True, 'It copies software without a licence.', 'E', '18.4'),
    ('Fake branded clothes break a trademark.', True, 'They use the brand\'s mark.', 'E', '18.4'),
    ('Anything you can download is free to use.', False, 'Being easy to copy is not permission.', 'E', '18.4'),
    ('Freeware gives you its source code.', False, 'Its code is closed.', 'E', '18.5'),
    ('Open source software must always cost nothing.', False, 'It may be sold; it is about the recipe.', 'M', '18.5'),
    ('Free software may be sold.', True, 'Free means freedom, not price.', 'M', '18.5'),
    ('Proprietary software lets you change its code.', False, 'Its code is secret.', 'E', '18.5'),
    ('Most programs that are free software are also open source.', True, 'Hence the name FOSS.', 'M', '18.5'),
    ('Creative Commons licences are made mainly for software.', False, 'For creative works; the GPL and Apache for software.', 'E', '18.6'),
    ('A CC BY-ND picture may be cropped and shared.', False, 'ND forbids changes.', 'M', '18.6'),
    ('A CC BY picture may be used in an advertisement, with credit.', True, 'CC BY allows any use, with credit.', 'M', '18.6'),
    ('Under the GPL, a shared changed version may be closed.', False, 'Copyleft keeps it open.', 'E', '18.6'),
    ('Under Apache, a changed version may be part of a closed product.', True, 'Apache is permissive.', 'E', '18.6'),
    ('A GPL program may be sold.', True, 'If it stays under the GPL, with its source code.', 'H', '18.6'),
    ('SA and ND can be combined in one CC licence.', False, 'SA is about changed versions; ND forbids changes.', 'H', '18.6'),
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
    ('Biometric data needs special care.', 'A fingerprint cannot be changed after a leak.', 'a', 'R explains A.', 'M', '18.1'),
    ('The law gives creators rights over their work.', 'Without a reward, fewer people would create.', 'a', 'R is the reason.', 'E', '18.1'),
    ('Copyright does not need registration.', 'Copyright is automatic.', 'a', 'R explains A.', 'E', '18.2'),
    ('Two programs for the same task can both be allowed.', 'Copyright protects ideas.', 'c', 'A is true; R is false: copyright protects expression.', 'M', '18.2'),
    ('An inventor publishes how the invention works.', 'A patent lasts 20 years.', 'b', 'Both true, but R does not explain the publishing.', 'M', '18.3'),
    ('A trademark helps buyers.', 'It tells them whose goods they are buying.', 'a', 'R explains A.', 'E', '18.3'),
    ('A trademark lasts only 10 years.', 'A trademark can be renewed every 10 years.', 'd', 'A is false; R is true.', 'M', '18.3'),
    ('Giving credit avoids copyright infringement.', 'Credit avoids plagiarism.', 'd', 'A is false: only permission avoids infringement; R is true.', 'M', '18.4'),
    ('Copying songs from a paid music app to share with friends is legal if you do not sell them.', 'Sharing copies of a work without its owner\'s permission breaks its copyright.', 'd', 'A is false: not selling does not make a copy legal; R is true.', 'M', '18.4'),
    ('Freeware is not open source.', 'Freeware keeps its source code closed.', 'a', 'R explains A.', 'E', '18.5'),
    ('Open source software can be sold.', 'Open source is about the source code, not the price.', 'a', 'R explains A.', 'M', '18.5'),
    ('Free software must be given away at no cost.', 'Free software gives users four freedoms.', 'd', 'A is false: it may be sold; R is true.', 'M', '18.5'),
    ('A GPL program\'s changed version stays open when shared.', 'The GPL is a copyleft licence.', 'a', 'R explains A.', 'M', '18.6'),
    ('Companies often choose Apache-licensed libraries.', 'The Apache licence allows use in closed products.', 'a', 'R explains A.', 'M', '18.6'),
    ('A CC BY-NC photo may be used on a sale poster.', 'NC allows only non-commercial use.', 'd', 'A is false; R is true and is why.', 'M', '18.6'),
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
    ('Give three kinds of sensitive data with an example of each.', 'Biometric (a fingerprint), health (a medical '
     'report), financial (a bank card number); also identity documents and private photos.', 'E', '18.1', 2),
    ('Why should intellectual property rights be protected? Give two reasons.', 'They reward creators with money and '
     'credit, so that people go on creating; and they let buyers trust a brand\'s goods. In return the work reaches '
     'everyone.', 'E', '18.1', 2),
    ('What four things may only a copyright owner do with a work?', 'Copy it, adapt it (make a new work from it), '
     'distribute copies, and show or perform it in public.', 'E', '18.2', 2),
    ('What is the public domain? How does a work enter it?', 'Works free for everyone to use. A work enters it when its '
     'copyright ends, or when its owner gives up the rights (for example with CC0).', 'M', '18.2', 2),
    ('What does "copyright protects the expression, not the idea" mean? Give an example.', 'The words, picture or code '
     'are protected, not the idea behind them: two people may each write their own program that adds GST to a bill.',
     'M', '18.2', 2),
    ('How does a patent encourage inventions, and what does the public get in return?', 'The inventor alone may make, '
     'use and sell the invention for 20 years from filing; in return the invention is published, and afterwards anyone '
     'may use it.', 'M', '18.3', 2),
    ('What is the difference between ™ and ®?', '™ says a mark is claimed as a trademark; ® says it is registered.',
     'E', '18.3', 1),
    ('How is a trademark beneficial for a business?', 'Buyers recognise its goods; no one else may use the same or a '
     'confusingly similar mark on such goods, so its reputation is protected.', 'E', '18.3', 2),
    ('Why is copyright infringement a punishable offence?', 'It takes the owner\'s work, and the money the work should '
     'earn, without permission. Done knowingly, it is an offence under the Copyright Act: prison from six '
     'months to three years and a fine.', 'M', '18.4', 2),
    ('Why does giving credit not make it legal to use a copyrighted picture?', 'Credit only avoids plagiarism; using '
     'the picture needs the owner\'s permission (a licence).', 'M', '18.4', 2),
    ('What is the difference between plagiarism and software piracy?', 'Plagiarism presents another\'s work or ideas as '
     'your own: it is about credit. Piracy copies or uses software without a licence: it is about permission, and it is '
     'piracy even when the maker is named.', 'E', '18.4', 2),
    ('Why should a credit for a web page give the date you saw it?', 'Web pages change or disappear; the date tells '
     'the reader which version you used.', 'E', '18.4', 1),
    ('Differentiate between proprietary software and open source software.', 'Proprietary: source code secret, used '
     'only under the maker\'s licence, no changes or sharing. Open source: source code open, under a licence that lets '
     'anyone use, change and share it.', 'E', '18.5', 2),
    ('Differentiate between freeware and shareware.', 'Freeware is free of cost to use; shareware may be tried free for '
     'a time, then must be paid for. Both keep their code closed.', 'M', '18.5', 2),
    ('Name the four freedoms of free software.', 'To run the program; to study and change it; to share copies; to share '
     'changed versions.', 'M', '18.5', 2),
    ('Explain the cake-and-recipe comparison for software.', 'The program is the cake; its source code is the recipe. '
     'Getting the cake, even free, does not let you change it; getting the recipe with permission to change and share '
     'it is open source, whatever the price.', 'E', '18.5', 2),
    ('What are the four elements of Creative Commons licences?', 'BY (credit the creator), SA (share adaptations alike), '
     'NC (non-commercial use only), ND (no adaptations).', 'E', '18.6', 2),
    # 26 Dec 2026 (website for v51, W2): "What is copyleft?" became printed Q20 in v51; replaced by an applied item.
    ('A software house changes a program licensed under the GPL and sells the changed version to a school. What must '
     'it give the school with the program, and what may the school then do with it?', 'The source code of the changed '
     'version, under the same GPL. The school may then run, study, change and share it, because copyleft keeps every '
     'shared changed version free; selling it is allowed.', 'H', '18.6', 2),
    ('What must a company do to use an Apache-licensed library in its closed app?', 'Give a copy of the licence, keep '
     'the original copyright and other notices, and mark the files it changed.', 'H', '18.6', 2),
    ('Expand: FOSS, FLOSS, GNU, CC.', 'Free and Open Source Software; Free/Libre and Open Source Software; GNU\'s Not '
     'Unix; Creative Commons.', 'E', '18.6', 2),
]


def short_answer():
    body = ''
    for k, (q, a, d, s, m) in enumerate(SHORT, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(SHORT) == 20)
    return page('05-short-answer.md', 'Short-answer questions', 'One or two marks each, as shown.', body, len(SHORT))


# ============================================================== 06 long answer (8)
LONG = [
    ('Explain copyright, patent and trademark with an example of each from one product, and say how each is obtained '
     'and how long it lasts in India.',
     'On a pair of jeans sold through an app: the product photo and the app\'s code are protected by **copyright** '
     '(automatic; for a work published in the author\'s lifetime, until 60 years after the year of the author\'s '
     'death); a new stretch fabric by a **patent** (applied for; 20 years from filing); the brand\'s name and logo by a '
     '**trademark** (registered; 10 years, renewable).', 'M', '18.3', 4),
    ('How does trademark infringement harm (i) the brand and (ii) the buyer? Give an example.',
     '(i) The brand loses sales and its good name: buyers blame it for the fakes\' poor quality. (ii) The buyer pays for '
     'a brand and gets a copy that may wear out fast or be unsafe. For example, fake chargers sold under a near-copy of '
     'a brand\'s logo can overheat.', 'E', '18.4', 3),
    ('Ankit\'s project video has a song, three photos from websites and a paragraph from a web page. For each, say what '
     'he must do to use it legally and honestly.',
     '**The song:** use his own music, music in the public domain or under a CC licence that allows it, or buy a '
     'licence; credit it. **The photos:** the same: his own, public-domain or suitably licensed photos, or the '
     'owners\' permission; credit each. **The paragraph:** quote only a short part, in quotation marks, or put it in his '
     'own words; either way, credit the page.', 'M', '18.4', 3),
    ('Compare proprietary software, freeware, shareware and open source software under cost, source code and the '
     'right to change.',
     'Proprietary: usually bought; code closed; no changes. Freeware: free; code closed; no changes. Shareware: free to '
     'try, then paid; closed; no changes. Open source: free or paid; code open; changes allowed under its licence.',
     'M', '18.5', 4),
    ('Explain the difference between free software and open source software. Why are most programs called FOSS?',
     'Free software stresses the user\'s four freedoms (free as in freedom, not price); open source stresses open code '
     'and better software made together. Most programs meet both, so they are called free and open source software.',
     'M', '18.5', 3),
    ('Explain Creative Commons licences: the four elements, the six licences, and CC0.',
     'Elements: BY credit, SA share alike, NC non-commercial, ND no changes. Licences: CC BY, CC BY-SA, CC BY-ND, CC '
     'BY-NC, CC BY-NC-SA, CC BY-NC-ND (most to least open). CC0 gives the work to the public domain.', 'M', '18.6', 4),
    ('Compare the GPL and the Apache licence. Which would a company prefer for a library inside its closed app, and '
     'why?',
     'Both allow use, change, sharing and sale. The GPL is copyleft: shared changed versions must stay under the GPL '
     'with source code. Apache is permissive: changed versions may be closed if the licence and notices are kept and '
     'changes marked; contributors also grant their patents. A company with a closed app prefers Apache.', 'H', '18.6', 4),
    ('Explain what can go wrong if each of these leaks: (i) a face scan, (ii) a card number with its OTP, (iii) a photo '
     'of an identity card.',
     '(i) It can be used to pretend to be you, and unlike a password it cannot be changed. (ii) Money can be taken from '
     'your account. (iii) Accounts or SIM cards can be opened in your name. All three are sensitive data, which is why '
     'they need the most care.', 'E', '18.1', 3),
]


def long_answer():
    body = ''
    for k, (q, a, d, s, m) in enumerate(LONG, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(LONG) == 8)
    return page('06-long-answer.md', 'Long-answer questions', 'Three or four marks each, as shown.', body, len(LONG))


# ============================================================== 07 case studies (12)
CASES = [
    ('Match each word with its meaning: (A) plagiarism, (B) copyright infringement, (C) software piracy, (D) trademark '
     'infringement. (1) Installing a bought program on five computers with one licence. (2) Copying a website\'s text '
     'into your report as if you wrote it. (3) Selling bags with a brand\'s logo that you have no right to. (4) Putting a '
     'singer\'s song in your video without permission. (Based on NCERT\'s exercise, in our words.)',
     'A–2, B–4, C–1, D–3.', 'E', '18.4'),
    ('Read the two cases. (i) Neel sells caps with a logo almost like a famous shoe brand\'s. (ii) Rhea hands in her '
     'cousin\'s old project report as her own. (a) Identify the IPR violation in each case. (b) Explain why each act is a '
     'violation.',
     '(a) (i) Trademark infringement; (ii) plagiarism. (b) Neel uses a mark confusingly like the brand\'s, so buyers may '
     'think the caps are the brand\'s. Rhea presents another\'s work as her own, without credit, even if her cousin '
     'agreed.', 'M', '18.4'),
    ('A small bakery names itself with a name one letter different from a famous bakery chain, and copies its colours. '
     '(i) Which right is broken? (ii) Why does the law forbid this?',
     '(i) Trademark (a deceptively similar mark). (ii) Buyers may think they are buying from the chain; the chain\'s '
     'name and trust are taken.', 'E', '18.3'),
    ('Rohit\'s uncle invents a new kind of solar lamp. (i) Which right can protect it? (ii) What must he do, and for '
     'how long will it be protected?',
     '(i) A patent. (ii) Apply for it and describe how the lamp works; protected for 20 years from filing, then free for '
     'all.', 'M', '18.3'),
    ('A school club writes a program to manage its library. It wants other schools to use and improve it, but every '
     'improved version must stay open. (i) Which licence should it choose? (ii) Why?',
     '(i) The GNU GPL. (ii) It is copyleft: shared changed versions must stay under the GPL, with source code.', 'M', '18.6'),
    ('A company wants to use a library in its paid, closed app. One library is under the GPL, one under Apache. (i) '
     'Which can it use while keeping its app closed? (ii) What must it do?',
     '(i) The Apache library. (ii) Give the licence, keep the notices and mark the files it changed.', 'H', '18.6'),
    ('Neeta takes great photos and wants them used widely, even in magazines, as long as her name is given. (i) Which CC '
     'licence fits? (ii) What if she wants no use for money?',
     '(i) CC BY. (ii) CC BY-NC.', 'M', '18.6'),
    ('A shopkeeper sells copied discs of new films and of a paid office suite. (i) Name the violations. (ii) Why should '
     'buyers avoid such copies?',
     '(i) Copyright infringement, and software piracy for the office suite. (ii) They are illegal, harm the makers, and '
     'pirated software often carries malware and gets no updates.', 'E', '18.4'),
    ('Aman finds a free photo editor whose code is closed, and a free one whose code is open. (i) Name each kind. '
     '(ii) Which may he change and share?',
     '(i) Freeware; open source software. (ii) The open-source one, under its licence.', 'E', '18.5'),
    ('A teacher asks: "Is Python free because you do not pay for it?" How would you correct the question?',
     'Python costs nothing, but it is free in a stronger sense: its source code is open, and anyone may use, study, '
     'change and share it. It is free and open source software; the price is not what makes it so.', 'M', '18.5'),
    ('Kiran writes an essay using ideas from three websites, in his own words, and lists the three at the end. His '
     'friend says it is plagiarism. Who is right?',
     'Kiran: he credited every source. Plagiarism is presenting another\'s work or ideas as one\'s own without credit.',
     'M', '18.4'),
    ('A hospital stores its patients\' reports on a computer. (i) Why is this data sensitive? (ii) Name one way to '
     'protect it (Chapter 19 explains more).',
     '(i) Health data can cause harm or embarrassment if it leaks. (ii) A password with a check of who is logging in, or '
     'scrambling (encrypting) the data.', 'E', '18.1'),
]


def case_study():
    body = ''
    for k, (q, a, d, s) in enumerate(CASES, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [3]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(CASES) == 12)
    return page('07-case-study.md', 'Case studies', 'Three marks each.', body, len(CASES))


# ============================================================== 08 which right protects it? (20)
RIGHTS = [
    ('A new design of a folding chair mechanism', 'Patent'), ('The lyrics of a song', 'Copyright'),
    ('A shoe brand\'s logo', 'Trademark'), ('The source code of a game', 'Copyright'),
    ('A new process for cleaning water', 'Patent'), ('A restaurant\'s name on its sign', 'Trademark'),
    ('A painting', 'Copyright'), ('A medicine made in a new way', 'Patent'), ('A bank\'s slogan', 'Trademark'),
    ('A photo in a magazine', 'Copyright'), ('A machine that sorts parcels', 'Patent'),
    ('The colours and name on a soap\'s wrapper', 'Trademark'), ('A short film', 'Copyright'),
    ('A new kind of battery', 'Patent'), ('A sports club\'s badge', 'Trademark'), ('A blog post', 'Copyright'),
    ('A new tool for planting seeds', 'Patent'), ('A clothing label\'s brand name', 'Trademark'),
    ('A map drawn for a book', 'Copyright'), ('A self-cleaning glass, newly invented', 'Patent')]


def which_right():
    ok(len(RIGHTS) == 20 and {r for _, r in RIGHTS} == {'Patent', 'Copyright', 'Trademark'})
    why = {'Patent': 'an invention', 'Copyright': 'a creative work', 'Trademark': 'it tells whose goods or services they are'}
    body = '*Copyright, patent or trademark? Answer, then read why.*\n\n'
    for k, (t, r) in enumerate(RIGHTS, 1):
        body += f'**Q{k}.** {t}{tag("E", "18.2–18.3")}\n\n**Answer.** {r}. *Why:* {why[r]}.\n\n'
    return page('08-which-right.md', 'Which right protects it?', 'One mark each.', body, len(RIGHTS))


# ============================================================== 09 name the violation (15)
VIOL = [
    ('A student copies a classmate\'s answers to a homework sheet and hands them in.', 'Plagiarism', 'Another\'s work as his own.'),
    ('A website posts a new film the day it is released, free.', 'Copyright infringement', 'Distributing the film without permission.'),
    ('Watches with a famous maker\'s name are sold at a fraction of the price.', 'Trademark infringement', 'The maker\'s mark on fake goods.'),
    ('An office runs one copy of a paid program on twenty computers.', 'Software piracy', 'Twenty copies, one licence.'),
    ('A video posted online uses a CC BY-ND clip, edited and shortened.', 'Copyright infringement', 'ND forbids changes.'),
    ('A speaker uses a famous scientist\'s words in a speech, saying they are his own.', 'Plagiarism', 'Passing off another\'s words.'),
    ('A shop sells phone covers with a well-known cartoon character printed on them, without permission.', 'Copyright infringement', 'The drawing is a copyrighted work.'),
    ('A cola sold in bottles shaped and labelled like a famous brand\'s.', 'Trademark infringement', 'The shape and label are the brand\'s marks.'),
    ('A "free download" site offers a paid antivirus with its licence check removed.', 'Software piracy', 'Paid software without a licence.'),
    ('A blogger copies a news article in full onto his blog, with a link to the newspaper.', 'Copyright infringement', 'A link is credit, not permission.'),
    ('A student submits a project made by a paid helper as her own.', 'Plagiarism', 'The work is not hers.'),
    ('A shop\'s board shows a famous sports brand\'s logo though it sells no such goods.', 'Trademark infringement', 'Using the mark misleads buyers.'),
    ('Discs of a paid video game are copied and sold in a market.', 'Software piracy', 'Copies of software sold without licences.'),
    ('A company closes and sells a changed GPL program without its source code.', 'Copyright infringement', 'Outside the GPL\'s permission.'),
    ('A report presents another student\'s survey results as the writer\'s own findings.', 'Plagiarism', 'Another\'s work as one\'s own.'),
]


def name_violation():
    ok(len(VIOL) == 15)
    body = '*Plagiarism, copyright infringement, trademark infringement or software piracy?*\n\n'
    for k, (t, a, why) in enumerate(VIOL, 1):
        body += f'**Q{k}.** {t}{tag("M", "18.4")}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    return page('09-name-the-violation.md', 'Name the violation', 'One mark each.', body, len(VIOL))


# ============================================================== 10 which licence? (10)
LIC = [
    ('A program whose every shared, changed version must stay open.', 'The GNU GPL', 'Copyleft.'),
    ('A library that companies may put inside their closed apps.', 'The Apache licence', 'Permissive.'),
    ('A photo anyone may use for anything, with credit.', 'CC BY', 'The most open CC licence.'),
    ('A song others may remix, but their remix must use the same licence.', 'CC BY-SA', 'ShareAlike.'),
    ('A poster that may be shared only as it is, never changed.', 'CC BY-ND', 'NoDerivatives.'),
    ('Notes others may use and change, but not to earn money.', 'CC BY-NC', 'NonCommercial.'),
    ('A drawing others may change, not for money, sharing their version alike.', 'CC BY-NC-SA', 'NonCommercial and ShareAlike.'),
    ('A video that may only be shared, unchanged and not for money.', 'CC BY-NC-ND', 'The least open of the six.'),
    ('A picture whose creator gives up every right, even credit.', 'CC0', 'The public domain.'),
    ('A program a company sells but whose code it keeps secret.', 'A proprietary licence', 'Not open source.'),
]


def which_licence():
    ok(len(LIC) == 10 and len({a for _, a, _ in LIC}) == 10)
    body = '*Which licence fits each wish? (The See-it page "Which licence?" asks the same, one question at a time.)*\n\n'
    for k, (t, a, why) in enumerate(LIC, 1):
        body += f'**Q{k}.** {t}{tag("M", "18.6")}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    return page('10-which-licence.md', 'Which licence?', 'One mark each.', body, len(LIC))


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-which-right.md', 'Which right protects it?'),
            ('09-name-the-violation.md', 'Name the violation'), ('10-which-licence.md', 'Which licence?')]
    t = (f'# Chapter 18: Intellectual Property and Open Source: questions\n\n*Chapter 18 · Questions (online). '
         f'{sum(counts)} questions with answers, by type. None repeats a question printed in the book. One is based on '
         'NCERT\'s exercise, rewritten in our own words.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n\n'
         'Also: the [Name the violation](../see-it-name-the-violation.md), [Build a Creative Commons licence]'
         '(../see-it-build-a-cc-licence.md) and [Which licence?](../see-it-which-licence.md) pages.\n')
    page_check('questions/index.md', t)
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              which_right(), name_violation(), which_licence()]
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
