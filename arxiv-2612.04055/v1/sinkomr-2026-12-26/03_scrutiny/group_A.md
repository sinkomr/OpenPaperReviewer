# Group A: platform and g-tensors

### A-01: mismatch reduction and dislocation density

**Claim (verbatim).** "Replacing the conventional Si substrate with Ge, reduces the lattice mismatch between the strained quantum well and the substrate by a factor of four, resulting in nearly an order-of-magnitude lower threading-dislocation density" (p. 2)

**Internal evidence.** Citation only. From the Methods composition (Ge fraction 0.83) and lattice constants of 5.431 Å (Si) and 5.658 Å (Ge), taken as standard values and linearly interpolated, the buffer mismatch is about 0.68% to Ge and 3.5% to Si: a ratio near 5, not 4.

**Literature.** The cited study reports nearly an order of magnitude lower threading-dislocation density [C-001]. No "factor of four" was found in the version read.

**Alternatives.** Not applicable to a material statement.

**Standard practice.** A definition of which mismatch is compared would settle the number.

**Strongest reading.** Growth on Ge reduces the mismatch several-fold and the dislocation density by nearly ten.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Methods, growth; C-001
- **Would settle it:** the two mismatch values the factor refers to.
- **Summary:** Dislocation figure matches the source; the mismatch ratio from the stated composition is nearer five than four.

### A-02: matching g-tensors

**Claim (verbatim).** "The qubits, 200 nm apart and embedded in a quantum dot crossbar array, have matching g-tensors" (Abstract)

**Internal evidence.** Fig. 2h and the Supplementary G matrices. Diagonalising the matrices gives gz' = 10.181 and 10.216, gx' = 0.325 and 0.328, gy' = 0.158 and 0.171, and tilt angles 2.513° and 2.423°, as tabulated. Supp. Fig. 2 shows fits to 180 and 178 resonances.

**Literature.** Si-substrate pairs in Supp. Table 1 differ far more.

**Alternatives.** A fit artefact common to both qubits would not create agreement in the raw Larmor tracks, which follow each other (Fig. 1d,e).

**Standard practice.** Orientation coverage and overlays are shown (P-18); fit residuals are not.

**Strongest reading.** The two tensors agree to about 1% in gz' and gx' and 7% in gy'.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Tabulated tensors reproduce from the supplementary matrices and agree closely.

### A-03: component differences

**Check.** From Fig. 2h: 0.39% (0.04 against a combined uncertainty of 0.036), 0.92% (0.003 against 0.0022, 1.3 sigma) and 6.9% (0.011). "Within the fit uncertainty" is loose for gx' but reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Percentages recompute; gx' difference is 1.3 combined standard errors.

### A-04: aligned quantization axes

**Claim (verbatim).** "retain well-aligned quantization axes for any considered magnetic-field orientation" (Abstract)

**Internal evidence.** Fig. 3b. Recomputing gamma over the whole sphere from the Supplementary matrices gives a maximum of 7.0° at (88.1°, 86°), the antipode of the quoted (91.9°, 265.5°), against 6.9(6)°.

**Literature.** Not needed.

**Alternatives.** Tensor fit error could move gamma by about the quoted 0.6°, which does not change "well aligned".

**Standard practice.** Uncertainty on the maximum is given (P-4).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Maximum misalignment of about 7° reproduces from the published tensors.

### A-05: Pauli spin blockade over in-plane angles

**Check.** The in-plane azimuth scans (Fig. 1d, Supp. Fig. 2a) are read out by spin blockade and show both resonances across the sweep. That the g-tensor uniformity is the cause is consistent with A-04; no visibility-versus-angle analysis is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In-plane sweeps show readout contrast throughout.

### A-06: comparison with Si-wafer pairs

**Claim (verbatim).** "all previously reported qubit pairs in heterostructures grown on Si wafers for which γmax ranges from 30◦ to 130◦ , with a median of 85◦ over 13 pairs" (p. 5)

**Internal evidence.** Recomputing gamma_max from the principal values and Euler angles of Supp. Table 1 reproduces all 14 rows to within 0.1°; the median of the 13 is 84.9°. Several of the 13 pairs share a dot, so they are not 13 independent samples.

**Literature.** The entries were not each traced to their sources. One Si-wafer device study [C-002] reports quantization-axis angles for further pairs that are not in the table; its values (near 45° for one pair) do not point outside the quoted range but were not computed as gamma_max.

**Alternatives.** Not applicable.

**Standard practice.** "All previously reported" would need a stated search.

**Strongest reading.** The 13 tabulated pairs span 30–130°.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 13 tabulated values reproduce; completeness of the set was not checked.

### A-07: frequencies remain distinct

**Check.** Fig. 3c and the matrices give a relative g difference up to 0.14, and about 0.09–0.10 (10–11 MHz at 30 mT) at the two coherence maxima. The difference vanishes along some orientations, consistent with "orientation-tunable".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 10 MHz splitting at the operating points, recomputed from the tensors.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
