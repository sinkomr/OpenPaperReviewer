# Group C: First-principles results

### C-01: Relaxed polar Cm structure

**Claim (verbatim).** "gives a polar equilibrium structure of Cm symmetry in which SeC sits 4.5 pm off the midpoint between the two In layers along the c axis" (Results p.6; Supp. Fig. 9)

**Internal evidence.** Method, functional, k-mesh and force criterion are stated. Lattice constants are fixed (a = 0.400, c = 2.85 nm; 3 × 0.9443 = 2.833 nm from Fig. 1, a 0.6% difference). No coordinates are deposited.

**Literature.** Not tested against an independent calculation here.

**Alternatives.** The distortion could depend on the imposed cell. No relaxed-cell check is shown.

**Standard practice.** Structures are normally deposited so that they can be recomputed (P-1).

**Strongest reading.** Under the stated constraints DFT finds a polar local minimum with a small out-of-plane offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A polar minimum is reported with an adequately described method.

### C-02: Double well; centrosymmetric structure is a barrier

**Claim (verbatim).** "Along this path, the centrosymmetric structure assumed so far is thus not the ground state but the barrier between two polar states." (Results p.7; Fig. 1b; Supp. Fig. 10)

**Internal evidence.** The linear-interpolation curve is symmetric with a 127 meV/f.u. maximum at the centrosymmetric point. The sentence is limited to 'along this path'.

**Literature.** β′ is reported as an antiferroelectric modification [18], not opened (C-013).

**Alternatives.** An antiferrodistortive or antipolar (β′-like) arrangement, or α, may be lower than the Cm state; neither is computed, and no phonons are shown.

**Standard practice.** A claimed ground state is compared with competing orderings and checked for dynamical stability (P-14).

**Strongest reading.** Along the computed path the uniform polar structure is 127 meV/f.u. below the centrosymmetric one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated with its path restriction; competing phases are not addressed.

### C-03: Computed polarization and gap

**Check.** The Berry-phase curve is continuous through zero with the gap (1.35 eV) open, so the branch choice is defined. The values are properties of the computed cell, not measurements.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard Berry-phase calculation along a gapped path.

### C-04: Comparable to α with much smaller motion

**Check.** [25] gives 0.11 eÅ per unit cell from its own calculations and a ~0.4 Å Se shift [C-007]; 0.11 eÅ over a ≈131 Å3 quintuple-layer cell is 1.35 µC/cm2. The two values come from different calculations, which 'comparable' allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited value and the unit conversion check out.

### C-05: Lattice polarization of 1–2 µC/cm2

**Claim (verbatim).** "The lattice polarization of β-In2Se3 is therefore 1–2 μC/cm2." (Results p.7)

**Internal evidence.** Both estimates recompute: 1.87 × 3.0/4.5 = 1.25, 1.87 × 2.4/4.5 = 1.00; C·MW/2 for EOT 3.9–4.9 nm and 4.31 V gives 1.5–1.9 µC/cm2. The first is not independent of the calculation it is said to corroborate, and assumes the STEM offsets (B-01). The second equates a transistor memory window with 2Pr/Cox; the window grows with sweep range (2.43, 3.23, 4.31 V, Supp. Table 2) and has no saturation.

**Literature.** [8] ties hysteresis in FeS-FETs to field distribution and EOT and does not use the window as a polarization meter [C-004].

**Alternatives.** Charge trapping or ionic motion widens a memory window with sweep range.

**Standard practice.** A polarization value is normally measured by switched charge on an insulating capacitor or by another calibrated electrometry (P-6).

**Strongest reading.** The calculated lattice polarization of the model structure is in the stated range (1.87 µC/cm2, p.7); no measurement here determines that of the films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.7, Supp. Table 2; C-004
- **Would settle it:** PUND or displacement-current integration on a capacitor whose leakage is negligible, matched to C·V limits.
- **Summary:** Holds as a calculated value; neither further estimate measures the films' polarization.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
