# The small part of a large Rabi frequency

A drive may rotate a qubit many times before its partner can affect that motion appreciably. We quantify the difference without assuming weak excitation, constant couplings, a dispersive regime or a particular pulse order.

## One ladder rung

Start with $`|10,n\rangle`$, so the conserved total is $`K=n+1`$. Label the states by their two spin bits, with the third entry fixed by conservation.

```math
\begin{array}{c|c}
\text{spin label}&\text{photons}\\ \hline
00&K\\
10,\ 01&K-1\\
11&K-2
\end{array}
```

When $`K=1`$, pad by an uncoupled fourth vector for the calculation. The formula below gives zero coupling to it. This identification is an isometry on the physical sector. The spin labels in this calculation are coordinates, since different labels may carry different photon numbers.

Write $`h_j=u_j\sigma_j^++\overline{u_j}\sigma_j^-`$, and $`Z=|0\rangle\langle0|-|1\rangle\langle1|`$. The oscillator matrix element for a flip depends only on the other bit. Put

```math
c_K=\frac{\sqrt K+\sqrt{K-1}}2,\qquad
d_K=\frac{\sqrt K-\sqrt{K-1}}2.
```

For instance the operator multiplying $`h_A`$ is diagonal on B, with entries $`\sqrt K`$ and $`\sqrt{K-1}`$. The full block, writing identities implicitly, is

```math
H_K=c_K(h_A+h_B)+d_K(h_A Z_B+Z_A h_B).
```

Let $`W_K`$ be the propagator of the first term alone. It factors into one unitary for each label even when the drives vary in time. Its action on the input labels is a product vector. Each $`h_j`$ has operator norm at most $`g`$. Integrating the derivative of $`W_K^\dagger U_K`$ therefore gives

```math
\|U_K(T)-W_K(T)\|\le 2gTd_K
 =\frac{gT}{\sqrt{n+1}+\sqrt n}.
```

This estimate holds for simultaneous drives. It uses the norm of the omitted term, so arbitrarily fast changes of phase cannot amplify that bound.

## A test on the qubits alone

The physical event “the qubits are in the target Bell state” has a particularly simple representation. Both components of $`|\Psi_+\rangle`$ have a single spin excitation. In the sector under study both carry the same photon number $`n`$. The projector for this event is consequently the Bell projector on the two labels, with zero weight on the padded vector.

The event has probability at most $`1/2`$ on any product vector, by the two equal Schmidt coefficients. A projector probability changes by at most trace distance, which for pure states is at most their vector distance. For the true probability $`F_n`$ this proves

```math
F_n\le\frac12+\frac{gT}{\sqrt{n+1}+\sqrt n}.
```

There is no assumption of physical separability of the spin state obtained by a general relabeling. The argument only uses this particular projector.

## Consequences

* An exact gate on sectors through $`M\ge1`$ includes the input with $`n=M-1`$. It needs $`gT\ge(\sqrt M+\sqrt{M-1})/2`$.
* For $`n\ge 4(gT)^2`$ the Bell deficit $`1-F_n`$ is at least $`1/4`$. For zero time this holds directly, including the vacuum.
* A thermal input gives positive weight to arbitrarily high levels for every $`m>0`$. Exact Bell preparation is impossible at finite time in that case.

The first consequence is a lower bound for **any** exchange protocol, including protocols that never extract parity. The last two give a quantitative cost once the distribution of occupations is specified.

[Model](model.md) · [Next — implementing the rotation](gate.md) · [From sectors to error](tails.md)
