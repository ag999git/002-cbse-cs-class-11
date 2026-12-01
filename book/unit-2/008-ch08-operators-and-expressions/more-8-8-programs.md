# Online for 8.8: complete programs

*Chapter 8 · section 8.8. More programs to read, run and change. (Until 1 Dec 2026 these programs were section 7.10 of Chapter 7.)*

| Online page | What you will find |
|---|---|
| [Ten more programs](practice-ten-more-programs.md) | Input, process, output: each with its steps, flowchart and run |
| [Programs notebook](practice-colab-notebook.md) | Run and change the programs of section 8.8 in your browser |
| [More programs, below](#more-programs) | A staff member's commission; the cost of petrol for a trip |
| [Kilometres to miles](practice-ten-more-programs.md#4-kilometres-to-miles) | Program 4 of the ten more |

## Flowcharts of Programs 2 to 5

The book prints the flowcharts of Program 1 (the bill) and Program 6 (swap), which has a shape of its own. Programs 2 to 5 have the same shape as Program 1: five boxes from Start to Stop. Here are their flowcharts; the boxes have the numbers of the steps printed beside each program.

### Program 2: simple and compound interest

![Program 2: simple and compound interest: the flowchart](../../assets/images/ch08/c08-flow-interest.png){ width="252" }

### Program 3: Celsius to Fahrenheit

![Program 3: Celsius to Fahrenheit: the flowchart](../../assets/images/ch08/c08-flow-celsius.png){ width="229" }

### Program 4: balls into overs

![Program 4: balls into overs: the flowchart](../../assets/images/ch08/c08-flow-overs.png){ width="225" }

### Program 5: the digits of a three-digit number

![Program 5: the digits of a three-digit number: the flowchart](../../assets/images/ch08/c08-flow-digits.png){ width="225" }

**Reading the figures.** Only what is inside the boxes changes; the shape, input, process, output between Start and Stop, is the skeleton of every program in this section. From Chapter 9 on, decisions add branches to it.

## More programs

### A staff member's commission

The store's owner pays each member of her sales staff a **commission** of 3% of their sales amount. Read a name and a sales amount; show the commission, to the paisa.

<div class="grid" markdown>

1. Start.
2. Input name, amount.
3. commission = amount × 3 ÷ 100.
4. Print name and commission.
5. Stop.

![A staff member's commission: the flowchart](../../assets/images/ch08/c08-prog-commission.png){ width="225" }

</div>

```python
name = input("Name: ")
amount = float(input("Sales amount (Rs): "))
commission = amount * 3 / 100
print(name, "earns Rs", round(commission, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Name: Alice
Sales amount (Rs): 48250.75
Alice earns Rs 1447.52
```

The name is text, so it stays a string; the amount may have paise, so `float()`. 48250.75 × 3 ÷ 100 is 1447.5225, rounded to the paisa: 1447.52. Why round? A float result may carry tiny errors in its last digits (section 7.3), and nobody is paid in fractions of a paisa.

### The cost of petrol for a trip

A maps app knows the distance; you know your car's mileage (kilometres per litre) and today's price of petrol. How much will the trip cost?

<div class="grid" markdown>

1. Start.
2. Input d, m, price.
3. litres = d ÷ m cost = litres × price.
4. Print litres and cost.
5. Stop.

![The cost of petrol for a trip: the flowchart](../../assets/images/ch08/c08-prog-petrol.png){ width="225" }

</div>

```python
d = float(input("Distance (km): "))
m = float(input("Mileage (km/litre): "))
price = float(input("Price (Rs/litre): "))
litres = d / m
cost = litres * price
print("Petrol needed:", litres, "litres")
print("Cost: Rs", round(cost, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Distance (km): 450
Mileage (km/litre): 18
Price (Rs/litre): 104.5
Petrol needed: 25.0 litres
Cost: Rs 2612.5
```

450 ÷ 18 is 25.0 litres, and 25.0 × 104.5 is 2612.5 rupees.

## A question with answer: the total cost

**Write a program that reads a price in rupees with paise (such as 499.99) and the number of items bought, and prints
the total cost rounded to paise. Show a run and trace it.** *(4 marks · Write code)*

```python
price = float(input("Price of one item (Rs): "))
qty = int(input("Number of items: "))
total = price * qty
print("Total: Rs", round(total, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Price of one item (Rs): 499.99
Number of items: 3
Total: Rs 1499.97
```

**Answer.** The price may have paise, so it is read with `float(input())`; a number of items is whole, so it is read with
`int(input())`. Line 3 multiplies them. The product is a float, and 499.99 cannot be stored exactly (section 7.3), so
line 4 rounds the total to two places, the paise, before showing it.

| After line | price | qty | total |
|:-:|:-:|:-:|:-:|
| 1 | 499.99 | – | – |
| 2 | 499.99 | 3 | – |
| 3 | 499.99 | 3 | 1499.97 |

## Before Chapter 10

To control what `print()` writes between its values and at the end, see [print() with sep and end](../007-ch07-data-types-input-output/before-chapter-10-sep-and-end.md).

---

*Every flowchart was drawn, tested and run by program, and every run made by Python 3.12.0.*
