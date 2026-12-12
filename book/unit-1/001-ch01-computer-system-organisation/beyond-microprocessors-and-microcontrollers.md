# Beyond syllabus: microprocessors and microcontrollers

*Chapter 1 · Beyond the syllabus (in NCERT). The printed book (section 1.4) explains the CPU, cores, clock speed and word size, and that the CPU of a phone or a PC is a microprocessor. The CBSE syllabus does not name the generations of microprocessors or the microcontroller, and no recent paper has asked them, but the NCERT textbook has both: they are here.*

## The generations of microprocessors

A **microprocessor** is a whole CPU on one chip. Since the first one in 1971, each generation has worked on more bits at a time, used more memory and run faster. The table follows the NCERT textbook; the memory sizes are also written as powers of 2 (an activity in NCERT).

| Generation | Era | Chip type | Word size | Maximum memory | Clock speed | Cores |
|---|---|---|---|---|---|---|
| First | 1971–73 | LSI | 4/8 bit | 1 KB = 2¹⁰ bytes | 108 kHz–200 kHz | Single |
| Second | 1974–78 | LSI | 8 bit | 1 MB = 2²⁰ bytes | Up to 2 MHz | Single |
| Third | 1979–80 | VLSI | 16 bit | 16 MB = 2²⁴ bytes | 4 MHz–6 MHz | Single |
| Fourth | 1981–95 | VLSI | 32 bit | 4 GB = 2³² bytes | Up to 133 MHz | Single |
| Fifth | 1995 till date | SLSI | 64 bit | 64 GB = 2³⁶ bytes | 533 MHz and above (a few GHz today) | Multicore |

A few well-known examples of each generation:

| Generation | Examples |
|---|---|
| First | Intel 4004, 8008 |
| Second | Intel 8080, 8085; Motorola 6800 |
| Third | Intel 8086 |
| Fourth | Intel 80386; Motorola 68030 |
| Fifth | Pentium, Celeron, Xeon; today's laptop and phone processors |

**How to read it.** LSI, VLSI and SLSI (Large, Very Large and Super Large Scale Integration) say how many components fit on one chip. Every column grows from top to bottom: word size from 4 to 64 bits, memory from 1 KB to 64 GB, clock speed from kilohertz to gigahertz, and from one core to many.

**Which generation?** A processor's word size places it: a 64-bit, multicore processor, like the one in your phone, is fifth generation.

## The microcontroller

A **microcontroller** is a small computer on one chip: a CPU **with** a fixed amount of RAM and ROM, a clock and input and output ports, all on the same chip. A microprocessor has only the CPU on its chip; its memory and devices are outside.

A microcontroller is built into another machine to do **one job**, over and over, without anyone touching it. Because it does one job, it is small, cheap and uses little power.

| Where | What its microcontroller does |
|---|---|
| Washing machine | Runs the washing cycle: fills water, soaks and washes, drains, spins dry |
| Microwave oven | Reads the keypad, counts down the time, switches the heating on and off |
| TV remote | Reads the button pressed and sends its code to the TV |
| Keyboard and mouse | Turn key presses and movements into codes for the computer |
| Digital camera | Controls the lens, the shutter and saving the picture |
| Pen drive | Manages where each file is kept in its flash chips |
| Smart bulb, smartwatch | Follow commands from a phone app; count steps; switch on and off |

| Basis of difference | Microprocessor | Microcontroller |
|---|---|---|
| On the chip | The CPU only | CPU, RAM, ROM, clock and ports |
| Memory and devices | Outside the chip, chosen by the maker of the computer | Fixed, on the same chip |
| Used for | Many jobs: it runs any program | One fixed job |
| Size, cost, power | Larger, costlier, uses more power | Small, cheap, uses little power |
| Example | A laptop's or phone's processor | A washing machine, a smart bulb |

## Questions with answers

**Q1.** How is a microcontroller different from a microprocessor?

**Answer.** A microprocessor has only the CPU on its chip and can run any program; a microcontroller has the CPU, RAM, ROM and input and output ports on one chip and does one fixed job.

**Q2.** Why do smart home appliances have a microcontroller instead of a microprocessor?

**Answer.** An appliance such as a smart bulb or a washing machine needs only one job done, so a microcontroller is enough, and it is smaller, cheaper and uses less power.

**Q3.** A computer has a 64-bit, quad-core processor. Which generation of microprocessor is it?

**Answer.** The fifth: 64-bit word size and more than one core.

**Q4.** Write the maximum memory size of a fourth-generation microprocessor as a power of 2.

**Answer.** 4 GB = 4 × 2³⁰ bytes = 2³² bytes.
