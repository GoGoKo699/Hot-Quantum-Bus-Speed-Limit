"""Check the finite signed basis maps and the explicit error budgets."""

from math import ceil, log, log1p, pi, sqrt


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def image_under_s(ket):
    """A doublet rotates by j quarter turns. Return its signed basis image."""
    a, b, n = ket
    j = n + a
    for _ in range(j % 4):
        # R(pi/2) takes low to high and high to minus low.
        if a:
            a, n = 0, n + 1
        else:
            a, n = 1, n - 1
    turns = j % 4
    minus = (turns + ket[0]) // 2
    return (-1) ** minus, (a, b, n)


def test_planes():
    for k in range(1, 4097):
        # Select the B rotation directly by local occupation, including K=1.
        pairs = [((a, 0, k - a), (a, 1, k - a - 1))
                 for a in (0, 1) if (k - a) % 2]
        require(len(pairs) == 1, (k, pairs))
        (left, right), = pairs
        sign1, x = image_under_s(left)
        sign2, y = image_under_s(right)
        require(sign1 == sign2, ("relative sign", k))
        require((x, y) == ((1, 0, k - 1), (0, 1, k - 1)), ("plane", k))
    print("Signed ordered planes passed for K = 1 through 4096")


def test_budgets():
    cases = 0
    for m in (1, 1.5, 2, 10, 100, 10000):
        b = log1p(1 / m)
        for e in (1/16, 0.01, 1e-5, 1e-10):
            ell = -log(e)
            n = ceil(ell / b)
            cap = n + 2
            require((n + 1) * b >= ell, ("tail", m, e))
            require((ell - log(4)) / b - 1 >= m * ell / 8, ("lower", m, e))
            require(cap <= (m + 1) * ell + 3, ("cutoff", m, e))
            f = max(128, 16 * cap)
            # Rationalized minimum separation of two consecutive nodes.
            spacing = 1 / (4 * sqrt(cap) * (sqrt(cap) + sqrt(cap - 1)))
            require(spacing >= 2 / f, ("separation", cap))
            # Test both the peak-limited and slope-limited regimes at g=1.
            area = pi / (4 * sqrt(cap))
            for slope in (0.01, 10, 1e4):
                dt = max(2 * area, 2 * sqrt(area / slope))
                require(2 * area / dt <= 1 + 1e-12, ("peak", dt))
                require(4 * area / dt**2 <= slope * (1 + 1e-12), ("slope", dt))
            cases += 1
    print(f"Thermal, separation and envelope budgets passed for {cases} cases")


if __name__ == "__main__":
    test_planes()
    test_budgets()
