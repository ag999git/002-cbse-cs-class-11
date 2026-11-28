# Explained: The OS at work: see it in Task Manager

*Chapter 2 · Explained. The printed chapter lists the functions of an operating system, with where you can see each one. Here is the clearest place to see them all at once: Task Manager on a Windows computer, and the same things on a phone.*

## Open it yourself

On a Windows computer, press **Ctrl + Shift + Esc**: Task Manager opens. (On a Mac, the same tool is **Activity
Monitor**; on an Android phone, the nearest are **Settings → Apps**, **Settings → Battery** and **Settings → Storage**.)

![Task Manager, Processes tab (a simplified drawing)](../../assets/images/ch02/c02-taskmanager.png){ width="675" }

## What each part shows

| In Task Manager | What you see | The OS function it shows |
|---|---|---|
| **Processes** tab, the list | every program running now (each one is a **process**) | **process management**: the OS starts and ends programs and keeps track of each |
| **CPU** column | the share of the CPU each program is using now | **process management**: the OS gives each program its turns on the CPU |
| **Memory** column | how much RAM each program holds | **memory management**: the OS gives RAM to each program and takes it back when the program ends |
| **Disk** column | how fast each program reads and writes files | **file management**: the OS reads and writes every file for the programs |
| **Network** column, **Performance** tab | Wi-Fi, the GPU, the disks, each drawn as a graph | **device management**: the OS works every device through its driver |
| **Users** tab | who is signed in | **security**: only allowed users get in, and each user's files are kept apart |
| the window itself, the buttons, the right-click menu | how you give commands and see results | **user interface** |

**Try it.** Open Task Manager, then open a big program such as a browser with many tabs: watch its CPU and Memory
numbers rise. Close it: they drop, because the OS took its RAM back. Select a program and press **End task**: the OS
stops it (use this only for a program that has stopped responding, and never for one you do not know).

## Several cores

On the **Performance** tab, the CPU graph can be split into one small graph for each **core**. A processor with 8 cores
can really run 8 programs at the same instant, one on each core, and each core still shares its time among many
programs in turns.

## Humanware: the people

Some books say a computer system has four parts: **hardware**, the **operating system**, **application programs** and
**humanware**, the people who use it. Task Manager's **Users** tab is where the OS shows the humanware: the people
signed in to this computer.
