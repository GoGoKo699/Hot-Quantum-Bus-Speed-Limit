# How the occupation tail sets the gate time

The [converse](converse.md) forces slow control on every sufficiently high rung. The [construction](gate.md) controls a whole interval of rungs at once. Which interval matters depends on what the input and output tests can resolve.

Write $`s=gT`$. Use $`0\lt\epsilon\le 1/16`$ throughout. All error tests use half trace distance, and each protocol is fixed before the actual input is supplied.

## A known thermal distribution

A single preparation experiment lower bounds the [joint gate error](model.md). Start from $`|10\rangle`$, ignore the bus at the end and test the qubits for $`|\Psi_+\rangle`$. The ideal answer is certain. On each level $`n\ge\lceil4s^2\rceil`$ the deficit is at least a quarter. Summing the geometric weights gives the necessary inequality

```math
\epsilon\ge\frac14 q^{\lceil4s^2\rceil},
\qquad q=\frac{m}{1+m}.
```

Let $`L=\log(1/\epsilon)`$ and $`b=\log(1+1/m)`$. Then

```math
4s^2\ge\frac{L-\log4}{b}-1
\ge \frac{m L}{2}-1\ge \frac{m L}{8}.
```

The last two inequalities use $`b\le1/m`$, $`m\ge1`$ and $`L\ge\log16`$.

Conversely take $`N=\lceil L/b\rceil`$ and $`M=N+2`$. All inputs with initial photon number at most $`N`$ have total excitation at most $`M`$ even on $`|11\rangle`$. On these sectors the implemented operator is exactly $`V\otimes I`$. For an arbitrary spin and reference input, convexity bounds the joint error by the remaining weight $`q^{N+1}\le\epsilon`$. Since $`b\ge 1/(m+1)`$, we have $`M\le(m+1)L+3`$. The construction costs at most $`3\pi\max(128,16M)/(2\sqrt M)`$ in units of $`s`$. Together these estimates prove the thermal theorem.

For example, with $`m=10`$ and $`\epsilon=0.01`$, this rule takes $`N=49`$, hence $`M=51`$. The untreated probability is $`(10/11)^{50}\simeq0.00852`$. This is a sufficient cutoff. It need not minimize the number of pulses.

## A promise on mean energy only

Replace the known thermal state by a promise that the mean photon number is at most $`E\ge1`$. Allow a reference throughout. Joint return now compares the full output with applying $`V\otimes I`$ to the actual input, preserving any correlations already present. The following are uniform optimal orders.

| Allowed input | Registers checked | Order of $`gT_*`$ |
| --- | --- | --- |
| Block diagonal in photon number | All | $`\sqrt{E/\epsilon}`$ |
| Arbitrary, including coherent number superpositions | All | $`\sqrt E/\epsilon`$ |
| Arbitrary | Qubits and reference only | $`\sqrt{E/\epsilon}`$ |

“Block diagonal” applies to the whole input including the reference. A purification that records different levels coherently belongs to the second row, even if the bus marginal is diagonal. The same lower bounds already hold with initially independent qubits, without a reference.

### Diagonal inputs

Take $`N=\lceil E/\epsilon\rceil`$ and $`M=N+2`$. Markov's inequality and convexity give error at most $`E/(N+1)`$, including for spin states chosen conditionally on the photon number.

For the converse use probabilities $`1-p,p`$ on vacuum and $`n=\lfloor E/p\rfloor`$ respectively, with $`p=8\epsilon`$. On input $`|10\rangle`$ the Bell deficit is at least $`p(1-F_n)`$. Thus $`F_n\ge7/8`$ is necessary. The [sector bound](converse.md) implies $`s\ge(3/8)(\sqrt{n+1}+\sqrt n)`$. Since $`n\ge E/(2p)`$, this proves the first row, even if only the qubits are checked.

### Coherent inputs with joint return

Purify the input and let $`\Pi`$ project onto total charge at most $`M`$. The two unitaries coincide there. Their output vector distance is at most

```math
2\|(I-\Pi)|\psi\rangle\|
\le 2\sqrt{\frac{E+2}{M+1}}.
```

Taking $`M=\lceil4(E+2)/\epsilon^2\rceil`$ suffices by contraction under discarding a purifying system.

For necessity prepare the bus in $`\sqrt{1-p}|0\rangle+\sqrt p|n\rangle`$ with $`p=4\epsilon^2`$ and $`n=\lfloor E/p\rfloor`$. Start the spins in $`|10\rangle`$. Write $`z_j`$ for the ideal versus actual output overlap from level $`j`$. The two branches occupy distinct conserved sectors under both evolutions. Their joint pure-state distance satisfies

```math
\begin{aligned}
D^2&=1-|(1-p)z_0+pz_n|^2\\
&\ge p(1-|z_n|^2)=p(1-F_n).
\end{aligned}
```

The last equality holds because the Bell event fixes the photon number in this sector. So $`F_n\ge3/4`$ is necessary. The sector bound yields $`s\ge(\sqrt{n+1}+\sqrt n)/4`$. The cost grows with the amplitude of a rare branch when coherences can be inspected.

### Coherent inputs with the bus discarded

There is a sharper upper bound for this test. Split the input by total charge into a low part $`K\le M-2`$ and a high part $`K\ge M-1`$. All low–low terms cancel in the difference of the two output density matrices. Cross terms with $`K\le M-2`$ on one side and $`K'\le M`$ on the other also cancel by exact implementation. For the remaining cross terms the charges differ by at least three. After either evolution the photon numbers on the two sides cannot agree, since the spins hold at most two excitations. The partial trace therefore kills those terms, even in the presence of a reference.

Only the high–high input block can contribute. It is positive with trace at most $`(E+2)/(M-1)`$. The half trace norm of the difference of its two reduced outputs is bounded by that same trace. Choose $`M=1+\lceil(E+2)/\epsilon\rceil`$. The diagonal lower bound already applies. This proves the third row.

## What the three laws measure

A thermal tail falls exponentially. A bare energy bound permits a much heavier tail. Coherent inspection of the returned oscillator can further distinguish a small amplitude from a small probability. The same finite-sector protocol suffices in all three settings. The change lies in what has to be controlled accurately.

[Science guide](README.md) · [Control assumptions and closest work](../references/related_work.md)
