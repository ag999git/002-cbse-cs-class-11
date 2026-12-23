# Online for 19.5: safe browsing in full

*Chapter 19 · section 19.5. The book gives the safe-browsing habits (stop when the browser says a security certificate could not be verified), Table 19.5 of the four tools and Figure 19.6 of the proxy. This page adds a third lane for a VPN, each tool in more detail, the home Wi-Fi, and cookies on unknown sites*

| Online page | What you will find |
|---|---|
| [Passwords and two-factor authentication](more-19-5-passwords-and-2fa.md) | Long first, then your own swaps; a sentence as a password; NCERT's Activity 11.3 |
| [How strong is this password?](see-it-how-strong-is-this-password.md) | Type one and see how many guesses it would take; nothing you type leaves your browser |
| [Follow a packet (Chapter 17)](../017-ch17-digital-footprints-and-netiquette/see-it-follow-a-packet.md) | The six steps of a request, and the two addresses in every packet |
| [What a website can see about you (Chapter 17)](../017-ch17-digital-footprints-and-netiquette/see-it-what-a-website-can-see.md) | What your own browser tells every site you open |

![The same log-in as an eavesdropper on the café's Wi-Fi sees it, over http and over https (Figure 19.5)](../../assets/images/ch19/c19-col-eavesdrop.png){ width="900" }

**No lock in your browser?** Some browsers now show a small settings icon where the lock used to be. It means the same: the line is encrypted (scrambled), not that the site is genuine. In an exam answer, write "https and the lock".

## The proxy, and now a VPN

Figure 19.6 of the book followed one request without a proxy and with one. Here a third lane adds a **VPN** (V). Look at packets 1 and 4: the café's Wi-Fi and your internet provider still see that your phone A talks to V, but the data inside is scrambled. V unscrambles it and sends packet 2 to the website on your behalf, so the website's log keeps V, as it kept the proxy B.

![Without a proxy, with a proxy, with a VPN: packets 1 to 4, and whose log keeps which address](../../assets/images/ch19/c19-col-proxy-vpn.png){ width="900" }

**What none of the three lanes changes:** someone's log always has you. Without a proxy it is the website's; with a proxy or a VPN it is the proxy's or the VPN company's, together with everything you asked for. And if you log in to the website, it knows who you are whatever the lane.

## The four tools in more detail

| Tool | Good for | Not good for |
|---|---|---|
| Private browsing | A shared or borrowed device: no history, cookies or form data left behind | Hiding anything from the network, the website or the internet provider |
| Anonymous browsing | Hiding your IP address from the sites you visit, by passing through several computers | Hiding who you are if you log in, or what you type into a site |
| Proxy | Hiding your IP address from one website | Privacy from the proxy, which sees everything; scrambling anything |
| VPN | Public Wi-Fi: your traffic to the VPN server is scrambled | Privacy from the VPN company; hiding who you are if you log in |

!!! warning "Common mistake: thinking that a VPN makes you invisible"

    **The wrong idea:** with a VPN nobody can know what I do online.

    **Why it is wrong:** the VPN company sees your traffic in place of your internet provider, and the website still knows you if you log in.

    **The right form:** a VPN moves the trust from the café's network and your provider to the VPN company: choose it with care, and do not do online what you would not do without it.

## Your home Wi-Fi

The book says: put a **strong password** on your own Wi-Fi. Here is why and how.

- **Why.** Anyone who joins your Wi-Fi is on the same network as your phones and laptops: they can use your internet in your name, and try to read the traffic of the devices around them, as at the café.
- **The Wi-Fi password.** Long (three or more unrelated words, as on the password page), different from every other password, and changed if you have shared it with many people.
- **The router's own password.** The router has a second password, for its settings page. If it is still the one printed on the box, anyone on the network can change the settings: change it too.
- **Updates.** Routers also get updates, which close weaknesses; switch on automatic updates if the router offers them.

## Cookies on unknown sites

Chapter 17 explained cookies: small files a site keeps in your browser to remember you. When a site you do not know asks you to accept all its cookies, **choose "reject" or "necessary only"**: the site still works, and fewer companies follow you from site to site. On a shared computer, also **clear the history and cookies** when you finish (or use private browsing), and log out of every account.

## Check yourself

**1.** In the VPN lane, which packets can the café's Wi-Fi read, and why?

??? success "The answer (try first)"

    None of them in full: it sees packets 1 and 4 travelling between A and V, but their data is scrambled. Packets 2 and 3 do not pass through the café at all.

**2.** Why should the router's settings password be changed, not only the Wi-Fi password?

??? success "The answer (try first)"

    Because the password printed on the box is known to anyone who reads the box or the maker's guide; with it, anyone on the network could change the router's settings.


---

*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official text of the Information Technology Act, 2000 (India Code) on 7 December 2026; this page explains the law for a student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*
