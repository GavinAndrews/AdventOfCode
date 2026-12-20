import fileinput
import re
from collections import Counter

# Part 1: which particle stays closest to the origin in the long run?
#
# 1. In the long run acceleration wins: the particle with the smallest
#    acceleration (Manhattan size) ends up closest. Ties would be settled by
#    velocity, but the assert checks there is a single smallest.
#
# Part 2: how many particles are left once all collisions are resolved?
#
# 2. Each tick: velocity += acceleration, then position += velocity, then
#    remove every particle sharing a position with another. Run until no
#    collision has happened for a long while (here, 1,000 quiet ticks).

def read_particles(path):
    return [list(map(int, re.findall(r"-?\d+", line))) for line in fileinput.input(path) if line.strip()]


def size(v):
    return sum(map(abs, v))


def part1(particles):
    accel = [size(p[6:]) for p in particles]
    assert accel.count(min(accel)) == 1  # step 1
    return accel.index(min(accel))


def part2(particles, trace=None):
    alive = {i: p[:] for i, p in enumerate(particles)}
    quiet = 0
    while quiet < 1000:  # step 2
        for p in alive.values():
            for k in range(3):
                p[3 + k] += p[6 + k]
                p[k] += p[3 + k]
        where = Counter(tuple(p[:3]) for p in alive.values())
        crashed = [i for i, p in alive.items() if where[tuple(p[:3])] > 1]
        if trace is not None:
            trace(alive, crashed)
        for i in crashed:
            del alive[i]
        quiet = 0 if crashed else quiet + 1
    return len(alive)


if __name__ == '__main__':
    assert part1(read_particles("test.txt")) == 0 and part2(read_particles("test2.txt")) == 1
    particles = read_particles("input.txt")
    print("Part 1:", part1(particles))
    print("Part 2:", part2(particles))
