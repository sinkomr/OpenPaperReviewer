# Group E: First-principles calculations

### E-01: PBE gap against the PL-derived gap

**Check.** Calculated gap 0.623 eV (Fig. 5, Table I) against 1.27 eV from the PL (Eg(6 K) = 1.2722 eV, Fig. 3): the ratio is 0.49. PBE underestimates gaps of insulators, often by a large fraction (general knowledge; no source opened in this run), so a factor of two is not out of range for a d^0 nitride halide. No hybrid or GW calculation and no independent measurement of the gap is given to test the attribution; the experimental number is itself the PL-derived value discussed in B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** PBE gap is 0.62 eV against 1.27 eV; a PBE underestimate of this size is plausible but not tested.

### E-02: Band structure agrees with an earlier study

**Check.** The statement compares with ref. [31] (Yin, Ylvisaker, Pickett; record matches, C-008 metadata only; its content was not read in this run). Fig. 5 shows the weak Γ-Z dispersion of a layered electronic structure, consistent with what is described for α-structure layered nitrides, as far as can be told without opening [31]. This is a routine comparison; the verdict rests on the paper's own figure and the recorded citation, not on a source that was read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Fig. 5 shows the expected layered dispersion; ref. [31] was not opened.

### E-03: Stable phonons, converged low-energy modes

**Check.** Fig. 6(a), (b) and Fig. 7(a) show all branches at or above zero energy; the three acoustic branches start at 0 at Γ and the low-energy ones along Γ-Z are weakly dispersive up to ≈ 2 meV. The q-mesh is 8×8×3 and the statement that the low-energy modes were checked for convergence is not accompanied by a test. Whether a van der Waals correction was used for the relaxation and for the interlayer force constants is not stated (P-30): interlayer modes near 1 meV are the most sensitive to it. The conclusion that there are no imaginary frequencies is what the figures show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No imaginary branches are visible in Fig. 6 and 7(a); convergence tests and vdW treatment are not shown.

### E-04: E1 lies near the Cl-dominated DOS band

**Claim (verbatim).** "The higher effective phonon energy E1 = 8.9 meV obtained from the two-oscillator Bose–Einstein model lies near a band of phonon modes with a double-peak structure in the DOS" (Sec. III D, p. 6)

**Internal evidence.** Fig. 6(c): the largest DOS feature is a sharp double peak with maxima at ≈ 9.7 and ≈ 11 meV (read ± 0.5 meV) and the arrow at the minimum between them, 10.6 meV (the caption says the arrow marks the minimum). So Table I's "ab initio E1 = 10.6 meV" is the energy of the minimum between two peaks, not of a peak. The fitted E1 = 8.93 meV lies 0.8 meV below the lower peak, 1.7 meV (16 %) below the arrow. "Near a band" is a fair description of that distance. It is also true that the allowed range of E1 (≈ 4-12 meV, D-02) takes in the whole band, so the proximity is permitted by the fit and not required by it. Larger DOS peaks exist at ≈ 23-24 meV (Ti/Cl, Fig. 6c); the paper does not discuss them, which is relevant to F-03.

**Strongest reading.** The fitted E1 is 1-2 meV below a prominent Cl-dominated double peak at ≈ 10-11 meV in the calculated DOS.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** E1 = 8.9 meV is 1-2 meV below the Cl double peak at 10-11 meV in Fig. 6(c).

### E-05: E2 is close to the DOS peak at 1.2 meV

**Claim (verbatim).** "The lower effective phonon energy E2 = 1.2 meV obtained from the same model is close to the DOS peak at 1.2 meV indicated by the arrow in Fig. 7(b)" (Sec. III D, p. 6)

**Internal evidence.** Fig. 7(b): the total DOS has a spike at ≈ 1.2-1.3 meV of height ≈ 0.0058 states/meV, standing on a continuum of ≈ 0.0042-0.0045 states/meV at 1.5-2.5 meV that rises on to > 0.008 by 6 meV. The spike is ≈ 30 % above the neighbouring continuum and is ≈ 1/270 of the height of the 10-11 meV Cl peak (≈ 1.6 states/meV, Fig. 6c); the text's "pronounced peak" describes it generously. The numerical agreement, 1.24 meV in both rows of Table I, is exact. With E2 undetermined from near 0 to ≈ 6 meV (D-02, D-05) the agreement does not discriminate. The statement itself, a comparison of two numbers, is correct.

**Strongest reading.** The fitted E2 equals the energy of a small van Hove-type spike on a rising continuum of low-energy states (0-6 meV); the fit does not select this energy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** E2 = 1.24 meV equals the energy of a small DOS spike in Fig. 7(b); the fit does not select it.

### E-06: The double peak is Cl-dominated

**Check.** Fig. 6(c): at 10-11 meV the Cl curve (blue) coincides with the total (black), and Ti (green) and N (red) are small there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Atom-projected DOS in Fig. 6(c) puts the 10-11 meV peak on Cl.

### E-07: No other prominent DOS features in the range

**Check.** In Fig. 6(c) and 7(b) the DOS between 0 and ≈ 11 meV has the 1.2 meV spike, a rising continuum and the 10-11 meV double peak; next features appear at ≈ 14-15 meV and the large one at ≈ 23-24 meV, outside the range stated. The claim is limited to the energy range "encompassing the two phonon groups", which is as read here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Between 0 and 11 meV the DOS holds only the spike, the continuum and the Cl band.

## Group E summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05, E-06 (F-02, F-03, F-04)
- Registry changes made in this phase: none
