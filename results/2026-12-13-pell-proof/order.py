"""Check the depth 1000 order independently, using PARI via cypari2."""

from pathlib import Path
from cypari2 import Pari


def verify():
    q, p = 1, 3
    for _ in range(999):
        q, p = p, 2 * p + q
    diameter = (5 * p + q - 6) // 2
    n = diameter + 1081
    for k in range(diameter + 1, n):
        if k % 2 and pow(2, k - 1, k) == 1:
            raise ArithmeticError(("no compositeness witness", k))
    print("All intervening orders are composite")
    pari = Pari()
    pari.allocatemem(128_000_000)
    path = Path(__file__).with_name("order1000.json")
    if path.exists():
        import json

        cert = pari(json.loads(path.read_text()))
    else:
        cert = pari.primecert(n)
    if int(cert[0][0]) != n or not pari.primecertisvalid(cert):
        raise ArithmeticError("invalid certificate")
    if not path.exists():
        path.write_text(str(cert) + "\n")
    print("Verified first prime", n)


if __name__ == "__main__":
    verify()
