"""Chapter 20 questions by type, online (8 Dec 2026; online plan ch20-online-plan-v3-1.md, P16, D14; NCERT's
exercises in our own words). About 180 questions on 9 pages in
book/unit-3/020-ch20-e-waste-technology-and-society/questions/. Every question has its answer with the reason.
MCQ answers are placed by a seeded shuffle (spread over (a)-(d)); every option set is checked for repeats; true/false
about half true; assertion-reason answers use all four letters. None repeats a printed question (rule 6.37). No company,
brand or app names; people-first words; no "polluter pays", Environment (Protection) Act or right to repair (all checked
by ch20_common.page_check). Facts from outside the printed chapter are asserted against the facts file with fact().
22 Dec 2026, book v5: 18 items that repeat a printed item replaced (V5 below; plan ch20-online-plan-v5-1.md).
Run from the repository root:  python tools/ch20_typed_questions.py"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch20_common import D, checks, fact, not_printed, ok, page_check, printed_questions  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
PRINTED = printed_questions()
ok(len(PRINTED) >= 25, f'printed questions found: {len(PRINTED)}')
TITLE = 'Chapter 20: E-waste, Technology and Society'

# outside facts used below, each checked against ch20-facts-checked-v1-1.md
fact('E1', 'E-Waste (Management) Rules, 2022')
fact('E2', '1 April 2023')
fact('E4', 'extended producer responsibility')
fact('E7', '1,000 units')
fact('E8', 'Refurbisher')
fact('D1', 'Rights of Persons with Disabilities Act, 2016')
fact('D6', 'Universal design')
fact('C2', 'collection corner')
fact('C3', "parent's consent")
fact('C5', 'must not open, break or dismantle')
fact('H2', 'fluorescent lamps')


def page(name, title, intro, body, n):
    head = (f'# {TITLE}: {title} ({n})\n\n*Chapter 20 · Questions (online). {intro} The difficulty (E easy, M medium, '
            'H hard) and the section of the book are given in brackets. None of these repeats a question printed in '
            'the book.*\n\n')
    text = head + body + ('\n---\n\n*Facts from outside the book (the E-Waste (Management) Rules, 2022; the Rights of '
                          'Persons with Disabilities Act, 2016; CBSE\'s circular on school collection drives) were '
                          'checked on 8 December 2026 against their official texts.*\n')
    page_check(name, text)
    (Q / name).write_text(text, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


# ============================================================== 01 MCQ (40)
MCQ = [
    ('Which of these is e-waste?', 'a charger thrown away because its cable is cut',
     ['a torn shirt', 'a broken plastic chair', 'an empty juice carton'],
     'It is electrical equipment thrown away; the others have no electronics.', 'E', '20.1'),
    ('A gadget that still works can become e-waste when it is', 'replaced by a newer one and put away',
     ['charged overnight', 'kept in a cover', 'updated'], 'Broken, outdated or simply replaced: all three.', 'E', '20.1'),
    ('Which of these is a valuable metal recovered from a phone?', 'gold', ['mercury', 'cadmium', 'lead'],
     'The other three are the toxic substances.', 'E', '20.1'),
    ('Which of these is a toxic substance found in e-waste?', 'mercury', ['copper', 'aluminium', 'silver'],
     'Copper, aluminium and silver are recovered and used again.', 'E', '20.1'),
    ('Lead, mercury and cadmium in e-waste harm mainly the', 'brain, kidneys and bones',
     ['hair and nails', 'teeth only', 'skin colour only'], 'As section 20.1 says.', 'M', '20.1'),
    ('In a landfill, rain makes the toxic substances of e-waste', 'leach into the soil and ground water',
     ['turn into gold', 'disappear', 'become harmless at once'], 'Leach means seep out.', 'E', '20.1'),
    ('Burning cables in the open to get the copper mainly pollutes the', 'air', ['screen', 'battery', 'keyboard'],
     'The smoke carries toxic fumes and dust.', 'E', '20.1'),
    ('Who is harmed most by e-waste dumped or burnt carelessly?', 'children living near the site',
     ['the shop that sold the gadget', 'the gadget\'s maker', 'nobody'],
     'Children take in the substances most easily.', 'M', '20.1'),
    ('E-waste grows so fast mainly because gadgets are', 'used for a short time and replaced cheaply',
     ['made of wood', 'never sold', 'too heavy to carry'], 'One of the fastest-growing kinds of waste.', 'E', '20.1'),
    ('Handling e-waste so that it causes the least harm, from buying to final disposal, is', 'e-waste management',
     ['e-commerce', 'ergonomics', 'encryption'], 'The book\'s definition.', 'E', '20.2'),
    ('Which of the four Rs keeps a working gadget in use by someone else?', 'reuse', ['reduce', 'recycle', 'repair'],
     'Give, sell or exchange it.', 'E', '20.2'),
    ('Replacing only the cracked screen of a phone is an example of', 'repair', ['reduce', 'recycle', 'landfilling'],
     'The rest of the phone stays in use.', 'E', '20.2'),
    ('Not buying a second pen drive and storing files online instead is', 'reduce', ['reuse', 'repair', 'recycle'],
     'One gadget fewer is made at all.', 'E', '20.2'),
    ('Before giving an old phone away, you should first', 'back up, sign out and reset it to factory settings',
     ['break its screen', 'remove its battery with a knife', 'paint it'], 'So that your data does not go with it.', 'E',
     '20.2'),
    ('A gadget repaired, cleaned and sold again at a lower price is called', 'refurbished',
     ['recycled', 'dismantled', 'segregated'], 'Many books count it under reuse.', 'E', '20.2'),
    ('In recycling, removing batteries, lamps and screens first happens during', 'dismantling',
     ['collection', 'recovery', 'safe disposal'], 'Dangerous parts come out first.', 'M', '20.2'),
    ('Sorting the parts into metals, plastics and glass is', 'segregation', ['collection', 'recovery', 'reduce'],
     'The third step.', 'E', '20.2'),
    ('Which recycling step sends copper and gold back to factories?', 'recovery',
     ['collection', 'segregation', 'dismantling'], 'The fourth step: materials recovered.', 'E', '20.2'),
    ('The first step of recycling e-waste is', 'collection', ['recovery', 'dismantling', 'safe disposal'],
     'It must first reach the recycler.', 'E', '20.2'),
    ('In India, e-waste may be processed only by', 'registered recyclers', ['any scrap dealer', 'any shop', 'anyone who pays'],
     'Registration with the Pollution Control Board.', 'E', '20.2'),
    ('India\'s law on e-waste is the', 'E-Waste (Management) Rules, 2022',
     ['Information Technology Act, 2000', 'Copyright Act, 1957', 'Digital Personal Data Protection Act, 2023'],
     'The Ministry of Environment made them; the others are about other things.', 'M', '20.2'),
    ('The E-Waste (Management) Rules, 2022 came into force on', '1 April 2023',
     ['1 January 2022', '15 August 2020', '2 October 2016'], 'They replaced the 2016 Rules.', 'H', '20.2'),
    ('Under extended producer responsibility, the gadget\'s maker must', 'see that a fixed amount of e-waste is recycled each year',
     ['repair every gadget free for ever', 'buy back every gadget at full price', 'stop making gadgets'],
     'The maker stays responsible after the sale.', 'M', '20.2'),
    ('A school e-waste drive hands what it collects to', 'a registered recycler',
     ['the nearest scrap dealer', 'the school canteen', 'a landfill'], 'Never to unorganised scrap dealers.', 'E', '20.2'),
    ('Which is a benefit of e-waste management for the "pocket"?', 'valuable metals are recovered, so less is mined',
     ['gadgets cost more', 'screens get bigger', 'batteries last for ever'], 'People, planet, pocket.', 'M', '20.2'),
    ('A swollen battery should be', 'kept apart, never opened, and given to a registered recycler',
     ['charged once more', 'pressed flat', 'put in the household dustbin'], 'It can catch fire.', 'M', '20.2'),
    ('A fixed, unfair idea of what boys or girls are good at is a', 'gender stereotype',
     ['role model', 'firewall', 'caption'], 'For example "computers are for boys".', 'E', '20.3'),
    ('A woman engineer talking to a school\'s coding club acts as a', 'role model',
     ['stereotype', 'screen reader', 'recycler'], 'A person whose example others want to follow.', 'E', '20.3'),
    ('Fewer girls choosing computer science is called', 'under-representation',
     ['refurbishment', 'segregation', 'ergonomics'], 'Fewer than their share.', 'M', '20.3'),
    ('In a pair at the computer, the fairest arrangement is', 'rotating roles at fixed times',
     ['the boy types, the girl watches', 'the faster typist always types', 'each works alone without talking'],
     'Both get practice.', 'E', '20.3'),
    ('A device or program that helps a person with a disability use a computer is', 'assistive technology',
     ['malware', 'a firewall', 'a landfill'], 'Assist means help.', 'E', '20.4'),
    ('Voice typing helps most a person who', 'cannot use the hands easily', ['cannot hear', 'has no internet',
                                                                             'types very fast'],
     'It types what is spoken.', 'E', '20.4'),
    ('Captions help most a person who', 'cannot hear', ['cannot see', 'cannot walk', 'has a slow phone'],
     'They show spoken words as text.', 'E', '20.4'),
    ('Students with and without disability learning together is', 'inclusive education',
     ['special education only', 'home schooling', 'distance learning'], 'The teaching is adapted to their needs.', 'E',
     '20.4'),
    ('India\'s law on the rights of persons with disabilities is the', 'Rights of Persons with Disabilities Act, 2016',
     ['IT Act, 2000', 'E-Waste Rules, 2022', 'Copyright Act, 1957'], 'It asks schools for inclusive education.', 'M',
     '20.4'),
    ('Products usable by all people as far as possible, without adaptation, follow', 'universal design',
     ['open source', 'refurbishment', 'ergonomics only'], 'Designed for everyone from the start.', 'H', '20.4'),
    ('A ramp and wide doors at the computer lab fix which kind of issue?', 'infrastructure',
     ['materials', 'curriculum', 'gender'], 'Many Teachers Can Include: I is infrastructure.', 'E', '20.4'),
    ('At a computer the eyes should look', 'slightly down at the screen', ['up at the screen', 'sideways',
                                                                            'straight at a bright window'],
     'The screen just below eye level.', 'E', '20.5'),
    ('Typing with bent wrists for hours mainly causes', 'pain in the wrists and fingers', ['eye strain', 'hair loss',
                                                                                         'a fever'],
     'Keep the wrists straight.', 'E', '20.5'),
    ('Fixed screen-free times and outdoor games help prevent', 'addiction, stress and obesity',
     ['e-waste', 'captions', 'refurbishment'], 'Too much time online is the cause.', 'E', '20.5'),
]


def mcq():
    body = ''
    letters = 'abcd'
    spots = [0] * 4
    places = [0, 1, 2, 3] * (len(MCQ) // 4 + 1)
    random.Random(20).shuffle(places)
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
    ('E-waste is short for ______ waste.', 'Electronic', 'Electrical and electronic equipment thrown away.', 'E', '20.1'),
    ('A substance able to harm people, animals or the environment is called ______.', 'Hazardous',
     'Toxic means poisonous; hazardous is wider.', 'E', '20.1'),
    ('A place where waste is buried in the ground is a ______.', 'Landfill', 'Rain makes e-waste leach there.', 'E',
     '20.1'),
    ('When toxic substances seep out of buried waste into the soil, we say they ______.', 'Leach',
     'Then they reach ground water.', 'M', '20.1'),
    ('Lead, mercury and ______ are three toxic substances in e-waste.', 'Cadmium', 'The book names these three.', 'E',
     '20.1'),
    ('The first of the four Rs is ______.', 'Reduce', 'Making less e-waste is best.', 'E', '20.2'),
    ('Giving a working phone to a cousin is ______.', 'Reuse', 'Someone else uses it.', 'E', '20.2'),
    ('A gadget repaired, cleaned and sold again is called ______.', 'Refurbished', 'It is used again.', 'E', '20.2'),
    ('Taking gadgets apart, dangerous parts first, is the recycling step called ______.', 'Dismantling',
     'The second step.', 'E', '20.2'),
    ('Sorting parts into metals, plastics and glass is called ______.', 'Segregation', 'The third step.', 'E', '20.2'),
    ('Getting copper, gold and silver back from e-waste is called ______.', 'Recovery', 'The fourth step.', 'E', '20.2'),
    ('In India, e-waste may be processed only by ______ recyclers.', 'Registered',
     'Registered with the Pollution Control Board.', 'E', '20.2'),
    ('India\'s e-waste law, the E-Waste (Management) Rules, was made in the year ______.', '2022',
     'In force from 1 April 2023.', 'M', '20.2'),
    ('The idea that a gadget\'s maker stays responsible for recycling it is called extended ______ responsibility.',
     'Producer', 'EPR: the producer must meet a recycling target.', 'M', '20.2'),
    ('A school\'s e-waste drive keeps old electronics in a secure, dry ______ corner.', 'Collection',
     'Then a registered recycler takes them.', 'M', '20.2'),
    ('Students bring old gadgets to the school drive only with a ______\'s consent.', 'Parent',
     'The gadget belongs to the family.', 'M', '20.2'),
    ('Nine boys and one girl applying for an internship shows the ______ of girls in computing.',
     'Under-representation', 'Fewer than their share.', 'M', '20.3'),
    ('"Computers are for boys" is an example of a gender ______.', 'Stereotype', 'A fixed, unfair idea.', 'E', '20.3'),
    ('A ______ reads aloud the text, buttons and menus on a screen.', 'Screen reader', 'For a person who cannot see.',
     'E', '20.4'),
    ('Making a device, an app or a place usable by everyone is called ______.', 'Accessibility',
     'Including people with disabilities.', 'E', '20.4'),
    ('Students with and without disability learning together is ______ education.', 'Inclusive',
     'Teaching adapted to their needs.', 'E', '20.4'),
    ('A keyboard with raised dots for a person who cannot see is a ______ keyboard.', 'Braille',
     'One of the materials and aids.', 'E', '20.4'),
    ('Tired, dry or watering eyes after long screen use are called eye ______.', 'Strain', 'Breaks help.', 'E', '20.5'),
    ('At a computer the elbows should be bent at a ______ angle.', 'Right', '90 degrees, with straight wrists.', 'E',
     '20.5'),
    ('The screen should be about an ______\'s length away from the eyes.', 'Arm', 'Read the figure head to toe.', 'E',
     '20.5'),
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
    ('A remote-control toy with a battery inside becomes e-waste when thrown away.', True,
     'It is electrical equipment.', 'E', '20.1'),
    ('A gadget is e-waste only when it is broken.', False, 'Outdated or replaced gadgets become e-waste too.', 'E',
     '20.1'),
    ('The toxic substances in a phone harm the user while it is whole and in use.', False,
     'They stay sealed inside; the harm begins when it is dumped or burnt.', 'M', '20.1'),
    ('E-waste contains both valuable and hazardous materials.', True, 'Gold and copper; lead and mercury.', 'E', '20.1'),
    ('Toxic substances from a landfill can reach our food.', True, 'Through ground water, wells, crops and fish.', 'E',
     '20.1'),
    ('Burning cables in the open is a safe way to recover copper.', False, 'The smoke carries toxic fumes.', 'E',
     '20.1'),
    ('Reduce means buying a gadget only when you need it.', True, 'And looking after it so it lasts.', 'E', '20.2'),
    ('Recycling uses no energy at all.', False, 'It uses energy; that is one reason reuse comes first.', 'M', '20.2'),
    ('A factory reset should be done before you give a phone away.', True, 'After a backup and signing out.', 'E',
     '20.2'),
    ('Keeping old phones in a drawer for years is the best way to manage e-waste.', False,
     'They become harder to reuse and batteries may swell.', 'E', '20.2'),
    ('Repair comes before recycling in the order of preference.', True, 'Reduce, reuse, repair, recycle.', 'E', '20.2'),
    ('Some books count repair inside reuse and give only three Rs.', True, 'Both lists describe the same idea.', 'E',
     '20.2'),
    ('Safe disposal is the first step of recycling.', False, 'It is the last; collection is first.', 'E', '20.2'),
    ('A scrap dealer who pays a good price is a registered recycler.', False,
     'Payment says nothing about registration.', 'E', '20.2'),
    ('Under India\'s E-Waste Rules, a maker of gadgets has a yearly recycling target.', True,
     'Extended producer responsibility.', 'M', '20.2'),
    ('Students should open old devices at school to take out the batteries.', False,
     'Students must not open, break or dismantle devices.', 'M', '20.2'),
    ('A school\'s e-waste drive may give its collection to any scrap dealer.', False,
     'Only to authorised recyclers, never to unorganised scrap dealers.', 'E', '20.2'),
    ('Fewer girls choose computer science because of differences in opportunity and encouragement.', True,
     'Not ability.', 'E', '20.3'),
    ('Role models help girls see that computing is for everyone.', True, 'Talks by women engineers, for example.', 'E',
     '20.3'),
    ('Giving the shared family computer first to the son is fair.', False,
     'It gives girls less access and less practice.', 'E', '20.3'),
    ('Girls are more often targets of trolls and bullies online.', True, 'Safe spaces and reporting help.', 'M', '20.3'),
    ('A person with a disability is kept out only by their own difficulty.', False,
     'The difficulty together with the barriers around them.', 'M', '20.4'),
    ('A screen reader can read aloud a button that has no text label.', False,
     'It can only say "button".', 'E', '20.4'),
    ('Voice typing types what is spoken.', True, 'It helps a person who cannot use the hands easily.', 'E', '20.4'),
    ('Every modern phone has built-in accessibility settings.', True,
     'Larger text, high contrast, magnifier, read-aloud, captions, voice typing.', 'E', '20.4'),
    ('Accessibility features help only people with a disability.', False,
     'Larger text and captions help everyone at times.', 'M', '20.4'),
    ('Ergonomics is about recycling old computers.', False, 'It is about safe and comfortable workplaces.', 'E', '20.5'),
    ('Bending over a phone for hours can cause neck pain.', True, 'Keep the screen at the right height.', 'E', '20.5'),
    ('The feet should hang freely below a high chair.', False, 'Flat on the floor, or on a footrest.', 'E', '20.5'),
    ('Looking at something far away from time to time reduces eye strain.', True, 'The eyes relax.', 'E', '20.5'),
]


def true_false():
    body = ''
    for k, (q, a, why, d, s) in enumerate(TF, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q}{tag(d, s)}\n\n**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n'
    ok(len(TF) == 30 and 12 <= sum(1 for t in TF if t[1]) <= 18)
    return page('03-true-false.md', 'True or false', 'One mark each.', body, len(TF))


# ============================================================== 04 assertion and reason (15)
AR = [
    ('E-waste should not be put in the household dustbin.', 'In a landfill its toxic substances can leach into soil and water.',
     'a', 'R is the reason for A.', '20.1'),
    ('E-waste is one of the fastest-growing kinds of waste.', 'Gadgets are used for a short time and replaced cheaply.',
     'a', 'Short use and cheap replacement make it grow.', '20.1'),
    ('A phone contains gold.', 'Gold is a toxic substance.', 'c', 'Gold is valuable, not toxic.', '20.1'),
    ('Reuse comes before recycle.', 'Recycling recovers copper and gold.', 'b',
     'Both true, but R does not say why reuse is better (a working gadget saves more than its materials).', '20.2'),
    ('A phone should be reset to factory settings before it is sold.', 'A reset removes your accounts and data from it.',
     'a', 'That is the reason.', '20.2'),
    ('Dismantling comes before segregation.', 'Parts can be sorted only after the gadget is taken apart.', 'a',
     'The order follows from R.', '20.2'),
    ('Only registered recyclers may process e-waste.', 'Unregistered dealers often burn cables for the copper.', 'a',
     'Unsafe methods are why registration is required.', '20.2'),
    ('Landfilling is the best way to deal with e-waste.', 'Landfills keep e-waste away from homes for ever.', 'd',
     'A is false; R is false too, since it leaches into ground water.', '20.2'),
    ('Under extended producer responsibility, the maker must see that e-waste is recycled.',
     'The maker sells the gadget, so it shares responsibility for its end.', 'a', 'That is the idea of EPR.', '20.2'),
    ('Fewer girls choose computer science.', 'Girls are less able at computing.', 'c',
     'A is true; R is false: the gap is in opportunity, not ability.', '20.3'),
    ('Rotating roles in pair work helps girls in the computer lab.', 'Both partners then get time at the keyboard.',
     'a', 'R explains A.', '20.3'),
    ('Captions make a video accessible to a person who cannot hear.', 'Captions show spoken words as text.', 'a',
     'R explains A.', '20.4'),
    ('A ramp makes a computer lab accessible to a wheelchair user.', 'A screen reader reads the screen aloud.', 'b',
     'Both true; R is about another difficulty.', '20.4'),
    ('Ergonomics reduces eye strain and back pain.', 'Ergonomics designs workplaces to be safe and comfortable.', 'a',
     'That design is why it reduces strain.', '20.5'),
    ('Sitting close to a bright screen for hours is healthy.', 'Eye strain comes from staring at the glare of a screen.',
     'd', 'A is false; R is true.', '20.5'),
]


def assertion_reason():
    body = ('*(a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is '
            'false. (d) A is false, R is true.*\n\n')
    for k, (a, r, ans, why, s) in enumerate(AR, 1):
        not_printed(a, PRINTED)
        body += (f'**Q{k}.** **A:** {a} **R:** {r}{tag("M", s)}\n\n**Answer.** ({ans}). *Why:* {why}\n\n')
    ok(len(AR) == 15 and set(x[2] for x in AR) == set('abcd'))
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(AR))


# ============================================================== 05 short answer (20)
SHORT = [
    ('When does a gadget become e-waste? Give three situations.', 'When it breaks and cannot be repaired; when it becomes '
     'outdated (too slow, no longer updated); when it is replaced by a newer one and put away.', 'E', '20.1'),
    ('Name two valuable and two toxic materials in e-waste.', 'Valuable: copper, gold, silver, platinum, aluminium (any '
     'two). Toxic: lead, mercury, cadmium (any two).', 'E', '20.1'),
    ('How do the toxic substances of dumped e-waste reach people?', 'They leach from landfills into soil and ground water, '
     'then into wells, crops and fish; smoke from burning carries them into the air. People eat, drink and breathe them in.',
     'M', '20.1'),
    ('Why are workers at unregistered scrap yards at risk?', 'They break gadgets with bare hands and burn cables in the '
     'open, so they breathe toxic fumes and dust and touch the substances.', 'M', '20.1'),
    ('What should you do to a phone before you give it away?', 'Back it up, sign out of every account, remove the SIM and '
     'memory cards, and reset it to factory settings.', 'E', '20.2'),
    ('Why does recycling come last among the four Rs?', 'Recycling saves only the materials and uses energy; a gadget '
     'used again (reused or repaired) saves far more.', 'M', '20.2'),
    ('Give two examples of reduce.', 'Any two: do not buy a gadget you do not need; look after a gadget so it lasts; keep '
     'files online instead of buying another pen drive; keep using a phone with a scratch.', 'E', '20.2'),
    ('What is a refurbished gadget?', 'A used gadget repaired, cleaned and sold again, usually at a lower price.', 'E',
     '20.2'),
    ('What happens in the dismantling step of recycling, and why are some parts removed first?', 'Trained workers take the '
     'gadgets apart; dangerous parts such as batteries, lamps and screens are removed first so that they do not break or '
     'leak.', 'M', '20.2'),
    ('What does "extended producer responsibility" mean?', 'Under the E-Waste (Management) Rules, 2022, the maker of a '
     'gadget stays responsible after the sale: it must see that a fixed amount of e-waste is recycled each year, through '
     'registered recyclers only.', 'H', '20.2'),
    ('Why may a school not give its collected e-waste to a scrap dealer?', 'Only registered (authorised) recyclers may '
     'process e-waste; a dealer may break it by hand or burn it, which harms people and the environment.', 'E', '20.2'),
    ('Write two rules a school must follow in an e-waste collection drive.', 'Any two: students bring gadgets only with a '
     'parent\'s consent; students and staff must not open, break or dismantle devices; damaged batteries and broken lamps '
     'are not handled by children; the collection goes only to an authorised recycler.', 'M', '20.2'),
    ('What is a gender stereotype? Give one example from computing.', 'A fixed, unfair idea of what boys or girls are good '
     'at or should do. Example: "computers are for boys".', 'E', '20.3'),
    ('How do role models help girls in computing?', 'Seeing women engineers and programmers shows girls that computing is '
     'for them too, and builds interest and confidence.', 'E', '20.3'),
    ('Why do girls often have less practice on computers than boys?', 'At home the shared phone or computer often goes '
     'first to the son, and in class boys often take the keyboard in pairs.', 'M', '20.3'),
    ('What is the difference between assistive technology and accessibility?', 'Assistive technology is a device or '
     'program a person uses (a screen reader); accessibility is how the device, app or place is made so that everyone can '
     'use it (labelled buttons, a ramp).', 'H', '20.4'),
    ('Why did the store\'s payment screen fail a blind customer, and what fixed it?', 'Its buttons were pictures with no '
     'text, so the screen reader said only "button". Giving every button a text label fixed it.', 'M', '20.4'),
    ('Name four built-in accessibility settings on a phone.', 'Any four: larger text, high contrast, magnifier, read-aloud '
     '(screen reader), captions, voice typing.', 'E', '20.4'),
    ('Give two health problems caused by long use of screens, with a prevention for each.', 'Any two: eye strain: breaks '
     'and looking far away; neck and back pain: screen at the right height, a supporting chair; wrist pain: straight '
     'wrists, keyboard at elbow height.', 'E', '20.5'),
    ('Describe the correct position of the wrists, knees and feet at a computer.', 'Wrists straight; knees bent at a right '
     'angle; feet flat on the floor or on a footrest.', 'E', '20.5'),
]


def short_answer():
    body = ''
    for k, (q, a, d, s) in enumerate(SHORT, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [2]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    ok(len(SHORT) == 20)
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, len(SHORT))


# ============================================================== 06 long answer (8)
LONG = [
    ('Explain why e-waste is harmful. Describe how its toxic substances reach people, and who is harmed most.', [
        '**What it holds:** valuable metals (copper, gold, silver) and toxic substances (lead, mercury, cadmium).',
        '**Landfill:** rain makes the substances leach into soil and ground water; from there they reach wells, crops and fish.',
        '**Burning:** cables burnt for copper send toxic fumes and fine dust into the air.',
        '**Into people:** by eating, drinking and breathing; they harm the brain, kidneys and bones.',
        '**Most harmed:** workers who break gadgets by hand, families nearby, and above all children.'], '20.1'),
    ('Explain the four Rs of e-waste management in their order of preference, with one example of each. Why is this '
     'order followed?', [
        '**Reduce:** buy only what you need (no second pen drive; store files online).',
        '**Reuse:** give or sell a working phone, after a backup and factory reset.',
        '**Repair:** replace a cracked screen or a weak battery instead of the whole phone.',
        '**Recycle:** a dead laptop goes to a registered recycler.',
        '**Why this order:** the earlier ways keep the whole gadget in use; recycling saves only the materials and uses energy.'],
     '20.2'),
    ('Describe the five steps by which a registered recycler handles e-waste, and give the memory aid for them.', [
        '**Collection** from homes, schools, offices and shops.',
        '**Dismantling** by trained workers; batteries, lamps and screens first.',
        '**Segregation** into metals, plastics and glass (shredded where needed).',
        '**Recovery** of copper, gold, silver, aluminium, iron and plastics for factories.',
        '**Safe disposal** of the rest in places built for hazardous waste.',
        '**Memory aid:** Careful Doctors Save Real Diamonds.'], '20.2'),
    ('Your school is starting an e-waste collection drive. Plan it in five points.', [
        'Set up a secure, dry **collection corner** for old phones, chargers, cables, calculators and keyboards.',
        'Ask students to check their homes and bring gadgets **with a parent\'s consent**, data erased.',
        '**Safety:** no one opens, breaks or dismantles a device; damaged batteries and broken lamps are not handled by children.',
        'Hand everything only to a **registered recycler**, never to a scrap dealer.',
        'Get a **handover receipt** and a recycling certificate; share what was collected to raise awareness.'], '20.2'),
    ('Discuss the gender issues in teaching and using computers, and suggest a remedy for each.', [
        '**Role models are few:** invite women engineers; use examples that show everyone.',
        '**Access at home is less:** give equal lab time at school.',
        '**Interest and confidence are low:** coding clubs and contests.',
        '**Stereotypes:** teachers and parents show that computing is for everyone.',
        '**Encouragement in class is less:** mixed pairs with rotating roles. (RAISE)'], '20.3'),
    ('Describe the disability issues in teaching computers under four headings, with a solution for each.', [
        '**Materials and aids** missing: a budget for screen readers, Braille keyboards, captioned videos.',
        '**Teachers** not trained: train every teacher in the assistive tools; employ special-needs teachers.',
        '**Curriculum and tools** assume sight and a mouse: choose tools that work with a keyboard and a screen reader; allow other ways to answer.',
        '**Infrastructure:** a ramp, wide doors, adjustable desks.',
        '**Memory aid:** Many Teachers Can Include (the four legs of the table).'], '20.4'),
    ('What is accessibility? Explain with four examples how an app can be made accessible.', [
        '**Accessibility:** making a device, an app or a place usable by everyone, including people with disabilities.',
        'A **text label** on every button and picture, so a screen reader can read it.',
        '**Captions** on every video.',
        'Meaning never carried by **colour alone** ("Sold out" written, not only a red dot).',
        '**Large buttons** with space between them, for shaky hands.'], '20.4'),
    ('What is ergonomics? Describe the correct posture at a computer from head to toe, and two healthy habits.', [
        '**Ergonomics:** designing and arranging a workplace, its furniture and equipment so that it is safe and comfortable.',
        '**Head to toe:** eyes slightly down at the screen, an arm\'s length away; head and neck upright; back upright and supported; elbows at a right angle, wrists straight; knees at a right angle; feet flat.',
        '**Habit 1:** regular breaks, looking at something far away.',
        '**Habit 2:** fixed screen-free times, outdoor games and friends (against addiction, stress and obesity).'], '20.5'),
]


def long_answer():
    body = ''
    for k, (q, pts, s) in enumerate(LONG, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [5]{tag("M", s)}\n\n**Answer.**\n\n' + ''.join(f'- {p}\n' for p in pts) + '\n'
    ok(len(LONG) == 8)
    return page('06-long-answer.md', 'Long-answer questions', 'Five marks each.', body, len(LONG))


# ============================================================== 07 case studies (12)
CASE = [
    ('Meera\'s family has five old phones in a drawer: two work, one has a cracked screen, two are dead. What should '
     'happen to each?', 'The two working ones: back up, reset and give or sell (reuse). The cracked one: replace the '
     'screen (repair). The two dead ones: a registered recycler or the school\'s collection corner (recycle).', '20.2'),
    ('A shop offers Rohan ₹200 for his old laptop and a bag of cables, "to sell the copper". Should he accept? Why?',
     'No, unless the shop is a registered recycler or refurbisher: an unregistered dealer may burn the cables for copper, '
     'harming workers and neighbours. He should take them to a registered recycler or a take-back point.', '20.2'),
    ('Aditi wants to buy a new phone because a new model has just come out; hers works well. What would you advise, and '
     'which R is this?', 'Keep using her phone: buying only what she needs is **reduce**, the best of the four Rs.',
     '20.2'),
    ('A school collects 40 kg of e-waste. A teacher asks students to open the old monitors to see what is inside. What is '
     'wrong?', 'Students must not open, break or dismantle devices; old picture-tube monitors and damaged batteries are '
     'dangerous. The collection should go, unopened, to a registered recycler.', '20.2'),
    ('An office replaces 30 working computers with new ones. Suggest a responsible plan.', 'Erase the data; give or sell '
     'the working computers to schools or staff (reuse); repair what can be repaired; send only the dead ones to a '
     'registered recycler and keep the receipt.', '20.2'),
    ('In a coding club, the teacher notices that girls rarely ask questions and boys always present the projects. Suggest '
     'three steps.', 'Rotate roles (presenting, typing, guiding) at fixed times; invite a woman engineer as a role model; '
     'encourage every student by name and give girls equal lab time.', '20.3'),
    ('A parent says, "My son needs the laptop more; my daughter will study something else." Which issue is this, and '
     'how can the school help?', 'Less access at home, from a stereotype. The school can give equal lab time, run '
     'coding clubs, and talk to parents about computing being for everyone.', '20.3'),
    ('Ishaan, who cannot see, joins Class XI computer science. List what the school should provide.', 'A screen reader '
     'and a Braille keyboard; files a screen reader can read; a teacher trained in the tools; programs that work with a '
     'keyboard; other ways to answer where a diagram is asked.', '20.4'),
    ('Farah cannot hear. The teacher plays video lessons in class. What should change?', 'Every video needs captions, and '
     'notes should be given in writing; the teacher can learn some sign language or the school can arrange an '
     'interpreter.', '20.4'),
    ('A new student uses a wheelchair; the lab is on the first floor with a narrow door. What issue is this, and the '
     'solution?', 'Infrastructure: a ramp or lift, a wide door and an adjustable desk.', '20.4'),
    ('Riya studies on her phone in bed for four hours every night and now has neck pain and tired eyes. Advise her.',
     'Sit at a table with the screen at eye level, an arm\'s length away; take breaks and look far away; fix screen-free '
     'times before sleep.', '20.5'),
    ('A cyber café has low chairs and high desks; users complain of wrist pain. Using ergonomics, suggest two changes.',
     'Adjustable chairs so the elbows are at a right angle and the feet flat; the keyboard at elbow height so the wrists '
     'stay straight.', '20.5'),
]


def case_study():
    body = ''
    for k, (q, a, s) in enumerate(CASE, 1):
        not_printed(q, PRINTED)
        body += f'**Q{k}.** {q} [3]{tag("M", s)}\n\n**Answer.** {a}\n\n'
    ok(len(CASE) == 12)
    return page('07-case-study.md', 'Case studies', 'Three marks each.', body, len(CASE))


# ============================================================== 08 which way is right? (15)
WAY = [
    ('An old phone that works: (a) household dustbin (b) give it, after a reset (c) burn it', '(b)',
     'Reuse comes before recycling.'),
    ('A swollen battery: (a) charge it once more (b) keep it apart and give it to a registered recycler (c) press it flat',
     '(b)', 'Never open or charge it.'),
    ('A dead laptop: (a) scrap dealer who pays most (b) registered recycler (c) landfill', '(b)',
     'Only registered recyclers may process e-waste.'),
    ('A cracked phone screen: (a) buy a new phone (b) replace the screen (c) throw it away', '(b)', 'Repair first.'),
    ('A box of cut cables: (a) burn them for the copper (b) registered recycler (c) household dustbin', '(b)',
     'Burning releases toxic fumes.'),
    ('A burnt-out fluorescent lamp: (a) break it into the bin (b) a collection point or registered recycler (c) bury it '
     'in the garden', '(b)', 'It contains mercury.'),
    ('A second pen drive "just in case": (a) buy it (b) store files online instead (c) buy two', '(b)', 'Reduce.'),
    ('A working camera nobody uses: (a) keep it for ever (b) sell or give it (c) recycle it at once', '(b)',
     'Reuse while it works.'),
    ('An old phone before selling: (a) sell as it is (b) back up, sign out, remove cards, reset (c) delete only photos',
     '(b)', 'All four steps protect your data.'),
    ('A school\'s collected e-waste: (a) to a scrap dealer (b) to an authorised recycler, with a receipt (c) to a landfill',
     '(b)', 'Never to unorganised scrap dealers.'),
    ('A laptop with a weak battery: (a) replace the laptop (b) replace the battery (c) bin the laptop', '(b)',
     'The rest of the laptop works.'),
    ('An old picture-tube television: (a) break it open (b) registered recycler (c) roadside dump', '(b)',
     'Its glass holds lead.'),
    ('Earbuds that work, while friends buy new ones: (a) keep using them (b) buy new ones too (c) recycle the old',
     '(a)', 'Reduce: buy only what you need.'),
    ('A charger whose cable is cut, the third spare: (a) household dustbin (b) registered recycler (c) drawer', '(b)',
     'It cannot be used again.'),
    ('A slow two-year-old phone: (a) buy a new one at once (b) try freeing storage or a new battery first (c) bin it',
     '(b)', 'Try a repair before replacing.'),
]


def which_way():
    ok(len(WAY) == 15)
    body = '*A gadget and three choices: which way is right? Then read why. More in the [Where should it go?](../see-it-where-should-it-go.md) game.*\n\n'
    for k, (t, a, why) in enumerate(WAY, 1):
        not_printed(t, PRINTED)
        body += f'**Q{k}.** {t}{tag("E", "20.2")}\n\n**Answer.** {a}. *Why:* {why}\n\n'
    return page('08-which-way-is-right.md', 'Which way is right?', 'One mark each.', body, len(WAY))


# ============================================================== 09 issue and solution (15)
ISSUE = [
    ('In pairs, boys always take the keyboard.', 'Mixed pairs with rotating roles at fixed times', '20.3'),
    ('Textbooks show only men as programmers.', 'Examples and pictures that show everyone; talks by women engineers', '20.3'),
    ('The family\'s only laptop goes to the son.', 'Equal lab time at school; talk to parents', '20.3'),
    ('Girls say "coding is not for me".', 'Coding clubs and contests that build confidence', '20.3'),
    ('A girl is trolled after posting her project online.', 'Privacy settings, reporting, and a safe online space', '20.3'),
    ('The lab has no screen reader.', 'A budget for assistive technology', '20.4'),
    ('Video lessons have no captions.', 'Captioned videos (or written notes)', '20.4'),
    ('No teacher knows the assistive tools.', 'Train every teacher; employ special-needs teachers', '20.4'),
    ('A quiz can be answered only by dragging with a mouse.', 'Tools that work with a keyboard and a screen reader', '20.4'),
    ('The lab is up a flight of stairs.', 'A ramp (or lift) and a wide door', '20.4'),
    ('Desks are too high for a wheelchair user.', 'Adjustable desks', '20.4'),
    ('A diagram question cannot be answered by a student who cannot see.', 'Allow another way to answer (in words)', '20.4'),
    ('An app shows "sold out" only by a red dot.', 'Write "Sold out" in words', '20.4'),
    ('A student with shaky hands keeps pressing the wrong small button.', 'Large buttons with space between them; voice typing', '20.4'),
    ('Files given to a student who cannot see are scanned pictures of pages.', 'Files a screen reader can read (text, not pictures)', '20.4'),
]


def issue_solution():
    ok(len(ISSUE) == 15)
    body = '*An issue in teaching or using computers: what is one solution? Then compare with the answer.*\n\n'
    for k, (t, a, s) in enumerate(ISSUE, 1):
        not_printed(t, PRINTED)
        body += f'**Q{k}.** {t}{tag("E", s)}\n\n**Answer.** {a}.\n\n'
    return page('09-issue-and-solution.md', 'Issue and solution', 'One mark each.', body, len(ISSUE))


# ============================================================== book v5 (22 Dec 2026): repeats replaced
# Plan ch20-online-plan-v5-1.md, O-D and O-E ("approved, build the chapter 20 online pages"). Book v5 prints NCERT's
# exercises 16(a) and 21 as Q7 and Q11; two items came to repeat them, and sixteen already repeated printed items that
# v5 did not change (the check of 8 Dec compared whole stems only). The 18 items (part 3 of the plan, read by hand), and
# MCQ Q20 (registered recyclers only: printed item 11), found while building, are
# each replaced here by a new item of the same type and section; the old stem is named by its start, and must match
# exactly one item. Two practise the new printed shapes on other data (O-E): short answer Q19 (Q7's four steps, for a
# phone) and case Q11 (Q11's health points, for a grandmother's tablet).
V5 = {
    'MCQ': [
        ('Burning cables in the open to get the copper',
         ('Which of these is NOT e-waste?', 'a used paper notebook',
          ['a broken mouse', 'an old charger', 'a dead phone battery'],
          'E-waste is electrical or electronic equipment thrown away; paper is not electronic.', 'E', '20.1')),
        ('In a pair at the computer, the fairest arrangement',
         ('Which of these has technology made possible for society?',
          'a doctor consulted on a video call from a village',
          ['a phone that never needs charging', 'gadgets that never become e-waste', 'free internet in every home'],
          'Health care, learning, payments and government services can now reach people wherever they are.', 'E',
          '20.3')),
        ('A device or program that helps a person with a disability',
         ('Making an app or a website usable by everyone, including people with a disability, is called',
          'accessibility', ['ergonomics', 'recycling', 'refurbishment'],
          'Accessible means anyone can reach and use it.', 'E', '20.4')),
        ('Voice typing helps most a person who',
         ('Which of these is NOT assistive technology?', 'a printer cable',
          ['a screen reader', 'voice typing', 'a Braille keyboard'],
          'A cable helps no one with a difficulty; each of the other three helps a person with a disability.', 'E',
          '20.4')),
        ('In India, e-waste may be processed only by',
         ('A maker that collects its own old gadgets from buyers, to send them for recycling, runs a',
          'take-back scheme', ['refurbishing shop', 'landfill', 'scrap yard'],
          'A take-back scheme is one of the safe places for e-waste, beside a registered recycler and a school drive.',
          'M', '20.2')),
    ],
    'FILL': [
        ('In India, e-waste may be processed only by',
         ('Getting a cracked screen or a weak battery mended, so the phone lasts longer, is the R called ______.',
          'Repair', 'It delays the day the phone becomes e-waste.', 'E', '20.2')),
    ],
    'TF': [
        ('Burning cables in the open is a safe way',
         ('E-waste harms only the country where the gadget was made.', False,
          'The harm happens where it is dumped or burnt, which may be far from where it was made.', 'M', '20.1')),
        ('Repair comes before recycling in the order',
         ('A gadget that is reused must still be recycled one day.', True,
          'Reuse and repair delay its last day; recycling is for when it is truly finished.', 'M', '20.2')),
        ('Fewer girls choose computer science because of differences',
         ('A coding club that meets only late in the evening may keep some girls away.', True,
          'Getting home late can be a barrier; meeting in school hours is fairer to everyone.', 'M', '20.3')),
        ('A screen reader can read aloud a button that has no text label',
         ('A screen reader can describe any photo on a page, even one with no text description.', False,
          'It reads text; a photo needs a short text description to be read aloud.', 'M', '20.4')),
        ('Ergonomics is about recycling old computers',
         ('Ergonomics matters only for people who work in offices.', False,
          'Anyone at a screen, a student at home too, needs a safe and comfortable set-up.', 'E', '20.5')),
        ('Looking at something far away from time to time',
         ('Staring at a screen makes us blink less, which is one reason the eyes feel dry.', True,
          'Blinking keeps the eyes moist; the 20.5 page explains it.', 'M', '20.5')),
    ],
    'AR': [
        ('E-waste should not be put in the household dustbin',
         ('The valuable metals in old phones are worth recovering.',
          'Recovering them means less new metal has to be mined.', 'a', 'R explains why they are worth it.', '20.1')),
        ('Reuse comes before recycle',
         ('Getting an old phone repaired is often better than buying a new one.',
          'Phones contain toxic metals such as lead.', 'b',
          'Both are true, but R does not explain A: repair is better because the phone stays in use and no new one '
          'has to be made.', '20.2')),
        ('Fewer girls choose computer science.',
         ('Mixed pairs with rotating roles help girls in the computer lab.', 'Girls do not like using computers.', 'c',
          'A is true; R is false: rotating roles give both partners time at the keyboard.', '20.3')),
        ('Captions make a video accessible',
         ('A sign-language interpreter in a video lesson helps a student who cannot hear.',
          'Sign language shows the spoken words with the hands.', 'a', 'R explains A.', '20.4')),
    ],
    'SHORT': [
        ('Give two health problems caused by long use of screens',
         ('Write four steps you would take to keep your phone in good condition for a longer time.',
          'Any four: a cover and a screen guard against falls; only a proper charger; keep it away from heat, water and '
          'sand; install its updates; clean the charging port gently, never with a pin.', 'E', '20.5')),
    ],
    'LONG': [
        ('Describe the five steps by which a registered recycler',
         ('Compare giving e-waste to a registered recycler with selling it to an unregistered scrap dealer, under four '
          'headings: who does the work, how it is done, what happens to the toxic parts, and what happens to the '
          'valuable metals.', [
              '**Who:** a registered recycler is a factory with permission, with trained workers; a scrap dealer is '
              'often a small yard with untrained workers, sometimes children.',
              '**How:** the recycler dismantles with tools, safety gear and the dangerous parts first; the dealer breaks '
              'gadgets by hand and burns cables in the open.',
              '**Toxic parts:** the recycler keeps lead, mercury and cadmium sealed and disposes of them safely; at the '
              'dealer they reach soil, water and air, and the workers and their neighbours.',
              '**Valuable metals:** the recycler recovers copper, gold and silver fully; the dealer takes only the easy '
              'copper and loses the rest.',
              '**So:** only registered recyclers may process e-waste in India, even if the dealer pays more.'], '20.2')),
    ],
    'CASE': [
        ('Riya studies on her phone in bed',
         ('Dadi has a new tablet for video calls and the news. She holds it on her lap for hours, and her eyes and neck '
          'ache. Help her grandson list the health points he should tell her.',
          'Any three: hold it on a stand or a cushion at eye level, about an arm\'s length away (neck and eyes); look '
          'at something far away every few minutes and take breaks (eye strain); make the text larger so she does not '
          'lean close; no screen in the last hour before sleep (rest).', '20.5')),
    ],
}


def _swap(lst, name):
    for start, new in V5[name]:
        hits = [i for i, item in enumerate(lst) if item[0].startswith(start)]
        ok(len(hits) == 1, f'{name}: {start!r} matches {len(hits)} items')
        lst[hits[0]] = new


for _name, _lst in (('MCQ', MCQ), ('FILL', FILL), ('TF', TF), ('AR', AR), ('SHORT', SHORT), ('LONG', LONG),
                    ('CASE', CASE)):
    _swap(_lst, _name)
ok(sum(len(v) for v in V5.values()) == 19, 'nineteen items replaced')


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-which-way-is-right.md', 'Which way is right?'),
            ('09-issue-and-solution.md', 'Issue and solution')]
    t = (f'# {TITLE}: questions\n\n*Chapter 20 · Questions (online). {sum(counts)} questions with answers, by type. '
         'None repeats a question printed in the book. NCERT\'s exercises 16(a) and 21 of its chapter 11 are '
         'printed in the book (Q7 and Q11); two items here practise their shapes on a phone and a tablet.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n\n'
         'Also: the [Where should it go?](../see-it-where-should-it-go.md), [Hear the page](../see-it-hear-the-page.md) '
         'and [Is this app easy for everyone?](../see-it-is-this-app-easy-for-everyone.md) pages.\n')
    page_check('questions/index.md', t)
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    old = [p for p in Q.glob('*.md') if p.name != 'index.md']
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              which_way(), issue_solution()]
    keep = {'01-mcq.md', '02-fill-in.md', '03-true-false.md', '04-assertion-reason.md', '05-short-answer.md',
            '06-long-answer.md', '07-case-study.md', '08-which-way-is-right.md', '09-issue-and-solution.md'}
    stale = [p.name for p in old if p.name not in keep]
    if stale:
        print('placeholder pages not made by this script (check them):', stale)
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
