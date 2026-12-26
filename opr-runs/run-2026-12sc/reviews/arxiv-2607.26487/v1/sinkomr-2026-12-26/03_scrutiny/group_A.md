# Phase 3: Group A, Device, spin filtering and conversion

### A-01: Reflected fraction

**Check.** Signals are reflected downstream, but the paper states Rd is "typically a few % of the quantum Hall resistance" and that "most quasiparticles are absorbed" (p. 3). The narrower statement, a measurable few per cent, is what holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Fig. 2e
- **Would settle it:** A corrected wording.
- **Summary:** The reflected fraction is a few per cent, which the paper itself shows; "substantial" overstates it.

### A-02: Spin filters

**Claim (verbatim).** "they stay fixed at filling factor νL,R = 1, thereby serving as spin polarizers, allowing only the spin-up electrons e↑ to pass through." (p. 2, Results)

**Internal evidence.** The second device (Fig. S2) gives clearly different Rd patterns for νF = +1 and −1, so the filter is strongly spin selective. Its quantitative test, that the average of the two equals the νF = +2 curve, holds for any symmetric leakage ε: orange = (1−ε)↑ + ε↓ and blue = ε↑ + (1−ε)↓ average to (↑+↓)/2 for every ε. The test therefore does not bound ε. It is also a different device, gate material and field (3 T).

**Literature.** Gate-defined ν = 1 spin filtering is standard; no source was opened for its purity in this device.

**Alternatives.** Leakage or inter-channel equilibration could move holes from the spin-down to the spin-up channel. A large admixture would give a strong positive correlation between the two channels; the measured correlation is small (C-11), and holes also appear at ν = 1, where only one channel exits (D-03). Large leakage is therefore disfavoured; small leakage is not bounded.

**Standard practice.** A measurement of the transmission of each spin through each filter in the main device (P-4). (P-4)

**Strongest reading.** The filters select predominantly spin-up; the purity is unquantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2c,d; paper: p. 2
- **Would settle it:** Two-filter transmission or cross-talk measurement in the main device.
- **Summary:** Spin selectivity is shown, but leakage between spin channels is not measured.

### A-03: Subtraction check

**Check.** In the deposited data the two curves of Fig. S6b correlate at r = 0.94 with an rms difference of about 210 Ω on a signal of 550 Ω rms [C-010]. The grounded-contact curve needs a constant offset of about 3.6 kΩ removed (added as 2 × 1800 Ω in the script); the caption mentions an offset but not its size. This tests the subtraction, not the filter purity (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6b; C-010
- **Summary:** The two routes agree (r = 0.94 in the deposited data) after a constant offset is removed.

### A-04: Second-device check

**Check.** Fig. S2d shows the average of the νF = ±1 curves on the νF = +2 curve. This verifies the average rule used in the subtraction. It says nothing about leakage (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2d
- **Summary:** The average of the two spin-filtered curves overlaps the unfiltered curve.

### A-05: Rd to probability

**Check.** From Eq. (S2) with V_F = (P11+P21)V_B/(2−P12−P22), Rd↑ ≈ (h/e²)P11 and Rd↓ = 2R_F − Rd↑ ≈ (h/e²)P21, and the unpolarized R_F ≈ (h/2e²)(P11+P21), each to first order in the P, which are of order 0.01. The deposited analysis uses h/e² for both spin channels and satisfies R↓ = 2R_F − R↑ exactly [C-010]. The method is that of [13] [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (S2); C-012
- **Summary:** The conversion follows from the stated matrices to first order in P.

### A-06: Index convention

**Check.** Row D of Eq. (S2), the spin-up probe, contains −g1 P12 δV_G, and G feeds the spin-down channel into C. So P12 is spin-down → spin-up, and P1 ≡ P11 + P21 is consistent with the matrix, not with the sentence. Eq. (S4) labels the down-to-up probability P21, following the sentence. The plotted results do not depend on the label.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (S2)
- **Would settle it:** Swap the indices in the sentence and in Eq. (S4).
- **Summary:** The matrix of Eq. (S2) uses P12 for spin-down into spin-up, the reverse of the sentence.

### A-07: Sign of Rd

**Check.** Follows from Eq. (1); standard for a grounded superconducting contact.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** Follows from the Landauer–Büttiker relation.

### A-08: Loss

**Check.** 1 kΩ is 4% of h/e². Absorption by vortex cores is discussed in [11] [C-001] and treated theoretically in [41] [C-002]. That the sink is vortices and not another lossy channel is taken from that work, not tested here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; C-001; C-002
- **Summary:** The small signal implies strong loss; vortex absorption is the established reading.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: A-02, A-05
- Registry changes made in this phase: none
