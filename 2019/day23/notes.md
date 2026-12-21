---
algorithms: intcode, simulation, deque
puzzle: Fifty Intcode computers send packets to one another over a network. Part 1 wants the first packet sent to address 255; part 2 adds a NAT that wakes the network when idle, and wants the first value it delivers twice in a row.
---

Fifty copies of the Intcode program on a network, each given its address as its first input. The solution steps them in turns, one instruction each per round (`single_step=True`), so no computer can block the rest. Every three outputs make a packet (address, x, y), which joins that computer's input queue. A computer that wants input with nothing queued is given −1.

- **Part 1:** the y of the first packet sent to address 255.
- **Part 2:** address 255 is the NAT, which keeps only the latest packet. When no computer has output anything for 10,000 rounds, the network counts as idle, and the NAT sends its packet to computer 0. The answer is the first y it sends twice in a row.

Here that is the 26th wake-up, after 367,869 rounds and 660 packets. The visualisation's build replays the same loop with the solution's `Machine` and logs every packet. It uses only the real input, so it stays in the repo and is left off the site.
