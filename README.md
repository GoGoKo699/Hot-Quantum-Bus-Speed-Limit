# Hot quantum bus speed limit

**How fast can two qubits entangle through a hot oscillator?** More photons make each qubit rotate faster. But the two qubits can influence one another only through the change of one photon, and that change becomes harder to resolve.

For two resonant qubits with independently controlled Jaynes–Cummings couplings of magnitude at most $`g`$, the minimum time for a Bell-producing exchange gate with joint oscillator return obeys

```math
T_*=\Theta\!\left(\frac{\sqrt{m\log(1/\epsilon)}}{g}\right).
```

Here $`m\ge1`$ is the initial thermal mean photon number and $`0\lt\epsilon\le1/16`$ bounds the joint trace distance, including a reference for the qubits. The gate rotates the single-excitation pair by $`\pi/4`$ and leaves the other two spin states fixed. At fixed accuracy, quadrupling the mean occupation doubles the characteristic time scale.

## Why the bounds meet

[The speed limit](science/converse.md) already holds for preparing a single Bell state, with the oscillator discarded. In a sector with many excitations, the leading evolution factors into independent rotations. Only a small difference of neighboring square roots can take the system away from that product evolution.

[The construction](science/gate.md) works for the full gate. Three sequences of resonant pulses rotate the same ordered pair in every sector through a chosen cutoff. A [bounded interpolation argument](science/pulses.md) realizes each sequence with one common list of phases. No measurement or oscillator reset is required.

## What changes if only the energy is known?

For mean photon number at most $`E\ge1`$, a rare high-energy component can matter more than it would in a thermal state. All three rows use the same controls and the same gate.

| Input promise | Output checked | Optimal order of $`gT_*`$ |
| --- | --- | --- |
| Number mixture | Qubits, reference and bus | $`\sqrt{E/\epsilon}`$ |
| Arbitrary, including coherent superpositions | Qubits, reference and bus | $`\sqrt E/\epsilon`$ |
| Arbitrary | Qubits and reference | $`\sqrt{E/\epsilon}`$ |

The [tail proofs](science/tails.md) explain why coherence costs extra only when it can still be observed. The [control model](science/model.md) assumes a lossless mode and ideal phase switching. The [finite-slope implementation](science/controls.md) gives a sufficient time bound when switching takes time. Its optimality is open.

## Read or reproduce

* **Follow the proof** through the [science guide](science/README.md) and [related work](references/related_work.md).
* **Start with one qubit** in the [tutorial bridge](learning/bridge.md), then use the [30 milestones](learning/milestones.md) to reconstruct the argument.
* **Try the pulses** with the [verification guide](verification/README.md). The [file guide](llms.txt) maps specific questions to their sources.

From the repository root, with Python 3.10 or newer and no additional packages, run

```bash
python3 verification/pulse_example.py
python3 verification/sector_checks.py
```

The first check replays 72 specified pulses. The second checks the orientation of the rotation through 4,096 total excitations and tests finite parameter choices. The general bounds follow from the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
