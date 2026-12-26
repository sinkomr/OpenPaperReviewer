# Phase 3: Group C

### C-01: Stretch energies

**Check.** Table I: 3041 and 2226 cm⁻¹ × 0.12398 meV cm = 377.0 and 276.0 meV. EELS values 363 and 269 meV differ by 14 and 7 meV, inside the ±20 meV of the Fig. 4 caption. Figs. S3–4 were not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 4
- **Summary:** Consistent within the stated width, using Table I.

### C-02: Dashed lines called centroids

**Claim (verbatim).** "…the dashed vertical lines superimposed on the background-subtracted spectra (C, D) represent the fitted peak centroids" (Fig. 4 caption)

**Internal evidence.** Each panel has two dashed lines, near 348 and 378 meV in (c) and 250 and 288 meV in (d). Neither sits at the peak; they bracket it, as centroid ± about one width would (363 ± 15 and 269 ± 19 meV).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Relabel the lines.
- **Summary:** The lines bracket the peaks; they do not mark centroids.

### C-03: Fitted signal decays 1.7× more slowly

**Claim (verbatim).** "…the fitted C–D peak (Fig. 4D) decayed to 1/e of its initial intensity 1.7 ± 0.3× more slowly than C–H" (p. 3)

**Internal evidence.** The fitted curves of Fig. 4e cross 1/e near 4.2×10⁴ and 7.1×10⁴ e⁻/Å² (6.3/3.8 = 1.66). Points scatter as their bars suggest. Normalizing to the fitted amplitude (about 0.8) instead of the first point changes the ratio little.

**Standard practice.** The background model on the zero-loss tail is not stated; the C–D Gaussian runs past the lower window edge (P-6). One area each is implied (P-9).

**Strongest reading.** The fitted signal from the deuterated area decayed more slowly than that from the protiated area, by about 1.7 with a stated 0.3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Summary:** Describes the fitted data; what it means physically is judged in C-05.

### C-04: EELS fluence against crater epicentre

**Claim (verbatim).** "…a relatively harsh fluence of 3.1 × 103 e−Å−2 pixel−1, similar to the pinpoint overexposure delivered at the epicenter of the impact crater." (p. 3)

**Internal evidence.** 1 pA × 200 ms = 1.25×10⁶ electrons. 3.1×10³ e⁻/Å² corresponds to 400 Å² per electron bunch, i.e. the 2 nm step cell. The data record gives a 1.5 Å probe on a 10×10 grid with 2 nm step [C-001]: inside the probe (π × 0.75² = 1.8 Å²) each dwell delivers about 7×10⁵ e⁻/Å², about 230 times more. The paper states neither probe size nor step.

**Alternatives.** Secondary electrons and beam broadening spread the dose by some nm, so the cell average may describe the dose field roughly; the paper does not argue this.

**Strongest reading.** The step-averaged fluence per pass is 3.1×10³ e⁻/Å².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State probe size and step, and how fluence and dose are averaged.
- **Summary:** The value is a step-cell average of a much more concentrated probe.

### C-05: Protection beyond the diffraction dose regime

**Claim (verbatim).** "…extending the radioprotective effect of perdeuteration beyond the dose regime sampled by diffraction." (p. 3)

**Internal evidence.** Fig. 4e: C–H and C–D fitted signals fall to 1/e at 3.8 and 6.3 ×10⁵ MGy, some 10³ times the diffraction values. Doses are averages over the scan cells (C-04). One area of each compound is shown, no thickness is given, and 1.7 ± 0.3 is about two stated errors from 1.

**Alternatives.** Vibrational excitation is long-range: signal is detected with the probe 100 nm from a specimen [C-003], and γħv/E is a few hundred nm here, against a 20 × 20 nm patch [C-001]. Fig. 4e limits how much this matters: the C–H signal falls to about 0.1 and C–D to about 0.2, so a constant contribution from undamaged surroundings can be at most about that. Unequal floors could still shift the 1/e ratio by some tens of per cent. Knock-on of H is also not negligible at these fluences (E-04), and mass loss is unexamined (P-13).

**Standard practice.** For a result this far beyond usual doses: several areas, measured thickness, and off-axis or broad-illumination collection.

**Strongest reading.** In one area of each compound the fitted C–D signal outlasted the C–H signal at fluences far beyond diffraction. How reproducible the factor is, and what dose the surviving bonds absorbed, are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-001; C-003
- **Would settle it:** Several areas per isotopologue with measured thickness, and a repeat with off-axis collection or a large uniformly illuminated area.
- **Summary:** Shown for one area each, with unstated thickness and cell-averaged dose; delocalized signal is limited by the small residuals but not examined.

### C-06: Signal loss implies H and D lost

**Check.** Plausible chemistry, but no hydrogen loss, mass loss or product is measured; loss of the sp² band could also come from conversion to other C–H environments or removal of material. The wording is hedged ("some fraction").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Thickness and C K-edge or mass-spectrometric monitoring during exposure.
- **Summary:** Bond alteration is likely; irreversible H/D loss is not measured.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
