# Practice: ten more programs

*Chapter 8 · Practice. Section 8.8 shows six complete programs. Here are ten more, in the same three parts: input, process, output. Each is shown as numbered steps, as a flowchart with the same numbers (section 5.4), as a program, and as a run. Cover the run, predict it, then check.*

| No. | Program | Reads | Shows |
|:-:|---|---|---|
| 1 | [A bill with GST](#1-a-bill-with-gst) | price, qty, gst | total, to the paisa |
| 2 | [A mobile data pack](#2-a-mobile-data-pack) | per_day, days | total |
| 3 | [A cab fare](#3-a-cab-fare) | base, rate, km | fare |
| 4 | [Kilometres to miles](#4-kilometres-to-miles) | km | miles |
| 5 | [A phone's storage](#5-a-phones-storage) | used, size | free; pct |
| 6 | [A recipe for more people](#6-a-recipe-for-more-people) | grams, people | need |
| 7 | [A fuel bill split among friends](#7-a-fuel-bill-split-among-friends) | bill, friends | share |
| 8 | [Swap two values](#8-swap-two-values) | a, b | a, b (before and after) |
| 9 | [The average of three tests](#9-the-average-of-three-tests) | t1, t2, t3 | avg |
| 10 | [Time to download a file](#10-time-to-download-a-file) | size, speed | secs |

## 1. A bill with GST

A clothing store adds GST to the price of what you buy. Read the price of one item, how many you buy and the GST rate in per cent; show the total to the paisa.

<div class="grid" markdown>

1. Start.
2. Input price, qty, gst.
3. total = price × qty × (1 + gst ÷ 100).
4. Print total, to the paisa.
5. Stop.

![A bill with GST: the flowchart](../../assets/images/ch08/c08-prog-gst-bill.png){ width="237" }

</div>

```python
price = float(input("Price of one item (Rs): "))
qty = int(input("How many: "))
gst = float(input("GST (%): "))
total = price * qty * (1 + gst / 100)
print("Total: Rs", round(total, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Price of one item (Rs): 499
How many: 2
GST (%): 18
Total: Rs 1177.64
```

The price and the GST rate may have a point, so `float()`; a number of items is whole, so `int()`. 1 + gst ÷ 100 turns 18% into 1.18.

## 2. A mobile data pack

A data pack gives a fixed amount of data every day. Read the data per day (GB) and the number of days; show the total data of the pack.

<div class="grid" markdown>

1. Start.
2. Input per_day, days.
3. total = per_day × days.
4. Print total.
5. Stop.

![A mobile data pack: the flowchart](../../assets/images/ch08/c08-prog-data-pack.png){ width="225" }

</div>

```python
per_day = float(input("Data per day (GB): "))
days = int(input("Days: "))
total = per_day * days
print("Total data:", total, "GB")
```

*A run (the typed values are shown after the prompts):*

```text
Data per day (GB): 1.5
Days: 28
Total data: 42.0 GB
```

A float times an int gives a float, so the total shows a point: 42.0.

## 3. A cab fare

A cab app charges a fixed base fare and then a rate for every kilometre. Read the base fare, the rate and the distance; show the fare.

<div class="grid" markdown>

1. Start.
2. Input base, rate, km.
3. fare = base + rate × km.
4. Print fare.
5. Stop.

![A cab fare: the flowchart](../../assets/images/ch08/c08-prog-cab-fare.png){ width="225" }

</div>

```python
base = float(input("Base fare (Rs): "))
rate = float(input("Rate per km (Rs): "))
km = float(input("Distance (km): "))
fare = base + rate * km
print("Fare: Rs", round(fare, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Base fare (Rs): 50
Rate per km (Rs): 12.5
Distance (km): 14.2
Fare: Rs 227.5
```

Python multiplies before it adds (Chapter 8), so `base + rate * km` adds the base fare to the cost of the kilometres.

## 4. Kilometres to miles

A running app shows distance in kilometres; a friend abroad asks for miles. One kilometre is 0.621371 mile.

<div class="grid" markdown>

1. Start.
2. Input km.
3. miles = km × 0.621371.
4. Print miles.
5. Stop.

![Kilometres to miles: the flowchart](../../assets/images/ch08/c08-prog-km-to-miles.png){ width="225" }

</div>

```python
km = float(input("Distance (km): "))
miles = km * 0.621371
print("Miles:", round(miles, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Distance (km): 21.1
Miles: 13.11
```

A half marathon is 21.1 km; rounded to two places, it is 13.11 miles.

## 5. A phone's storage

Read how much of a phone's storage is used and how much it has in all (both in GB); show the free space and the percentage used.

<div class="grid" markdown>

1. Start.
2. Input used, size.
3. free = size − used pct = used ÷ size × 100.
4. Print free.
5. Print pct.
6. Stop.

![A phone's storage: the flowchart](../../assets/images/ch08/c08-prog-phone-storage.png){ width="237" }

</div>

```python
used = float(input("Used (GB): "))
size = float(input("Storage (GB): "))
free = size - used
pct = used / size * 100
print("Free:", round(free, 1), "GB")
print("Used:", round(pct, 1), "%")
```

*A run (the typed values are shown after the prompts):*

```text
Used (GB): 97.4
Storage (GB): 128
Free: 30.6 GB
Used: 76.1 %
```

One process box may hold two steps; the program writes them on two lines.

## 6. A recipe for more people

A recipe app gives the grams of an ingredient for 4 people. Read the grams and the number of people you are cooking for; show the grams you need.

<div class="grid" markdown>

1. Start.
2. Input grams, people.
3. need = grams × people ÷ 4.
4. Print need.
5. Stop.

![A recipe for more people: the flowchart](../../assets/images/ch08/c08-prog-recipe.png){ width="225" }

</div>

```python
grams = float(input("Grams for 4 people: "))
people = int(input("People: "))
need = grams * people / 4
print("You need", round(need), "g")
```

*A run (the typed values are shown after the prompts):*

```text
Grams for 4 people: 250
People: 6
You need 375 g
```

`round()` with one argument gives a whole number of grams (section 7.1).

## 7. A fuel bill split among friends

Friends share the petrol bill of a trip equally. Read the bill and the number of friends; show each share to the paisa.

<div class="grid" markdown>

1. Start.
2. Input bill, friends.
3. share = bill ÷ friends.
4. Print share.
5. Stop.

![A fuel bill split among friends: the flowchart](../../assets/images/ch08/c08-prog-split-bill.png){ width="225" }

</div>

```python
bill = float(input("Petrol bill (Rs): "))
friends = int(input("Friends: "))
share = bill / friends
print("Each pays Rs", round(share, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Petrol bill (Rs): 2612.5
Friends: 3
Each pays Rs 870.83
```

2612.5 ÷ 3 never ends (870.8333…), so the share is rounded to the paisa: 870.83.

## 8. Swap two values

Read two names; swap them, so that the first name now holds the second value and the second name the first; show both before and after.

<div class="grid" markdown>

1. Start.
2. Input a, b.
3. Print a, b.
4. a, b = b, a.
5. Print a, b.
6. Stop.

![Swap two values: the flowchart](../../assets/images/ch08/c08-prog-swap.png){ width="225" }

</div>

```python
a = input("First: ")
b = input("Second: ")
print("Before:", a, b)
a, b = b, a
print("After:", a, b)
```

*A run (the typed values are shown after the prompts):*

```text
First: Alice
Second: Bob
Before: Alice Bob
After: Bob Alice
```

`a, b = b, a` works out the right side first, both values, and only then ties the names (section 6.7).

## 9. The average of three tests

Read the marks of three unit tests; show their average to two places.

<div class="grid" markdown>

1. Start.
2. Input t1, t2, t3.
3. avg = (t1 + t2 + t3) ÷ 3.
4. Print avg.
5. Stop.

![The average of three tests: the flowchart](../../assets/images/ch08/c08-prog-average.png){ width="225" }

</div>

```python
t1 = float(input("Test 1: "))
t2 = float(input("Test 2: "))
t3 = float(input("Test 3: "))
avg = (t1 + t2 + t3) / 3
print("Average:", round(avg, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Test 1: 18
Test 2: 22.5
Test 3: 20
Average: 20.17
```

The brackets make Python add the three marks before it divides (section 8.7).

## 10. Time to download a file

A file of a given size (MB, megabytes) downloads at a given speed (Mbps, megabits per second). One byte is 8 bits (Chapter 1). Show the time in seconds.

<div class="grid" markdown>

1. Start.
2. Input size, speed.
3. secs = size × 8 ÷ speed.
4. Print secs.
5. Stop.

![Time to download a file: the flowchart](../../assets/images/ch08/c08-prog-download.png){ width="225" }

</div>

```python
size = float(input("File size (MB): "))
speed = float(input("Speed (Mbps): "))
secs = size * 8 / speed
print("Time:", round(secs, 1), "seconds")
```

*A run (the typed values are shown after the prompts):*

```text
File size (MB): 750
Speed (Mbps): 40
Time: 150.0 seconds
```

The size is in bytes and the speed in bits, so the size is multiplied by 8 first.

---

*Every flowchart was drawn and run by program, and every run made by Python 3.12.0.*
