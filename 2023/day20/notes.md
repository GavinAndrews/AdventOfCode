---
algorithms: simulation, lcm-of-cycles, reverse-engineering
---

Simulate the pulses with a queue, in the order they are sent. Flip-flops toggle on a low pulse, and a conjunction sends low only when all its inputs last sent high. Part 1 counts the pulses over 1000 presses.

Part 2 waits for a low pulse to reach `rx`, which never happens in reasonable time. `rx` is fed by one conjunction whose inputs each fire on their own cycle. In fact the network is four 12-bit binary counters. Time each input's first firing, and the answer is the LCM of the four times.
