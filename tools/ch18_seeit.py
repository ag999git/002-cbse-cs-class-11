"""Chapter 18 "See it" pages (7 Dec 2026; online plan ch18-online-plan-v4-1.md, O8, O11, O12; O-B approved).
  see-it-name-the-violation.md     Name the violation: 30 cases (6 of each answer), each with its reason
  see-it-build-a-cc-licence.md     Build a Creative Commons licence: all 16 combinations of BY, SA, NC, ND, and CC0;
                                   the six real licences named as on creativecommons.org (facts file), the rest explained
  see-it-which-licence.md          Which licence?: a tree of questions; every path ends in a licence of the chapter
The logic is in book/assets/javascripts/ch18-licences.js; the page test is tools/ch18_page_test.js (run at the end).
Run from the repository root:  python tools/ch18_seeit.py"""
import itertools
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_common import ROOT, checks, head, in_source, ok, write  # noqa: E402


def script_block(prefix, data, call, controls):
    return (f'<div class="ch12-lab" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':'),
                                                                               ensure_ascii=False) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch18Licences.{call}JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n'
            '</script>\n\n')


# ============================================================== Name the violation
P, C, T, S, N = ('Plagiarism', 'Copyright infringement', 'Trademark infringement', 'Software piracy', 'Nothing wrong')
CASES = [  # text, answer, why
    ('Ravi rewrites a paragraph from a website in his own words for his project and does not name the website.', P,
     'The ideas are someone else\'s, presented as his. Naming the website would have been enough here.'),
    ('Dev puts a downloaded film song as background music in his video and writes the singer\'s name in the description.', C,
     'The credit avoids plagiarism, but he had no permission to use the song.'),
    ('A shop sells shoes made in a small workshop with a famous sports brand\'s logo stitched on them.', T,
     'The logo is the brand\'s registered mark; using it on fake goods is trademark infringement.'),
    ('Meera installs a paid photo-editing program on ten computers of her coaching centre with a licence for one.', S,
     'A licence for one computer does not allow nine more copies.'),
    ('Arun uses a CC BY photo in his poster and writes the photographer\'s name and the licence under it.', N,
     'CC BY allows any use, with credit, and he gave the credit.'),
    ('Tara hands in her elder brother\'s old project report as her own; he does not mind.', P,
     'His permission does not make it her work: presenting it as hers is plagiarism.'),
    ('A magazine\'s cartoons are printed on T-shirts and sold, with the cartoonist\'s name on the back.', C,
     'Credit is not permission: selling copies of the cartoons needs the owner\'s licence.'),
    ('A café opens with a logo almost the same as a famous café chain\'s, and a name one letter different.', T,
     'A deceptively similar mark is not allowed: customers may think it is the chain\'s café.'),
    ('Kabir downloads a game whose licence check has been removed, so that it runs without paying.', S,
     'Using paid software without a licence is piracy; such copies often carry malware too.'),
    ('A student quotes two lines of a novel in quotation marks in her book review, with the author and title.', N,
     'Quoting a little, marked and credited, for a review is fair dealing under the Copyright Act (section 52).'),
    ('In a debate, Kunal presents a published article\'s main argument as his own idea.', P,
     'Even without copying the words, he passed off someone else\'s idea as his.'),
    ('Someone scans a new textbook and puts it on a website for anyone to download free.', C,
     'Copying and distributing the book needs the owner\'s permission, free or not.'),
    ('Phone chargers are sold in boxes copying a well-known brand\'s colours and name.', T,
     'The name and the look of the packet are the brand\'s marks; buyers are misled.'),
    ('A paid program\'s licence key is shared in a class group so that everyone can use it.', S,
     'Each user needs a licence; sharing one key spreads unlicensed copies.'),
    ('Riya and Kabir write their own programs for the same task, without seeing each other\'s code.', N,
     'Copyright protects code, not the idea of the task: both programs are allowed.'),
    ('Neha copies her friend\'s program, with the friend\'s permission, and submits it as her own work.', P,
     'Permission to copy does not make it her own: submitting it as hers is plagiarism.'),
    ('A shop owner uses a CC BY-NC photo on a poster selling cakes.', C,
     'NC allows only non-commercial use; outside the licence the use is not permitted.'),
    ('A website selling bags uses a famous fashion house\'s name as the name of its shop.', T,
     'Using a registered name for the same kind of goods without permission is trademark infringement.'),
    ('Copied discs of a paid design program are sold at a market stall.', S,
     'Making and selling copies of software without a licence is piracy.'),
    ('A school makes its project in Python and LibreOffice and shares it with other schools.', N,
     'Both are open source: anyone may use and share them.'),
    ('Sam prints a poem whose copyright ended long ago in his magazine, and signs it as his own.', P,
     'The poem is free to use, but not to claim: the poet must be named.'),
    ('Anil changes a GPL program and sells it as a closed app without its source code.', C,
     'The GPL allows changes and sale only if the changed version stays under the GPL with its source code; outside the licence it is infringement.'),
    ('Tea in ordinary packets is labelled with a famous tea company\'s name and sold as theirs.', T,
     'The company\'s name is its mark; using it on others\' tea misleads buyers.'),
    ('A cyber café runs unlicensed copies of a paid office suite on its computers.', S,
     'Running copies without licences is piracy, even if the café charges only for time.'),
    ('A company puts an Apache-licensed library in its closed app, keeps the licence and notices, and marks its changes.', N,
     'Apache is permissive: closed use is allowed when its conditions are met.'),
    ('Priya presents the survey her group did as her own work in her report.', P,
     'The work was the group\'s: she must name it.'),
    ('A novel is translated into Hindi and published without the author\'s permission, with the author\'s name on the cover.', C,
     'Translating is adapting, which needs the owner\'s permission; credit is not enough.'),
    ('Car seat covers are sold with a car maker\'s badge so that they look like the maker\'s own.', T,
     'The badge is the maker\'s registered mark.'),
    ('An antivirus that must be bought is copied from a friend\'s pen drive.', S,
     'Each copy needs a licence; copying a friend\'s is piracy.'),
    ('A shop prints a CC0 photo on calendars it sells.', N,
     'Under CC0 the owner gave up all rights: anyone may use the photo, even to sell.'),
]


def violation_page():
    ok(len(CASES) == 30 and len({c[0] for c in CASES}) == 30)
    for a in (P, C, T, S, N):
        ok(sum(1 for c in CASES if c[1] == a) == 6, f'six of {a}')
    for i in range(len(CASES) - 1):
        ok(CASES[i][1] != CASES[i + 1][1], 'no two answers in a row the same')
    data = {'choices': [P, C, T, S, N], 'items': [{'text': t, 'answer': a, 'why': w} for t, a, w in CASES]}
    md = head('See it: Name the violation', 'See it, section 18.4',
              'Thirty short cases: plagiarism, copyright infringement, trademark infringement, software piracy, or '
              'nothing wrong? Choose, then read why')
    md += ('**How to decide.** Ask three questions: *Did they present it as their own?* (plagiarism) *Did they have '
           'the owner\'s permission, or a licence that covers this use?* (copyright, or piracy for software) *Did they '
           'use another\'s brand name or logo?* (trademark). Figure 18.2 of the book shows the first two together.\n\n')
    controls = ('<p id="nv18-count" class="ch12-note"></p><div id="nv18-item"></div><p id="nv18-choices"></p>\n'
                '<p><button id="nv18-next" class="md-button md-button--primary">Next</button> <button id="nv18-again" class="md-button">Start again</button></p>')
    md += script_block('nv18', data, "quizPage('nv18', ", controls)
    md += ('**The rules in full** are in section 18.4 of the book, with Table 18.3; the cases about licences are '
           'explained in 18.6.\n\n')
    write('see-it-name-the-violation.md', md)


# ============================================================== Build a CC licence
ELEMS = ['BY', 'SA', 'NC', 'ND']
WORDS = {'BY': 'credit the creator', 'SA': 'share your adaptation under the same terms',
         'NC': 'use it only for non-commercial purposes', 'ND': 'share it only as it is: no adaptations'}
SIX = ['CC BY', 'CC BY-SA', 'CC BY-ND', 'CC BY-NC', 'CC BY-NC-SA', 'CC BY-NC-ND']


def cc_result(combo):
    s = set(combo)
    if 'BY' not in s:
        return {'title': 'Not a Creative Commons licence', 'text': 'Every Creative Commons licence includes **BY**: the '
                'creator is always credited. To give up every right, even credit, a creator uses **CC0** (tick the '
                'last box).'}
    if 'SA' in s and 'ND' in s:
        return {'title': 'Not possible: SA with ND', 'text': '**SA** asks you to share your *changed* version under '
                'the same terms; **ND** forbids changes. A licence cannot ask both, so this combination does not '
                'exist.'}
    name = 'CC ' + '-'.join(e for e in ['BY', 'NC', 'SA', 'ND'] if e in s)
    ok(name in SIX, name)
    can = ['Copy and share it: **yes**', 'Credit the creator: **always**',
           'Use it to earn money: ' + ('**no** (NC)' if 'NC' in s else '**yes**'),
           'Change it (adapt it): ' + ('**no** (ND)' if 'ND' in s else '**yes**'),
           'Share your changed version: ' + ('**not allowed** (ND)' if 'ND' in s else
                                            '**only under the same licence** (SA)' if 'SA' in s else '**on any terms**')]
    return {'title': name, 'text': 'You must: ' + '; '.join(WORDS[e] for e in ['BY', 'NC', 'SA', 'ND'] if e in s) + '.',
            'can': can}


def cc_page():
    results = {}
    for r in range(0, 5):
        for combo in itertools.combinations(ELEMS, r):
            results[','.join(combo)] = cc_result(combo)
    results['CC0'] = {'title': 'CC0: no rights reserved', 'text': 'The creator gives the work to the **public domain**, '
                      'giving up all rights as far as the law allows: anyone may copy, change and use it, even for '
                      'money, without asking and without giving credit.'}
    ok(len(results) == 17)
    names = sorted({v['title'] for v in results.values() if v['title'].startswith('CC BY')})
    ok(names == sorted(SIX), names)
    for six in SIX:
        in_source('facts', six)
    for e, t in (('BY', 'Credit must be given to you, the creator.'), ('SA', 'Adaptations must be shared under the same terms.'),
                 ('NC', 'Only noncommercial use of your work is permitted.'), ('ND', 'No derivatives or adaptations of your work are permitted.')):
        in_source('facts', t)
    in_source('facts', 'You can copy, modify, distribute and perform the work, even for commercial purposes, all without asking permission.')
    data = {'results': results}
    md = head('See it: Build a Creative Commons licence', 'See it, section 18.6',
              'Tick the conditions you want for your work; the page names the licence and says what others may do. '
              'It also explains the combinations that do not exist')
    md += ('**The four elements** (Table 18.5 of the book): **BY** credit the creator; **SA** share adaptations under the '
           'same terms; **NC** non-commercial use only; **ND** no adaptations. They make six licences, from **CC BY** '
           '(the most open) to **CC BY-NC-ND**.\n\n')
    controls = ('<p><label><input type="checkbox" id="cc18-BY"> BY (credit)</label> &nbsp; '
                '<label><input type="checkbox" id="cc18-SA"> SA (share alike)</label> &nbsp; '
                '<label><input type="checkbox" id="cc18-NC"> NC (non-commercial)</label> &nbsp; '
                '<label><input type="checkbox" id="cc18-ND"> ND (no changes)</label></p>\n'
                '<p><label><input type="checkbox" id="cc18-zero"> Give up all rights (CC0)</label></p>\n'
                '<p><button id="cc18-again" class="md-button">Start again</button></p>')
    md += script_block('cc18', data, 'ccPage(', controls)
    md += ('**Try these:** tick only BY (the most open licence); add NC (no use for money); add ND as well; then try SA '
           'with ND together, and untick BY.\n\n')
    write('see-it-build-a-cc-licence.md', md)
    return results


# ============================================================== Which licence?
NODES = {
    'kind': {'q': 'What have you made?', 'options': [{'label': 'A program', 'next': 'prog-open'},
                                                     {'label': 'A picture, text, music or a video', 'next': 'cc-keep'}]},
    'prog-open': {'q': 'If someone changes your program and shares it, must their version stay open, with its source code?',
                  'options': [{'label': 'Yes, always', 'next': 'GPL'},
                              {'label': 'No: they may even put it in a closed product', 'next': 'Apache'}]},
    'cc-keep': {'q': 'Do you want to keep any right at all, even to be credited?',
                'options': [{'label': 'Yes', 'next': 'cc-money'}, {'label': 'No, I give it to everyone', 'next': 'CC0'}]},
    'cc-money': {'q': 'May others use it to earn money (on a product, in an advertisement)?',
                 'options': [{'label': 'Yes', 'next': 'cc-change'}, {'label': 'No', 'next': 'cc-change-nc'}]},
    'cc-change': {'q': 'May others change it (crop, translate, remix)?',
                  'options': [{'label': 'Yes, on any terms', 'next': 'CC BY'},
                              {'label': 'Yes, but their version must use my licence', 'next': 'CC BY-SA'},
                              {'label': 'No changes', 'next': 'CC BY-ND'}]},
    'cc-change-nc': {'q': 'May others change it (crop, translate, remix)?',
                     'options': [{'label': 'Yes, on any non-commercial terms', 'next': 'CC BY-NC'},
                                 {'label': 'Yes, but their version must use my licence', 'next': 'CC BY-NC-SA'},
                                 {'label': 'No changes', 'next': 'CC BY-NC-ND'}]},
}
WHY = {'GPL': 'The **GNU GPL** is copyleft: every shared changed version must stay under the GPL, with its source code.',
       'Apache': 'The **Apache licence** is permissive: others may use and change your program even in closed products, '
                 'if they keep the licence and notices and mark their changes; contributors also grant their patents.',
       'CC0': '**CC0** gives your work to the public domain: anyone may use it for anything, without asking.'}


def tree_page(cc):
    results = {}
    for n in NODES.values():
        for o in n['options']:
            t = o['next']
            if t in NODES:
                continue
            if t in WHY:
                results[t] = {'name': t if t != 'Apache' else 'The Apache licence', 'why': WHY[t]}
            else:
                key = ','.join(e for e in ELEMS if e in t.replace('CC ', '').split('-'))
                ok(cc[key]['title'] == t, (t, key))
                results[t] = {'name': t, 'why': cc[key]['text'] + ' ' + ' '.join(cc[key]['can'][2:])}
    ok(set(results) == set(SIX) | {'GPL', 'Apache', 'CC0'}, results.keys())
    paths = []

    def walk(node, path):
        for o in NODES[node]['options']:
            (walk(o['next'], path + [o['label']]) if o['next'] in NODES else paths.append((path + [o['label']], o['next'])))
    walk('kind', [])
    ok(len(paths) == 9 and len({p[1] for p in paths}) == 9)
    data = {'start': 'kind', 'nodes': NODES, 'results': results}
    md = head('See it: Which licence?', 'See it, section 18.6',
              'Answer a few questions about your own work, a program or a picture, and the page suggests a licence '
              'from the chapter, with the reason')
    controls = ('<p id="wl18-options"></p>\n<p><button id="wl18-back" class="md-button">Back</button> '
                '<button id="wl18-again" class="md-button">Start again</button></p>')
    md += script_block('wl18', data, 'treePage(', controls)
    md += ('**Nine answers in all:** the GPL or Apache for a program; one of the six Creative Commons licences, or '
           'CC0, for a picture, text, music or a video. Section 18.6 of the book explains each.\n\n')
    write('see-it-which-licence.md', md)


violation_page()
cc = cc_page()
tree_page(cc)
r = subprocess.run(['node', 'tools/ch18_page_test.js'], cwd=ROOT, capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-400:])
ok(r.returncode == 0 and 'bad 0' in r.stdout, 'page test failed')
print('see-it:', checks[0], 'checks, 0 wrong')
