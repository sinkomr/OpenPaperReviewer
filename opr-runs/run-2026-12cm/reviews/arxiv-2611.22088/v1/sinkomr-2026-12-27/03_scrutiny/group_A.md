# Group A: Framing, prior work and headline statements

### A-01: universality and inversion

**Check.** Established symmetry: a rank-four tensor is inversion-even. Hong and Vanderbilt state the linear effect is always symmetry-allowed [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3; C-003
- **Summary:** Standard symmetry statement, also stated in an opened first-principles paper.

### A-02: the assumption being overturned

**Claim (verbatim).** "Flexoelectricity (polarization induced by strain gradients) is assumed to be insensitive to space inversion in all materials" (Abstract)

**Internal evidence.** p.3 derives the expectation from the parity of the linear rank-four tensor, which is correct for that tensor.

**Literature.** Chu and Yang (the paper's Ref. 12) conclude that a quadratic flexoelectric effect exists only in non-centrosymmetric systems [C-002], so inversion sensitivity at second order was already proposed. Narvaez et al. interpret anisotropy in BaTiO3 as surface piezoelectricity [C-005]. Abdollahi et al. analyse asymmetric piezoelectricity that survives sample flipping [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A priority-type statement should be worded for the linear coefficient (P-12).

**Strongest reading.** The linear bulk flexoelectric tensor is inversion-even; departures in polar materials are a known theoretical possibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3; C-002; C-005; C-001
- **Would settle it:** Reword to 'the linear flexoelectric response'.
- **Summary:** True of the linear tensor only; higher-order and surface-piezoelectric departures were already discussed.

### A-03: nonlinear regime at 1e7

**Check.** Chu and Yang estimate a critical gradient of about 10^7 m-1 from their model [C-002]. Wang et al. report a material-dependent threshold in PVDF (abstract only) [C-007]. Ref. 11 was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-007
- **Summary:** Ref. 12 gives a critical gradient near 1e7 per metre from a lattice model.

### A-04: assumption wrong at all thickness and curvature

**Claim (verbatim).** "we show that this assumption is wrong for ferroelectrics of all thickness and at all curvatures, owing to an intrinsic quadratic contribution" (Abstract)

**Internal evidence.** Frequency doubling is visible in Fig. 3C, S9, S10, S14 and S13-4: poled samples respond asymmetrically to up and down bending at the larger drives used. 'All thickness' rests on four ceramic thicknesses (0.5-1.5 mm), one film and a few PMN-PT pieces. 'All curvatures' is not measured: below about 0.3 m-1 the second harmonic in Fig. S11 is within zero. The harmonic does not follow G^2 (D-04: about G^2.7 to G^3).

**Literature.** Asymmetric piezoelectricity gives bending charge that flipping cannot distinguish from flexoelectricity [C-001]; the surface-piezoelectric term depends on the electrostatic boundary conditions [C-004].

**Alternatives.** Clamp-induced axial stretch times the piezoelectric coefficient (order-of-magnitude estimate in methods Topic 3 is comparable to the signal; hypothesis); domain-wall (Rayleigh-type) nonlinearity; graded poling. None is excluded by a measurement.

**Standard practice.** An intrinsic claim needs a single crystal or thickness series under a support that cannot stretch the beam, and a power-law test (P-19, P-20).

**Strongest reading.** Poled BaTiO3 and PMN-PT beams in this rig give a charge signal with a second harmonic that grows faster than the first.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S11; paper: Eq. 1; C-001; C-004
- **Would settle it:** Repeat on a simply supported (axially free) four-point fixture over a decade of drive; an intrinsic term must keep amplitude proportional to G^2.
- **Summary:** A nonlinear, frequency-doubled bending response is shown for some poled samples; universality, quadratic form and intrinsic origin are not.

### A-05: persists to 1 per metre or less

**Claim (verbatim).** "an intrinsic quadratic contribution that persists down to strain gradients of 1 m-1 or less" (Abstract)

**Internal evidence.** Fig. S11 shows nonzero second-harmonic points at 0.43-0.57 m-1 (h = 1.5 mm, 13-32 µC/m2) and 0.64 m-1 (h = 1 mm, 19 µC/m2). So a harmonic exists below 1 m-1. Its dependence on G is near G^2.7 to G^3, not G^2.

**Literature.** No outside check needed for the observation.

**Alternatives.** As for A-04.

**Standard practice.** Noise floor and harmonic distortion of the drive-to-charge chain should be quoted (P-5).

**Strongest reading.** A 2f charge signal is detected below 1 m-1 in the thicker poled ceramics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S11
- **Would settle it:** Noise floor plus dummy (unpoled or paraelectric) traces at the same drive.
- **Summary:** A second harmonic is resolved near 0.3-1 per metre; it is not shown to be intrinsic or quadratic.

### A-06: nonlinearity at 1e-2

**Claim (verbatim).** "we have observed nonlinearity at curvatures as small as 10-2 m-1, the smallest we can measure in our laboratory" (p.3)

**Internal evidence.** The smallest drive with a waveform is about 0.06-0.07 m-1 (S9-4A, S13-4E), and these look like single-frequency sinusoids. Estimate with the paper's largest coefficient: w G0^2/2 = 140e-6 C x (0.01 m-1)^2 / 2 = 7e-9 C/m2 = 0.007 µC/m2, against trace noise of a few tenths of µC/m2 in Fig. 3B.

**Literature.** None needed.

**Alternatives.** Residual harmonic distortion of the actuator would also appear at 2f.

**Standard practice.** Show the trace, its spectrum and the noise floor.

**Strongest reading.** Frequency doubling is shown from about 0.3 m-1 upward. The sentence is an aside: the abstract claims only 1 m-1 or less, which Fig. S11 (p.36) covers, so no conclusion changes if it is removed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S11; paper: Fig. 3B; paper: Table S1
- **Would settle it:** The spectrum at 0.01 m-1 with the noise floor, or deletion of the sentence.
- **Summary:** No data near 0.01 per metre are shown, and the predicted harmonic there is far below the plotted noise.

### A-07: millions of times smaller

**Claim (verbatim).** "which is millions of times smaller than conventional expectations for nonlinear flexoelectricity" (Abstract)

**Internal evidence.** 10^7 / 1 = 10^7, so 'millions' is arithmetically fair.

**Literature.** The 10^7 m-1 benchmark is for intrinsic lattice nonlinearity [C-002].

**Alternatives.** A macroscopic, thickness-scaled or fixture-related nonlinearity is a different quantity from the lattice threshold.

**Standard practice.** Compare like with like.

**Strongest reading.** A measurable harmonic appears at gradients about 10^7 times below lattice-model thresholds for intrinsic nonlinearity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3; C-002
- **Would settle it:** Establishing the intrinsic origin (A-04).
- **Summary:** The ratio is arithmetic, but it compares an intrinsic lattice threshold with a signal not shown to be intrinsic.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
