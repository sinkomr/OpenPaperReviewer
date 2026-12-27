# Group D

### D-01: Chevron under simultaneous drive at weak coupling

**Check.** Fig. 3b matches Fig. 3a in outline, with loss of contrast near 6 µs; 3a is the control. Some slant of the fringes in 3b is not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the two maps.

### D-02: Strong-coupling setting

**Claim (verbatim).** "We set J/h ≫ ΩQ1 ≈ ΩQ2 by applying an exchange pulse" (p. 3)

**Internal evidence.** J/h = 1.2 MHz and Ω = 0.74 MHz give J/(hΩ) = 1.6, and J/(hΩ+) = 0.81.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Regime labels should match the ratio (P-14).

**Strongest reading.** J exceeds each Rabi frequency, but not by a large factor, and is smaller than Ω+.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: Fig. 3c
- **Would settle it:** Say J > Ω, or measure at larger J/Ω.
- **Summary:** The ratio is 1.6, not much greater than one.

### D-03: Two exchange-split chevrons

**Claim (verbatim).** "In the opposite limit, two exchange-split patterns emerge in the Rabi chevrons." (abstract; Fig. 3c)

**Internal evidence.** Fig. 3c shows two sets of fringes at different drive frequencies, clearest below about 5 µs. A simulation of Eq. (2) made for this review at J/h = 1.2 MHz, Ω = 0.74 MHz, with Q1 at its lower resonance, shows the same two-lobe structure qualitatively.

**Literature.** Conditional resonances are the basis of the driven CNOT [C-004].

**Alternatives.** Frequency shifts from the exchange pulse move both patterns together and do not make two.

**Standard practice.** Only one J and one Ω are shown; the splitting against J would be the natural test (P-10).

**Strongest reading.** At one strong-coupling setting two split patterns appear.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-004
- **Summary:** Two patterns are visible and expected from the level scheme.

### D-04: Splitting equals J

**Claim (verbatim).** "The separation in frequency of these two patterns corresponds to J/h." (p. 3)

**Internal evidence.** The text gives centres of 11.620 and 11.621 GHz, a 1.0 MHz difference; J/h is 1.2 MHz. Read from the panel the two sets of fringes are centred near 11.6201 and 11.6216 GHz (±0.2 MHz each), about 1.5 MHz apart. No fit is given. At this J/Ω the fringe centres need not equal the bare resonances.

**Literature.** The resonances of the isolated level scheme are split by J [C-004].

**Alternatives.** Not applicable.

**Standard practice.** A fit of both resonances with uncertainty (P-3).

**Strongest reading.** The splitting is of order J/h.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Fit the map with Eq. (2) and quote the splitting with uncertainty.
- **Summary:** The quoted and visible separations do not establish equality with J.

### D-05: Transitions behind the two resonances

**Check.** The level scheme follows from antiparallel states lowered by J/2; it was checked here and agrees with [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct for the stated Hamiltonian.

### D-06: Strong-coupling simulation agrees with data

**Claim (verbatim).** "we simulate the Rabi chevrons in the strong coupling regime and confirm good agreement with the experimental data" (p. 4)

**Internal evidence.** The evidence is in Supplemental Material that is not in the arXiv record. This review's own simulation agrees qualitatively (D-03), which says nothing about the paper's simulation or its parameters.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Simulation parameters and overlay (P-21).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, reference [30]
- **Would settle it:** Supply the Supplemental Material.
- **Summary:** The simulation was not available.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
