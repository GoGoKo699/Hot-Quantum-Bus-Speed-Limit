# Replaying the exchange gate

Use Python 3.10 or newer from the repository root. Both scripts use the standard library, require no network access and raise an exception if a check fails.

## A list of physical phases

```bash
python3 verification/pulse_example.py
```

[The script](pulse_example.py) contains two lists of 24 phases in radians. They were fitted by least squares to the matrix entries of the four active doublets for each sequence. The lists are fixed inputs to the test. They illustrate one solution without requiring the user to run an optimizer or factor a polynomial.

Each segment turns on one coupling $`g e^{i\phi}`$ for $`\pi/(8g)`$. The array `A` implements the signed rotation $`S`$, and `B` implements $`P`$ from the [gate proof](../science/gate.md). The inverse uses the reversed first list with $`\pi`$ added. The complete chronological program is inverse A, B, A. It takes 72 segments and $`gT=9\pi`$.

The script builds every physical basis vector with total charge up to four. It applies each pulse by its exact two-dimensional propagator in floating point and compares all columns with the desired rotations. The expected final column of the printed table is approximately

| Total excitation | Frobenius error of the gate |
| --- | --- |
| 0 | 0 |
| 1 | 2.55 × 10⁻¹⁵ |
| 2 | 5.18 × 10⁻¹⁵ |
| 3 | 1.09 × 10⁻¹⁴ |
| 4 | 1.87 × 10⁻¹⁴ |

Rounding varies by platform. The tolerance is $`10^{-11}`$ for each sequence and for the gate in each sector. The Frobenius norm bounds the operator norm within a block. The maximum operator error of the blocks bounds the error on their direct sum, including coherent superpositions. For arbitrary spin inputs the example covers initial occupations zero through two. Some higher occupations are covered for particular spin states.

## Signs and resource bounds

```bash
python3 verification/sector_checks.py
```

[This check](sector_checks.py) follows the active ordered pair under integer quarter turns, testing both signs for total excitations 1 through 4,096. It also checks the thermal cutoff inequalities, node spacing and triangular envelopes for 24 combinations of mean occupation and tolerance. The expected output is

```text
Signed ordered planes passed for K = 1 through 4096
Thermal, separation and envelope budgets passed for 24 cases
```

These checks do not certify arbitrary-cutoff interpolation, optimal constants or pulse behavior in a lossy device. See the [exact synthesis](../science/pulses.md), [time lower bound](../science/converse.md) and [calibration estimate](../science/controls.md).

[Project overview](../README.md)
