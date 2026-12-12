# Helps you understand: how a hard disk finds data

*Chapter 1 · Helps you understand. The printed book (section 1.6) says that a hard disk keeps data as magnetic spots on spinning platters and is slower than an SSD; this page shows how it finds the data, and why that takes time.*

![Tracks and sectors on a platter](../../assets/images/ch01/c01-fig-tracks.png)

## Tracks and sectors

- The surface of each platter is divided into rings called **tracks**, and each track into slices called **sectors**. A sector usually holds 512 or 4096 bytes.
- To read a file, the arm moves the head to the right **track**, then waits for the right **sector** to spin under it.
- This moving and waiting is why a hard disk (HDD) is far slower than an SSD, which has no moving parts: an SSD reaches any of its flash chips directly.

**Reading the figure:** the rings are the tracks; one slice of a ring is a sector; the head on its arm moves across the tracks, and the platter spins the sectors under it.

## Questions with answers

**Q1.** What are tracks and sectors?

**Answer.** Tracks are the rings into which the surface of a platter is divided; a sector is a slice of a track, holding usually 512 or 4096 bytes.

**Q2.** Why is a hard disk slower than an SSD?

**Answer.** Its arm must move the head to the right track and then wait for the right sector to spin under it; an SSD has no moving parts.
