# What the pulse budget buys

There are two distinct laboratory demands in the [finite-sector construction](gate.md). As the maximum excitation $`M`$ grows, the total interaction time grows, but the duration of each constant-phase segment **shrinks**. Each segment has dimensionless area $`a_0=\pi/(4\sqrt M)`$. Bare phase changes and switching between the qubits do not consume time in the main model.

## A finite slope option

A variant works if the complex envelope must be continuous with $`|\dot u_j|\le L`$ almost everywhere for a fixed positive $`L`$. Replace each rectangular segment by a triangular pulse of the same phase and area. Start and end at zero, and take duration

```math
\tau=\max\left\{\frac{2a_0}{g},\ 2\sqrt{\frac{a_0}{L}}\right\}.
```

The peak is $`2a_0/\tau`$ and the two slopes have magnitude $`4a_0/\tau^2`$. Within one pulse the generator is always proportional to the same operator. Its propagator therefore depends only on area. Adjacent pulses meet at zero, where the phase can change without a jump in the complex envelope. Every doublet sees exactly the original product.

Multiplying by at most $`6\max(128,16M)`$ gives the sufficient duration

```math
T=O\!\left(\frac{\sqrt M}{g}+
               \frac{M^{3/4}}{\sqrt L}\right).
```

The [unrestricted lower bound](converse.md) still applies. Whether the second term is necessary for general slope-limited controls remains open. A bounded derivative also allows nonzero high-frequency Fourier components, so this construction gives no hard bandwidth guarantee.

## Calibration

Suppose one segment on doublet $`j`$ has area error at most $`\delta`$ and phase error at most $`\eta`$ radians, constant on that segment. The integrated generator changes in norm by at most $`\sqrt j(\delta+a_0\eta)`$, using the chord bound for two unit vectors. The corresponding unitaries differ by at most this amount. Telescoping the product of $`D`$ segments bounds the worst operator error through $`M`$ by

```math
D\sqrt M\,(\delta+a_0\eta).
```

This pessimistic bound allows systematic errors. It can be added to the [tail error](tails.md) by the triangle inequality. For example one can allocate half a target tolerance to each contribution, increasing the cutoff accordingly. It is sufficient to control the absolute area error on the scale of $`\epsilon/M^{3/2}`$ and the phase error on the scale of $`\epsilon/M`$ with suitably small constants. No necessity or fault tolerance follows from this estimate.

## Physical boundary

The oscillator is hot at preparation. It does not exchange heat with an external bath while the pulses run. Damping, imperfect level spacings and terms beyond the rotating-wave description can affect an actual device. In particular, a large mean occupation may invalidate a microscopic derivation of the square-root ladder. The time theorem is exact for the stated Hamiltonian.

[Science guide](README.md) · [Numerical pulse replay](../verification/README.md)
