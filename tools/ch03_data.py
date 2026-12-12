"""Data shared by the Chapter 3 online pages (tools/ch03_sections.py) and their drawings (tools/ch03_pictures.py),
10 Dec 2026. Every expression here is checked row by row by the scripts that use it."""

# 3.8: twenty sentences turned into circuits: (sentence, {letter: what 1 means}, output letter, what it means,
# expression in the book's notation)
SENT20 = [
    ("The alarm of the store rings when the back door is opened and the alarm system is switched on.",
     {'D': 'the back door is opened', 'S': 'the system is switched on'}, 'A', 'the alarm rings', "D·S"),
    ("A ceiling fan runs when its switch is on or the room is hotter than 30 °C (it has a sensor).",
     {'S': 'the switch is on', 'H': 'the room is hotter than 30 °C'}, 'F', 'the fan runs', "S + H"),
    ("A phone's screen lights up when a message arrives or the power button is pressed.",
     {'M': 'a message arrives', 'P': 'the power button is pressed'}, 'L', 'the screen lights up', "M + P"),
    ("A car beeps when the engine is on and the seat belt is not fastened.",
     {'E': 'the engine is on', 'B': 'the seat belt is fastened'}, 'W', 'the car beeps', "E·B'"),
    ("The school gate opens when the guard presses its button and it is not a holiday.",
     {'G': 'the guard presses the button', 'H': 'it is a holiday'}, 'O', 'the gate opens', "G·H'"),
    ("An online order is dispatched when it is paid for and the item is in stock.",
     {'P': 'the order is paid for', 'K': 'the item is in stock'}, 'D', 'the order is dispatched', "P·K"),
    ("A login succeeds when the password is right and either the OTP is right or the device is trusted.",
     {'P': 'the password is right', 'O': 'the OTP is right', 'T': 'the device is trusted'}, 'L',
     'the login succeeds', "P·(O + T)"),
    ("A street light is on when it is dark and it has not been switched off for repair.",
     {'D': 'it is dark', 'R': 'it is switched off for repair'}, 'L', 'the light is on', "D·R'"),
    ("A store's discount applies when the bill is over ₹2000 or the customer is a member, but not during a sale.",
     {'B': 'the bill is over ₹2000', 'M': 'the customer is a member', 'S': 'a sale is on'}, 'D',
     'the discount applies', "(B + M)·S'"),
    ("A water heater works when it is switched on and the water level is not low.",
     {'S': 'it is switched on', 'W': 'the water level is low'}, 'H', 'the heater works', "S·W'"),
    ("A quiz buzzer sounds when exactly one of the two buttons is pressed.",
     {'A': 'button A is pressed', 'B': 'button B is pressed'}, 'Z', 'the buzzer sounds', "A ⊕ B"),
    ("A lift door closes when no one stands in the doorway and either the close button is pressed or ten seconds "
     "have passed.",
     {'P': 'someone stands in the doorway', 'C': 'the close button is pressed', 'T': 'ten seconds have passed'},
     'Z', 'the door closes', "P'·(C + T)"),
    ("A study lamp is on when its switch is on and either the room is dark or reading mode is set.",
     {'S': 'the switch is on', 'D': 'the room is dark', 'R': 'reading mode is set'}, 'L', 'the lamp is on',
     "S·(D + R)"),
    ("A payment fails when the balance is too low or the network is down.",
     {'B': 'the balance is too low', 'N': 'the network is down'}, 'F', 'the payment fails', "B + N"),
    ("A smart door unlocks when the right card is shown and the right PIN is typed, or when the fire alarm rings.",
     {'C': 'the right card is shown', 'P': 'the right PIN is typed', 'A': 'the fire alarm rings'}, 'U',
     'the door unlocks', "C·P + A"),
    ("A water pump runs when neither the tank is full nor the power has failed.",
     {'T': 'the tank is full', 'F': 'the power has failed'}, 'P', 'the pump runs', "(T + F)'"),
    ("A warning light shows unless both doors of a bus are shut.",
     {'D': 'the front door is shut', 'E': 'the back door is shut'}, 'W', 'the warning light shows', "(D·E)'"),
    ("A video plays when it has downloaded and either Wi-Fi is on or mobile data is allowed.",
     {'D': 'the video has downloaded', 'W': 'Wi-Fi is on', 'M': 'mobile data is allowed'}, 'V', 'the video plays',
     "D·(W + M)"),
    ("A car's inside light is on when the left door or the right door is open, but not when the light is switched "
     "off.",
     {'L': 'the left door is open', 'R': 'the right door is open', 'O': 'the light is switched off'}, 'I',
     'the inside light is on', "(L + R)·O'"),
    ("A student passes when the theory marks and the practical marks are both enough, or when a re-test was "
     "passed.",
     {'T': 'the theory marks are enough', 'P': 'the practical marks are enough', 'R': 'a re-test was passed'}, 'Y',
     'the student passes', "T·P + R"),
]

# 3.3: NOT, AND and OR from NAND gates only and from NOR gates only:
# (gate, the build in the book's notation, the same build for the drawing (schemdraw's words), how it works)
NAND_BUILDS = [
    ('NOT', "(A·A)'", 'A nand A', "Join both inputs of one NAND gate: A·A = A, so (A·A)' = A'."),
    ('AND', "((A·B)'·(A·B)')'", '(A nand B) nand (A nand B)',
     "A NAND gives (A·B)'; a second NAND used as a NOT turns it round again: ((A·B)')' = A·B."),
    ('OR', "(A'·B')'", '(A nand A) nand (B nand B)',
     "Two NANDs used as NOTs give A' and B'; a third NAND gives (A'·B')' = A + B (De Morgan, section 3.6)."),
]
NOR_BUILDS = [
    ('NOT', "(A + A)'", 'A nor A', "Join both inputs of one NOR gate: A + A = A, so (A + A)' = A'."),
    ('OR', "((A + B)' + (A + B)')'", '(A nor B) nor (A nor B)',
     "A NOR gives (A + B)'; a second NOR used as a NOT turns it round again: ((A + B)')' = A + B."),
    ('AND', "(A' + B')'", '(A nor A) nor (B nor B)',
     "Two NORs used as NOTs give A' and B'; a third NOR gives (A' + B')' = A·B (De Morgan, section 3.6)."),
]
