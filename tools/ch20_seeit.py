"""Chapter 20 "See it" pages (8 Dec 2026; online plan ch20-online-plan-v3-1.md, P9-P11; O-B approved).
  see-it-where-should-it-go.md            Where should it go? (the game the printed chapter promises): 30 old gadgets;
                                          the reader chooses reduce, reuse, repair, recycle, or a wrong way, and sees
                                          the right answer and why; each right way at least five times
  see-it-hear-the-page.md                 Hear the page: a passage read aloud by the visitor's own browser, each word
                                          lit as it is read; then an unlabelled and a labelled payment screen, as a
                                          screen-reader user hears them. Nothing is sent (the page test checks it)
  see-it-is-this-app-easy-for-everyone.md Is this app easy for everyone?: eight screens of the store's app (drawn by
                                          tools/ch20_pictures.py); who is blocked, and why
The logic is in book/assets/javascripts/ch20-society.js; the page test is tools/ch20_page_test.js (run at the end).
Run from the repository root:  python tools/ch20_seeit.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch20_common import IMG, ROOT, checks, head, ok, write  # noqa: E402


def script_block(prefix, data, call, controls):
    return (f'<div class="ch12-lab" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':'),
                                                                               ensure_ascii=False) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch20Society.{call}JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n'
            '</script>\n\n')


def quiz_controls(p):
    return (f'<p id="{p}-count" class="ch12-note"></p><div id="{p}-item"></div><p id="{p}-choices"></p>\n'
            f'<p><button id="{p}-next" class="md-button md-button--primary">Next</button> '
            f'<button id="{p}-again" class="md-button">Start again</button></p>')


def no_two_in_a_row(items):
    for a, b in zip(items, items[1:]):
        ok(a[1] != b[1], f'the same answer twice in a row: {a[0]!r}, {b[0]!r}')


# ============================================================== Where should it go?
RD, RU, RP, RC = 'Reduce', 'Reuse', 'Repair', 'Recycle at a registered recycler'
DB, SD, DR = 'The household dustbin', 'A scrap dealer who pays', 'Keep it in a drawer'
WRONG_WHY = {
    DB: 'The household dustbin is never right: in a landfill the toxic substances leach into soil and water.',
    SD: 'An unregistered dealer often breaks gadgets by hand and burns cables for the copper; only registered '
        'recyclers may process e-waste.',
    DR: 'A drawer only delays the decision: the gadget becomes harder to reuse, and a battery may swell.'}
GADGETS = [
    ('Your phone works well, but a new model has just come out.', RD,
     'Do not buy what you do not need: keep using the phone. Reduce comes first.'),
    ('An old phone that still works; your younger cousin needs one.', RU,
     'Back up, sign out, remove the cards and factory reset it, then give it: someone else uses it.'),
    ('A phone whose screen is cracked, but everything else works.', RP,
     'A new screen costs far less than a new phone and keeps this one in use for years.'),
    ('A battery from an old phone that has swollen.', RC,
     'A swollen battery is dangerous: keep it apart, never open or charge it, and hand it to a registered recycler '
     '(or the school\'s collection corner, where a teacher handles it).'),
    ('A laptop that works but is too slow for you; a nearby school needs computers.', RU,
     'Reset it and give it to the school: a working laptop used again saves far more than its recovered metals.'),
    ('A charger whose cable is cut, the third spare one at home.', RC,
     'It cannot be used again and you have spares: its copper and plastic go to a registered recycler.'),
    ('A laptop whose battery now lasts only twenty minutes.', RP,
     'Replace the battery: the rest of the laptop works. Recycle the old battery at a registered recycler.'),
    ('You want a second pen drive just to carry a few files to school.', RD,
     'Keep the files in online storage, or use the drive you have: one gadget fewer.'),
    ('A remote-control toy with a battery inside, broken beyond repair.', RC,
     'A toy with electronics is e-waste: it goes to a registered recycler, never the dustbin.'),
    ('A tablet that will not charge; only its charging port is loose.', RP,
     'A loose port is a small, cheap repair at a repair shop.'),
    ('A smartwatch that works; you were given a new one as a gift.', RU,
     'Sell it or give it to someone who will use it, after a factory reset.'),
    ('An empty printer cartridge that cannot be refilled.', RC,
     'It cannot be used again: a registered recycler (or the maker\'s take-back scheme) recovers its materials.'),
    ('A keyboard with one sticky key.', RP, 'Clean or repair the key: the keyboard works.'),
    ('Everyone in class is buying the new earbuds; yours work fine.', RD,
     'Keep using yours: buying only what you need is the best way to make less e-waste.'),
    ('A burnt-out fluorescent tube lamp.', RC,
     'It contains mercury: do not break it; a registered recycler or a collection point takes it.'),
    ('A mouse that works; the office is replacing every mouse with a new model.', RU,
     'Working mice can be given to a school or a staff member: reuse before recycling.'),
    ('A tangle of old cables that nobody has used for years.', RC,
     'They will not be used again: a registered recycler recovers the copper safely, without burning.'),
    ('A speaker that has gone silent because a wire inside came loose.', RP,
     'Re-joining a wire is a small repair.'),
    ('A camera that works, but nobody at home has used it for two years.', RU,
     'Sell or give it while it still works: in a drawer it only loses value.'),
    ('A laptop whose main board is dead after water damage; repair would cost more than a new one.', RC,
     'It cannot be repaired sensibly: remove or have the storage destroyed, then a registered recycler.'),
    ('You plan to buy a tablet "just in case", though you have a phone and a laptop.', RD,
     'Do not buy a gadget you do not need.'),
    ('A power bank that no longer holds any charge.', RC,
     'A dead battery goes to a registered recycler: never in the dustbin, never opened.'),
    ('A calculator that works; you now need a scientific one for Class XI.', RU,
     'Give the old one to a younger student who needs a simple calculator.'),
    ('A phone whose back glass is scratched; it works perfectly, but you want a new one for the looks.', RD,
     'Keep using it, with a cover: a scratch is not a reason to make e-waste.'),
    ('A desktop computer at the store, replaced by a new billing counter; it still works.', RU,
     'Erase its data and give it to a school or a staff member: reuse.'),
    ('A headphone whose cushion has torn; the sound is fine.', RP, 'Replace the cushion: a cheap repair.'),
    ('An old phone, broken beyond repair, with your data already erased.', RC,
     'It cannot be used again: a registered recycler, the maker\'s take-back point, or the school\'s collection corner.'),
    ('A phone that is two years old and slowing down; you think of replacing it.', RP,
     'Often a cleaned-up storage or a new battery makes it fast enough again: try a repair before a new phone.'),
    ('An old picture-tube television that has stopped working and cannot be repaired.', RC,
     'It holds lead in its glass: only a registered recycler may handle it.'),
    ('A games console that works; you have stopped playing.', RU, 'Sell or give it to someone who will play.'),
]


def p_where():
    ok(len(GADGETS) == 30)
    for a in (RD, RU, RP, RC):
        ok(sum(1 for g in GADGETS if g[1] == a) >= 5, f'too few {a}')
    no_two_in_a_row(GADGETS)
    ok(len({g[0] for g in GADGETS}) == 30, 'a gadget repeated')
    data = {'noun': 'Gadget', 'choices': [RD, RU, RP, RC, DR, SD, DB], 'wrongWhy': WRONG_WHY, 'imgBase': '',
            'items': [{'text': t, 'answer': a, 'why': w} for t, a, w in GADGETS]}
    md = head('See it: where should it go?', 'section 20.2',
              'Thirty old gadgets. For each, choose the right way, in the order of Figure 20.2: reduce (do not buy), '
              'reuse (give or sell), repair, or recycle at a registered recycler. Three wrong ways are offered too')
    md += ('Ask the questions of Figure 20.2 in order: *Do I really need a new one? Does the old one still work? Can it '
           'be repaired?* The first "no" way out is the answer; only what fails all three goes to the recycler.\n\n')
    md += script_block('wg20', data, 'quizPage(\'wg20\', ', quiz_controls('wg20'))
    md += ('**Remember it:** the four Rs follow a gadget\'s life: before buying (reduce), still working (reuse), broken '
           '(repair), dead (recycle). The dustbin, the drawer and the scrap dealer are never right.\n\n')
    write('see-it-where-should-it-go.md', md)


# ============================================================== Hear the page
PASSAGE = ('Every gadget you own will one day stop being useful. Inside it are metals worth recovering and substances '
           'that can poison soil, water and people. Reduce, reuse and repair first; recycle last, only at a registered '
           'recycler.')
SCREENS = [
    {'title': 'The payment screen before the fix', 'buttons': [{'shape': 'tick', 'label': ''}, {'shape': 'cross', 'label': ''}],
     'note': 'The buttons are pictures with no text behind them, so the screen reader can only say "button". Which one '
             'pays and which one cancels? Tanvi cannot tell.'},
    {'title': 'The payment screen after the fix', 'buttons': [{'shape': 'text', 'label': 'Pay ₹1,299'},
                                                             {'shape': 'text', 'label': 'Cancel'}],
     'note': 'Each button has a **label**, so the screen reader says what it does. Sighted users read the same words.'},
]


def mock_screen(n, s):
    btns = ''
    for b in s['buttons']:
        if b['shape'] == 'tick':
            btns += '<span class="ch20-mockbtn ch20-mockbtn--icon ch20-mockbtn--ok" aria-hidden="true">&#10003;</span>'
        elif b['shape'] == 'cross':
            btns += '<span class="ch20-mockbtn ch20-mockbtn--icon ch20-mockbtn--no" aria-hidden="true">&#10007;</span>'
        else:
            btns += f'<span class="ch20-mockbtn">{b["label"]}</span>'
    return (f'<div class="ch20-mock"><p class="ch20-mock__title">{s["title"]}</p>'
            '<p class="ch20-mock__item">Linen shirt · ₹1,299</p>'
            f'<p>{btns}</p>'
            f'<p><button id="hp20-listen{n}" class="md-button">Listen as a screen-reader user</button></p>'
            f'<p id="hp20-heard{n}" class="ch12-note"></p></div>\n')


def p_hear():
    data = {'passage': PASSAGE, 'screens': SCREENS, 'heardLabel': 'The screen reader says:',
            'ready': 'Press Read aloud. Your browser reads the passage with its own voice; nothing leaves your device.',
            'reading': 'Reading…',
            'noVoice': 'This browser has no built-in voice, so it cannot read aloud here. The words of each screen '
                       'below are still shown as the screen reader would say them.'}
    ok(len(PASSAGE.split(' ')) > 20)
    controls = ('<p id="hp20-status" class="ch12-note"></p>\n<p id="hp20-passage" class="ch20-passage"></p>\n'
                '<p><button id="hp20-read" class="md-button md-button--primary">Read aloud</button> '
                '<button id="hp20-stop" class="md-button">Stop</button> '
                '<label>Speed <select id="hp20-rate"><option value="0.75">slow</option><option value="1" selected>'
                'normal</option><option value="1.5">fast</option></select></label></p>\n'
                '<h3>Two payment screens, as a screen-reader user hears them</h3>\n'
                + ''.join(mock_screen(n, s) for n, s in enumerate(SCREENS)))
    md = head('See it: hear the page', 'section 20.4',
              'A screen reader and text to speech, the assistive technology of Table 20.3, tried in your own browser. '
              'Nothing you do here is stored or sent')
    md += ('**Text to speech** reads written words aloud; a **screen reader** does the same for everything on the '
           'screen, buttons and menus included, so that a person who cannot see can use a phone or a computer. Press '
           '*Read aloud*: your browser\'s own voice reads the passage, and each word lights up as it is read. Then '
           'listen to the two payment screens of the store\'s app, before and after the developer\'s fix (Tanvi\'s '
           'story in section 20.4).\n\n')
    md += script_block('hp20', data, 'hearPage(', controls)
    md += ('**What this shows.** A screen reader can only say what the app gives it. A picture with no text behind it '
           'is just "button"; a label turns it into "Pay ₹1,299, button". That is why every button, picture and link '
           'needs a text label (an exam\'s assertion and reason asks exactly this).\n\n'
           '*Your phone has a real screen reader and read-aloud built in, under its accessibility settings. Try it '
           'with your eyes closed for two minutes: it is the best way to understand what an unlabelled button means.*\n\n')
    write('see-it-hear-the-page.md', md)


# ============================================================== Is this app easy for everyone?
SR, CB, SH, HE, NB = ('A screen-reader user', 'A colour-blind user', 'A user with shaky hands', 'A user who cannot hear',
                      'Nobody: this screen is fine')
APP = [
    (1, 'The payment screen: two round buttons, one green with a tick, one red with a cross.', SR,
     'The buttons are pictures with no text behind them: a screen reader says only "button, button". **Fix:** a label '
     'on each button ("Pay ₹1,299", "Cancel").'),
    (2, 'Choose a size: each size has a dot; green means in stock, red means sold out.', CB,
     'The only difference between "in stock" and "sold out" is the colour of the dot; many colour-blind people see red '
     'and green alike. **Fix:** write "Sold out" in words beside the dot.'),
    (3, 'A video in which the stylist explains how to choose your size.', HE,
     'All the information is spoken, and there are no captions. **Fix:** captions (and the size advice written below '
     'the video).'),
    (4, 'Choose a size: five tiny size buttons, close together.', SH,
     'The buttons are small and touch each other: shaky hands hit the wrong size. **Fix:** large buttons with space '
     'between them.'),
    (5, 'The payment screen after the fix: two large buttons, "Pay ₹1,299" and "Cancel".', NB,
     'Words on the buttons (read by a screen reader), large targets, and no meaning carried by colour alone.'),
    (6, 'Offers: the sale banner is a picture of the words "Buy 2, get 1 free", with no description behind it.', SR,
     'A screen reader cannot read words inside a picture; it says "image". **Fix:** a text description of the picture, '
     'or the offer written as text.'),
    (7, 'Delivery address: "Please correct the fields in red", and two boxes have a red border.', CB,
     'Which fields are wrong is shown only by colour. **Fix:** a message under each wrong field ("Enter a 10-digit '
     'phone number"), with an icon.'),
    (8, 'Trial room queue: "When it is your turn, the phone will beep."', HE,
     'The turn is announced only by a sound. **Fix:** a vibration and a message on the screen as well.'),
]


def p_app():
    for n, *_ in APP:
        ok((IMG / f'c20-app-{n}.png').exists(), f'missing screen {n}: run tools/ch20_pictures.py')
    ok({a[2] for a in APP} == {SR, CB, SH, HE, NB})
    data = {'noun': 'Screen', 'choices': [SR, CB, SH, HE, NB], 'imgBase': '../../../assets/images/ch20/',
            'items': [{'img': f'c20-app-{n}.png', 'alt': t, 'text': t, 'answer': a, 'why': w} for n, t, a, w in APP]}
    md = head('See it: is this app easy for everyone?', 'section 20.4',
              'Eight screens of the store\'s app. For each, who is blocked, and what would fix it? One screen is fine')
    md += ('Look at each screen as four different customers would: one who uses a screen reader, one who is '
           'colour-blind, one with shaky hands, one who cannot hear. Choose who is blocked; the answer gives the fix. '
           'Every fix is part of **accessibility**, and every fix makes the app easier for all customers.\n\n')
    md += script_block('ap20', data, 'quizPage(\'ap20\', ', quiz_controls('ap20'))
    md += ('**The four checks** a developer can make on any screen: *Does everything have a text label? Is any meaning '
           'carried by colour alone? Are the buttons large and apart? Is anything only spoken or only a sound?*\n\n')
    write('see-it-is-this-app-easy-for-everyone.md', md)


p_where()
p_hear()
p_app()
r = subprocess.run(['node', 'tools/ch20_page_test.js'], cwd=ROOT, capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip())
ok(r.returncode == 0, 'page test failed')
print('see it:', checks[0], 'checks, 0 wrong')
