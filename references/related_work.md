# What earlier results supply

The question here is how much time *any* bounded two-qubit exchange control needs to implement a prescribed entangling operation through a single occupied mode. Three distinct lines of work bear on it. The [bibliography](sources.bib) provides source identifiers.

## What a thermal mode can mediate

[Kim, Lee, Ahn and Knight](https://arxiv.org/abs/quant-ph/0109052) studied two qubits in a single thermal field. Entanglement may arise even when the field is hot. Nonzero entanglement on a particular input can coexist with a severe time cost for a high-fidelity Bell output. The [lower bound](../science/converse.md) quantifies the latter requirement under time-dependent control.

[Sárkány, Fortágh and Petrosyan](https://arxiv.org/pdf/1801.06362), Sec. II, analyze single-excitation transfer in a finite-temperature cavity. Their dispersive calculation involves two paths through neighboring photon numbers. A detuning large compared with the occupied Rabi frequencies, together with a virtual exchange rate of order $`g^2/|\Delta|`$, already suggests why high occupation can be costly. This is a motivation for the square-root scale. A dispersive approximation does not rule out faster resonant or overlapping controls. Transfer probabilities alone also leave relative phases on other inputs untested.

[Sørensen and Mølmer](https://arxiv.org/pdf/quant-ph/9810039) use sidebands of opposite signs to couple even-parity spin states in thermal motion. [Kendall et al.](https://arxiv.org/abs/2609.24933) study a thermal microwave bus with dispersive, driven-cavity and bichromatic Raman protocols. Additional drives can change the speed question. In particular a conditional oscillator force can trace a closed loop and leave a spin phase independent of initial occupation. Such a force contains terms outside the [excitation-conserving Hamiltonian](../science/model.md). A statement that *all* hot gates slow down would be unwarranted.

## What selective control can do

[Liu et al.](https://arxiv.org/abs/2105.02896) address finite subspaces and qudit operations by sideband and carrier pulses. [Huang et al.](https://arxiv.org/abs/2605.18658) combine Jaynes–Cummings operations and qubit rotations for oscillator control. A universal control set answers a different question from the duration of a specific gate using exchange alone.

[Fong and Lau](https://arxiv.org/pdf/2508.20261), Sec. V and Appendix G, formulate kernel interpolation for number-selective phases on the Jaynes–Cummings ladder. [Majumdar et al.](https://arxiv.org/abs/2606.26085) develop signal-processing methods for selective Fock-state operations. [Ryan et al.](https://arxiv.org/abs/2612.08274) study resonant parity mapping and its speed limit, including phase-sensitive spin–parity exchange. Resolving neighboring ladder couplings and using parity are established ideas.

Even an ideal parity-controlled transfer needs care here. An unsigned transfer can reverse the entangling angle in alternating sectors. The [three-sequence identity](../science/gate.md) keeps the common sign on both columns. The converse compares short evolutions to product rotations without requiring a competing protocol to implement a parity map. It remains applicable to simultaneous drives that do not have separately identifiable selective steps.

## Mathematical ingredients and scope

* [Candès and Fernandez-Granda](https://arxiv.org/pdf/1203.5871), Theorem 1.2 and Proposition 2.1, supply a bounded complex trigonometric interpolant for separated nodes, including arbitrary phases. We use their dual certificate directly. No frequency data are estimated.
* [Low, Yoder and Chuang](https://arxiv.org/pdf/1603.03996), Eq. (4) and Theorem 2(1), supply the composite rotation characterization. The [pulse proof](../science/pulses.md) also derives the particular factorization needed here. The separation, mirrored phases, zero node and saturation ensure the requested rotations with a linear number of segments.
* [Bina](https://arxiv.org/pdf/1111.1143) gives the one-spin background used in the [learning bridge](../learning/bridge.md).

The resulting conclusion combines a two-spin speed bound, exact simultaneous finite-sector synthesis and distribution-dependent error estimates. In particular it distinguishes inspecting the full joint output from discarding the oscillator. These are model-specific comparisons. Recent work on parity, selective operations and microwave gates is cited for its stated tasks and methods. No exhaustive priority claim is intended.

[Science guide](../science/README.md) · [Project overview](../README.md)
