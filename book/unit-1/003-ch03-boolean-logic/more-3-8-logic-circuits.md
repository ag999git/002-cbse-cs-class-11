# Online for 3.8: logic circuits

*Chapter 3 · section 3.8. The book draws circuits from expressions, reads circuits back as expressions, builds a circuit from NAND gates only, and turns sentences into circuits. This page gives the eight-row checks of the printed worked examples, the water-pump case study, twenty sentences turned into circuits, and, beyond the syllabus, how a computer adds two bits.*

| Online page | What you will find |
|---|---|
| [Logic circuits, to draw and to read (30 questions)](questions/10-circuits.md) | Thirty circuits to draw and read, every answer checked row by row |
| [Circuits with NAND gates only, or NOR gates only (20 questions)](questions/11-nand-nor-only.md) | Circuits of NAND gates only and NOR gates only |
| [NAND, NOR and the universal gates](more-3-3-nand-nor-universal.md) | NOT, AND and OR built from NAND or NOR gates only |
| [Two bits for three results](challenge-two-bits-three-results.md) | Challenge: two bits for three results |

## Worked example 3, checked row by row

The book reads the circuit as Y = (A·B + C')' and simplifies it to (A' + B')·C. Both forms, row by row:

| A | B | C | (A·B + C')' | (A' + B')·C |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 |

The last two columns match in all eight rows.

## Worked example 13: the lift, all eight rows

The lift moves (M = 1) when the door is closed (D) and a button is pressed (B), or the emergency key is turned (K).

![M = D·B + K](../../assets/images/ch03/c03-case-lift-v12.png){ width="300" }

| D | B | K | M = D·B + K |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

Output column: 0, 1, 0, 1, 0, 1, 1, 1.

## Worked example 14: the phone, all eight rows

The phone unlocks (U = 1) when the face matches (F) or the PIN is right (P), and it is not in lockdown (L).

![U = (F + P)·L'](../../assets/images/ch03/c03-case-phone-v12.png){ width="300" }

| F | P | L | U = (F + P)·L' |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Output column: 0, 0, 1, 0, 1, 0, 1, 0.

*Why the brackets in U = (F + P)·L'?* Without them, F + P·L' would unlock a matching face even in lockdown (row F = 1, P = 0, L = 1 gives 1).

## Case study: the school's water pump

**A school's water pump P runs when the tank is not full and the power is on, or when the caretaker presses the test switch.** Let T = 1 mean "the tank is full", W = 1 "the power is on", and S = 1 "the test switch is pressed". (i) Write the Boolean expression for P. (ii) How many rows has its truth table? (iii) Give the output column, for T, W, S = 000 to 111. (iv) Draw the circuit. (v) Does the pump run when the tank is full, the power is on and the switch is not pressed? [5 marks]

??? success "The answer (try first)"

    (i) **P = T'·W + S**: "not full" is T', "and" is ·, "or" is +. (ii) 2³ = **8** rows. (iii) **0, 1, 1, 1, 0, 1, 0, 1**. (iv) A NOT for T', an AND for T'·W, an OR with S (the circuit below). (v) **No**: T = 1, W = 1, S = 0 gives P = 0·1 + 0 = 0. *How to answer:* say what 1 means for each letter before writing the expression.

![The pump: P = T'·W + S](../../assets/images/ch03/c03-ec-pump-v12.png){ width="320" }

| T | W | S | P = T'·W + S |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 |

## Twenty sentences turned into circuits

For each sentence: say what 1 means for each letter, write the expression, then draw the circuit. Open the answer to see all three.

**1.** The alarm of the store rings when the back door is opened and the alarm system is switched on.

??? success "The answer (try first)"

    D = 1: the back door is opened; S = 1: the system is switched on; A = 1: the alarm rings.<br>**A = D·S**
    
    ![A = D·S](../../assets/images/ch03/c03-sent-01.png){ width="300" }

**2.** A ceiling fan runs when its switch is on or the room is hotter than 30 °C (it has a sensor).

??? success "The answer (try first)"

    S = 1: the switch is on; H = 1: the room is hotter than 30 °C; F = 1: the fan runs.<br>**F = S + H**
    
    ![F = S + H](../../assets/images/ch03/c03-sent-02.png){ width="300" }

**3.** A phone's screen lights up when a message arrives or the power button is pressed.

??? success "The answer (try first)"

    M = 1: a message arrives; P = 1: the power button is pressed; L = 1: the screen lights up.<br>**L = M + P**
    
    ![L = M + P](../../assets/images/ch03/c03-sent-03.png){ width="300" }

**4.** A car beeps when the engine is on and the seat belt is not fastened.

??? success "The answer (try first)"

    E = 1: the engine is on; B = 1: the seat belt is fastened; W = 1: the car beeps.<br>**W = E·B'**
    
    ![W = E·B'](../../assets/images/ch03/c03-sent-04.png){ width="300" }

**5.** The school gate opens when the guard presses its button and it is not a holiday.

??? success "The answer (try first)"

    G = 1: the guard presses the button; H = 1: it is a holiday; O = 1: the gate opens.<br>**O = G·H'**
    
    ![O = G·H'](../../assets/images/ch03/c03-sent-05.png){ width="300" }

**6.** An online order is dispatched when it is paid for and the item is in stock.

??? success "The answer (try first)"

    P = 1: the order is paid for; K = 1: the item is in stock; D = 1: the order is dispatched.<br>**D = P·K**
    
    ![D = P·K](../../assets/images/ch03/c03-sent-06.png){ width="300" }

**7.** A login succeeds when the password is right and either the OTP is right or the device is trusted.

??? success "The answer (try first)"

    P = 1: the password is right; O = 1: the OTP is right; T = 1: the device is trusted; L = 1: the login succeeds.<br>**L = P·(O + T)**
    
    ![L = P·(O + T)](../../assets/images/ch03/c03-sent-07.png){ width="300" }

**8.** A street light is on when it is dark and it has not been switched off for repair.

??? success "The answer (try first)"

    D = 1: it is dark; R = 1: it is switched off for repair; L = 1: the light is on.<br>**L = D·R'**
    
    ![L = D·R'](../../assets/images/ch03/c03-sent-08.png){ width="300" }

**9.** A store's discount applies when the bill is over ₹2000 or the customer is a member, but not during a sale.

??? success "The answer (try first)"

    B = 1: the bill is over ₹2000; M = 1: the customer is a member; S = 1: a sale is on; D = 1: the discount applies.<br>**D = (B + M)·S'**
    
    ![D = (B + M)·S'](../../assets/images/ch03/c03-sent-09.png){ width="300" }

**10.** A water heater works when it is switched on and the water level is not low.

??? success "The answer (try first)"

    S = 1: it is switched on; W = 1: the water level is low; H = 1: the heater works.<br>**H = S·W'**
    
    ![H = S·W'](../../assets/images/ch03/c03-sent-10.png){ width="300" }

**11.** A quiz buzzer sounds when exactly one of the two buttons is pressed.

??? success "The answer (try first)"

    A = 1: button A is pressed; B = 1: button B is pressed; Z = 1: the buzzer sounds.<br>**Z = A ⊕ B**
    
    ![Z = A ⊕ B](../../assets/images/ch03/c03-sent-11.png){ width="300" }

**12.** A lift door closes when no one stands in the doorway and either the close button is pressed or ten seconds have passed.

??? success "The answer (try first)"

    P = 1: someone stands in the doorway; C = 1: the close button is pressed; T = 1: ten seconds have passed; Z = 1: the door closes.<br>**Z = P'·(C + T)**
    
    ![Z = P'·(C + T)](../../assets/images/ch03/c03-sent-12.png){ width="300" }

**13.** A study lamp is on when its switch is on and either the room is dark or reading mode is set.

??? success "The answer (try first)"

    S = 1: the switch is on; D = 1: the room is dark; R = 1: reading mode is set; L = 1: the lamp is on.<br>**L = S·(D + R)**
    
    ![L = S·(D + R)](../../assets/images/ch03/c03-sent-13.png){ width="300" }

**14.** A payment fails when the balance is too low or the network is down.

??? success "The answer (try first)"

    B = 1: the balance is too low; N = 1: the network is down; F = 1: the payment fails.<br>**F = B + N**
    
    ![F = B + N](../../assets/images/ch03/c03-sent-14.png){ width="300" }

**15.** A smart door unlocks when the right card is shown and the right PIN is typed, or when the fire alarm rings.

??? success "The answer (try first)"

    C = 1: the right card is shown; P = 1: the right PIN is typed; A = 1: the fire alarm rings; U = 1: the door unlocks.<br>**U = C·P + A**
    
    ![U = C·P + A](../../assets/images/ch03/c03-sent-15.png){ width="300" }

**16.** A water pump runs when neither the tank is full nor the power has failed.

??? success "The answer (try first)"

    T = 1: the tank is full; F = 1: the power has failed; P = 1: the pump runs.<br>**P = (T + F)'**
    
    ![P = (T + F)'](../../assets/images/ch03/c03-sent-16.png){ width="300" }

**17.** A warning light shows unless both doors of a bus are shut.

??? success "The answer (try first)"

    D = 1: the front door is shut; E = 1: the back door is shut; W = 1: the warning light shows.<br>**W = (D·E)'**
    
    ![W = (D·E)'](../../assets/images/ch03/c03-sent-17.png){ width="300" }

**18.** A video plays when it has downloaded and either Wi-Fi is on or mobile data is allowed.

??? success "The answer (try first)"

    D = 1: the video has downloaded; W = 1: Wi-Fi is on; M = 1: mobile data is allowed; V = 1: the video plays.<br>**V = D·(W + M)**
    
    ![V = D·(W + M)](../../assets/images/ch03/c03-sent-18.png){ width="300" }

**19.** A car's inside light is on when the left door or the right door is open, but not when the light is switched off.

??? success "The answer (try first)"

    L = 1: the left door is open; R = 1: the right door is open; O = 1: the light is switched off; I = 1: the inside light is on.<br>**I = (L + R)·O'**
    
    ![I = (L + R)·O'](../../assets/images/ch03/c03-sent-19.png){ width="300" }

**20.** A student passes when the theory marks and the practical marks are both enough, or when a re-test was passed.

??? success "The answer (try first)"

    T = 1: the theory marks are enough; P = 1: the practical marks are enough; R = 1: a re-test was passed; Y = 1: the student passes.<br>**Y = T·P + R**
    
    ![Y = T·P + R](../../assets/images/ch03/c03-sent-20.png){ width="300" }

## Beyond the syllabus: how a computer adds two bits

Adding two bits A and B gives a **sum** bit S and a **carry** bit C, just as 7 + 5 in decimal gives 2 and a carry of 1. Look at the four rows: the sum is 1 when exactly one input is 1 (XOR), and the carry is 1 only when both are 1 (AND). So one XOR gate and one AND gate, the **half adder**, add two bits; chains of such circuits add whole numbers inside the CPU (Chapter 1).

| A | B | S = A ⊕ B | C = A·B |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

Read each row as a sum: 1 + 1 = 10 in binary (carry 1, sum 0).

![The half adder: S = A ⊕ B and C = A·B](../../assets/images/ch03/c03-half-adder.png){ width="420" }

**In one line:** a **logic circuit** is gates joined by wires; draw it from an expression **inside out** (brackets, NOT, AND, OR), and read it back **from the inputs to the output**.
