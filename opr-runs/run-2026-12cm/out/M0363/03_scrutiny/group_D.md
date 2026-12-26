# Group D: Rotational dynamics and friction

### D-01: Damped oscillation

**Claim (verbatim).** "misaligned islands relax through weakly damped sub-gigahertz oscillations." (Abstract)

**Internal evidence.** Five island sizes, four or five runs each, frequencies with small scatter (Table S2). The paper says damping depends on the thermostat and cell and omits electronic friction. It is a simulation result; no experiment resolves the motion (SI S4).

**Literature.** No outside source is needed.

**Alternatives.** Phonons returning from the periodic cell can change the decay rate, not the oscillation.

**Standard practice.** Decay times are rightly not reported as intrinsic. SI S4's "tens of nanoseconds" is an extrapolation that S15 declines to quote.

**Strongest reading.** In simulation, the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C, SI S15; C-002
- **Summary:** Trajectories give 0.35–0.64 GHz with 10–35% amplitude decay in 10 ns; damping is model-dependent, as stated.

### D-02: Frequency scaling

**Claim (verbatim).** "The frequency falls as f ∝ An , with n = −0.65 ± 0.03." (Fig. 4 caption; Sec. II.C)

**Internal evidence.** Recomputed K/A for the 10 nm island: (2π×0.638 GHz)²×0.98e−37 kg m² = 1.58e−18 J = 9.8 eV; /155.8 nm² = 0.063 eV/nm². The 20 nm island gives 0.063. So K ∝ A.

**Literature.** No outside source is needed.

**Alternatives.** Amplitude dependence shifts n between −0.59 and −0.65, disclosed; both are far from the boundary value −0.89.

**Standard practice.** Adequate.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2
- **Summary:** (1−2.28)/2 = −0.64 matches; K = (2πf)²I gives 60–66 meV/nm²/rad² per area.

### D-03: Friction bound

**Claim (verbatim).** "The realignment observed in experiment bounds the rotational friction within the range of structural superlubricity, at least 30 times below that of frictional metal–graphite contacts." (Abstract)

**Internal evidence.** Eq. S13 assumes the island at rest, with friction torque (2/3)πR³τ_f opposing restoring torque πR²ε″θ. The data show only the angle after a push. SI S4 says the trajectory is unknown; SI S15 says the bound does not depend on how the island rotates during the push. That holds only if it arrives at the final position still misaligned.

**Literature.** For a Coulomb-friction disk that slides while spinning, the friction torque falls as sliding dominates [C-001]; for v ≫ Rω it is µF_nR × Rω/(4v), against 2/3 at rest. Estimate (assumed push distance d = 100 nm, R = 59 nm, rotation 7° spread over d): Rω/v ≈ 0.07, torque about 1/37 of the static value. The 1.04 MPa comparison is correctly quoted for Sb on graphite [C-003]; 1.04/0.030 = 35.

**Alternatives.** The tip itself applies torque and mechanical agitation. A rotation completed during the push under either would satisfy the observation with much larger static friction. The aligning curvature also comes from MD, not experiment, and τ_f scales with it.

**Standard practice.** P-12 not addressed.

**Strongest reading.** Resistance to rotation during manipulation did not prevent alignment. A static bound of this size is conditional on the island having had to rotate at rest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S4, S15; C-001; C-003
- **Would settle it:** Release an island at rest at a known misalignment (stop the push at first crossing, image, repeat), or measure lateral force during rotation.
- **Summary:** Realignment happens while the tip pushes and the island slides, so it does not bound the static rotational friction of a resting island.

### D-04: Numerical bound

**Claim (verbatim).** "For the largest transferred island (131.5 nm), τf ≲ 15–30 kPa" (Sec. II.C)

**Internal evidence.** Arithmetic reproduces: with ε″ = 0.39 eV nm⁻² rad⁻², θ = 0.5°, R = 59 nm, τ = 1.5 ε″θ/R ≈ 14 kPa. The deposited crossings list a single crossing for the 131.5 nm island, of 7° (C-002). R comes from an 11 000 nm² top facet; an equilateral triangle of side 131.5 nm would have 7 500 nm², so the facet must be a truncated shape, which was not checked.

**Literature.** See D-03 [C-001].

**Alternatives.** As D-03.

**Standard practice.** P-2: ε″ is the largest of three simulated estimates, which is conservative for that input.

**Strongest reading.** Conditional on static rotation and the MD curvature, τ_f of order 10–100 kPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S15; C-002; C-001
- **Would settle it:** As D-03, on several large islands.
- **Summary:** The number rests on one 7° crossing, a simulated curvature and the static-rest assumption.

### D-05: Torque distribution

**Check.** Fig. 4d is near zero inside and largest in the outer shells for 10° and 20°. The text correctly states that the net torque is a small residual (1 eV/rad over ≈1500 atoms ≈ 1e−4 nN nm, recomputed) that the maps do not locate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4d shows the radial profile; the paper states that these maps do not locate the net torque.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
