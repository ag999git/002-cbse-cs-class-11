# Online for 1.5: block diagram of a computer

*Chapter 1 · section 1.5. The book explains the functional units, the paths between them, the Von Neumann architecture and the bus, and follows one key press through the units. This page links the real parts in large full-colour drawings, puts each part in its unit of the block diagram, and follows a photo from the camera to the screen and into storage.*

| Online page | What you will find |
|---|---|
| [Inside the computer](see-it-inside-the-computer.md) | The cabinet, the motherboard, the CPU, the RAM and the drives, in large full-colour drawings, each part labelled |

## Each part in its unit

The block diagram is a plan; the cabinet is the real thing. This table puts each real part in the unit of the block diagram it belongs to.

| Real part | Unit of the block diagram | Why |
|---|---|---|
| CPU chip (processor) | CPU | The control unit, the ALU and the registers are all inside it |
| RAM modules | Primary memory | The working memory: programs and data in use |
| ROM chip on the motherboard | Primary memory | The start-up program (firmware) |
| SSD | Secondary memory | Keeps programs and files in flash chips |
| Hard disk (HDD) | Secondary memory | Keeps programs and files as magnetic spots |
| Keyboard, mouse | Input unit | Plugged in from outside the cabinet |
| Monitor | Output unit | Plugged in from outside the cabinet |
| Graphics card | On the way to the output unit | Makes the picture that is sent to the monitor |
| Motherboard | Not a unit: it joins them | Its copper tracks are the bus between the units |
| Power supply, fans, cables | Not units | They give power, keep the parts cool and connect them |

## A photo, from the camera to storage

The book follows one key press through the units. A photo takes the same path, with one difference at the end.

1. **Input:** The camera turns light into data and sends it to the CPU.
2. **Store:** The CPU puts the picture into RAM.
3. **Process:** The camera app, also in RAM, tells the CPU what to do: adjust the colours and the brightness, then pack the picture into a file of a few MB (a JPEG).
4. **Output:** The CPU sends the picture to the screen: you see the photo.
5. **Storage:** The camera app saves the file from RAM into the phone's storage (secondary memory) at once, so the photo is still there when the phone is switched off.

**The difference:** a document reaches storage only when **you** save it (step 5 of the key press); a photo is saved by the camera app **at once**, without being asked. Both pass through the CPU and RAM on the way: no unit sends data straight to another.

**In one line:** the **block diagram** shows the functional units (input, CPU, primary and secondary memory, output) and the paths between them; all data passes through the CPU and primary memory.
