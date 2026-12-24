# From one photon to a gate through a hot oscillator

Why does adding photons speed up a flip yet slow down an entangling gate? The [worked bridge](bridge.md) follows one extra photon through both calculations.

The first ten milestones build the background from one transition to a measurement on a joint state. The remaining twenty follow the argument from one excitation sector to the full distribution. This phase takes more space because a speed limit, a realizable pulse sequence and a uniform error guarantee each need a separate argument.

## Phase 1 · Background

The starting point is Matteo Bina’s [tutorial on the Jaynes–Cummings model](https://arxiv.org/pdf/1111.1143). Section and page links refer to arXiv 1111.1143v1. The [bridge](bridge.md) translates the notation.

### M01

**What changes when an atom absorbs one photon?**

**Target** Write the transition from $`|0,j\rangle`$ to $`|1,j-1\rangle`$ and calculate the ladder factor $`\sqrt j`$.

**Depends on** none. **Role** Identify the elementary process. **Connection** The [absorption matrix element in §4](https://arxiv.org/pdf/1111.1143#page=5) links the photon count to the flip rate.

### M02

**Which terms preserve the excitation count?**

**Target** Check that absorption and emission preserve the sum of spin and field excitations. Raising both adds two.

**Depends on** M01. **Role** Define the physical approximation. **Connection** The [rotating wave approximation in §2.1](https://arxiv.org/pdf/1111.1143#page=3) motivates the [exchange Hamiltonian](../science/model.md#dynamics).

### M03

**Why does one spin see independent pairs of states?**

**Target** List the two states with fixed positive total $`j`$ and verify that both exchange terms annihilate $`|0,0\rangle`$.

**Depends on** M02. **Role** Reduce the infinite ladder to small matrices. **Connection** The [coupled pairs in §4](https://arxiv.org/pdf/1111.1143#page=5) become the [ordered doublets](../science/gate.md#one-active-qubit-at-a-time).

### M04

**How fast do the amplitudes turn?**

**Target** Derive the angle $`g\sqrt j\,t`$ from the resonant splitting $`2g\sqrt j`$. Squaring the cosine doubles its oscillation frequency.

**Depends on** M03. **Role** Fix the time convention. **Connection** [Section 5.1](https://arxiv.org/pdf/1111.1143#page=7) gives the splitting and [Eq. (34)](https://arxiv.org/pdf/1111.1143#page=10) gives the amplitudes.

### M05

**What phase does a complete transfer leave behind?**

**Target** Apply the real coupling for $`gt=\pi/2`$ at $`j=1`$. Track the factor $`-i`$ relative to the dark state.

**Depends on** M04. **Role** Make relative phase observable. **Connection** The [vacuum transfer in §8.1](https://arxiv.org/pdf/1111.1143#page=16) motivates the [choice of drive phase](bridge.md#one-pulse-on-two-doublets).

### M06

**What survives when the field is ignored?**

**Target** Trace a term $`|x,n\rangle\langle y,k|`$ over the oscillator to obtain $`\delta_{nk}|x\rangle\langle y|`$.

**Depends on** M03, M05. **Role** Identify accessible interference. **Connection** The [atomic measurement in §7.2](https://arxiv.org/pdf/1111.1143#page=13) supplies the rule for reading a spin signal.

### M07

**How often does a thermal oscillator exceed a cutoff?**

**Target** For mean $`m`$ set $`q=m/(1+m)`$. Sum the geometric weights $`(1-q)q^n`$ from $`N+1`$ upward to get $`q^{N+1}`$.

**Depends on** M06. **Role** Quantify rare occupations. **Connection** The [thermal mixture in §7.2](https://arxiv.org/pdf/1111.1143#page=13) gives weights for the [many frequencies in §9](https://arxiv.org/pdf/1111.1143#page=17).

### M08

**Why do neighboring frequencies separate slowly?**

**Target** Rationalize $`\sqrt{n+1}-\sqrt n`$ and estimate the time needed for unit relative phase at large $`n`$.

**Depends on** M04, M07. **Role** Form a speed estimate. **Connection** The [revival argument in §9](https://arxiv.org/pdf/1111.1143#page=18) suggests the scale of the [controlled problem](../science/converse.md).

### M09

**How much overlap can a product state have with a Bell state?**

**Target** Bound the squared overlap with $`(|10\rangle+|01\rangle)/\sqrt2`$ by $`1/2`$ using Cauchy–Schwarz. Check that changing the plus sign gives an orthogonal state.

**Depends on** M05, M06. **Role** Define a sensitive witness. **Connection** The [Bell measurement](../science/converse.md#a-test-on-the-qubits-alone) detects an error that spin populations miss.

### M10

**What does it mean to return the oscillator?**

**Target** Compare the actual joint output to the ideal gate tensored with the original thermal state. Allow an inert reference entangled with the spins.

**Depends on** M06, M07, M09. **Role** Specify success for every input. **Connection** The [joint trace distance](../science/model.md#gate-and-test) bounds the change in probability of any single measurement event, including the Bell test.

## Phase 2 · The gate argument

### M11

**What can two independently driven spins do in one sector?**

**Target** At fixed $`K`$ attach photon counts $`K,K-1,K-1,K-2`$ to $`00,10,01,11`$. Omit negative counts and identify the two possible active doublets.

**Depends on** M02, M03, M10. **Role** Set the arena for both proofs. **Connection** The [two bounded controls](../science/model.md#dynamics) act on the same [sector coordinates](../science/converse.md#one-ladder-rung).

### M12

**Which part of a flip knows about the other spin?**

**Target** Write the conditional factors $`\sqrt K,\sqrt{K-1}`$ as their mean $`c_K`$ plus or minus their half difference $`d_K`$.

**Depends on** M08, M11. **Role** Isolate the interaction. **Connection** The [block Hamiltonian](../science/converse.md#one-ladder-rung) puts all dependence on the other bit into terms proportional to $`d_K`$.

### M13

**Can simultaneous controls accumulate that interaction faster?**

**Target** Drop the $`d_K`$ terms to form the product propagator $`W_K`$. Integrate the derivative of $`W_K^\dagger U_K`$ to bound the operator error by $`2gTd_K`$.

**Depends on** M12. **Role** Cover every permitted waveform. **Connection** The [norm estimate](../science/converse.md#one-ladder-rung) charges both drives even when their phases vary.

### M14

**Why can a product bound on labels constrain a physical Bell test?**

**Target** Starting from $`|10,n\rangle`$, show that both Bell components carry $`n`$ photons. Deduce $`F_n\le1/2+gT/(\sqrt{n+1}+\sqrt n)`$.

**Depends on** M06, M09, M13. **Role** Turn a matrix estimate into a measurable obstruction. **Connection** The [projector argument](../science/converse.md#a-test-on-the-qubits-alone) uses the shared photon number to preserve interference.

### M15

**How high can an exact gate reach in time $`T`$?**

**Target** Substitute $`n=M-1`$ and $`F_n=1`$. Also verify a deficit of at least $`1/4`$ whenever $`n\ge4(gT)^2`$.

**Depends on** M14. **Role** Extract both lower bounds needed later. **Connection** The [sector consequences](../science/converse.md#consequences) give a finite cutoff cost and a threshold for thermal averaging.

### M16

**How can a pulse on B select one pair in each sector?**

**Target** Label the states of M11 by $`a,b,c,d`$. The odd-doublet rotation $`P`$ selects $`(a,c)`$ for odd $`K`$ and $`(b,d)`$ for even positive $`K`$.

**Depends on** M03, M11. **Role** Choose the plane to rotate. **Connection** Subtracting the idle spin from $`K`$ explains the [parity rule](../science/gate.md#one-active-qubit-at-a-time).

### M17

**How can an apparently idle pair reverse the gate?**

**Target** At $`K=2`$ use $`S_j=R(j\pi/2)`$ on A. Compute $`S(b,d)=(-b,-c)`$ and repeat with $`S_2=I`$.

**Depends on** M05, M09, M16. **Role** Expose a sign error in the smallest four-state sector. **Connection** The [worked example](bridge.md#two-excitations-shared-by-three-systems) ties the doublet phase to Bell fidelity.

### M18

**Why does the same exchange work at every supported occupation?**

**Target** For $`K=2r`$ and $`2r+1`$ map the selected ordered pair to $`(-1)^r(b,c)`$. Check the dark states at $`K=0,1`$.

**Depends on** M16, M17. **Role** Prove the full gate identity. **Connection** The [conjugation](../science/gate.md#check-the-ordered-pair-including-signs) cancels both signs, fixes the complementary states and preserves superpositions across sectors.

### M19

**How can one field supply so many different angles?**

**Target** Set the segment area to $`\pi/(4\sqrt M)`$ and express each pulse as the same matrix function sampled at $`z_j=(\pi/4)\sqrt{j/M}`$.

**Depends on** M04, M05, M18. **Role** Translate the two rotation lists into a synthesis problem. **Connection** The [signal model](../science/pulses.md#the-signal-seen-by-one-doublet) gives every doublet the same sequence of phases.

### M20

**Are the sample points far enough apart?**

**Target** Place $`0,\pm z_j/\pi`$ on a unit circle. Bound their minimum spacing by $`1/(8M)`$ from below and check $`f=\max(128,16M)`$.

**Depends on** M08, M19. **Role** Set the interpolation degree. **Connection** The [spacing estimate](../science/pulses.md#interpolate-a-complex-number-of-modulus-one) turns the shrinking frequency gap into a linear degree budget.

### M21

**Why interpolate one complex number?**

**Target** Assign conjugate unit phases at opposite nodes. Explain why the real and imaginary parts must have squared sum at most one everywhere.

**Depends on** M19, M20. **Role** Enforce unitarity between samples. **Connection** The [overshoot example](../science/pulses.md#interpolate-a-complex-number-of-modulus-one) shows how separately bounded components can violate the joint constraint.

### M22

**What fills the unused part of the unit norm?**

**Target** Symmetrize the interpolant $`q`$ to obtain real Fourier coefficients. Factor $`1-|q|^2`$ and show that the extra matrix components vanish at the nodes.

**Depends on** M21. **Role** Recover exact target matrices. **Connection** The [unitary completion](../science/pulses.md#complete-the-response-and-recover-phases) protects relative phases across the doublets.

### M23

**How does a polynomial become a sequence of pulses?**

**Target** Identify the orthogonal ranges of the two extreme Laurent coefficients. Use their projectors to remove one equatorial rotation and reduce the degree.

**Depends on** M19, M22. **Role** Realize the formal construction with allowed controls. **Connection** Repeating the [factorization](../science/pulses.md#complete-the-response-and-recover-phases) ends at the identity after at most $`2f`$ factors.

### M24

**How much time do the three sequences cost?**

**Target** Reverse the first phase list and add $`\pi`$ to implement its inverse. Multiply at most $`6f`$ segments by their duration to get $`gT\le3\pi f/(2\sqrt M)`$.

**Depends on** M15, M18, M23. **Role** Match the finite-sector lower bound in order. **Connection** The [cost calculation](../science/gate.md#cost) combines a linear pulse count with inverse square root pulse duration.

### M25

**What can a finite replay verify?**

**Target** Follow all columns at $`K=0,\ldots,4`$ through the two fitted lists and the gate. Check that 72 segments give $`gT=9\pi`$.

**Depends on** M17, M24. **Role** Test phase, pulse order and boundary cases numerically. **Connection** The [replay code](../verification/pulse_example.py) bounds operator error by Frobenius error for this instance. The general guarantee comes from M23.

### M26

**How does a single Bell test constrain thermal gate time?**

**Target** Sum the forced deficits above $`\lceil4(gT)^2\rceil`$ to get $`\epsilon\ge q^{\lceil4(gT)^2\rceil}/4`$.

**Depends on** M07, M10, M15. **Role** Prove necessity for the joint test. **Connection** The [thermal lower bound](../science/tails.md#a-known-thermal-distribution) assigns positive weight to every inaccessible high sector.

### M27

**Which cutoff guarantees accuracy for every spin input?**

**Target** Choose $`N=\lceil\log(1/\epsilon)/\log(1+1/m)\rceil`$ and $`M=N+2`$. Bound the joint error by $`q^{N+1}`$ using convexity.

**Depends on** M10, M11, M24, M26. **Role** Close the thermal proof. **Connection** Allowing two extra spin excitations yields the [matching time law](../science/model.md#main-theorem) $`gT_*=\Theta(\sqrt{m\log(1/\epsilon)})`$ for $`m\ge1`$ and $`0\lt\epsilon\le1/16`$.

### M28

**What if only the mean photon number is bounded by $`E\ge1`$?**

**Target** Compare a rare level of probability $`p`$ in a mixture and amplitude $`\sqrt p`$ in a superposition. Explain why joint return costs order $`\sqrt{E/\epsilon}`$ and $`\sqrt E/\epsilon`$ respectively.

**Depends on** M10, M15, M27. **Role** Identify the cost of retaining coherence. **Connection** [Rare high levels](../science/tails.md#a-promise-on-mean-energy-only) give lower bounds that match the probability and vector norm estimates.

### M29

**Why does discarding the bus change the coherent guarantee?**

**Target** Show that sectors separated by three excitations share no photon number. Bound the surviving high block by $`(E+2)/(M-1)`$.

**Depends on** M06, M11, M28. **Role** Recover the diagonal time scale for the reduced test. **Connection** The [partial trace argument](../science/tails.md#coherent-inputs-with-the-bus-discarded) uses the two-spin capacity to eliminate distant coherences.

### M30

**What determines the gate time from preparation to readout?**

**Target** Connect the rate difference, the occupation cutoff and the return test to the thermal time law. Preserve pulse area with a triangular envelope of slope at most $`L`$. Derive the extra sufficient time term $`O(M^{3/4}/\sqrt L)`$ and sum calibration errors separately.

**Depends on** M02, M19, M24, M27, M29. **Role** Locate the boundary of the theorem. **Connection** The [control estimates](../science/controls.md) leave optimal time under a slope bound open and separate preparation temperature from damping during the gate.

[Worked bridge](bridge.md) · [Science guide](../science/README.md)
