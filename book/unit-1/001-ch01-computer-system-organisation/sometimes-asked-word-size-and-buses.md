# Sometimes asked: word size, buses and Mbps

**Sometimes asked** · asked in a few school papers; word size and the buses are also in the NCERT textbook · Chapter 1, section 1.4

*The printed book (sections 1.4 and 1.5) explains word size and memory size, and the three buses with their directions. This page shows word size at work, the memory sizes as powers of 2, how the buses carry one read and one write, and the difference between Mbps and MBps.*

## Word size at work

The **word size** of a processor is the number of bits it can work on in one step. Most phones and laptops today are **64-bit**; older computers were 8-, 16- or 32-bit.

**What a 64-bit processor does in one step.** It can add two whole numbers of up to 64 bits each, that is up to 18 446 744 073 709 551 615, in **one** step. A 32-bit processor can hold only 32 bits at a time, so it adds such numbers in **two** steps: first the lower 32 bits of each, then the upper 32 bits with the carry from the first step. The same work, done in half the steps: that is what a bigger word size buys.

**Word size and memory size.** A memory address is a number, and the processor can use only as many addresses as its address can count. A 32-bit address can count 2³² bytes:

2³² = 2² × 2³⁰ = 4 × (1024 × 1024 × 1024) bytes = **4 GB**

so a 32-bit computer cannot use more than 4 GB of RAM. A 64-bit address can count 2⁶⁴ bytes = 16 × 1024⁶ bytes = **16 EB** (exabytes): far more than any computer has.

## The three buses

A **bus** is a set of shared wires that carries signals between the CPU, memory and the other units. The three together are the **system bus**.

| Bus | Carries | Direction | Why |
|---|---|---|---|
| **Data bus** | The data itself | **Two-way** (bidirectional) | The CPU both reads data from memory and writes data into it |
| **Address bus** | The address: which memory location to use | **One-way** (unidirectional): CPU → memory | Only the CPU chooses the location; memory never sends an address back |
| **Control bus** | Control signals such as "read" and "write" | **One-way** (unidirectional): CPU → memory and devices | The CPU gives the orders |

**One read, step by step.**

1. The CPU puts the **address** on the address bus.
2. It puts the signal **"read"** on the control bus.
3. A circuit called the **memory controller** places the content of that address on the **data bus**.
4. The CPU takes the data from the data bus.

**One write, step by step.**

1. The CPU puts the **address** on the address bus.
2. It puts the **data** on the data bus.
3. It puts the signal **"write"** on the control bus, and the data is written into that location.

## Mbps and MBps

- **Mbps** = mega**bits** per second (small b): used for internet speeds.
- **MBps** = mega**bytes** per second (capital B): used for copying files.
- 8 bits = 1 byte, so **divide Mbps by 8 to get MBps**: an 80 Mbps connection moves at most 80 ÷ 8 = 10 MB per second.

## Questions with answers

**Q1.** What is meant by the word size of a computer?

**Answer.** The number of bits the processor can work on in one step, for example 64 bits.

**Q2.** Why can a 32-bit computer not use more than 4 GB of RAM?

**Answer.** Its addresses have 32 bits, so it can number only 2³² bytes, which is 4 GB.

**Q3.** Name the three buses and say which of them is bidirectional.

**Answer.** Data bus, address bus and control bus; only the data bus is bidirectional, because data goes both into and out of the CPU.

**Q4.** What does the memory controller do in a read?

**Answer.** It places the content of the address given by the CPU on the data bus.

**Q5.** A connection is 80 Mbps. What is that in MBps?

**Answer.** 80 ÷ 8 = 10 MBps.
