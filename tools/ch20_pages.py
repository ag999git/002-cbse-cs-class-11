"""Chapter 20 online pages (8 Dec 2026; online plan ch20-online-plan-v3-1.md, "O-A to O-H approved, build the online
pages"). Anurag, 8 Dec: no "polluter pays", no Environment (Protection) Act and no right to repair (checked by
ch20_common.page_check).
  index.md                                         P1  every page in three groups; NCERT's order; colour pictures
  more-20-1-e-waste-and-harm.md                    P3  when a gadget becomes e-waste; what is inside; the six
                                                       substances (WHO); how they enter the body; Figure 20.1 in colour
  more-20-2-proper-disposal.md                     P4  the four Rs in colour; three Rs and refurbishing; your data on an
                                                       old gadget (five steps; a broken device too); recycling in both
                                                       lists; the operation theatre and People, Planet, Pocket in colour;
                                                       the school's e-waste drive
  more-20-3-gender-issues.md                       P5  what technology has given society; RAISE in colour on school
                                                       cases; family pressure; remedies beyond the classroom
  more-20-4-disability-issues.md                   P6  the kinds of disability; the full assistive technology table;
                                                       accessibility helps everyone; the four-legged table in colour
  more-20-5-health-and-ergonomics.md               P7  the colour posture picture with the measurements; each problem;
                                                       screen time; device care
  practice-police-files-in-full.md                 P8  the phone that was not wiped
  sometimes-asked-landfill-burning-and-green-computing.md  P12
  beyond-e-waste-law-and-figures.md                P13 the E-Waste Rules 2022; the RPwD Act 2016; figures with year
  beyond-the-digital-divide.md                     P14 the four gaps, digital literacy
  practise-and-revise.md                           P20 the end page
Every outside fact is asserted against ch20-facts-checked-v1-1.md (fact()); the book's own words against the printed
chapter (in_chapter()). Run from the repository root (after ch20_pictures.py):  python tools/ch20_pages.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch20_common import (D, answer_box, checks, fact, further_box, head, in_chapter, links, ok, pic,  # noqa: E402
                         sometimes_box, three_parts, try_it, write)

CH17 = '../017-ch17-digital-footprints-and-netiquette'
CH19 = '../019-ch19-cyber-crime-safety-and-it-act'


def check2(a, b):
    return '## Check yourself\n\n' + a + b


# ============================================================== P3 20.1
def p_20_1():
    md = head('Online for 20.1: e-waste and why it is harmful', 'section 20.1',
              'The book says what e-waste is and how dumped e-waste reaches soil, water, air and then people. This page '
              'adds when a gadget becomes e-waste, what is inside it, the six hazardous substances with what each '
              'harms, and how they get into the body')
    md += pic('c20-col-harm.png', 'Why e-waste must not go in the dustbin: Soil, Water, Air, then us (Figure 20.1)', 900)
    md += ('*Figure 20.1 of the book in colour. Remember it: dumped gadgets poison **S**oil, **W**ater and **A**ir, '
           '*then us*.*\n\n')
    md += ('## When does a gadget become e-waste?\n\n| It becomes e-waste when … | An example |\n|---|---|\n'
           '| It **breaks** and cannot be repaired | A phone whose main board is damaged by water |\n'
           '| It becomes **outdated** | A laptop too slow for today\'s programs, which gets no more updates |\n'
           '| It is **replaced** and put away | The old phone kept in a drawer after a new one is bought |\n'
           '| Repairing it would cost more than a new one | A printer whose spare part is no longer made |\n\n'
           'A gadget in a drawer is not yet waste, but it is on its way: the longer it lies there, the harder it is to '
           'reuse, and its battery may swell. India\'s E-Waste (Management) Rules, 2022 also count as e-waste the '
           'rejects of factories, refurbishers and repair shops, and old solar panels'
           + fact('E3', 'solar panels', 'rejects from manufacturing, refurbishing and repair') + '.\n\n')
    md += ('## What is inside a gadget\n\nA gadget is a mixture of many materials, and the same gadget is both '
           'valuable and dangerous.\n\n| Kind | Examples | What happens to them |\n|---|---|---|\n'
           '| **Valuable metals** | Copper, gold, silver, platinum, palladium, aluminium, iron, nickel, tin | A registered '
           'recycler recovers them for new products, so less has to be mined |\n'
           '| **Plastics and glass** | Cases, cable covers, screens | Sorted and recycled where possible |\n'
           '| **Hazardous substances** | Lead, mercury, cadmium, beryllium, hexavalent chromium, flame-retardant plastics '
           '| Kept sealed while the gadget is whole; released when it is dumped, broken by hand or burnt |\n\n'
           'The kinds of equipment that become e-waste are many: large household appliances (washing machines, '
           'refrigerators), small ones (irons, mixers), computers, phones and printers, televisions, lamps, and toys '
           'and sports equipment with electronics inside.\n\n')
    md += ('## The six hazardous substances\n\nThe book names three (lead, mercury and cadmium), because an exam asks '
           'only for "toxic substances". The World Health Organization lists these six as the main ones in e-waste:\n\n'
           '| Substance | Where it is found | What it harms in people |\n|---|---|---|\n'
           '| Lead | Circuit boards, old picture-tube screens, batteries | The developing brain, kidneys, heart and blood vessels |\n'
           '| Mercury | Switches, sensors, fluorescent lamps, LCD screens | The developing brain, kidneys |\n'
           '| Cadmium | Printer inks and toners, circuit boards, batteries, chips, mobile phones | Kidneys, bones |\n'
           '| Beryllium | Power supply boxes, computers, ceramic parts | Lungs; can cause cancer |\n'
           '| Hexavalent chromium | Anticorrosion coatings | Can cause cancer; allergy |\n'
           '| Flame-retardant plastics (brominated) | Plastic cases, cable covers | Hormones, the developing brain; can cause cancer |\n\n'
           + fact('H1', 'Lead', 'kidneys') + fact('H2', 'Mercury', 'kidneys') + fact('H3', 'Cadmium', 'bones')
           + fact('H4', 'Hexavalent chromium', 'cancer') + fact('H5', 'Beryllium', 'lung') + fact('H6', 'Brominated'))
    md += ('## How they get into the body\n\n- **Swallowed**: in food grown on poisoned soil, in water from a poisoned '
           'well, and in dust on the hands.\n- **Breathed in**: in the smoke of open burning and the fine dust of '
           'breaking gadgets by hand.\n- **Through the skin**: when gadgets are broken and their parts handled without '
           'protection.\n\n' + fact('H7', 'swallowed', 'breathed in', 'skin') +
           'Burning cables, heating circuit boards to remove their parts, and breaking gadgets apart all release fumes, '
           'particles and ash, and e-waste dumped in one place can leach into water that flows far away'
           + fact('H8', 'leach into water far away') + '. **Children** and **pregnant women** are the most at risk, '
           'because a growing body takes in more for its size and is harmed more' + fact('E18', 'children and pregnant women')
           + '.\n\n')
    md += three_parts('thinking that an old gadget is harmful while it is in use',
                      'my phone has lead inside, so it is dangerous to hold.',
                      'while a gadget is whole, its substances stay sealed inside it; the harm begins when it is dumped, '
                      'broken by hand or burnt.',
                      'use gadgets normally; dispose of them only through a registered recycler.')
    md += check2('**1.** Why are children more at risk from e-waste than adults?\n\n'
                 + answer_box('A growing body takes in more for its size, and the developing brain is the part most '
                              'harmed by lead and mercury; children near informal recycling also play in the dust.'),
                 '**2.** Name one valuable and one hazardous material in the same phone, and say what should happen to each.\n\n'
                 + answer_box('Valuable: gold or copper, to be recovered by a registered recycler. Hazardous: lead or '
                              'cadmium, to be kept out of soil, water and air by safe disposal.'))
    write('more-20-1-e-waste-and-harm.md', md)


# ============================================================== P4 20.2
def p_20_2():
    md = head('Online for 20.2: proper disposal', 'section 20.2',
              'The book gives the four Rs in their order, the five steps of recycling and the benefits. This page adds '
              'the three Rs and refurbishing, your data on an old gadget, both lists of recycling steps, and the school\'s '
              'e-waste drive in full')
    md += links([('see-it-where-should-it-go.md', 'Where should it go?', 'Thirty old gadgets: choose the right way for '
                  'each and see why')])
    md += pic('c20-col-rs.png', 'The four Rs as questions, in the order of a gadget\'s life (Figure 20.2)', 900)
    md += ('*Figure 20.2 of the book in colour. Remember it: the four Rs follow a gadget\'s life: **before buying** '
           '(reduce), **still working** (reuse), **broken** (repair), **dead** (recycle).*\n\n')
    md += ('## Three Rs or four?\n\nMany books give **three Rs**: reduce, reuse, recycle. They count repair inside '
           'reuse, because a repaired gadget is used again. This book lists **repair** on its own, because it is the '
           'choice people most often forget: a new battery or a new screen costs far less than a new phone, and keeps '
           'the old one out of the waste for years. In an exam, either answer earns the marks if the **order** is right: '
           'recycling comes **last**.\n\n'
           '**Refurbishing.** A **refurbisher** repairs or assembles used equipment so that it works for its original '
           'use for longer, and sells it' + fact('E8', 'Refurbisher', 'extend its working life') + '. A '
           '**refurbished** phone is such a phone: repaired, cleaned, tested and sold again at a lower price. Buying '
           'one is reuse.\n\n'
           '**Reduce, in practice.** Do not keep unused gadgets stored for ever; give them on while they still work. '
           'Need one more pen drive? Keeping the files in online storage may do instead'
           + fact('E15', 'pen drive') + '. Look after what you have: a cover, a careful charger, updates.\n\n')
    md += ('## Your data on an old gadget\n\nA phone in a drawer still holds your photos, messages, contacts, saved '
           'passwords and the accounts that are still **signed in**: your digital footprint (Chapter 17) lives on the '
           'device. **Deleting a file does not erase it**: storage keeps the data until it is written over; deleting '
           'only marks the place as free, and a recovery program can often bring the file back. Before a phone, '
           'tablet or laptop leaves your hands, whether you sell it, give it away or recycle it:\n\n'
           '1. **Back up** what you want to keep.\n'
           '2. **Sign out** of every account, and turn off any "find my device" lock.\n'
           '3. **Remove** the SIM card and the memory card.\n'
           '4. **Factory reset** it: this erases everything and sets the device back as it was when new.\n'
           '5. **Check** that it starts like a new device, asking for no account of yours.\n\n'
           '**A broken device too.** A phone that no longer starts, or a hard disk that has failed, still holds your '
           'data. If it cannot be reset, remove its memory card, and ask the recycler to **destroy the storage** (a '
           'registered recycler can wipe or shred it); never hand a storage device to an unregistered dealer.\n\n')
    md += three_parts('thinking that deleting the files erases them',
                      'I deleted my photos and emptied the recycle bin, so the phone is clean.',
                      'deleting only marks the space as free; the data stays until something is written over it, and a '
                      'recovery program can read it. Signed-in accounts stay open.',
                      'sign out of every account, remove the cards, then **factory reset** the device.')
    md += ('The [Police Files case in full](practice-police-files-in-full.md) shows what happened to one person who '
           'deleted but did not reset.\n\n')
    md += pic('c20-col-mem-v3.png', 'Careful Doctors Save Real Diamonds: Collect, Dismantle, Segregate, Recover, Dispose', 900)
    md += ('## Recycling: the two lists\n\nThe book gives the five steps as **collection, dismantling, segregation, '
           'recovery, safe disposal** (*Careful Doctors Save Real Diamonds*). '
           + in_chapter('Some books start with dismantling and add refurbishment and reuse (repairing working parts so '
                        'they can be used again) as the third step; both lists describe the same process.') + '\n\n'
           '| The book\'s list | The other common list | What happens |\n|---|---|---|\n'
           '| 1 Collection | (before the list starts) | E-waste is gathered from homes, schools, offices and shops |\n'
           '| 2 Dismantling | 1 Dismantling | Taken apart by trained workers; dangerous parts (batteries, lamps, screens) first |\n'
           '| 3 Segregation | 2 Segregation | Sorted, and shredded where needed, into metals, plastics and glass |\n'
           '| (part of reuse, before recycling) | 3 Refurbishment and reuse | Working parts are repaired and used again |\n'
           '| 4 Recovery | 4 Recovery | Copper, gold, silver, aluminium, iron and plastics go to factories |\n'
           '| 5 Safe disposal | 5 Treatment and disposal | What cannot be recovered is treated and disposed of in places built for hazardous waste |\n\n')
    md += pic('c20-col-mem-v4.png', 'People, Planet, Pocket: the three arrows of the recycling sign', 560)
    md += ('## The benefits, one arrow each\n\n- **People:** health is protected; no toxic smoke or dust reaches '
           'workers, neighbours and children.\n- **Planet:** soil, water and air stay clean, and less waste goes to '
           'landfills.\n- **Pocket:** valuable metals are recovered, so less has to be mined; and safe jobs are '
           'created.\n\n')
    md += ('## Your school\'s e-waste drive\n\nIn 2026 the CBSE asked its schools to run an **e-waste awareness '
           'campaign and collection drive** through their Eco Clubs, with the Ministry of Education and the Ministry of '
           'Environment' + fact('C1', 'Collection Drive', 'Eco Clubs') + '. How it works:\n\n'
           '1. The school sets up an **e-waste collection corner** with dry, secure containers for cables, old phones, '
           'calculators, chargers and keyboards' + fact('C2', 'collection corner') + '.\n'
           '2. Students look at home for gadgets at the end of their life and bring them, **with a parent\'s consent**'
           + fact('C3', 'consent') + '.\n'
           '3. Students and staff do **not open, break or dismantle** any gadget, and children do not handle damaged '
           'lithium-ion batteries, leaking cells, broken picture-tube monitors or fluorescent lamps' + fact('C5', 'Safety')
           + '.\n'
           '4. The e-waste goes **only to recyclers authorised by the Central or State Pollution Control Board**, never '
           'to unorganised scrap dealers' + fact('C4', 'never to unorganised scrap dealers') + '.\n'
           '5. The recycler weighs the e-waste in front of the school\'s teacher in charge and gives a **handover '
           'receipt** and a **recycling certificate**' + fact('C6', 'handover receipt', 'recycling certificate') + '.\n\n')
    md += try_it('the drawer audit', 'Count the old gadgets at home: phones, chargers, cables, earphones, remotes, '
                 'batteries. For each, write which of the four Rs fits, using the questions of Figure 20.2. Which ones '
                 'could go to your school\'s collection corner?')
    md += check2('**1.** A refurbished laptop is offered at half the price of a new one. Which of the four Rs is buying '
                 'it, and why is it good for the environment?\n\n'
                 + answer_box('Reuse: a working laptop is used again, so no new one has to be made and the old one '
                              'stays out of the waste for years.'),
                 '**2.** Your phone has stopped starting and you want to recycle it. What should you do about your data?\n\n'
                 + answer_box('Remove the SIM and memory cards, sign out of your accounts from another device, and give '
                              'it only to a registered recycler who wipes or destroys the storage.'))
    write('more-20-2-proper-disposal.md', md)


# ============================================================== P5 20.3
def p_20_3():
    md = head('Online for 20.3: technology, society and gender', 'section 20.3',
              'The book names the two gender issues and their five causes (RAISE). This page adds what technology has '
              'given society, each cause on a school case, and what helps beyond the classroom')
    md += ('## What technology has given society\n\nLook at one ordinary day. A class is held online when the school '
           'is closed; a doctor in a city sees a patient in a village on a video call; a vegetable seller is paid by '
           'scanning a code; a family applies for a certificate on a government website without standing in a queue; '
           'and the store, which once sold only from its shop, now sells across the country through its app.\n\n'
           '| Area | What changed | An example |\n|---|---|---|\n'
           '| Learning | Lessons, books and courses from anywhere, often free | Online classes; videos that explain a chapter |\n'
           '| Health | A doctor\'s advice without a long journey | A consultation on a video call |\n'
           '| Payments and banking | Money sent in seconds, at any hour; banking from home | Paying by scanning a code |\n'
           '| Government services | Forms, certificates and records online | Applying for a certificate on a government site |\n'
           '| Work and business | New jobs; a small seller reaches buyers across the country and the world | The store\'s app; working from home |\n'
           '| Ideas and voices | Anyone can share information and opinions | A student\'s blog; a community group online |\n\n'
           'The same changes bring new problems: privacy is harder to keep (Chapter 17), cheats move online '
           '(Chapter 19), and the people without a device, a connection or the skills are left further behind (the '
           '[digital divide](beyond-the-digital-divide.md)). Technology helps everyone only if **everyone can use '
           'it**, and that is why the syllabus asks about girls and about people with a disability.\n\n')
    md += pic('c20-col-mem-v5.png', 'RAISE girls in computing: Role models, Access, Interest, Stereotypes, Encouragement', 640)
    md += ('## The two issues\n\n' + in_chapter('The two issues are under-representation (fewer girls choose computer '
                                             'science) and a lab culture that is not girl-friendly (girls get less '
                                             'time at the keyboard).') + '\n\n')
    md += ('## RAISE on five school cases\n\n| Cause | A case | What helps |\n|---|---|---|\n'
           '| **R**ole models are few | Asked to draw "a programmer", most of a Class 8 draws a man | Talks by women '
           'engineers; textbook examples and pictures that show everyone |\n'
           '| **A**ccess at home is less | The family laptop is in the son\'s room; the daughter uses it "when he is done" '
           '| Equal lab time at school; families sharing fairly |\n'
           '| **I**nterest and confidence are low | Having practised less, a girl does not volunteer to show her program '
           '| Coding clubs and contests where girls can practise freely |\n'
           '| **S**tereotypes | "Computers are for boys"; "choose a career that suits a family" | Teachers and parents '
           'who say and show that computing is for everyone, and a good career for anyone |\n'
           '| **E**ncouragement in class is less | The teacher asks the boys to set up the projector; in pairs, boys take '
           'the keyboard | Mixed pairs with rotating roles; tasks shared by turn |\n\n'
           '**Family pressure.** Some girls are told, directly or not, to choose a subject or a career that "leaves '
           'time for the family" later, as if computing could not. This is a stereotype too: computing offers work '
           'from home, part-time work and flexible hours more than many other fields.\n\n')
    md += ('## What helps beyond the classroom\n\n- **Programmes and scholarships** for girls in science and computing, '
           'run by governments, universities and companies.\n- **Fair portrayal**: films, advertisements and news that '
           'show women as engineers and programmers, not only as users.\n- **Mentors**: a woman in the field who meets '
           'a girl a few times a year and answers her questions.\n- **Safe online spaces**: girls are more often '
           'targets of trolls and bullies; privacy settings, blocking and reporting ([Chapter 19\'s page on trolls and '
           'bullying](' + CH19 + '/more-19-4-trolls-and-bullying.md)) keep them online and learning.\n\n')
    md += three_parts('thinking that a gender issue is solved when girls are allowed into the lab',
                      'girls may join the computer class, so there is no issue.',
                      'being allowed is not the same as being encouraged: with fewer role models, less practice at home '
                      'and less time at the keyboard, fewer girls choose the subject and fewer stay.',
                      'RAISE them: role models, access, interest, an end to stereotypes, encouragement.')
    md += check2('**1.** In a school, the computer club has 18 boys and 2 girls. Name the issue, and suggest two remedies.\n\n'
                 + answer_box('Under-representation of girls. Any two: talks by women engineers (role models); a '
                              'girls\' coding session or mixed teams with rotating roles; equal lab time; teachers who '
                              'invite girls directly.'),
                 '**2.** Give one way in which technology has changed government services, and one new problem it brings.\n\n'
                 + answer_box('Certificates and forms can be applied for online, without a queue; but people without a '
                              'device, a connection or the skills are left out (the digital divide), and cheats copy '
                              'government sites.'))
    write('more-20-3-gender-issues.md', md)


# ============================================================== P6 20.4
def p_20_4():
    md = head('Online for 20.4: disability issues and assistive technology', 'section 20.4',
              'The book gives one assistive tool for each difficulty and the four legs of inclusive computer education. '
              'This page adds the kinds of disability, the full table of assistive technology, and why accessibility '
              'helps everyone')
    md += links([('see-it-hear-the-page.md', 'Hear the page', 'Your own browser reads a passage aloud, and you hear an '
                  'unlabelled and a labelled button as a screen-reader user does'),
                 ('see-it-is-this-app-easy-for-everyone.md', 'Is this app easy for everyone?', 'Eight screens of the '
                  'store\'s app: who is blocked, and why?')])
    md += pic('c20-col-mem-v6.png', 'Many Teachers Can Include: the four legs Materials, Teachers, Curriculum, Infrastructure', 900)
    md += ('*Remember it: **M**any **T**eachers **C**an **I**nclude. Left: the teachers\' leg is missing, and the '
           'student\'s learning falls. Right: all four legs in place.*\n\n')
    md += ('## The kinds of disability\n\nThe Rights of Persons with Disabilities Act, 2016 describes a person with '
           'disability as a person with a long-term physical, mental, intellectual or sensory impairment which, with '
           '**barriers**, keeps them from taking part in society equally with others' + fact('D2', 'barriers') +
           '. For using a computer, four groups matter most:\n\n'
           '| Group | What is hard | Examples |\n|---|---|---|\n'
           '| **Seeing** | Seeing the screen, or seeing it clearly | Blindness, low vision |\n'
           '| **Hearing and speech** | Hearing sound and spoken instructions; speaking to a device | Deafness, hard of hearing |\n'
           '| **Moving** | Using a keyboard, a mouse or a touch screen | Cerebral palsy, an injury, weak or shaky hands |\n'
           '| **Learning and understanding** | Reading, spelling or numbers; long instructions | Dyslexia (reading), dyscalculia (numbers) |\n\n')
    md += ('## Assistive technology: the full table\n\n| Difficulty | Assistive technology | What it does |\n|---|---|---|\n'
           '| Seeing | **Screen reader** | Reads aloud the text, buttons and menus on the screen |\n'
           '| Seeing (low vision) | **Screen magnifier**; large text; high contrast | Enlarges part of the screen; makes text clearer |\n'
           '| Seeing | **Braille display** and Braille keyboard | Shows text as raised dots to touch; types in Braille |\n'
           '| Hearing | **Captions** (subtitles) | Show spoken words as text |\n'
           '| Speech | Text to speech | Speaks aloud what is typed |\n'
           '| Moving the hands | **Voice typing** (speech to text) | Types what is spoken |\n'
           '| Moving the hands | **On-screen keyboard**, a switch or a joystick | Lets a single movement choose keys |\n'
           '| Moving the hands | Eye tracking | Moves the pointer where the eyes look |\n'
           '| Reading and learning | Text to speech; simple layouts | Reads a long text aloud; less to take in at once |\n\n'
           'The book\'s table has one row for each difficulty (screen reader, captions, voice typing, text to speech); '
           'an exam asks for one example each.\n\n')
    md += ('## Accessibility helps everyone\n\nEvery phone and computer now has built-in accessibility settings: '
           'larger text, high contrast, a magnifier, read-aloud, captions, voice typing. They were made for people '
           'with disabilities, and they help everyone at some time:\n\n'
           '- **Captions** help on a noisy bus, in a quiet library, and when the speaker\'s accent is new to you.\n'
           '- **Large text** helps a grandparent, and anyone with tired eyes at night.\n'
           '- **Voice typing** helps when your hands are busy or full.\n'
           '- **A ramp** helps a parent with a pram and a delivery worker with a trolley, as well as a wheelchair user.\n\n'
           'This is why the law asks for **universal design**: products and services designed from the start to be '
           'usable by all people as far as possible, without changes' + fact('D6', 'Universal design') + '.\n\n')
    md += three_parts('thinking that accessibility is only for people with a disability',
                      'captions and large text are special features for a few users.',
                      'they help everyone at some time: captions in a noisy place, large text for tired eyes, voice '
                      'typing with busy hands; universal design is meant for all.',
                      'build every app and every lesson accessible from the start.')
    md += ('## Tanvi and the store\'s app, in full\n\nTanvi, a customer who is blind, uses the store\'s app with a '
           'screen reader. On the payment page her phone says only "button, button": the two buttons are pictures '
           'with no text behind them, so the reader cannot say which is "Pay" and which is "Cancel". The product videos '
           'have no captions, and "sold out" is shown only by a red mark. The developer gives every button a **label** '
           'that the screen reader can read, adds **captions** to every video, and writes "Sold out" in words beside '
           'the red mark, so that the information does not depend on colour alone. Every customer finds the app easier '
           'to use afterwards.\n\n')
    md += check2('**1.** A student in your class has low vision. Name two tools, one built into every phone, that help.\n\n'
                 + answer_box('A screen magnifier (built in), large text or high contrast (built in), or a screen '
                              'reader.'),
                 '**2.** Why does the law speak of "barriers" in describing a person with disability?\n\n'
                 + answer_box('Because what keeps the person out is the difficulty together with the barriers around '
                              'them; remove the barrier (an unlabelled button, a step without a ramp) and the person '
                              'can take part.'))
    write('more-20-4-disability-issues.md', md)


# ============================================================== P7 20.5
def p_20_5():
    md = head('Online for 20.5: health and ergonomics', 'section 20.5',
              'The book shows the posture from head to toe with NCERT\'s measurements, the health problems with their '
              'prevention, and NCERT\'s four points on looking after the device; its questions include NCERT\'s two '
              'exercises on keeping a computer in good condition and on the health hazards of a laptop. This page explains '
              'each problem in more detail, and adds one more habit for the device.')
    md += pic('c20-col-posture.png', 'Correct posture at a computer, from head to toe, with the measurements' +
              fact('G3', '19"–24"', '30°', '90°', '23"–28"'), 560)
    md += ('*Figure 20.3 of the book in colour, with NCERT\'s measurements: eyes about 30° down to the screen, 19–24 '
           'inches away; elbows, the seat back and the knees at about 90°; the seat 23–28 inches high.*\n\n')
    md += ('## Each problem, and why it happens\n\n- **Eye strain.** Staring at a bright screen, we blink less, so '
           'the eyes dry; looking at one distance for long tires the eye\'s focusing muscles; a small screen held close '
           'makes both worse. *Prevention:* look at something far away from time to time, take breaks outdoors, reduce '
           'the glare, keep the screen at arm\'s length.\n'
           '- **Neck and back pain.** Bending the head forward over a phone or a low laptop makes the neck carry the '
           'head\'s weight at an angle for hours. *Prevention:* raise the screen to eye level; sit back against a chair '
           'that supports the lower back.\n'
           '- **Wrist and finger pain.** Typing or swiping with bent wrists, for long, strains them; in the long run it '
           'may need a doctor. *Prevention:* wrists straight, keyboard at elbow height, breaks.\n'
           '- **Addiction, stress and obesity.** ' + in_chapter('Too much time online can become a habit that is hard '
                                                                 'to break (addiction), and brings stress, tiredness '
                                                                 'and weight gain (obesity)') +
           '. *Prevention:* fixed screen-free times (meals, the last hour before sleep), outdoor games, hobbies and '
           'friends met in person.\n\n')
    md += ('## Looking after the device: one more habit\n\nThe book prints NCERT\'s four points (clean it, wipe the '
           'screen with a soft cloth, keep it away from heat and sunlight, no food or drink over the keyboard). One more:\n\n'
           '- Charge it with a proper charger, and do not leave a swollen battery in use: take it to a repair shop.\n\n')
    md += try_it('check your own desk', 'Sit at the desk or table where you study with a screen. Go from head to toe: '
                 'eyes, neck, back, wrists, knees, feet. Which one is wrong? What can you change today (a cushion, a '
                 'book under the laptop, a footrest)?')
    md += check2('**1.** Why does looking at something far away every few minutes help the eyes?\n\n'
                 + answer_box('It rests the eye\'s focusing muscles, which work hard at one near distance, and makes us '
                              'blink again, which keeps the eyes moist.'),
                 '**2.** Why does a laptop used for hours at a desk often need a stand or a separate keyboard?\n\n'
                 + answer_box('Its screen and keyboard are joined. With the keyboard at elbow height the screen is too '
                              'low, so the neck bends; with the screen at eye level the keyboard is too high for straight '
                              'wrists. A stand raises the screen, and a separate keyboard stays low.'))
    write('more-20-5-health-and-ergonomics.md', md)


# ============================================================== P8 Police Files in full
def p_police():
    md = head('From the Police Files, in full: the phone that was not wiped', 'practice',
              'A typical case, without names. It shows why proper disposal includes your data (section 20.2)')
    md += ('## What happened\n\n**(1) The sale.** A young man sells his old phone to a second-hand buyer for a good '
           'price. He deletes his photos and chats first, but does not reset the phone, and his messaging account is '
           'still signed in.\n\n**(2) The find.** The buyer recovers the "deleted" photos with a free program, and '
           'finds the signed-in account.\n\n**(3) The misuse.** Writing from that account, the buyer asks the owner\'s '
           'friends for "urgent" money transfers. Then he threatens the owner that he will share the photos unless he '
           'is paid.\n\n**(4) The report.** The owner\'s friends call him to check. He calls **1930** at once and reports '
           'on **cybercrime.gov.in** (Chapter 19), with screenshots of the messages and the threat. The police trace the '
           'buyer through the sale of the phone.\n\n')
    md += ('## Where it could have been stopped\n\n| Step | What would have stopped it |\n|---|---|\n'
           '| Before the sale | Back up, sign out of every account, remove the cards, **factory reset**, check |\n'
           '| The "deleted" photos | A factory reset erases them; deleting does not |\n'
           '| The signed-in account | Signing out, or signing out of all devices from the new phone |\n'
           '| The friends\' money | Friends who call to check before paying, as these did |\n'
           '| The threat | Do not pay; keep the evidence; call 1930 and report on the portal |\n\n')
    md += ('## The law\n\nUsing another person\'s account to pretend to be him and cheat his friends is **identity '
           'theft** and **cheating by personation** under the IT Act, and threatening to share private photos is a '
           'crime too (Chapter 19, without section numbers). The victim did the right things: he did not pay, kept the '
           'evidence and reported at once.\n\n'
           '**Remember:** **back up, sign out, remove the cards, factory reset, check**, before any gadget leaves your '
           'hands.\n\n')
    md += check2('**1.** The owner had deleted his photos. Why could the buyer still see them?\n\n'
                 + answer_box('Deleting only marks the space as free; the photos stayed in the storage until written '
                              'over, and a recovery program read them. A factory reset would have erased them.'),
                 '**2.** Which two things should the owner have done before the sale, besides the reset?\n\n'
                 + answer_box('Any two: back up what he wanted to keep; sign out of every account; remove the SIM and '
                              'memory cards; check that the phone starts like a new one.'))
    write('practice-police-files-in-full.md', md)


# ============================================================== P12 Sometimes asked
def p_sometimes():
    md = head('Sometimes asked: landfill, burning and green computing', 'sometimes asked',
              'The ways e-waste is wrongly disposed of, what happens inside a registered recycler, and green computing')
    md += sometimes_box('Not every paper asks these, but a long answer on e-waste management may need them.')
    md += ('## Three wrong ways, and why each is dangerous\n\n| Way | What happens | The danger |\n|---|---|---|\n'
           '| **Landfilling** | E-waste is buried with other waste | Rain and moisture make lead, mercury and cadmium leach '
           'into the soil and the ground water, and from there into wells, crops and fish |\n'
           '| **Open burning** | Cables and boards are burnt to get the copper out | The smoke carries toxic fumes and '
           'fine dust; the ash is left on the ground |\n'
           '| **Informal recycling** | Gadgets are broken by hand, boards heated, parts soaked in acid, in small '
           'unregistered workshops | The workers, their families and above all children breathe and touch the substances |\n\n'
           'The World Health Organization estimated in 2021 that about 95% of India\'s e-waste was recycled in the '
           'informal sector' + fact('E11', '95%') + '; this is why the law allows only registered recyclers.\n\n')
    md += ('## Inside a registered recycler\n\nA registered recycler is a factory with permission from the Pollution '
           'Control Board. Its workers wear gloves and masks; batteries, lamps and screens are taken out first and kept '
           'apart; the parts are shredded and sorted by machines (magnets for iron, air and water for plastics); the '
           'valuable metals are sent to factories that refine them; and what is left is treated and sent to a place '
           'built for hazardous waste. Every load is weighed and recorded.\n\n')
    md += ('## Green computing\n\n**Green computing** means using computers in ways that harm the environment as '
           'little as possible, from buying to disposal:\n\n'
           '- **Buy green**: choose energy-efficient products that last, can be repaired, and come from makers who take '
           'their old products back.\n'
           '- **Use less power**: switch off the monitor and the computer when they are not in use; use sleep mode.\n'
           '- **Print less**: read on the screen; print on both sides.\n'
           '- **Use it longer**: update, repair and upgrade instead of replacing.\n'
           '- **Dispose of it properly**: the four Rs, and a registered recycler at the end.\n\n')
    md += check2('**1.** Why is informal recycling more dangerous than recycling in a registered unit?\n\n'
                 + answer_box('Gadgets are broken by hand, boards heated and cables burnt without protection, so '
                              'workers and their families breathe and touch the toxic substances; a registered unit '
                              'uses protection and machines and disposes of the rest safely.'),
                 '**2.** Give two habits of green computing a student can follow at home.\n\n'
                 + answer_box('Any two: switch off the monitor and computer when not in use; print less, on both sides; '
                              'repair instead of replacing; give old gadgets to a registered recycler.'))
    write('sometimes-asked-landfill-burning-and-green-computing.md', md)


# ============================================================== P13 Further: the law and the figures
def p_law():
    md = head('Further study: the e-waste law, the disability law, and the figures', 'further study',
              'India\'s E-Waste (Management) Rules, 2022 and the Rights of Persons with Disabilities Act, 2016, as far '
              'as they touch this chapter, and the figures with their year and source')
    md += further_box('Not asked in the exam. The book says only that registered recyclers may process e-waste and '
                      'that schools must provide inclusive education; this page shows where that comes from.')
    md += ('## The E-Waste (Management) Rules, 2022\n\n'
           '- **What and when.** India\'s e-waste law is the **E-Waste (Management) Rules, 2022**, made by the Ministry '
           'of Environment, Forest and Climate Change and published in the Gazette of India on 2 November 2022'
           + fact('E1', 'Ministry of Environment, Forest and Climate Change', '2 Nov 2022') + '. They came into force on '
           '**1 April 2023** and replaced the Rules of 2016' + fact('E2', '1 April 2023', '2016 Rules') + '.\n'
           '- **What counts.** Electrical and electronic equipment, including solar panels, thrown away whole or in '
           'part, and the rejects of manufacturing, refurbishing and repair' + fact('E3', 'solar panels') + '.\n'
           '- **Extended producer responsibility (EPR).** The Rules rest on one idea: the **producer**, the company '
           'that makes a gadget, sells it under its own brand, or imports it' + fact('E16', 'imports') + ', must see '
           'that a fixed amount of e-waste is recycled every year, **only through registered recyclers**'
           + fact('E4', 'extended producer responsibility', 'only through registered recyclers') + '. In plain words: '
           'the company that sells a gadget must pay to have it recycled at the end of its life. A producer must also '
           'make people aware of proper disposal' + fact('E6', 'awareness') + '.\n'
           '- **Registration.** Producers, refurbishers and recyclers must register on an online portal of the Central '
           'Pollution Control Board' + fact('E5', 'register') + ', and collection and processing of e-waste can be '
           'carried out only by registered producers, recyclers and refurbishers' + fact('E14', 'only by registered')
           + '.\n'
           '- **Bulk consumers.** An organisation that used at least 1,000 units of the listed equipment in a year (an '
           'office, a bank, an online seller) is a **bulk consumer**, and must hand its e-waste only to a registered '
           'producer, refurbisher or recycler' + fact('E7', '1,000 units') + '. The Rules give no such duty to a person '
           'at home: for a family, the registered recycler is the right way, not a legal duty.\n'
           '- **Limits on substances.** New equipment may contain lead, mercury, hexavalent chromium and two kinds of '
           'brominated flame retardant only below 0.1% by weight, and cadmium only below 0.01%'
           + fact('E9', '0.1% by weight', 'cadmium 0.01%') + '.\n\n')
    md += ('## The Rights of Persons with Disabilities Act, 2016\n\n'
           '- **The Act.** Published in the Gazette of India on 28 December 2016' + fact('D1', '28 Dec 2016') + '.\n'
           '- **Inclusive education.** Students with and without disability learn together, and the teaching is '
           'adapted to their needs; governments must see that schools provide it' + fact('D3', 'Inclusive education') + '.\n'
           '- **In schools.** Teachers trained in sign language and Braille; Braille, sign language and other ways of '
           'communicating; and, for students with benchmark disabilities, learning materials and assistive devices '
           'free of cost up to the age of 18' + fact('D4', 'up to 18 years') + '.\n'
           '- **Accessible formats.** Content in audio, print and electronic media in accessible formats, with '
           '**audio description, sign language and captions**; everyday electronic goods in **universal design**'
           + fact('D5', 'captions', 'universal design') + '.\n\n')
    md += ('## The figures, with their year and source\n\nFigures change every year; the book prints none. These are '
           'the latest in the official sources saved for this chapter:\n\n'
           '| What | Figure | Year | Source |\n|---|---|---|---|\n'
           '| E-waste produced in the world | About 62 million tonnes; 22.3% documented as formally collected and '
           'recycled | 2022 | WHO fact sheet (2024) |\n'
           '| The world, three years earlier | 17.4% documented as properly collected and recycled | 2019 | WHO (2023) |\n'
           '| E-waste generated in India | 16,01,155 tonnes; 32.92% collected and recycled | 2021–22 | Central Pollution '
           'Control Board, through the Press Information Bureau (2023) |\n'
           '| Producers\' recycling targets in India | 86% met (2,98,393 of 3,46,505 tonnes) | 2024–25 | Central '
           'Pollution Control Board, Annual Report 2024–25 |\n'
           '| E-waste recycled in India\'s informal sector | About 95% (an estimate) | 2021 | WHO (2021) |\n\n'
           + fact('E17', '62 million tonnes', '22.3%', '16,01,155', '32.92%') + fact('E12', '17.4%', '2019')
           + fact('E10', '86%', '2,98,393', '3,46,505') + fact('E11', '95%') +
           'E-waste is **one of the fastest-growing solid waste streams in the world**' + fact('E13', 'fastest-growing')
           + ': the only line about its size that the book prints.\n\n')
    write('beyond-e-waste-law-and-figures.md', md)


# ============================================================== P14 Further: the digital divide
def p_divide():
    md = head('Further study: the digital divide', 'further study',
              'Technology helps only the people who can use it. This page explains the gap between those who can and '
              'those who cannot, in four parts')
    md += further_box('Not in the syllabus, and not asked; it explains why the syllabus asks about gender and '
                      'disability.')
    md += pic('c20-col-divide.png', 'The digital divide: four gaps between people who have technology and people who do not', 900)
    md += ('## What it is\n\nThe **digital divide** is the gap between people who have **devices, a connection and the '
           'skills** to use them, and people who do not. It has four parts:\n\n'
           '| Gap | What it means | What closes it |\n|---|---|---|\n'
           '| **Access** | No device of one\'s own; no network nearby | Public internet centres, school labs, wider networks |\n'
           '| **Cost** | A device or data too costly | Cheaper data; shared and refurbished devices (reuse, 20.2) |\n'
           '| **Skills** | Not knowing how to use it safely and well | Digital literacy classes; teaching at home and school |\n'
           '| **Language** | Content only in a language one cannot read | Apps and sites in Indian languages (Unicode, '
           'Chapter 4); voice input |\n\n'
           '**Digital literacy** is the skill to use digital devices and the internet safely and well: finding '
           'information and judging it, keeping accounts safe (Chapter 19), and behaving well online (Chapter 17).\n\n'
           '**Gender and disability cut across all four gaps.** In many families the shared phone goes first to the '
           'son; a person who cannot see a screen is left out of an app that a screen reader cannot read. That is why '
           'sections 20.3 and 20.4 of the book deal with them.\n\n')
    md += ('## How e-waste and the divide meet\n\nA working phone kept in a drawer helps no one; the same phone, reset '
           'and given away, can give a student her first device. **Reuse** (20.2) closes the cost gap, and keeps one '
           'gadget out of the waste for years.\n\n')
    md += check2('**1.** Name the four gaps of the digital divide.\n\n'
                 + answer_box('Access, cost, skills, language.'),
                 '**2.** How can a school close the skills gap for its students\' parents?\n\n'
                 + answer_box('By holding digital literacy classes: how to use a phone safely, recognise a fraud '
                              'message, pay safely and use government services online.'))
    write('beyond-the-digital-divide.md', md)


# ============================================================== P1 index, P20 end
EXAM = [
    ('more-20-1-e-waste-and-harm.md', 'Online for 20.1: inside a gadget, the six substances, how they enter the body', '20.1'),
    ('more-20-2-proper-disposal.md', 'Online for 20.2: three Rs or four, your data, the two recycling lists, the school drive', '20.2'),
    ('see-it-where-should-it-go.md', 'Where should it go? Thirty old gadgets', '20.2'),
    ('practice-police-files-in-full.md', 'From the Police Files, in full: the phone that was not wiped', '20.2'),
    ('more-20-3-gender-issues.md', 'Online for 20.3: technology and society, RAISE on school cases', '20.3'),
    ('more-20-4-disability-issues.md', 'Online for 20.4: the kinds of disability, the full assistive table', '20.4'),
    ('see-it-hear-the-page.md', 'Hear the page: a passage read aloud; an unlabelled and a labelled button', '20.4'),
    ('see-it-is-this-app-easy-for-everyone.md', 'Is this app easy for everyone? Eight screens', '20.4'),
    ('more-20-5-health-and-ergonomics.md', 'Online for 20.5: each problem, one more habit, the colour posture', '20.5'),
    ('questions/index.md', 'Questions with answers, by type', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 20 cheat sheet (printable A4)', 'the whole chapter'),
    ('revise-remember-it.md', 'Remember it: every memory aid of the chapter, in colour', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 6 exam tips of the chapter', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'the whole chapter'),
    ('revise-chapter-map.md', 'The whole chapter map', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'end of the chapter'),
]
SOMETIMES = [('sometimes-asked-landfill-burning-and-green-computing.md', 'Landfill, burning, informal recycling; '
              'inside a recycler; green computing', '20.1, 20.2')]
FURTHER = [('beyond-e-waste-law-and-figures.md', 'The E-Waste Rules 2022, the disability Act 2016, the figures', '20.2, 20.4'),
           ('beyond-the-digital-divide.md', 'The digital divide: access, cost, skills, language', '20.3')]
GENERATED_LATER = {'revise-chapter-map.md', 'revise-remember-it.md', 'see-it-where-should-it-go.md',
                   'see-it-hear-the-page.md', 'see-it-is-this-app-easy-for-everyone.md', 'homework-sheets.md',
                   'homework-answer-key.md', 'revise-cheat-sheet.md', 'practise-and-revise.md',
                   'revise-exam-bytes.md'}


def p_index():
    def table(rows, cls, label):
        s = '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, t_, sec in rows:
            ok(f in ('questions/index.md', 'glossary.md', 'flashcards.md') or (D / f).exists() or f in GENERATED_LATER,
               f'index links a missing page {f}')
            s += f'| [{t_}]({f}) | <span class="syl-tag syl-tag--{cls}">{label}</span> | {sec} |\n'
        return s + '\n'
    md = ('# Chapter 20: E-waste, Technology and Society\n\nThe online pages of Chapter 20 of *Computer Science with '
          'Python, CBSE Class XI*, in three groups. The tag says whether a page is for the exam.\n\n')
    md += pic('c20-col-rs.png', 'The four Rs as questions, in the order of a gadget\'s life', 900)
    md += ('*The four Rs of section 20.2: reduce, reuse, repair, and recycle last, at a registered recycler.*\n\n')
    md += '## <span class="syl-head syl-head--syllabus"></span>For the exam\n\n' + table(EXAM, 'syllabus', 'In syllabus')
    md += ('## <span class="syl-head syl-head--sometimes"></span>Sometimes asked\n\n'
           + table(SOMETIMES, 'sometimes', 'Sometimes asked'))
    md += ('## <span class="syl-head syl-head--further"></span>Further study (not in syllabus)\n\n'
           + table(FURTHER, 'further', 'Not in syllabus'))
    md += ('## For teachers: this chapter and NCERT\n\nNCERT\'s Class XI Computer Science book has no e-waste, gender or '
           'disability section; its 11.7 teaches the impact on health. NCERT teaches e-waste in its Class XII '
           'Informatics Practices book, chapter 6 (Societal Impacts), 6.8 and 6.9. This book follows the syllabus lines.\n\n'
           '| NCERT | This book |\n|---|---|\n'
           '| XII IP 6.8 E-waste: hazards and management; 6.8.1 environment; 6.8.2 humans | 20.1 |\n'
           '| XII IP 6.8.3 Management of e-waste (reduce, reuse, recycle) | 20.2 (four Rs, with repair) |\n'
           '| XII IP 6.8.4 E-waste management in India | 20.2 (registered recyclers); the law on the Further page |\n'
           '| (not in NCERT) Gender and disability issues | 20.3, 20.4 |\n'
           '| XI CS 11.7 and XII IP 6.9 Impact on health | 20.5 |\n'
           '| XI CS 11.7 the posture measurements (Figure 11.5) and Device Safety | 20.5, printed (NCERT, so in print) |\n'
           '| XI CS chapter 11 exercises 16(a) and 21 | printed as Q7 and Q11, in our words |\n\n')
    md += ('## The pictures in colour\n\n' + pic('c20-col-harm.png', 'Soil, Water, Air, then us', 900)
           + pic('c20-col-mem-v3.png', 'Careful Doctors Save Real Diamonds', 900)
           + pic('c20-col-mem-v6.png', 'Many Teachers Can Include', 900))
    write('index.md', md, foot=False)


def p_end():
    md = head('Practise and revise: Chapter 20', 'the end of the chapter',
              'Questions, homework, revision sheets and flashcards for the whole chapter, and the three See-it pages')
    md += links([
        ('questions/index.md', 'Questions with answers', 'By type: multiple choice, fill in the blanks, true or false, '
         'assertion and reason, short and long answers, case studies, which way is right?, issue and solution'),
        ('see-it-where-should-it-go.md', 'Where should it go?', 'Thirty old gadgets: the right way for each'),
        ('see-it-hear-the-page.md', 'Hear the page', 'Read aloud by your own browser; nothing is sent'),
        ('see-it-is-this-app-easy-for-everyone.md', 'Is this app easy for everyone?', 'Eight screens: who is blocked?'),
        ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
        ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
        ('revise-remember-it.md', 'Remember it', 'Every memory aid, in colour: Soil-Water-Air, the four Rs, Careful '
         'Doctors, People-Planet-Pocket, RAISE, Many Teachers Can Include, head to toe'),
        ('revise-exam-bytes.md', 'Exam Bytes', 'The 6 exam tips printed in the chapter, in one place'),
        ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
        ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
        ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes'),
    ])
    write('practise-and-revise.md', md, foot=False)



def exam_bytes():
    """O-H of plan v5-1: the 2 Exam Bytes of book v5, in section order (as Chapters 6-19)."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(20)
    import re
    from ch20_common import chapter_md
    md5 = chapter_md()
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', md5, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            mt = re.match(r'\*\*(.+?)\*\* ?(.*)', m.group(2), re.S)
            ok(mt and re.match(r'20\.\d ', sec), m.group(2)[:40])
            blocks.append((sec.split()[0], mt.group(1), mt.group(2).strip()))
    ok([b[0] for b in blocks] == ['20.3', '20.5'], blocks)
    t = ('# Revise: Exam Bytes of Chapter 20\n\n*Chapter 20 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are both of them, by the section of the book they belong '
         'to.*\n\n')
    for s_, title, body in blocks:
        t += f'## Section {s_}: {title.rstrip(".:,?")}\n\n{body}\n\n'
    t += 'Each Exam Byte is also a card on the [flashcards page](flashcards.md).\n\n'
    write('revise-exam-bytes.md', t)


p_20_1()
p_20_2()
p_20_3()
p_20_4()
p_20_5()
p_police()
p_sometimes()
p_law()
p_divide()
p_index()
p_end()
exam_bytes()
print('pages:', checks[0], 'checks, 0 wrong')
