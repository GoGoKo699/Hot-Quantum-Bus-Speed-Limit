# From a list of angles to physical pulses

The [gate construction](gate.md) asks one field to address many inequivalent Rabi frequencies. Here is the precise interpolation statement that makes this possible.

**Lemma.** For arbitrary real angles $`\alpha_1,\ldots,\alpha_M`$, a common sequence of at most $`2f`$ resonant segments, with $`f=\max(128,16M)`$, implements $`R(\alpha_j)=\exp(-i\alpha_jY)`$ on each ordered doublet $`\mathcal D_j`$ through $`M`$. Only the phase varies between segments. The dark state is fixed. No prescribed action is needed above the cutoff.

## The signal seen by one doublet

Choose the active coupling $`u=g e^{i\phi}`$ for a duration $`\Delta t=\pi/(4g\sqrt M)`$. In the ordered doublet the Hamiltonian is $`g\sqrt j(X\cos\phi+Y\sin\phi)`$, with the usual Pauli matrices. The pulse is

```math
U_\phi(z)=\exp[-iz(X\cos\phi+Y\sin\phi)],
\qquad z_j=\frac{\pi}{4}\sqrt{j/M}.
```

Thus a single sequence evaluated at $`z=z_j`$ must give the requested rotation on doublet $`j`$. The signal angle in the convention of [Low, Yoder and Chuang](../references/related_work.md) is $`2z`$.

## Interpolate a complex number of modulus one

On the unit circle parametrized by $`t`$ modulo one take the nodes $`0,\pm t_j`$ with $`t_j=z_j/\pi`$. Prescribe the values $`1`$ and $`e^{\mp i\alpha_j}`$ respectively. The nodes’ circular separation satisfies the hypothesis of [Candès and Fernandez-Granda](https://arxiv.org/pdf/1203.5871), Theorem 1.2 and Proposition 2.1. Indeed, with $`t_0=0`$,

```math
t_j-t_{j-1}
=\frac{1}{4\sqrt M(\sqrt j+\sqrt{j-1})}
\ge\frac{1}{8M}\ge\frac2f.
```

The gap around the back of the circle is $`1/2`$. The cited result, specifically equations (2.1)–(2.2), supplies a trigonometric polynomial $`q`$ with frequencies from $`-f`$ through $`f`$, taking the prescribed values and satisfying $`|q(t)|\le1`$ everywhere. The even cutoff also permits their squared Fejér kernel construction with interpolation and zero derivative at the nodes.

Replace $`q(t)`$ by $`(q(t)+\overline{q(-t)})/2`$. The values and bound survive, and now all Fourier coefficients are real. Put $`x=\cos z`$ and $`y=\sin z`$. We can write

```math
q(z/\pi)=A(x)+i x D(y).
```

Indeed $`\cos(2kz)=T_{2k}(x)`$ and, for positive $`k`$, $`\sin(2kz)=2xy\,U_{k-1}(1-2y^2)`$ using the two kinds of Chebyshev polynomial. Hence $`A`$ is even of degree at most $`2f`$, $`D`$ is odd of degree at most $`2f-1`$, $`A(1)=1`$, and

```math
A(x)^2+x^2 D(y)^2\le1
\quad\text{for all real }z.
```

This **joint** inequality is essential. For example let $`c=1/\sqrt2`$ and interpolate the two components with $`c+(1-c)\cos(2z)`$ and $`-c\sin(2z)`$. They hit the correct values for a single target angle $`\pi/4`$ at $`z=\pi/4`$, with the right normalization at zero. Each is bounded by one. Yet at $`z=\pi/8`$ the sum of their squares is $`5/2-\sqrt2>1`$, impossible for a unitary response.

## Complete the response and recover phases

Equation (4) and Theorem 2(1) of [Low, Yoder and Chuang](https://arxiv.org/pdf/1603.03996) give a sequence of length $`2f`$ with response

```math
F=A I+iB Z+i x C X+i x D Y .
```

Here $`B`$ depends on $`x`$ and $`C`$ on $`y`$. At every node the two specified components exhaust the unit norm, so $`B=xC=0`$. Thus $`F(z_j)=\cos(\alpha_j)I-i\sin(\alpha_j)Y`$ **as a matrix**. A phase multiplying this matrix would be observable across different oscillator levels.

For clarity, the following factorization explains why no extra spin operation is needed in this application.

1. In the variable $`u=e^{2iz}`$, the nonnegative Laurent polynomial $`1-|q|^2`$ has real reciprocal coefficients and degree at most $`2f`$. By Fejér–Riesz factorization it equals $`|p(u)|^2`$ on the circle for a real polynomial of degree at most $`2f`$. To see the real choice, take the roots inside the circle in conjugate pairs and half the multiplicity of each unit-circle root, which has even multiplicity by nonnegativity. Match the positive scale at a nonzero value. A constant or identically zero residual uses its constant square root.
2. Expand $`u^{-f}p(u)=B(x)+ixC(y)`$ exactly as above. This gives the displayed unitary $`F`$ by the Pauli identity. As a Laurent matrix in $`w=e^{iz}`$ it has only even powers, degree at most $`2f`$, $`F(1)=I`$ in the variable $`w`$, and $`F(w^{-1})=ZF(w)Z`$.
3. For actual degree $`d>0`$, write $`F_k`$ for the coefficient of $`w^k`$. Unitarity gives $`F_{-d}^\dagger F_d=0`$. Both extreme coefficients are nonzero and their ranges are orthogonal lines. If $`P`$ projects onto the range of $`F_d`$, the other projector is $`Q=ZPZ=I-P`$. Then $`Q-P`$ is an equatorial Pauli matrix because it is a traceless Hermitian involution that anticommutes with $`Z`$.
4. Multiply on the left by $`w^{-1}P+wQ`$. The extreme powers of degree $`d+1`$ vanish. The remaining powers have the opposite parity, so the degree drops by at least one. Symmetry, normalization and unitarity survive. The removed factor $`wP+w^{-1}Q=\exp[-iz(Q-P)]`$ is precisely an allowed pulse. Repeat down to the constant identity and apply the extracted factors in the order required by the product, rightmost first.

The algorithm assumes exact real arithmetic and freely programmable phases. It bounds physical interaction time and pulse count. It gives no guarantee on classical bit complexity, numerical conditioning or tolerance to a fixed calibration floor.

[Three sequences](gate.md) · [Next — thermal and energy tails](tails.md)
