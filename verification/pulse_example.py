"""Replay a numerical Jaynes–Cummings pulse example with the standard library.

The two 24-phase lists are in time order, in radians. Each segment sets
g_active = g exp(i phase) for pi/(8g) with the other coupling off. Least
squares fitted the real and imaginary matrix entries of the four doublets
simultaneously for each list. Verification needs no optimizer. This example
illustrates finite synthesis and makes no claim of minimum pulse count.

For each total excitation K = 0,...,4, the check compares every column on
the physical basis |a,b,n>, a+b+n=K. This covers every two-qubit input with
up to two photons, including superpositions across sectors. Absolute
Frobenius errors per sector bound operator errors, including relative phases.
The 1e-11 tolerance allows for rounded phase lists and floating-point replay.
"""

from cmath import exp
from math import cos, pi, sin, sqrt

AREA = pi / 8
TOL = 1e-11
A = (
    2.084757379905392, 2.272304176986570, -2.931288366104196,
    -1.981221203535856, -1.033026647319209, -0.438821839168542,
    -0.295800000617407, -0.743468925122695, -1.756023009789634,
    -3.094936034385840, 2.034683267436018, 1.313917426935390,
    0.900415894103274, 0.727563329307560, 0.931173086106340,
    1.779589180089979, 1.827356429126954, 0.444958959696016,
    -1.851682727103042, -1.331543140711007, -1.290168348975672,
    -0.668794603455280, -2.366321856208686, 2.336358749636103,
)
B = (
    -0.021074068732070, 0.028260447495760, 0.281225547769207,
    0.221984053520114, -0.233796841459712, -2.230142792085374,
    1.288096979837807, 0.210822407648613, 0.251476438710178,
    -0.056615058898753, -0.756474055494248, -0.986340631571542,
    -0.236935732857496, 0.537150643952287, 0.509037421096869,
    0.094769318714485, 0.080197120968468, 0.404304057113852,
    0.705470027040316, 0.934027213708361, 1.508288383410580,
    2.245650219764959, 2.221489921015842, 0.958171180508685,
)


def apply_train(state, spin, phases):
    """Apply exp(-i H dt) on every |0,j>, |1,j-1> pair in place."""
    for phase in phases:
        for low in state:
            j = low[2]
            if low[spin] or j == 0:
                continue
            high = (1, low[1], j - 1) if spin == 0 else (low[0], 1, j - 1)
            angle = AREA * sqrt(j)
            c, v = cos(angle), -1j * exp(1j * phase) * sin(angle)
            x, y = state[low], state[high]
            state[low] = c * x - v.conjugate() * y
            state[high] = v * x + c * y


def sector_error(basis, trains, rotations):
    """Compare with prescribed real rotations on disjoint ordered pairs."""
    squared = 0.0
    for ket in basis:
        state = {label: complex(label == ket) for label in basis}
        target = state.copy()
        for left, right, theta in rotations:
            c, s = cos(theta), sin(theta)
            x, y = target[left], target[right]
            target[left], target[right] = c * x - s * y, s * x + c * y
        for spin, phases in trains:
            apply_train(state, spin, phases)
        squared += sum(abs(state[k] - target[k]) ** 2 for k in basis)
    return sqrt(squared)


def main():
    # The inverse runs first. Reverse the list and negate each Hamiltonian.
    inverse = tuple(phi + pi for phi in reversed(A))
    gate = [(0, inverse), (1, B), (0, A)]
    segments = sum(len(phases) for _, phases in gate)
    print(f"{segments} segments, gT = {segments * AREA / pi:g} pi")
    print("K    A error    B error    gate error")
    for k in range(5):
        basis = [(a, b, k - a - b) for a in (0, 1) for b in (0, 1) if a + b <= k]
        a_pairs = [((0, b, j), (1, b, j - 1), j * pi / 2)
                   for a, b, j in basis if a == 0 and j > 0]
        b_pairs = [((a, 0, j), (a, 1, j - 1), pi / 4)
                   for a, b, j in basis if b == 0 and j % 2 == 1]
        exchange = [((1, 0, k - 1), (0, 1, k - 1), pi / 4)] if k else []
        errors = (
            sector_error(basis, [(0, A)], a_pairs),
            sector_error(basis, [(1, B)], b_pairs),
            sector_error(basis, gate, exchange),
        )
        print(k, *(f"{error:10.2e}" for error in errors))
        if not all(error <= TOL for error in errors):
            raise AssertionError(f"Pulse replay failed in sector {k}")


if __name__ == "__main__":
    main()
