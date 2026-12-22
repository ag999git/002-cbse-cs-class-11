# Sometimes asked: spam, pharming, threats and attacks, DoS and DDoS

*Chapter 19 · Sometimes asked, sections 19.2 and 19.3. These are not in the syllabus lines, but older papers sometimes ask them, often with phishing and malware*

## Spam

**Spam** is unwanted bulk messages (emails, SMS, comments) sent to many people at once, usually to advertise. **Spamming** is sending them. Most spam is only a nuisance, but it is also how phishing messages and links to malware arrive, so the habits of section 19.3 apply: do not click links in unexpected messages, and never reply with details.

!!! example "Try it: unsubscribe or block (NCERT Activity 11.5)"

    1. Open your email and find an advertising mail you never asked for.
    2. Look for **Unsubscribe** at the bottom of a mail from a company you know: it stops their mails. For a sender you do not know, do **not** click anything in the mail: use your email's own **Block** or **Report spam** button instead.
    3. On your phone, find how to block an SMS sender and report it as spam.

    Why the difference? In a fake mail, "Unsubscribe" may itself be a link to a phishing page, and any click tells the sender that your address is real.

## Pharming

In **phishing** you are tricked into **clicking** a link to a fake site. In **pharming** you do nothing wrong: you type the **right address**, and are still taken to a fake site. It works by changing the step that turns a name into an address (DNS, Chapter 17): a tampered setting on your computer, or on a router whose password was never changed, sends the right name to the wrong address.

| Basis of difference | Phishing | Pharming |
|---|---|---|
| What the victim does | Clicks a link in a message | Types the right address |
| What is tampered with | Nothing: the message is fake | The name-to-address step (DNS settings) |
| Defence | Do not click; go to the app yourself | Change the router's password, keep an antivirus updated, check the lock and the address on every log-in page |

## Threat and attack

A **threat** is anything that **could** harm a system: a weak password, an un-updated program, a person who might trick an employee. An **attack** is the act itself: someone actually trying to use that weakness. Cyber safety reduces threats so that attacks fail.

## DoS and DDoS

*The book names a denial-of-service attack in section 19.1 (NCERT does too). Here: how it works, DDoS, and why it is harder to stop.*

A **denial-of-service (DoS) attack** floods a website or a server with so many requests that it cannot answer real users: the store's app would simply stop loading. A **distributed denial-of-service (DDoS)** attack sends the flood from **thousands of computers at once**, often computers and devices infected with malware whose owners do not know they are taking part (such a group of infected devices is called a **botnet**). Nothing is stolen; the harm is that the service is unavailable, which can cost a business its sales and its customers' trust. Defences are mostly the business's: extra capacity, filters that drop the flood, and a firewall. Your part is not to let your own devices become part of a botnet: updates, an antivirus, and a changed router password.

## Check yourself

**1.** Neha types the store's correct address and still reaches a fake log-in page. Is this phishing or pharming? Why?

??? success "The answer (try first)"

    Pharming: she typed the right address and clicked no link; the name-to-address step was tampered with.

**2.** Why is a DDoS attack harder to stop than a DoS attack from one computer?

??? success "The answer (try first)"

    The flood comes from thousands of computers at once, so blocking one address does not stop it.


---

*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official text of the Information Technology Act, 2000 (India Code) on 7 December 2026; this page explains the law for a student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*
