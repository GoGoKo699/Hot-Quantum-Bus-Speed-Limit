# From a vacuum swap to an exchange gate

A pulse can move one excitation from an atom into an empty cavity. Add one photon and that same pulse will generally leave some amplitude behind. The gate problem asks how a single choice of controls can return the cavity and entangle two spins over a whole range of photon counts.

## Where to start

The selected reading is Matteo Bina, [*The coherent interaction between matter and radiation – A tutorial on the Jaynes-Cummings model*](https://arxiv.org/pdf/1111.1143), [arXiv 1111.1143v1](https://arxiv.org/abs/1111.1143v1). Its two by two calculation lets us follow amplitudes, phases and the state of the field in one basis.

| Reading | What to carry forward | Milestones |
| --- | --- | --- |
| [§2.1](https://arxiv.org/pdf/1111.1143#page=3) and [§4](https://arxiv.org/pdf/1111.1143#page=5) | Count the excitations before and after one absorption. | [M01–M03](milestones.md#m01) |
| [§5.1](https://arxiv.org/pdf/1111.1143#page=7), [§6.1, Eq. (34)](https://arxiv.org/pdf/1111.1143#page=10) and [§8.1](https://arxiv.org/pdf/1111.1143#page=16) | Recover the vacuum swap with its phase. | [M04–M05](milestones.md#m04) |
| [§7.2](https://arxiv.org/pdf/1111.1143#page=13) and [§9](https://arxiv.org/pdf/1111.1143#page=17) | Trace out the field, average over thermal occupations and compare neighboring rates. | [M06–M08](milestones.md#m06) |

The next steps add a second spin, complex controls and a test of the joint output. The speed bound and the pulse synthesis below use the [project’s model](../science/model.md).

## Translate the labels

Bina’s $`|g\rangle,|e\rangle`$ are $`|0\rangle,|1\rangle`$ here. The coupling strength is also written $`g`$. Equation (34) puts the excited atom first. Reverse the order and set $`j=n+1`$ to obtain

```math
(|g,n+1\rangle,|e,n\rangle)
=(|0,j\rangle,|1,j-1\rangle).
```

For one active spin, $`j`$ is conserved. With a second spin of fixed value $`s`$ idle, the full sector label is $`K=j+s`$. When both drives act together only the full count is needed. In the thermal weights we use $`n`$ for the actual photon count and $`m`$ for its mean.

## One pulse on two doublets

The splitting in frequency units is $`\Omega_n=2g\sqrt{n+1}`$. The angle in Eq. (34) is half the splitting times the duration. Indeed $`\cos^2(\Omega_nt/2)=(1+\cos(\Omega_nt))/2`$, as in [Eq. (37)](https://arxiv.org/pdf/1111.1143#page=11).

With the real coupling and $`gt=\pi/2`$ the excited vacuum state becomes $`-i|0,1\rangle`$. Starting with one extra photon, the probability of complete emission at that same time is

```math
\Pr(0,2\mid 1,1)=\sin^2(\pi\sqrt2/2)\simeq0.633.
```

A complex drive $`u=g e^{i\phi}`$ changes the axis. Acting on the first basis vector gives

```math
|0,j\rangle\longmapsto
\cos z\,|0,j\rangle-i e^{i\phi}\sin z\,|1,j-1\rangle,
\qquad z=g\sqrt j\,t.
```

At $`\phi=\pi/2`$ the two columns are $`(\cos z,\sin z)^T`$ and $`(-\sin z,\cos z)^T`$. This fixes the orientation of the real rotation used in the [gate](../science/gate.md).

## Two excitations shared by three systems

At $`K=2`$ the four states are

```math
a=|00,2\rangle,\quad b=|10,1\rangle,\quad
c=|01,1\rangle,\quad d=|11,0\rangle.
```

Driving A couples $`(a,b)`$ at rate $`g\sqrt2`$ and $`(c,d)`$ at rate $`g`$. B’s state sets the difference. For large $`K`$ the rate difference falls to $`g/(\sqrt K+\sqrt{K-1})`$. Replacing both rates by their mean leaves independent rotations on the two spin labels. A product vector then has Bell probability at most one half. The actual Bell test sees the interference of $`b`$ and $`c`$ because their photon counts agree. [M09–M15](milestones.md#m09) turn this observation into a [bound valid for simultaneous drives](../science/converse.md).

For the construction, suppose A can apply $`S_j=R(j\pi/2)`$ and B can apply $`P_j=R(\pi/4)`$ on odd doublets while fixing even ones. In this sector $`P`$ rotates $`(b,d)`$. Since $`Sb=-b`$ and $`Sd=-c`$, the complete calculation on one input reads

```math
\begin{aligned}
S^\dagger b &= -b,\\
P S^\dagger b &= -\frac{b+d}{\sqrt2},\\
S P S^\dagger b &= \frac{b+c}{\sqrt2}.
\end{aligned}
```

Replacing $`S_2=-I`$ by $`I`$ produces $`(b-c)/\sqrt2`$. The two answers have identical spin populations and zero mutual overlap. [M16–M18](milestones.md#m16) extend this sign check to every column and sector.

## From two rates to a thermal distribution

[M19–M25](milestones.md#m19) explain how [one phase list per operation](../science/pulses.md) can meet all the doublet conditions through $`M`$. A linear number of segments of duration proportional to $`1/(g\sqrt M)`$ gives total time of order $`\sqrt M/g`$. The [numerical replay](../verification/pulse_example.py) checks both signs in the example above.

For a thermal mean of one photon, $`q=1/2`$. Covering initial counts through $`N=3`$ leaves probability $`2^{-4}=1/16`$. Including $`|11,3\rangle`$ requires $`M=5`$. The gate is exact throughout the covered part, and convexity bounds the joint error by the omitted probability. [M26–M27](milestones.md#m26) give the [general thermal law](../science/tails.md#a-known-thermal-distribution). [M28–M30](milestones.md#m28) examine how this conclusion changes with a mean energy promise, a reduced measurement or a limit on control slopes.

[All milestones](milestones.md) · [Science guide](../science/README.md)
