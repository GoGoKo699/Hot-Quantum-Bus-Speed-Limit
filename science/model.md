# What must a hot bus return?

Two resonant qubits share a single oscillator. A photon can excite either qubit. Once one qubit is excited, it takes one quantum out of circulation. At high occupation this makes only a small difference to the Rabi rate seen by the other qubit. How long does it take to use that difference to make a gate?

## Dynamics

Use the interaction picture and set $`\hbar=1`$. Write $`a`$ for the oscillator annihilation operator and $`\sigma_j^+=|1\rangle_j\langle0|`$ for raising qubit $`j`$. The entire Hamiltonian is

```math
H(t)=\sum_{j=A,B}
\left[u_j(t)\sigma_j^+ a+
\overline{u_j(t)}\sigma_j^- a^\dagger\right].
```

The two complex controls are predetermined measurable functions with $`|u_j(t)|\le g`$ individually, for $`g>0`$. They can overlap. We charge elapsed time, including both arms of an echo if used. Switching phase is instantaneous in this model. There is no direct spin coupling, external transverse drive, blue sideband, oscillator drive, extra system under control, measurement, feedback, loss or reset.

The total excitation $`K=a^\dagger a+n_A+n_B`$, with $`n_j=\sigma_j^+\sigma_j^-`$, commutes with the Hamiltonian. We also use $`K`$ for its integer eigenvalue. Each block has at most four states. Its finite-dimensional time evolution defines the full unitary by direct sum, with no oscillator truncation in the model.

## Gate and test

On the ordered pair $`|10\rangle,|01\rangle`$, the target $`V`$ acts by the real rotation below, fixing $`|00\rangle`$ and $`|11\rangle`$.

```math
R(\theta)=
\begin{pmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{pmatrix},
\qquad \theta=\pi/4.
```

In particular, the output from $`|10\rangle`$ is the Bell state $`|\Psi_+\rangle=(|10\rangle+|01\rangle)/\sqrt2`$. The sign matters. The opposite rotation would produce an orthogonal state on this input.

Let $`Q=AB`$ and let $`R`$ also denote an inert reference when used as a register label. The oscillator starts independently in a thermal state of mean occupation $`m`$.

```math
\tau_m=\sum_{n\ge0}(1-q)q^n|n\rangle\langle n|,
\qquad q=\frac{m}{1+m}.
```

Take the supremum, over every input $`\rho_{QR}`$, of the **joint** trace distance between the two outputs

```math
U(T)(\rho_{QR}\otimes\tau_m)U(T)^\dagger,
\qquad
(V\rho_{QR} V^\dagger)\otimes\tau_m.
```

Identities on untouched registers are implicit. Trace distance is $`D(\rho,\sigma)=\|\rho-\sigma\|_1/2`$. In particular the returned bus must be uncorrelated with the gate output to the stated accuracy. A purification of the thermal state is outside this test. We allow arbitrary reference correlations with the bus in a [separate energy-bounded test](tails.md).

## Main theorem

Let $`T_*`$ be the infimum time for joint error at most $`\epsilon`$. Uniformly for $`m\ge1`$ and $`0\lt\epsilon\le1/16`$,

```math
gT_*=\Theta\!\left(\sqrt{m\log(1/\epsilon)}\right).
```

Logs are natural. The constants are absolute. The following bounds also specify how the two sides of the argument meet.

| Bound | Task | Reason |
| --- | --- | --- |
| Lower | Prepare one Bell state with infidelity at most $`\epsilon`$ | [A product rotation approximates every short evolution in a highly occupied sector](converse.md) |
| Upper | Implement the whole gate with joint error at most $`\epsilon`$ | [Three pulse sequences solve every sector through a cutoff exactly](gate.md) |

The lower bound uses a weaker test that discards the bus. The upper bound preserves both amplitudes and relative phases across all supported sectors. The [thermal tail calculation](tails.md) bridges the two statements. The result concerns ideal controlled exchange. Extrapolating to large occupations in a particular device also requires checking the rotating-wave approximation, the available switching rate and the coherence time.

[Science guide](README.md) · [Next — the speed limit](converse.md)
