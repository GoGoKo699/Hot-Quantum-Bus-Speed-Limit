# Three pulse sequences for a common exchange

Fix a positive integer $`M`$. The objective is exact action on **every vector** with total excitation at most $`M`$. This includes all spin inputs if the initial photon number is at most $`M-2`$. The oscillator can still gain photons during the gate.

## One active qubit at a time

When the other spin is idle, the active spin and oscillator decompose into the dark state $`|0,0\rangle`$ and ordered doublets

```math
\mathcal D_j=(|0,j\rangle,\ |1,j-1\rangle),\qquad j=1,2,\ldots
```

Here $`j`$ counts excitations excluding the idle spin. Define two operations by the real rotations they apply in each doublet through $`j=M`$.

| Sequence | Active qubit | Angle on doublet $`j`$ |
| --- | --- | --- |
| $`S`$ | A | $`j\pi/2`$ |
| $`P`$ | B | $`\pi/4`$ for odd $`j`$, zero for even $`j`$ |

Each row is a **single common phase list** for all doublets. The [pulse synthesis lemma](pulses.md) proves that for each row such a list exists and gives the duration. The spectator is untouched. The dark state never moves.

Run $`S^\dagger`$ first, then $`P`$, then $`S`$. The inverse reverses the segment order and adds $`\pi`$ to every phase to negate each Hamiltonian. No photon count is measured.

## Check the ordered pair, including signs

Within a fixed sector denote the vectors by $`a,b,c,d`$ with spin labels $`00,10,01,11`$ respectively. Their oscillator occupations are fixed by the [sector table](converse.md). In this paragraph $`a`$ is a basis vector. The central sequence $`P`$ rotates exactly one pair in each nonzero sector.

* For $`K=2r+1`$, the active pair is $`(a,c)`$ because B sees odd $`j=K`$ when A is zero. On $`(a,b)`$ the angle of $`S`$ is $`r\pi+\pi/2`$. On $`(c,d)`$ it is $`r\pi`$. Thus $`S(a,c)=((-1)^r b,(-1)^r c)`$. At $`K=1`$ the vector $`c`$ is dark under A, so the statement still holds with $`d`$ absent.
* For $`K=2r`$, $`r\ge1`$, the active pair is $`(b,d)`$ because B sees odd $`j=K-1`$ when A is one. The angles of $`S`$ are $`r\pi`$ and $`r\pi-\pi/2`$ respectively. Now $`S(b,d)=((-1)^r b,(-1)^r c)`$.

Both columns have the same sign. Conjugation cancels this common sign and preserves the sense of rotation. The complementary subspace is fixed pointwise, and the vacuum sector is fixed throughout. Consequently

```math
S P S^\dagger= V\otimes I
\quad\text{on all sectors }0\le K\le M .
```

There is no sector-dependent phase left on a superposition. As a check, take $`K=2`$. Sequence $`S`$ sends $`b`$ to $`-b`$ and $`d`$ to $`-c`$. Changing only the doublet at $`j=2`$ from a rotation by $`\pi`$ to the identity would reverse the Bell rotation, even though the probabilities of measuring each spin string would be unchanged on input $`b`$.

## Cost

Set $`f=\max(128,16M)`$. Each of the three sequences has at most $`2f`$ segments, each lasting $`\pi/(4g\sqrt M)`$. The total satisfies

```math
gT\le \frac{3\pi f}{2\sqrt M}.
```

For $`M\ge8`$ this is $`24\pi\sqrt M`$. The [lower bound](converse.md) has the same order even with both drives on at once. These constants need not be optimal. The [72-pulse example](../verification/README.md) illustrates a shorter implementation for a small cutoff.

[Science guide](README.md) · [Next — synthesizing the two lists](pulses.md)
