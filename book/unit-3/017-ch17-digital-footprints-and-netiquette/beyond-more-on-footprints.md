# Beyond the syllabus: more on footprints

*Chapter 17 · further study, sections 17.1–17.3. For readers who want to know more: how a browser can be recognised without cookies, a photo's hidden location read by a short Python program, and more about IP addresses and what a secure connection hides*

Nothing on this page is asked in the Class XI exam. The IP-address part is the start of the Class XII networks unit.

## Browser fingerprinting

Even with cookies blocked, a site can often recognise a browser by putting together the many small facts it sends anyway: the user agent, the screen size, the time zone, the language, the fonts and features it supports. Each fact is shared by millions; together they may be shared by very few. This combination is called a **browser fingerprint**. It is passive (you send it without knowing), and clearing your cookies does not change it. See which of these facts your own browser sends on [What a website can see about you](see-it-what-a-website-can-see.md).

## A photo's hidden location, read by Python

A phone's camera can store, inside each photo, the date, the phone's model and the place where it was taken, as latitude and longitude. This hidden part of the file is called **EXIF data**. The book (17.2) says a photo shared as a file can carry that place with it; here a short program reads it. It uses **Pillow**, a library for pictures (install it with `pip install pillow`; Chapter 16 explains libraries).

![Flowchart of the photo program: open the photo, read the location part, and either print the latitude and longitude or print that there is no location](../../assets/images/ch17/c17-col-photo-flow.png){ width="520" }

```python
from PIL import Image                     # box 2: Pillow, a library (pip install pillow)

photo = Image.open("jeans.jpg")           # box 2: open the photo
gps = photo.getexif().get_ifd(0x8825)     # box 3: 0x8825 is the part that keeps the location
if len(gps) == 0:                         # box 4: any location in it?
    print("This photo carries no location.")         # box 5
else:
    d, m, s = gps[2]                      # box 6: latitude in degrees, minutes, seconds
    lat = float(d + m / 60 + s / 3600)
    d, m, s = gps[4]                      # box 6: longitude
    lon = float(d + m / 60 + s / 3600)
    print("Taken at", round(lat, 4), gps[1], round(lon, 4), gps[3])   # box 7
```

*Run by Python 3.12.7 on [the photo with location data](../../assets/images/ch17/c17-photo-with-location.jpg), saved as `jeans.jpg`:*

```text
Taken at 28.6129 N 77.2295 E
```

*Run on [the same photo without it](../../assets/images/ch17/c17-photo-without-location.jpg):*

```text
This photo carries no location.
```

**Reading the program.** Box 3 takes the part of the EXIF data that keeps the location (its number is `0x8825`); it is a dictionary (Chapter 15) whose keys are numbers. Key 2 holds the latitude as three values, degrees, minutes and seconds, and key 1 its letter, N or S; keys 4 and 3 do the same for the longitude. A degree has 60 minutes and a minute 60 seconds, so `d + m / 60 + s / 3600` turns the three into one number of degrees; Pillow keeps the three as exact fractions, so `float()` turns the result into an ordinary float. The place, 28.6129 N 77.2295 E, is India Gate in New Delhi: a public place chosen for this page.

**What this means for you.** Many apps remove the location when you post a photo, but a photo sent **as a file** (as a document, by email, or copied) usually keeps it. Turn off *location tags* (or *save location*) in your camera's settings if you do not want your photos to carry it.

## More about IP addresses

- **Shared and private addresses.** Your home router gets one public address from the ISP and gives each device at home a **private address**, such as `192.168.1.5`, which works only inside the home. Every device goes out to the internet with the one public address: that is why the book says an IP address identifies a connection, not a person. A mobile network goes further and shares one public address among many customers.
- **IPv6.** The addresses in the book (four numbers from 0 to 255) are **IPv4**: about 4.3 billion of them, too few for every device in the world. The newer **IPv6** has addresses of eight groups of four hexadecimal digits (Chapter 4), such as `2001:db8::25` (also from a range kept for examples), enough for every device many times over.
- **Many servers behind one name.** A busy site such as a large store may answer from hundreds of servers. The DNS may give different people different addresses for the same name, often the address of a server near them.
- **What HTTPS hides, and what it does not.** When the address starts with `https://` (often shown with a lock), the **data** of each packet is scrambled (encrypted) between your browser and the server: the networks on the way cannot read what you typed or the page you got. The **two addresses** on each packet are not hidden (they are needed to deliver it), and the site's own server still sees and logs everything.
- **From a log line to a customer.** A server's log gives an address and a time. The ISP's records say which customer had that address at that second. A difference of a few minutes, or a wrong time zone, may point to a different customer: that is why investigators ask for the exact time with the time zone.


---

*Chapter 17 has no programs. Every example address on this page comes from the ranges kept for examples (198.51.100.x, 203.0.113.x, names ending in `.example`); no company, app or browser is named, except the official places to report a crime.*
