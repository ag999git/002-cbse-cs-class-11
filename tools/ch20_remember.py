"""Chapter 20 "Remember it" page (8 Dec 2026; online plan ch20-online-plan-v3-1.md, P15; D13): every memory aid of the
chapter on one page, each with its fact, its colour picture and a quick check. Every hook must be in the printed
chapter (v3 or later), word for word. Pictures by tools/ch20_pictures.py.
Writes book/unit-3/020-ch20-e-waste-technology-and-society/revise-remember-it.md.
Run from the repository root:  python tools/ch20_remember.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch20_common import answer_box, chapter_md, checks, head, ok, pic, write  # noqa: E402

CH = chapter_md()
HOOKS = ['*dumped gadgets poison* **S**oil, **W**ater and **A**ir, *then us*.',
         'the four Rs follow a gadget\'s life: **before buying** (reduce), **still working** (reuse), **broken** '
         '(repair), **dead** (recycle).',
         '**Remember it: "Careful Doctors Save Real Diamonds".**',
         'count its three arrows: **people, planet, pocket**.',
         'spell **RAISE**',
         '**Remember it: "Many Teachers Can Include".**',
         'read yourself from **head to toe**: eyes, neck, back, wrists, knees, feet.']
for hook in HOOKS:
    ok(hook in CH, 'not in the printed chapter: ' + hook)


def check(q, a):
    return f'**Quick check.** {q}\n\n' + answer_box(a)


def page():
    md = head('Remember it: Chapter 20', 'Revise',
              'Seven memory aids, each printed beside its topic in the book; here they are together, in colour, each '
              'with its fact and a quick check')
    md += ('**How to use this page.** Read a section, cover it, and say the hook aloud; then rebuild the fact from the '
           'hook. A hook is only a way back to the fact: in the exam, write the fact in full.\n\n')

    md += '## 1. Soil, Water, Air, then us (section 20.1)\n\n'
    md += pic('c20-col-harm.png', 'Dumped and burnt e-waste: toxic substances reach soil, water and air, then people', 680)
    md += ('**The hook:** *dumped gadgets poison* **S**oil, **W**ater and **A**ir, *then us*. In a landfill, lead, '
           'mercury and cadmium **leach** into the soil and ground water; cables burnt for copper send toxic smoke into '
           'the air; people eat, drink and breathe them in.\n\n')
    md += check('Which of the three does open burning of cables pollute first?', 'The **air**: the smoke carries toxic '
                'fumes and dust, which people nearby breathe in.')

    md += '## 2. The four Rs follow a gadget\'s life (section 20.2)\n\n'
    md += pic('c20-col-rs.png', 'The four Rs as questions, in the order of a gadget\'s life', 680)
    md += ('**The hook:** the four Rs follow a gadget\'s life: **before buying** (reduce), **still working** (reuse), '
           '**broken** (repair), **dead** (recycle). Recycling comes **last**, and only at a registered recycler.\n\n')
    md += check('Your phone works, but its battery lasts half a day. Which R?', '**Repair**: replace the battery; the '
                'phone is broken in one part only.')

    md += '## 3. Careful Doctors Save Real Diamonds (section 20.2)\n\n'
    md += pic('c20-col-mem-v3.png', 'A hospital operation on e-waste: collect, dismantle, segregate, recover, dispose', 680)
    md += ('**The hook:** **C**areful **D**octors **S**ave **R**eal **D**iamonds: **C**ollection, **D**ismantling, '
           '**S**egregation, **R**ecovery, safe **D**isposal. E-waste comes in like a patient; the doctor takes the '
           'dangerous battery out first; the nurse sorts metal, plastic and glass; the chief doctor holds up the diamond '
           '(the valuable metals); what cannot be saved goes into a sealed drum.\n\n')
    md += check('Which step comes between dismantling and recovery?', '**Segregation**: sorting the parts into metals, '
                'plastics and glass.')

    md += '## 4. People, Planet, Pocket (section 20.2)\n\n'
    md += pic('c20-col-mem-v4.png', 'The recycling sign with one benefit on each arrow: people, planet, pocket', 480)
    md += ('**The hook:** every time you see the recycling sign, count its three arrows: **people, planet, pocket**. '
           '**People:** health protected. **Planet:** soil, water and air clean, less landfill. **Pocket:** valuable '
           'metals recovered, so less is mined, and safe jobs.\n\n')
    md += check('"Less copper has to be mined." Which arrow?', '**Pocket**: the metal is recovered and used again.')

    md += '## 5. RAISE girls in computing (section 20.3)\n\n'
    md += pic('c20-col-mem-v5.png', 'RAISE: five steps up, role models, access, interest, stereotypes, encouragement', 480)
    md += ('**The hook:** **RAISE**: **R**ole models are few; **A**ccess at home is less; **I**nterest and confidence '
           'are low; **S**tereotypes; **E**ncouragement in class is less. Each cause has its remedy: talks by women '
           'engineers, equal lab time, coding clubs, teachers and parents who show computing is for everyone, mixed '
           'pairs with rotating roles.\n\n')
    md += check('In pairs, the boy always types. Which letter, and the remedy?', '**E**, encouragement in class: mixed '
                'pairs with **rotating roles** at fixed times.')

    md += '## 6. Many Teachers Can Include (section 20.4)\n\n'
    md += pic('c20-col-mem-v6.png', 'Two tables with four legs, M, T, C and I: one leg missing and the laptop slides off; '
              'all four in place', 680)
    md += ('**The hook:** inclusive computer education stands on four legs: **M**aterials, **T**eachers, '
           '**C**urriculum, **I**nfrastructure. A missing leg is an **issue**; the leg put back is its **solution**: a '
           'budget for assistive technology, trained teachers, tools that work with a keyboard and a screen reader, an '
           'accessible lab.\n\n')
    md += check('The lab is on the first floor with no ramp. Which leg?', '**Infrastructure**: a ramp (or lift), wide '
                'doors and adjustable desks.')

    md += '## 7. Head to toe (section 20.5)\n\n'
    md += pic('c20-col-posture.png', 'Correct posture at a computer, from head to toe', 480)
    md += ('**The hook:** read yourself from **head to toe**: eyes, neck, back, wrists, knees, feet. Eyes slightly '
           'down at the screen, an arm\'s length away; neck upright; back supported; elbows at a right angle and '
           'wrists straight; knees at a right angle; feet flat.\n\n')
    md += check('Which two body parts are bent at a right angle?', 'The **elbows** and the **knees**.')

    md += ('**All seven in one line:** poison **S**oil, **W**ater, **A**ir, then us · reduce, reuse, repair, recycle (a '
           'gadget\'s life) · **C**areful **D**octors **S**ave **R**eal **D**iamonds · **P**eople, **P**lanet, '
           '**P**ocket · **RAISE** girls · **M**any **T**eachers **C**an **I**nclude · posture from head to toe.\n\n')
    write('revise-remember-it.md', md)


page()
print('remember it:', checks[0], 'checks, 0 wrong')
