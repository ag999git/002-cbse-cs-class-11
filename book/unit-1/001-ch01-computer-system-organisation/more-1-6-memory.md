# Online for 1.6: memory

*Chapter 1 · section 1.6. The book explains why a computer has so many kinds of memory, RAM and ROM, booting, addresses, cache and secondary memory. This page links how a hard disk finds data, the memory pyramid with real speeds and sizes and the types of RAM and ROM, and explains how a phone's storage keeps your photos.*

| Online page | What you will find |
|---|---|
| [How a hard disk finds data](helps-tracks-and-sectors.md) | *Helps you understand:* how a hard disk finds data on its tracks and sectors, and why its moving arm and spinning platters make it slower than an SSD |
| [The memory hierarchy in depth](beyond-memory-hierarchy.md) | The memory pyramid in full, with rough sizes and speeds; if one nanosecond were one second; cache hit and miss; virtual memory |
| [EPROM, flash and the other types of RAM and ROM](sometimes-asked-types-of-rom-ram.md) | EPROM, flash memory and the other types of RAM and ROM, with where each is used |

## How a phone's storage keeps your photos

Your phone's storage, the "128 GB" of its specification sheet, is **flash memory**: the same kind of chip as in an SSD, a pen drive and a memory card.

1. **Saving.** When you take a photo, the picture is first in RAM; the camera app then writes the file into the flash chips. Flash keeps each bit as a tiny electric charge trapped in a memory cell.
2. **Keeping.** The charge stays trapped when the power goes, so the photo stays when the phone is switched off, for years: flash is **non-volatile**. RAM is not: what was in RAM is gone.
3. **Looking.** When you open the gallery, the photo is **copied** from storage into RAM, and the CPU sends it to the screen. Close the app and the copy in RAM is soon replaced; the copy in storage stays.
4. **Wearing.** Each flash cell can be rewritten only a limited number of times, so the phone spreads its writing over all the cells, and no cell wears out early.

**Why the phone shows less than 128 GB.** The maker counts 1 GB as 1 000 000 000 bytes, so "128 GB" is 128 000 000 000 bytes. A computer that counts 1 GB as 1024 × 1024 × 1024 bytes shows this as about **119.2 GB**; and the operating system itself takes part of the storage before you save anything (the 1000-or-1024 question is on the page of section 1.7).

**In one line:** memory close to the CPU is **fast, small and costly**; memory far from it is **big, slow and cheap**; a computer uses all of them, so that it is both fast and able to hold a lot.
