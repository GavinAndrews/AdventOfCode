"""Lines of sight between asteroids on the grid.

The grid points strictly between (x0, y0) and (x1, y1) are the multiples of one small step:
divide the offset by the greatest common divisor of its two parts. (3, 6) is 3 steps of (1, 2),
so (1, 2) and (2, 4) lie on the way; (2, 3) has a gcd of 1, so nothing lies between.
"""
from math import atan2, degrees, gcd, sqrt


def angle_between(x0, y0, x1, y1):
    """Clockwise from straight up (y grows downwards), in degrees, 0 <= angle < 360."""
    dy = y1-y0
    dx = x1-x0
    angle = degrees(atan2(dy,dx))+90
    return angle if angle>=0 else angle+360


def along_an_angle(x0, y0, x1, y1):
    """Every grid point after (x0, y0) up to and including (x1, y1) on the straight line."""
    dx, dy = x1 - x0, y1 - y0
    n = gcd(dx, dy)
    return [(x0 + k * dx // n, y0 + k * dy // n) for k in range(1, n + 1)]


def distance_between(x0, y0, x1, y1):
    return sqrt((x1-x0)*(x1-x0)+(y1-y0)*(y1-y0))


if __name__ == "__main__":
    assert along_an_angle(0, 0, 3, 6) == [(1, 2), (2, 4), (3, 6)]
    assert along_an_angle(0, 0, 2, 3) == [(2, 3)]
    assert [angle_between(0, 0, *p) for p in [(0, -1), (1, 0), (0, 1), (-1, 0)]] == [0, 90, 180, 270]
