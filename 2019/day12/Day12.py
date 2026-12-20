import re
import itertools


class Moon:

    def __init__(self, name, px, py, pz):
        self.name = name
        self.px = px
        self.py = py
        self.pz = pz
        self.vx = 0
        self.vy = 0
        self.vz = 0

    def __eq__(self, o: object):
        return self.name == o.name

    def get_pe(self):
        return abs(self.px) + abs(self.py) + abs(self.pz)

    def get_ke(self):
        return abs(self.vx) + abs(self.vy) + abs(self.vz)

    def get_te(self):
        return self.get_ke() * self.get_pe()

    def __str__(self) -> str:
        return "{0} P=<{1},{2},{3}>, V=<{4},{5},{6}>, PE={7}, KE={8}, TE={9}".format(self.name, self.px, self.py,
                                                                                     self.pz, self.vx, self.vy, self.vz,
                                                                                     self.get_pe(), self.get_ke(),
                                                                                     self.get_te())


def read_moons(filename):
    moons = []
    for n, line in enumerate(l for l in open(filename) if l.strip()):
        x, y, z = map(int, re.findall(r"-?\d+", line))
        moons.append(Moon("M%d" % (n + 1), x, y, z))
    return moons


def solve(filename="input.txt", energy_after=1000):
    # Part 1: step the moons, and after `energy_after` steps add up the total energy.
    # Part 2: x, y and z never affect each other, so each axis repeats on its own cycle; the
    # whole system first repeats after the lowest common multiple of the three. Each axis is
    # back to its start when every moon's position and velocity on that axis are as they began.
    c1, c2, c3, c4 = read_moons(filename)
    m1, m2, m3, m4 = read_moons(filename)
    moons = (m1, m2, m3, m4)

    energy = None

    repeat_step = None
    step = 0

    x_repeat = None
    y_repeat = None
    z_repeat = None

    while True:
        step += 1
        for (p, q) in itertools.combinations(moons, 2):
            # Gravity
            if p.px < q.px:
                p.vx += 1
                q.vx -= 1
            elif p.px > q.px:
                p.vx -= 1
                q.vx += 1

            if p.py < q.py:
                p.vy += 1
                q.vy -= 1
            elif p.py > q.py:
                p.vy -= 1
                q.vy += 1

            if p.pz < q.pz:
                p.vz += 1
                q.vz -= 1
            elif p.pz > q.pz:
                p.vz -= 1
                q.vz += 1

        # Apply Velocity
        for m in moons:
            m.px += m.vx
            m.py += m.vy
            m.pz += m.vz

        if step == energy_after:
            energy = sum(m.get_te() for m in moons)
        # print("Step {0}".format(s))
        # system_energy = 0
        # for m in moons:
        #     system_energy += m.get_te()
        #     print(m)
        # print("Total System Energy : {0}".format(system_energy))
        # print()

        if c1.px == m1.px and c1.vx == m1.vx \
                and c2.px == m2.px and c2.vx == m2.vx \
                and c3.px == m3.px and c3.vx == m3.vx \
                and c4.px == m4.px and c4.vx == m4.vx:
            x_repeat = step if x_repeat is None else x_repeat

        if c1.py == m1.py and c1.vy == m1.vy \
                and c2.py == m2.py and c2.vy == m2.vy \
                and c3.py == m3.py and c3.vy == m3.vy \
                and c4.py == m4.py and c4.vy == m4.vy:
            y_repeat = step if y_repeat is None else y_repeat

        if c1.pz == m1.pz and c1.vz == m1.vz \
                and c2.pz == m2.pz and c2.vz == m2.vz \
                and c3.pz == m3.pz and c3.vz == m3.vz \
                and c4.pz == m4.pz and c4.vz == m4.vz:
            z_repeat = step if z_repeat is None else z_repeat

        if x_repeat is not None and y_repeat is not None and z_repeat is not None and step >= energy_after:
            break

    # print("X={0},Y={1},Z={2}".format(x_repeat, y_repeat, z_repeat))

    from math import gcd
    # from fractions import gcd # If python version is below 3.5
    from functools import reduce  # Needed for Python3.x

    def lcm(denominators):
        return reduce(lambda a, b: a * b // gcd(a, b), denominators)

    return energy, lcm((x_repeat, y_repeat, z_repeat)), (x_repeat, y_repeat, z_repeat)


if __name__ == '__main__':
    assert solve("test.txt", 10)[:2] == (179, 2772)
    assert solve("test2.txt", 100)[:2] == (1940, 4686774924)
    energy, repeat, _ = solve()
    print(f"Part 1: {energy}")
    print(f"Part 2: {repeat}")

