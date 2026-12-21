---
algorithms: modular-arithmetic, brute-force
puzzle: A card and a door each use a secret loop size to make a public key by repeated multiplication. The single part finds the encryption key they share.
---

The card and the door each publish 7 raised to a secret loop size, mod 20201227: a Diffie-Hellman handshake. Finding a loop size is a discrete logarithm, so the solution simply keeps multiplying by 7 until each public key comes up (about 12 million steps). The encryption key is then the door's public key raised to the card's loop size, which equals the card's key raised to the door's, since both are `7^(a*b)`.

`day25.py` has the public keys written in, and `day25b.py` replays the handshake from the loop sizes it found. Python's three-argument `pow` would do each transform in microseconds.
