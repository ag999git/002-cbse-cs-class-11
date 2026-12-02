# Chapter 9: Conditional Statements: Draw the flowchart (10)

*Chapter 9 · Questions (online). Two marks each. The answers are drawn by program and checked against the program below each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

Draw each flowchart yourself first: Start and Stop, input and output in parallelograms, one diamond for each condition with Yes and No. Then open the answer: it is drawn with the path of one input in orange, and the program it matches is below it.

**Q1.** Draw the flowchart: read a whole number and print whether it is a multiple of 5. [2] *(E · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 1](../../../assets/images/ch09/c09-web-dq1-path.png){ width="380" }

    *The orange path is the input 35.*

    ```python
    n = int(input())
    if n % 5 == 0:
        print("multiple of 5")
    else:
        print("not a multiple")
    ```
    

    *Runs:* 35 → `multiple of 5`; 12 → `not a multiple`.

**Q2.** Draw the flowchart of the temperature program (Freezing below 0, Cold below 15, Pleasant below 30, otherwise Hot). [2] *(E · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 2](../../../assets/images/ch09/c09-web-dq2-path.png){ width="380" }

    *The orange path is the input -2.*

    ```python
    t = float(input())
    if t < 0:
        print("Freezing")
    elif t < 15:
        print("Cold")
    elif t < 30:
        print("Pleasant")
    else:
        print("Hot")
    ```
    

    *Runs:* -2 → `Freezing`; 10 → `Cold`; 25 → `Pleasant`; 38 → `Hot`.

**Q3.** Draw the flowchart: read the price and quantity, add ₹50 handling only when the total is below ₹500, and print the total. [2] *(E · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 3](../../../assets/images/ch09/c09-web-dq3-path.png){ width="380" }

    *The orange path is the input 120, 3.*

    ```python
    price = float(input())
    qty = int(input())
    total = price * qty
    if total < 500:
        total = total + 50
    print("Total:", total)
    ```
    

    *Runs:* 120, 3 → `Total: 410.0`; 200, 3 → `Total: 600.0`.

**Q4.** Draw the flowchart of the leap-year test written as one condition. [2] *(M · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 4](../../../assets/images/ch09/c09-web-dq4-path.png){ width="380" }

    *The orange path is the input 2024.*

    ```python
    y = int(input())
    if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
        print("Leap year")
    else:
        print("Not a leap year")
    ```
    

    *Runs:* 2024 → `Leap year`; 2100 → `Not a leap year`; 2000 → `Leap year`.

**Q5.** Draw the flowchart: divisible by 3, by 7, by both or by neither. [2] *(M · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 5](../../../assets/images/ch09/c09-web-dq5-path.png){ width="380" }

    *The orange path is the input 21.*

    ```python
    n = int(input())
    if n % 3 == 0 and n % 7 == 0:
        print("Both")
    elif n % 3 == 0:
        print("By 3")
    elif n % 7 == 0:
        print("By 7")
    else:
        print("Neither")
    ```
    

    *Runs:* 21 → `Both`; 9 → `By 3`; 14 → `By 7`; 10 → `Neither`.

**Q6.** Draw the flowchart: the smallest of three numbers. [2] *(M · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 6](../../../assets/images/ch09/c09-web-dq6-path.png){ width="380" }

    *The orange path is the input 4, -2, 9.*

    ```python
    a = float(input())
    b = float(input())
    c = float(input())
    small = a
    if b < small:
        small = b
    if c < small:
        small = c
    print("Smallest:", small)
    ```
    

    *Runs:* 4, -2, 9 → `Smallest: -2.0`; 5, 5, 6 → `Smallest: 5.0`.

**Q7.** Draw the flowchart of the income-tax program. [2] *(M · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 7](../../../assets/images/ch09/c09-web-dq7-path.png){ width="380" }

    *The orange path is the input 250000.*

    ```python
    s = float(input())
    if s <= 300000:
        tax = 0
    elif s <= 700000:
        tax = (s - 300000) * 5 / 100
    else:
        tax = 20000 + (s - 700000) * 10 / 100
    print("Tax:", tax)
    ```
    

    *Runs:* 250000 → `Tax: 0`; 500000 → `Tax: 10000.0`; 900000 → `Tax: 40000.0`.

**Q8.** Draw the flowchart of the water-park rule: children under 12 only with an adult. [2] *(E · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 8](../../../assets/images/ch09/c09-web-dq8-path.png){ width="380" }

    *The orange path is the input 10, n.*

    ```python
    age = int(input())
    adult = input()
    if age >= 12 or adult == "y":
        print("Allowed")
    else:
        print("Not allowed")
    ```
    

    *Runs:* 10, n → `Not allowed`; 10, y → `Allowed`; 15, n → `Allowed`.

**Q9.** Draw the flowchart of the quadrant program. [2] *(M · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 9](../../../assets/images/ch09/c09-web-dq9-path.png){ width="380" }

    *The orange path is the input 3, 4.*

    ```python
    x = float(input())
    y = float(input())
    if x == 0 or y == 0:
        print("On an axis")
    elif x > 0 and y > 0:
        print("Quadrant I")
    elif x < 0 and y > 0:
        print("Quadrant II")
    elif x < 0:
        print("Quadrant III")
    else:
        print("Quadrant IV")
    ```
    

    *Runs:* 3, 4 → `Quadrant I`; -3, 4 → `Quadrant II`; -3, -4 → `Quadrant III`; 3, -4 → `Quadrant IV`; 0, 5 → `On an axis`.

**Q10.** Draw the flowchart: a student passes only if both marks are 33 or more. [2] *(E · 9.3–9.8)*

??? note "Answer: the flowchart"
    ![Flowchart answer to question 10](../../../assets/images/ch09/c09-web-dq10-path.png){ width="380" }

    *The orange path is the input 40, 70.*

    ```python
    m1 = int(input())
    m2 = int(input())
    if m1 >= 33 and m2 >= 33:
        print("Pass")
    else:
        print("Fail")
    ```
    

    *Runs:* 40, 70 → `Pass`; 40, 20 → `Fail`.

