# Online for 17.1: your digital footprint

*Chapter 17 · section 17.1. The book shows a request and its reply in one figure (Figure 17.1) with six steps. This page takes the six steps one at a time, each with its own picture and what it adds to your footprint; then what goes into a footprint, where it is kept, what a website can tell from your IP address, and a task for you*

**See it moving:** [Follow a packet](see-it-follow-a-packet.md) lets you choose a city and a request and go through the six steps yourself, one press at a time.

![Figure 17.1 in colour: the phone, the ISP, the DNS, the request and the reply as packets of three cells, the server and its log line](../../assets/images/ch17/c17-col-request.png){ width="760" }

## The six steps, one at a time

### Step 1: You connect

![Figure 17.1 with step 1 lit: you connect](../../assets/images/ch17/c17-col-step-1.png){ width="620" }

Your phone joins the mobile network or the home Wi-Fi. The **ISP** (Internet Service Provider) gives the connection an **IP address**, here `198.51.100.23`: four numbers, each from 0 to 255, joined by dots (the older form, IPv4; the newer IPv6 addresses are longer). Nothing has been asked yet, but the ISP has already noted which customer got which address, and when.

*What this step adds to your footprint:* The ISP's record: this customer, this address, from this time.

### Step 2: The name becomes a number

![Figure 17.1 with step 2 lit: the name becomes a number](../../assets/images/ch17/c17-col-step-2.png){ width="620" }

You typed a name, `www.weather.example`, but packets travel by numbers. Your phone asks the **DNS** (Domain Name System) for the IP address of that name and gets back `203.0.113.25`. Your phone's contacts do the same job for phone numbers.

*What this step adds to your footprint:* The DNS server that answered may also keep a record of the name you asked for.

### Step 3: Your request is packed

![Figure 17.1 with step 3 lit: your request is packed](../../assets/images/ch17/c17-col-step-3.png){ width="620" }

The request "the weather in Noida" is put into a **packet** with two labels: the **destination IP** `203.0.113.25` (where it must go) and the **source IP** `198.51.100.23` (where the reply must come back). Without the source address the server could not answer.

*What this step adds to your footprint:* Your address is now written on the packet itself.

### Step 4: It travels

![Figure 17.1 with step 4 lit: it travels](../../assets/images/ch17/c17-col-step-4.png){ width="620" }

The packet goes through your ISP and from network to network, each one passing it on towards the destination address. Large data is cut into many packets that may take different paths and are joined again at the end.

*What this step adds to your footprint:* The networks on the way see the two addresses (they need them to pass the packet on).

### Step 5: The server writes it down

![Figure 17.1 with step 5 lit: the server writes it down](../../assets/images/ch17/c17-col-step-5.png){ width="620" }

The server answers, and also writes one line in its **log**: the time, your IP address `198.51.100.23` and what you asked. You typed only the city; the time and the address were recorded without your typing them. That line is a piece of your **passive footprint**.

*What this step adds to your footprint:* The log line: `2026-12-06 20:00:04  198.51.100.23  weather?city=Noida`.

### Step 6: The reply comes back

![Figure 17.1 with step 6 lit: the reply comes back](../../assets/images/ch17/c17-col-step-6.png){ width="620" }

The reply "28 °C, clear" travels in packets with the two addresses **swapped**: the server's `203.0.113.25` is now the source and your `198.51.100.23` the destination. That is how it reaches your phone among thousands of phones asking at the same moment.

*What this step adds to your footprint:* Nothing new is recorded about you, but your phone's browser or app may keep the page in its history.

**Why this matters for the chapter.** Steps 1 and 5 are the two records that matter most: the ISP knows which customer had which address at which time, and every server keeps the address with what was asked. Neither needs you to type your name. That is why a footprint is made even when you only read or watch, and why a person can be traced (section 17.3).

!!! warning "Common mistake: thinking that an IP address names a person"

    **The wrong idea:** my IP address is my identity, like my name.

    **Why it is wrong:** an IP address belongs to a **connection** at a time. All the phones on one home Wi-Fi go out with the same address, a mobile network may share one address among many customers, and the address may change the next time you connect.

    **The right form:** an IP address identifies a connection; only the ISP's records, with the exact time, say which customer had it.

## What goes into a footprint: more examples

| You do this | What is recorded | Where it is kept |
|---|---|---|
| Open a news site and read one story | The page, the time spent on it, your IP address, your phone model | The news site's server |
| Watch three videos | Which videos, how long you watched each, what you skipped | The video site's server |
| Ask a map app for the way to school | Where you started, where you went, the time | The map app's server, and your phone |
| Pay for a snack with your phone | The amount, the shop, the time, the place | Your bank and the payment app |
| Type a question to a homework-help site | The question you typed, and everything above | The site's server |
| Play an online game | Your playing hours, your scores, your chat | The game company's server |

**Where it is kept: two places.** Some of it stays on your own device: the browser's history, the photos and their details, saved passwords. You can clear these yourself. Most of it is kept on **servers**: the computers of the companies whose sites and apps you use. You cannot reach those copies; only the company can delete them, and it may also keep backups.

## What a website can tell from your IP address

Every website receives your IP address (step 3 above). Public lists show which ISP was given which blocks of addresses and in which area they are mostly used. So, from the address alone, a website can usually guess **your country, your state and often your city, and your ISP**. It cannot tell your house or your name: for that it would need the ISP's records, which the ISP gives only to the police with a legal request (section 17.3, From the Police Files).

This is why a shopping site may show prices in rupees and suggest the nearest store before you have typed anything. It is also why the guess is sometimes wrong: a mobile network may route your connection through another city, and the site then thinks you are there.

!!! example "Try it: list your own footprint (based on NCERT Activity 11.1)"

    1. Make a list of every online service you used in the last two days: apps, websites, games, payments, messages.
    2. For each, write one thing you gave it on purpose (active) and one thing it recorded about you (passive).
    3. Mark the ones that know your location, and the ones that know your phone number.

    Most students find ten or more services, and more passive entries than active ones.

## Check yourself

**(1)** You open a website once and do nothing on it. Name two things its server has recorded.

??? success "The answer (try first)"

    Your IP address and the time (in its log), and usually your browser and phone model and the page you came from. You typed nothing; all of it is passive.

**(2)** Why does the reply packet carry your IP address as its destination?

??? success "The answer (try first)"

    Because the server copied it from the request's source label: without it the reply could not find your phone among thousands.


---

*Chapter 17 has no programs. Every example address on this page comes from the ranges kept for examples (198.51.100.x, 203.0.113.x, names ending in `.example`); no company, app or browser is named, except the official places to report a crime.*
