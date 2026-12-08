# See it: How strong is this password?

*Chapter 19 · See it, section 19.5. Type a made-up password: the page counts its length and kinds of character, looks for common words, swaps and years, and estimates how long a fast cracking computer would need*

!!! warning "Type a made-up password, never your real one"

    The estimate is worked out by this page inside your own browser: nothing you type is stored or sent anywhere. Even so, a real password should never be typed into any page except the one it belongs to.

<div class="ch12-lab" markdown="0">
<p><label>Password: <input type="text" id="pw19-input" autocomplete="off" spellcheck="false" size="32"></label></p>
<p>Try: <button id="pw19-ex0" class="md-button">mango</button> <button id="pw19-ex1" class="md-button">m@ng0</button> <button id="pw19-ex2" class="md-button">MetroMangoChess</button> <button id="pw19-ex3" class="md-button">M3tro7!Mang0!Che$$</button> <button id="pw19-ex4" class="md-button">Rahul2008</button> <button id="pw19-ex5" class="md-button">tecnnology</button></p>
<div id="pw19-answer"></div>
</div>
<script id="pw19-data" type="application/json">{"common":["password","qwerty","123456","12345678","123456789","iloveyou","admin","welcome","letmein","india","cricket","monkey","dragon","football","sunshine","princess","abc123","abcdef","qwerty123","111111","000000","password1","baseball","master","shadow","superman","hello","freedom","whatever","mango","krishna","ganesh","sachin","love","secret","computer","school","family","mobile","student"],"rate":10,"rateWords":"ten thousand million guesses a second","examples":["mango","m@ng0","MetroMangoChess","M3tro7!Mang0!Che$$","Rahul2008","tecnnology"]}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch19Safety.passwordPage(JSON.parse(document.getElementById('pw19-data').textContent));
});
</script>

## How the estimate is made

1. **The kinds of character** give the size of the "alphabet" a cracking program must try: 26 small letters, 26 capitals, 10 digits, 33 symbols. A password of *n* characters from an alphabet of *p* has p<sup>n</sup> possibilities.
2. **But cracking programs try the likely ones first:** common passwords and words, the same words with the common swaps (`@` for `a`, `0` for `o`, `$` for `s` …) and with digits or a symbol added, and a name followed by a year. If the password is one of these, the estimate drops to the few thousand or few million guesses such a list needs.
3. **The time** assumes a fast computer trying ten thousand million guesses a second against a stolen list of scrambled passwords. A website that locks the account after a few wrong tries is far slower to attack, which is why the store's log-in page of section 19.1 had to be fixed.

The estimate is a guide, not a guarantee: a password you have used on another site, or written down, can leak however long it is. **Use a different password for each important account, and turn on two-factor authentication.**


---

*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official text of the Information Technology Act, 2000 (India Code) on 7 December 2026; this page explains the law for a student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*
