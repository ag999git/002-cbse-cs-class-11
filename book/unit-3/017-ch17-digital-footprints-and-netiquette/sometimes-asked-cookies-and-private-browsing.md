# Sometimes asked: cookies and private browsing

*Chapter 17 · Sometimes asked, section 17.2 and 17.3. The book names first-party and third-party cookies and says what private browsing does not hide. Some papers ask more: the kinds of cookies, super cookies, how a site knows your browser and the page you came from, and "why is private browsing a better way?"*

Questions on these points appear in some school papers (cookies in nine of the 93 papers searched; private browsing in four older ones). Learn the definitions and one example each.

**In the book now.** The 4-mark question "how do websites track you, and what are cookies?" is answered in full in the book's Exam Corner, with first-party and third-party cookies and Figure 17.3. This page keeps what the book does not print: the four kinds of cookie in a table, super cookies, the referrer, the user agent, clearing your data and private browsing in full.

## What a cookie is, and what it is for

A **cookie** is a small file that a website keeps in your browser. Each time your browser asks the same site for a page, it sends the site's cookie back with the request. So the site recognises your browser: you stay signed in, your cart keeps its items, your language choice is remembered. A cookie holds only what the site wrote into it, usually an identity number such as `id=7F3A`; the site keeps the rest on its own server, filed under that number.

| Kind | Kept by | How long | Example |
|---|---|---|---|
| **First-party cookie** | The site you are using | Any | The store remembers your cart |
| **Third-party cookie** | Another site whose box (often an advertisement) is on the page | Any | An advertiser sees you on many sites |
| **Session cookie** | Any site | Deleted when you close the browser | You stay signed in while you shop |
| **Persistent cookie** | Any site | Kept until a date the site chose | "Remember me" on a sign-in page |

![A third-party cookie: an advertiser's box on three sites, one cookie id sent back from all three, and the advertisement for black jeans the next morning](../../assets/images/ch17/c17-col-third-party.png){ width="760" }

**How a third-party cookie follows you.** The advertiser's box sits on the store's page, on a news site and on a recipe site. Each time a page with the box opens, your browser asks the advertiser for the box and sends the advertiser's own cookie, the same `id=7F3A` every time. The advertiser can now join your visits into one list: jeans at 8:05 pm, cricket at 9:10 pm, a recipe the next morning. That is the advertisement for black jeans in the book's story. Many browsers now block third-party cookies by default or let you block them.

## Super cookies, the referrer and the user agent

- A **super cookie** is tracking data kept somewhere other than the normal cookie store (for example added by a network to your requests, or hidden in other files the browser keeps). Deleting your cookies does **not** remove it, which is why it is called "super".
- The **referrer** is the address of the page you came from, sent with your request when you click a link. A site can see that you came from a search results page or from a particular post.
- The **user agent** is a line your browser sends with every request, naming the browser, its version, the operating system and often the phone model.

You can see your own browser's user agent and referrer on [What a website can see about you](see-it-what-a-website-can-see.md).

## Clearing history and cookies

In most browsers: open the menu, then **Settings**, then **Privacy** (or **History**), then **Clear browsing data**. Choose the time range and tick *history*, *cookies and site data*, and *cached files*. After this, sites will not recognise your browser: you are signed out and your carts are empty. It clears **your device's** copies only; the sites' servers keep their own records.

## Private browsing, in full

**Private browsing** is a mode of the browser (it opens a separate, usually dark, window) that keeps **no history, cookies or form entries of that session on your device**. When you close the window, they are deleted.

| Private browsing hides | Private browsing does **not** hide |
|---|---|
| The pages you opened, from the next person who uses your device | Your visits from the websites themselves (their logs) |
| The cookies of the session, after you close the window | Your IP address, sent with every request |
| What you typed into forms | What your school's, office's or home network records |
| Your searches, from your own device's history | Your ISP's records |

**"Why is private browsing a better way of browsing?"** (as some papers ask). Answer: *it keeps no history, cookies or form data of the session on the device, so it is useful on a shared or public computer and it stops sites from recognising you through old cookies; but it does not make you anonymous, because websites, the network and the ISP can still see your visits and your IP address.*

!!! warning "Common mistake: thinking that private browsing makes you anonymous"

    **The wrong idea:** in a private window nobody can know what I do.

    **Why it is wrong:** the browser only stops keeping its own copies. Every request still carries your IP address to the site, which writes it in its log, and the network you use can still see where you go.

    **The right form:** private browsing keeps your device clean; it does not hide you from the internet.

**Anonymous browsing, proxy and VPN.** Ways that hide your IP address from the sites you visit, by sending your requests through another computer first, are explained in **Chapter 19** (safe browsing). They do not make a person untraceable either: the other computer keeps records too.


---

*Chapter 17 has no programs. Every example address on this page comes from the ranges kept for examples (198.51.100.x, 203.0.113.x, names ending in `.example`); no company, app or browser is named, except the official places to report a crime.*
