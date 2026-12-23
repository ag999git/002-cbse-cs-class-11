"""Chapter 19 "Remember it" page (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O18; D14 as in Chapter 18;
C2 picture-sentences, K1 and K2, R1-R5; no Major System, F6).
Every hook below must be in the printed chapter (Chapter 19 v4 or later), word for word.
Writes book/unit-3/019-ch19-cyber-crime-safety-and-it-act/revise-remember-it.md (pictures copied by ch19_pictures.py).
Run from the repository root:  python tools/ch19_remember.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch19_common import answer_box, chapter_md, checks, head, ok, pic, write  # noqa: E402

CH = chapter_md()
HOOKS = ['hacking **with** permission is a job; **without** it, a crime.',
         'a virus **spreads**, a worm **crawls**, a trojan **hides**, adware **shouts**, spyware **watches**.',
         '*Stop. Check. Go to the app yourself.*', '**hurry + link + OTP = fraud.**',
         'ransomware **locks**; a disconnected backup unlocks nothing, it simply survives.',
         'a troll wants an **audience**; a bully wants a **target**.',
         'the lock means the line is private, not that the person on the other end is genuine.',
         'a proxy hides you **from the website**, not **from the proxy**.',
         'something you **know** (a password or PIN), something you **have** (your phone, which receives an OTP), '
         'and something you **are** (your face or fingerprint)',
         'your roll number is what you know, your admit card what you have',
         '`Metro7!Mango!Chess` becomes `M3tro7!Mang0!Che$$`',
         '*Stop, screenshot, 1930, portal, passwords.*']
for hook in HOOKS:
    ok(hook in CH, 'not in the printed chapter: ' + hook)
ok('Major System' not in CH)


def check(q, a):
    return f'**Quick check.** {q}\n\n' + answer_box(a)


def page():
    md = head('Remember it: Chapter 19', 'Revise',
              'Most of this chapter is understood, not learnt: but a few facts must come back exactly, in order, in '
              'the exam and on the day something goes wrong. The book prints a short hook beside each of them; this '
              'page puts them together, each with its fact and a quick check')
    md += ('**How to use this page.** Read a section, cover it, and say the hook aloud; then rebuild the fact from the '
           'hook. A hook is only a way back to the fact: in the exam, write the fact in full.\n\n')

    md += '## 1. Hacking: permission decides (section 19.1)\n\n'
    md += ('**The hook:** hacking **with** permission is a job; **without** it, a crime. An **ethical hacker** (white '
           'hat) has the owner\'s written permission **before** starting and reports every weakness; a **cracker** '
           '(black hat) has none. A grey hat who breaks in first and tells the owner later is still on the wrong side: '
           'the permission came too late.\n\n')
    md += check('A student finds a weakness in the school\'s result server by breaking in, then tells the principal. '
                'Job or crime?', 'A **crime**: there was no permission **before** the break-in. Telling afterwards '
                'does not make it ethical hacking.')

    md += '## 2. Five kinds of malware, five verbs (section 19.2)\n\n'
    md += pic('c19-col-mem-malware-ai.png', 'Five panels: a virus spreads, a worm crawls, a trojan hides, adware shouts, '
              'spyware watches', 680)
    md += ('**The hook:** a virus **spreads**, a worm **crawls**, a trojan **hides**, adware **shouts**, spyware '
           '**watches**. Online, each verb also gets a picture-sentence, to make it stick:\n\n'
           '| Malware | The verb | The picture-sentence |\n|---|---|---|\n'
           '| Virus | spreads | It travels inside a file, like a cold on a shared water bottle. |\n'
           '| Worm | crawls | It crawls from computer to computer on its own: no file, no click. |\n'
           '| Trojan | hides | A free gift with a thief inside. |\n'
           '| Adware | shouts | A loudspeaker of ads. |\n'
           '| Spyware | watches | A hidden eye (a keylogger is a hidden eye on your keys). |\n\n')
    md += check('Which of the five needs no file and no click to spread?',
                'The **worm**: it crawls over the network by itself.')

    md += '## 3. Phishing: hurry + link + OTP (section 19.3)\n\n'
    md += ('**The hooks:** **hurry + link + OTP = fraud**, and *Stop. Check. Go to the app yourself.* A message that '
           'hurries you, gives you a link and wants a code is a fraud, whoever it claims to be from. Do not click: '
           'open the bank\'s or the store\'s own app, or type its address yourself, and check there.\n\n')
    md += check('"Your parcel is held. Pay ₹30 within one hour at parcel-help.example." How many of the three signs?',
                'Two: **hurry** (one hour) and a **link**. No OTP yet, but the page behind the link will ask for card '
                'details and then an OTP. Stop; check in the store\'s own app.')

    md += '## 4. Ransomware locks; the backup survives (section 19.3)\n\n'
    md += ('**The hook:** ransomware **locks**; a disconnected backup unlocks nothing, it simply survives. Paying is no '
           'guarantee. The cure is a copy made **before** the attack and **kept disconnected**, because ransomware '
           'scrambles every drive connected when it strikes.\n\n')
    md += check('Riya backs up every night to a drive that stays plugged in. Is she safe from ransomware?',
                '**No**: the drive is connected, so it is scrambled too. She should unplug it after each backup.')

    md += '## 5. Troll or bully? (section 19.4)\n\n'
    md += ('**The hook:** a troll wants an **audience**; a bully wants a **target**. A troll provokes anyone, for '
           'attention: do not feed it (no reply). A bully goes after one person again and again: keep the evidence, '
           'block, report, tell an adult.\n\n')
    md += check('Someone posts the same insult under every video of one classmate. Troll or bully?',
                'A **bully**: one target, again and again.')

    md += '## 6. The lock, and the proxy (section 19.5)\n\n'
    md += ('**The hooks:** the lock means the line is private, not that the person on the other end is genuine; and a '
           'proxy hides you **from the website**, not **from the proxy**. A fake site can have the lock too (and some browsers now '
           'show a small settings icon in place of the lock: it means the same). A VPN '
           'does what a proxy does and also scrambles the traffic on the way, so the café\'s Wi-Fi sees only scrambled '
           'data.\n\n')
    md += pic('c19-col-proxy-vpn.png', 'Three lanes: direct, through a proxy, through a VPN; the website sees the '
              'proxy\'s or the VPN server\'s address; on the VPN lane the packets on the café\'s Wi-Fi are scrambled',
              620)
    md += check('A page has the lock and the address `bank-verify.example`. Is it safe to log in?',
                '**No**: the lock says only that the line is private. The address is not the bank\'s own; the person '
                'at the other end may be a fraudster.')

    md += '## 7. Passwords: three words, then your own swaps (section 19.5)\n\n'
    md += ('Start from three unrelated words with a number and a symbol: `Metro7!Mango!Chess`; then add swaps you will '
           'remember: `M3tro7!Mang0!Che$$`. Cracking programs know the common swaps, so `P@ssw0rd` falls almost as '
           'fast as `Password`: **length does most of the work**. A name and a birth year (`Rahul2008`) is one of the '
           'first patterns tried. These passwords are made up for the book: never use a printed one. Try your own '
           'made-up ones on [How strong is this password?](see-it-how-strong-is-this-password.md).\n\n')
    md += check('Which is stronger: `T1g3r!` or `tiger river lamp cup`? Why?',
                '`tiger river lamp cup`: it is far **longer**. `T1g3r!` is a common word with common swaps and only '
                'six characters.')

    md += '## 8. Know, have, are (section 19.5)\n\n'
    md += pic('c19-col-factors.png', 'The three factors: something you know, something you have, something you are',
              560)
    md += ('Three kinds of proof: something you **know** (a password or PIN), something you **have** (your phone, which '
           'receives an OTP), something you **are** (your face or fingerprint). You have met them on paper:\n\n'
           '| Factor | In the board-exam hall | On your own phone |\n|---|---|---|\n'
           '| Know | your roll number | the PIN |\n| Have | your admit card | the phone itself, which receives the code |\n'
           '| Are | your face, checked against the admit card\'s photo | face or fingerprint unlock |\n\n'
           'Two-factor authentication asks for **two different kinds**: a password and a PIN are both "know", so they '
           'are still one factor.\n\n')
    md += check('A site asks for your password and then a code sent to your phone. Which two factors?',
                '**Know** (the password) and **have** (the phone that receives the code): two different kinds, so it '
                'is two-factor authentication.')

    md += '## 9. When something goes wrong: five words, in order (section 19.6)\n\n'
    md += ('**The hook:** *Stop, screenshot, 1930, portal, passwords.*\n\n'
           '1. **Stop**: no more replies, clicks or payments.\n'
           '2. **Screenshot**: save the evidence (messages, numbers, transaction IDs).\n'
           '3. **1930**: if money was lost, call 1930 and your bank at once.\n'
           '4. **Portal**: report on cybercrime.gov.in (or at a police station or cyber cell).\n'
           '5. **Passwords**: change them, and tell a trusted adult.\n\n'
           'The sooner a fraud is reported, the better the chance that the money can be traced and stopped.\n\n')
    md += check('Money has just left your account after a call. Which step comes before the portal, and why?',
                '**1930** (and your bank) at once: the money can still be traced and stopped; the portal report can '
                'follow.')
    md += ('---\n\nThe same hooks are among the [flashcards](flashcards.md); the whole chapter is on the '
           '[cheat sheet](revise-cheat-sheet.md) and the [chapter map](revise-chapter-map.md).\n')
    write('revise-remember-it.md', md)


if __name__ == '__main__':
    page()
    print(f'Remember it: {checks[0]} checks')
