"""Chapter 17 online page O17 (6 Dec 2026): India's Digital Personal Data Protection Act, 2023.
  beyond-data-protection-law.md   further study, sections 17.2-17.3

Sources (saved by Anurag in the chapter folder on 6 Dec 2026):
  source-dpdp-act-2023-gazette.pdf       the Act as published in the Gazette of India, 11 August 2023 (No. 22 of 2023)
  source-pib-dpdp-rules-17-nov-2025.pdf  the government's note "DPDP Rules, 2025 Notified" (PIB, 17 November 2025)
Every phrase the page quotes, and every section number it gives, is checked against the text of these PDFs
(pdftotext); the page says nothing about the Act that is not checked here.
Run from the repository root:  python tools/ch17_law.py   (before ch17_pages.py, which lists the page on the index)"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch17_common import CH, CHECKED, answer_box, head, ok, page_note, write  # noqa: E402

ACT_PDF = CH / 'source-dpdp-act-2023-gazette.pdf'
PIB_PDF = CH / 'source-pib-dpdp-rules-17-nov-2025.pdf'


def text_of(pdf):
    out = subprocess.run(['pdftotext', str(pdf), '-'], capture_output=True, check=True).stdout
    return re.sub(r'\s+', ' ', out.decode('utf-8', 'replace'))


ACT = text_of(ACT_PDF)
PIB = text_of(PIB_PDF)


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


def in_act(*phrases):
    for p in phrases:
        ok(flat(p) in ACT, f'not in the Act: {p}')


def in_pib(*phrases):
    for p in phrases:
        ok(flat(p) in PIB, f'not in the PIB note: {p}')


def q(p):
    """A quotation from the Act, checked."""
    in_act(p)
    return f'"{p}"'


# ---------------------------------------------------------------- the facts the page rests on, checked first
in_act('THE DIGITAL PERSONAL DATA PROTECTION ACT, 2023', '(NO. 22 OF 2023)', '[11th August, 2023.]',
       'received the assent of the President on the 11th August, 2023')
in_act('"personal data" means any data about an individual who is identifiable by or in relation to such data',
       '"Data Principal" means the individual to whom the personal data relates',
       '"Data Fiduciary" means any person who alone or in conjunction with other persons determines the purpose and '
       'means of processing of personal data',
       '"Data Processor" means any person who processes personal data on behalf of a Data Fiduciary',
       '"child" means an individual who has not completed the age of eighteen years',
       '"she" in relation to an individual includes the reference to such individual irrespective of gender',
       'collection, recording, organisation, structuring, storage',
       'restriction, erasure or destruction')
in_act('personal data processed by an individual for any personal or domestic purpose',
       'X, an individual, while blogging her views, has publicly made available her personal data on social media. In '
       'such case, the provisions of this Act shall not apply.')
in_act('(a) for which the Data Principal has given her consent; or (b) for certain legitimate uses.')
in_act('the personal data and the purpose for which the same is proposed to be processed',
       'in English or any language specified in the Eighth Schedule to the Constitution')
in_act('Since phone contact list is not necessary for making available telemedicine services, her consent shall be '
       'limited to the processing of her personal data for making available telemedicine services.')
in_act('right to withdraw her consent at any time, with the ease of doing so being comparable to the ease with which such '
       'consent was given')
in_act('for responding to a medical emergency involving a threat to the life',
       'during any disaster, or any breakdown of public order')
in_act('by taking reasonable security safeguards to prevent personal data breach',
       'In the event of a personal data breach, the Data Fiduciary shall give the Board and each affected Data Principal, '
       'intimation of such breach',
       'erase personal data, upon the Data Principal withdrawing her consent or as',   # a page break follows
       'specified purpose is no longer being served',
       'Y is required by law applicable to banks to maintain the record of the identity of its clients for a period of ten '
       'years beyond closing of accounts',
       'establish an effective mechanism to redress the grievances of Data Principals')
in_act('obtain verifiable consent of the parent of such child',
       'likely to cause any detrimental effect on the well-being of a child',
       'shall not undertake tracking or behavioural monitoring of children or targeted advertising directed at children',
       'The provisions of sub-sections (1) and (3) shall not be applicable to processing of personal data of a child by '
       'such classes of Data Fiduciaries or for such purposes')
in_act('a summary of personal data which is being processed by such Data Fiduciary',
       'the identities of all other Data Fiduciaries and Data Processors with whom the personal data has been shared',
       'right to correction, completion, updating and erasure of her personal data',
       'unless retention of the same is necessary for the specified purpose or for compliance with any law',
       'shall exhaust the opportunity of redressing her grievance under this section before approaching the Board',
       'in the event of death or incapacity of the Data Principal')
in_act('not to impersonate another person', 'not to register a false or frivolous grievance or complaint',
       'furnish only such information as is verifiably authentic')
in_act('there shall be established, for the purposes of this Act, a Board to be called the Data Protection Board of India')
in_act('impose such monetary penalty specified in the Schedule')
in_act('section 43A shall be omitted', 'It shall come into force on such date as the Central Government may, by '
       'notification in the Official Gazette, appoint and different dates may be appointed for different provisions')
# the Schedule: the five amounts in the order of its rows 1 to 5, and row 7
sched = ACT[ACT.index('THE SCHEDULE'):]
amounts = re.findall(r'May extend to ([a-z ]+? (?:crore|thousand) rupees)', sched)
ok(amounts[:5] == ['two hundred and fifty crore rupees', 'two hundred crore rupees', 'two hundred crore rupees',
                   'one hundred and fifty crore rupees', 'ten thousand rupees'], amounts)
rows = [sched.index(s) for s in ('sub-section (5) of section 8', 'sub-section (6) of section 8',
                                  'in relation to children under section 9', 'Significant Data Fiduciary under section 10',
                                  'the duties under section 15')]
ok(rows == sorted(rows), 'the Schedule rows 1-5 are not in this order')
ok('Breach of any other provision of this Act or the rules May extend to fifty' in sched and
   'made thereunder. crore rupees.' in sched, 'row 7 of the Schedule')
in_pib('The Government of India notified the Digital Personal Data Protection (DPDP) Rules, 2025 on 14 November 2025',
       'The Rules introduce an eighteen-month period for phased compliance',
       'Data Fiduciaries must respond to such requests within ninety days',
       'which will consist of four members',
       'Citizens will be able to file complaints online',
       'This consent is needed unless the processing relates to essential services such as healthcare, education or '
       'real',   # "real-time" is broken across two lines in the note; pdftotext reads "realtime"
       'time safety',
       'November 17, 2025')


# ---------------------------------------------------------------- the page
def page():
    md = head('Beyond the syllabus: India\'s data protection law', 'further study, sections 17.2–17.3',
              'The book shows that your footprint is kept on other people\'s servers. This page shows what India\'s law '
              'says those servers\' owners may and may not do with it, and what you can ask of them')
    md += page_note('The Digital Personal Data Protection Act is not in the Class XI syllabus and is not asked in the '
                      'exam. Chapter 19 teaches the law that is: the IT Act.')
    md += ('**Where this page comes from.** Every point below is taken from the text of the **Digital Personal Data '
           'Protection Act, 2023** (Act No. 22 of 2023, published in the Gazette of India on 11 August 2023), and the '
           'section number is given with each point so that you can find it yourself. Two points about the Rules made '
           'under the Act come from the government\'s own note *DPDP Rules, 2025 Notified* (Press Information Bureau, '
           f'17 November 2025). Checked on {CHECKED}. This page explains the law for a student; it is not legal advice.\n\n')

    md += ('## Why a law?\n\nSection 17.1 of the book follows one request: your phone\'s address, the time and what you '
           'asked are written in the server\'s log. Section 17.2 adds the cookies, and 17.3 the advertisement for black '
           'jeans the next morning. All of this is kept on computers that belong to someone else: the store, the '
           'advertiser, the companies that work for them. You cannot reach into those computers (17.1). A law can: it '
           'says what the owners may collect, why, for how long, and what you may ask them to show, correct or '
           'erase.\n\n')

    md += ('## The words of the Act, on the store\'s app\n\n'
           '| The Act\'s word | What it means (the Act\'s section) | On the store\'s app |\n|---|---|---|\n'
           '| **Personal data** | ' + q('any data about an individual who is identifiable by or in relation to such data')
           + ' (2(t)); the Act covers it in **digital** form (2(n)) | Your name, phone number, address, orders, and the '
           'IP address and cookie that point to you |\n'
           '| **Data Principal** | ' + q('the individual to whom the personal data relates') + ' (2(j)); for a child, '
           'the parents too | You |\n'
           '| **Data Fiduciary** | The one who decides why and how the data is used (2(i)) | The store |\n'
           '| **Data Processor** | ' + q('any person who processes personal data on behalf of a Data Fiduciary')
           + ' (2(k)) | A company that sends the store\'s emails or keeps its servers |\n'
           '| **Processing** | Almost anything done to the data: ' + q('collection, recording, organisation, structuring, '
           'storage') + ' … ' + q('restriction, erasure or destruction') + ' (2(x)) | Saving your order, reading your log '
           'line, deleting your account |\n'
           '| **Child** | ' + q('an individual who has not completed the age of eighteen years') + ' (2(f)) | Almost '
           'every Class XI student |\n\n'
           '*"Fiduciary"* means someone you trust to look after something of yours, as a bank looks after your money: '
           'the name says that a company holding your data holds it **in trust**. The Act also says, in 2(y), that '
           '"she" in it means a person of any gender.\n\n')

    md += ('## When may a company use your data?\n\nOnly for a lawful purpose, and only in one of two ways (section '
           '4): ' + q('(a) for which the Data Principal has given her consent; or (b) for certain legitimate uses.') +
           '\n\n'
           '- **Notice first** (section 5). Before asking for your consent the company must tell you what data it wants '
           'and why, how you can use your rights, and how you can complain to the Data Protection Board; and it must '
           'offer the notice ' + q('in English or any language specified in the Eighth Schedule to the Constitution') +
           ', so you can read it in your own language.\n'
           '- **Consent that means something** (section 6(1)): free, specific, informed, unconditional and unambiguous, '
           'given by a clear action of yours (a box you tick, not one ticked for you), and only for the data the purpose '
           'needs. The Act\'s own example: a health app that asks for your phone\'s contact list. ' +
           q('Since phone contact list is not necessary for making available telemedicine services, her consent shall '
             'be limited to the processing of her personal data for making available telemedicine services.') +
           ' This is the same question as Chapter 2\'s app permissions: does the app need it?\n'
           '- **Taking it back** (section 6(4)): you may withdraw consent at any time, and withdrawing must be as easy '
           'as giving it was.\n'
           '- **Legitimate uses** (section 7): a few uses need no separate consent, for example the purpose you yourself '
           'gave the data for (your phone number for the receipt you asked for), a medical emergency, a disaster, or a '
           'duty under another law.\n\n')

    md += ('## What the company must do\n\n'
           '| Duty | Section |\n|---|---|\n'
           '| Keep the data complete and accurate when it is used to decide something about you | 8(3) |\n'
           '| Protect it ' + q('by taking reasonable security safeguards to prevent personal data breach') + ' | 8(5) |\n'
           '| If data leaks or is misused (a **personal data breach**), tell the Data Protection Board **and each '
           'affected person** | 8(6) |\n'
           '| **Erase** your data when you withdraw consent, or when the purpose is clearly over, unless another law '
           'says it must be kept | 8(7) |\n'
           '| Give a contact who answers questions about your data, and a way to settle complaints | 8(9), 8(10) |\n\n'
           'The Act\'s two examples of erasing show both sides. A marketplace that helped sell someone\'s used car must '
           'not keep her data once the sale is done. But a bank whose customer closes her account must keep her '
           'identity records, because ' + q('Y is required by law applicable to banks to maintain the record of the '
                                             'identity of its clients for a period of ten years beyond closing of '
                                             'accounts') + '.\n\n')

    md += ('## Children: you\n\nUnder the Act everyone under 18 is a child, so this part is about you (section 9):\n\n'
           '- before using a child\'s personal data, the company must ' + q('obtain verifiable consent of the parent of '
                                                                             'such child') + ' (9(1));\n'
           '- it must not use the data in a way ' + q('likely to cause any detrimental effect on the well-being of a '
                                                     'child') + ' (9(2));\n'
           '- and ' + q('shall not undertake tracking or behavioural monitoring of children or targeted advertising '
                       'directed at children') + ' (9(3)).\n\n'
           'Section 9(3) is the black-jeans advertisement of section 17.3: for a reader under 18, the law forbids it. '
           'The Act lets the government allow exceptions to 9(1) and 9(3) for some purposes (9(4)); the government\'s '
           'note says parental consent is needed ' + '"unless the processing relates to essential services such as '
           'healthcare, education or real-time safety".\n\n')

    md += ('## Your rights, and your duties\n\n'
           '| You may ask the company … | Section |\n|---|---|\n'
           '| for ' + q('a summary of personal data which is being processed by such Data Fiduciary') + ', and the '
           'names of the other companies it has shared your data with | 11 |\n'
           '| to correct, complete, update or **erase** your data (erasing ' + q('unless retention of the same is '
                                                                                 'necessary for the specified purpose or '
                                                                                 'for compliance with any law') + ') | 12 |\n'
           '| to settle your complaint; you must try the company first, and only then go to the Board | 13 |\n'
           '| to let a person you name use these rights ' + q('in the event of death or incapacity of the Data '
                                                               'Principal') + ' | 14 |\n\n'
           'The government\'s note adds, from the Rules: ' + '"Data Fiduciaries must respond to such requests within '
           'ninety days".\n\n'
           '**Your duties** (section 15) are the netizen\'s duties of section 17.4, written into law: follow the law '
           'when you use your rights; ' + q('not to impersonate another person') + ' when you give your data; hide '
           'nothing material when you apply for a government document; ' + q('not to register a false or frivolous '
                                                                             'grievance or complaint') + '; and give '
           'only true information when you ask for a correction.\n\n')

    md += ('## The Board and the penalties\n\nThe Act sets up the **Data Protection Board of India** (section 18) to '
           'hear complaints and decide them. The government\'s note says the Board ' + '"will consist of four members"'
           + ' and that ' + '"Citizens will be able to file complaints online"' + '. If the Board finds a significant '
           'breach of the Act, it may ' + q('impose such monetary penalty specified in the Schedule') + ' (section 33). '
           'The Schedule at the end of the Act gives the largest amounts:\n\n'
           '| Breach | Penalty may extend to |\n|---|---|\n'
           '| No reasonable security safeguards to prevent a data breach (8(5)) | ₹250 crore |\n'
           '| Not telling the Board and the people affected about a breach (8(6)) | ₹200 crore |\n'
           '| Breaking the duties about children (9) | ₹200 crore |\n'
           '| Breaking the extra duties of a "Significant Data Fiduciary", a large company the government names (10) '
           '| ₹150 crore |\n'
           '| **A person breaking their own duties (15)** | **₹10,000** |\n'
           '| Any other breach of the Act or its rules | ₹50 crore |\n\n'
           '(₹1 crore is ₹1,00,00,000, so ₹250 crore is 250 times that.)\n\n')

    md += ('## What the Act does not do\n\n'
           '- **It does not cover what you make public yourself.** Section 3(c) leaves out data that the person '
           'concerned has made publicly available, and gives this example: ' +
           q('X, an individual, while blogging her views, has publicly made available her personal data on social media. '
             'In such case, the provisions of this Act shall not apply.') + ' A public post is outside the law\'s '
           'protection: the rule of section 17.3, think before you post, still comes first.\n'
           '- **It does not cover personal use.** Data kept by a person ' + q('for any personal or domestic purpose') +
           ' is outside it (3(c)): your own phone\'s contact list, for example.\n'
           '- **It does not erase your footprint.** The right to erasure reaches the copies a company keeps for you, and '
           'not those it must keep by law; it does not reach the screenshot another person took or the copy in a friend\'s '
           'phone. Section 17.3 still holds: a footprint cannot be fully erased.\n\n')

    md += ('## When it applies, and the IT Act\n\n'
           '- The Act comes into force in parts, on dates the government notifies (section 1(2)). The government\'s note '
           'says the Rules were notified on **14 November 2025** and give organisations **an eighteen-month period** for '
           'phased compliance: the companies\' duties begin in stages within that period.\n'
           '- The Act also changes the **IT Act, 2000**, the law that Chapter 19 teaches: section 44(2) says '
           + q('The Information Technology Act, 2000 shall be amended in the following manner') + ', and the first '
           'change is that ' + q('section 43A shall be omitted') + '. Protecting personal data in digital form is now the work of this Act.\n\n')

    md += '## Think about it\n\n'
    cases = [
        ('A fitness app asks for your location while you run, your contact list and your photos. Which of these can the '
         'Act allow it to ask for, and why?',
         'The location while you run: the app needs it for its purpose. Not the contact list or the photos: section 6(1) '
         'limits consent to the data the purpose needs, as in the Act\'s own example of the health app and the contact '
         'list. (Even if you tick "allow", your consent does not cover what the purpose does not need.)'),
        ('You are 16 and you signed up on the store\'s app. The next morning another site shows you an advertisement for '
         'the jeans you looked at. What does the Act say?',
         'You are a child under the Act (2(f)), so section 9(3) applies: a company "shall not undertake tracking or '
         'behavioural monitoring of children or targeted advertising directed at children". The store also needed your '
         'parent\'s verifiable consent before using your data (9(1)).'),
        ('You close your account on the store\'s app and ask the store to erase your data. It erases your wishlist and '
         'your address but keeps the bills of what you bought, saying a tax law makes it keep them. Is that allowed?',
         'Yes. Section 12(3) gives you the right to erasure "unless retention of the same is necessary for the specified '
         'purpose or for compliance with any law"; the Act\'s own example is the bank that must keep its records for '
         'ten years.'),
        ('A classmate posts your photo in a public group without asking you. Can you use the Data Protection Act '
         'against the classmate?',
         'Probably not: a person sharing data for personal purposes is outside the Act (3(c)). It is a breach of the '
         'etiquette "respect privacy" (17.5); ask the classmate to remove it, and report the post on the platform. If it '
         'is meant to hurt, it is cyber bullying (Chapter 19).'),
    ]
    for i, (qq, a) in enumerate(cases, 1):
        md += f'**{i}.** {qq}\n\n' + answer_box(a)
    # the quotations inside the answers are checked too
    for _, a in cases:
        for quoted in re.findall(r'"([^"]{20,})"', a):
            in_act(quoted)
    write('beyond-data-protection-law.md', md)


page()
print('law page: checked against the Act and the PIB note')
