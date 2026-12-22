# Further study: security and the law

*Chapter 19 · Not in syllabus, sections 19.2, 19.5 and 19.6. For readers who want more: how investigators keep digital evidence, how an antivirus decides, how to defeat a keylogger, and the IT Act in more detail. Nothing here is asked in the exam*

## Computer forensics

**Computer forensics** (digital forensics) is collecting and examining digital evidence so that it can be used in a court. The first rule is **not to change the evidence**: investigators make an exact copy of a phone or a disk and work only on the copy. A short fingerprint of the data, called a **hash**, is worked out from the original and from the copy: if a single bit had changed, the hash would change too, so equal hashes show that the copy is exact. This is why section 19.6 of the book says **save the evidence**, with dates and times, and do not delete messages: a screenshot and the original message are what an investigation starts from.

## How an antivirus decides

| Method | How it works | Strength | Weakness |
|---|---|---|---|
| Signatures | Compares each file with a list of patterns of known malware | Sure and fast for known malware | Misses new malware until the list is updated |
| Behaviour (heuristics) | Watches what programs do: one program changing hundreds of files, or hiding itself | Can catch new malware | Sometimes blocks a harmless program |
| Sandbox | Runs a suspicious program in a closed space, cut off from your files, and watches it | Sees what the program really does | Slower; some malware waits before acting |

This is why the book says an antivirus is only as good as its last update, and why it cannot stop you giving away an OTP.

## Defeating a keylogger

- **Two-factor authentication:** a captured password alone does not open the account.
- **An on-screen keyboard:** some bank pages show a keyboard on the screen, clicked with the mouse, so that no key presses are recorded (a screen-recording program can still see it, so it helps only against simple keyloggers).
- **No important log-ins on shared computers**, and a look at the back of a shared computer for a small device between the keyboard and the computer.
- **An updated antivirus** for keylogger programs.

## The IT Act in more detail

- **Name and dates.** The Information Technology Act, 2000 ("ACT NO. 21 OF 2000") came into force on 17 October 2000. It was amended by the Information Technology (Amendment) Act, 2008, in force from 27 October 2009: the amendment added most of the offences named in section 19.6 of the book, such as identity theft, cheating by pretending to be someone and cyber terrorism.
- **A provision struck down.** The 2008 amendment also added a provision that punished sending "offensive" messages. The Supreme Court found it too vague and against freedom of speech: India Code's text notes that it "has been struck down by Supreme Court's Order dated 24th March, 2015". So a book that still gives a punishment for "spreading rumours" or "offensive messages" under the IT Act is out of date.
- **The appeals tribunal.** Appeals under the Act were first heard by the Cyber Appellate Tribunal. Since 26 May 2017 (the Finance Act, 2017), the Telecom Disputes Settlement and Appellate Tribunal shall "be the Appellate Tribunal for the purposes of this Act". Books that still name the Cyber Appellate Tribunal describe the Act as it was before 2017. (The book names both tribunals in one line of section 19.6, as NCERT does; this is their history.)
- **CERT-In.** The Act names the **Indian Computer Emergency Response Team** as the national agency for responding to cyber incidents. Its work includes the "collection, analysis and dissemination of information on cyber incidents", and alerts and guidelines on security.
- **Two laws, two jobs.** The IT Act deals with electronic records and cyber crime; the Digital Personal Data Protection Act, 2023 deals with how organisations collect and use personal data, with consent ([Chapter 17's page](../017-ch17-digital-footprints-and-netiquette/beyond-data-protection-law.md)).


---

*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official text of the Information Technology Act, 2000 (India Code) on 7 December 2026; this page explains the law for a student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*
