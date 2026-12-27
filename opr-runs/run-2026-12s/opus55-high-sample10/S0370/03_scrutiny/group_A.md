# Group A: Sample, structure and composition

Passages re-read: pp. 2–4 (Methods, Sec. III A), Fig. 1 (cropped at 300 dpi), SI pp. 16–18.

### A-01: single phase from Rietveld fit

**Check.** Fig. 1(a) shows every observed reflection indexed by the F-43m tick marks, and the difference curve is flat apart from small residuals at the strong peaks. No agreement factors or impurity detection limit are given (P-3), so the claim rests on visual agreement. That is the usual standard for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All visible reflections are indexed and the difference curve is flat; no R-factors are given.

### A-02: structure type and lattice parameter

**Check.** The (220) peak sits at 2θ ≈ 43.4° (read from Fig. 1a, ±0.1°). With Cu-Kα this gives d = 2.083 Å and a = 5.89 ± 0.01 Å, in agreement with 5.898(5) Å. Calculation. The text and Table I round this to 5.89 Å, which is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The lattice parameter recomputed from the (220) position agrees with 5.898(5) Å.

### A-03: (111) absent, (200) present

**Check.** The upper inset of Fig. 1(a) spans 2θ = 25–32°, which includes the (111) position (≈ 26.1°): there is no peak there. The (200) peak at ≈ 30.3° stands about 2.5 times above the noise band. The noise band is itself about ±15–20% of the (200) peak height, which sets the detection limit for a weak (111) (relevant to A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The inset shows (200) but no (111) above a noise level of roughly 20% of the (200) height.

### A-04: XRD reveals B2 disorder with Fe–Ru and Mn–Ge intermixing

**Claim (verbatim).** "X-ray diffraction reveals B2-type antisite disorder, where Fe–Ru and Mn–Ge intermix." (Abstract; Sec. III A, p. 4)

**Internal evidence.** The inference rests on A-03 and on Eqs. (2)–(3): (111) vanishes when both the real part (fFe − fRu) and the imaginary part (fGe − fMn) are suppressed, while (200) survives. A rough estimate with f ≈ Z (calculation; it ignores the angle dependence of f and anomalous dispersion, so it holds to a factor of about 2), including multiplicity and the Lorentz-polarization factor, gives I111/I200 as follows:
- ordered cell: ≈ 4.0;
- Fe–Ru fully mixed only: ≈ 0.5;
- Mn–Ge fully mixed only: ≈ 3.5;
- both mixed: 0;
- Fe–Mn fully mixed only: ≈ 4.9.
So the missing (111) mainly requires Fe–Ru (4a/4b) mixing. Mn–Ge mixing alone changes (111) by only about 13%. With Fe–Ru fully mixed, a residual (111) of about half the (200) height would sit near the noise of the inset (A-03), so the data cannot confirm Mn–Ge mixing. Fe–Mn exchange, which the SI's DFT cells use, is invisible to Cu-Kα XRD. No occupancies or order parameters were refined (P-19), and the paper states that "the exact disorder fraction cannot be determined solely from conventional XRD measurements" (p. 4).

**Literature.** In FeRuMnGa [12], the same XRD signature ((111) absent, (200) present) was first refined as B2. Neutron diffraction then rejected B2: "B2-type of structural disorder model obtained from the Rietveld refinement of XRD data fails to explain the ND diffraction data" [C-001]. Bainsla & Suresh [5] state that for a same-period Z element the structure is very difficult to determine by diffraction, and recommend synchrotron, Mössbauer or EXAFS [C-006].

**Alternatives.** Fe–Ru mixing with Mn–Ge order; mixing that also involves Fe/Mn on 4c/4a (invisible); the non-B2 multi-site disorder found in the Ga analogue. Nothing in the paper separates these.

**Standard practice.** Refined occupancies or order parameters S, α from I200/I220 and I111/I220, plus one contrast-sensitive probe (neutron, anomalous XRD or Mössbauer) (P-10, P-19). Both are missing, and both are needed for the specific "Fe–Ru and Mn–Ge" assignment.

**Strongest reading.** XRD shows substantial Fe–Ru (4a/4b) site mixing with a surviving (200) reflection, consistent with, but not specific to, B2-type disorder; Mn–Ge mixing and its degree are not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a) inset, Eqs. (2)–(3), p. 4; C-001; C-006
- **Would settle it:** Neutron or anomalous (resonant) powder diffraction with refined site occupancies.
- **Summary:** Missing (111) shows Fe–Ru mixing; Mn–Ge mixing is not resolved by Cu-Kα XRD, and the same signature was non-B2 in FeRuMnGa.

### A-05: 50% B2 simulation matches; substantial disorder

**Claim (verbatim).** "for 50% B2 disorder, the (111) peak nearly disappears while the (200) reflection remains visible, closely matching the experimental PXRD pattern. This suggests that FeRuMnGe possesses a substantial degree of B2-type disorder involving Fe–Ru and Mn–Ge site intermixing." (p. 4)

**Internal evidence.** Fig. 1(a), lower inset: the 25% simulation shows (111) comparable to (200), and the 50% simulation shows none. Only two levels were simulated, and the experimental inset has a detection limit of roughly 20% of (200) (A-03). The match therefore bounds the disorder from below, somewhere between 25% and the 50% maximum; it does not pick 50%. The paper says so itself on the same page.

**Literature.** As for A-04 [C-001, C-006].

**Alternatives.** Any combination dominated by Fe–Ru mixing (A-04).

**Standard practice.** A fit of I111/I200 against the disorder fraction, with the noise floor, would give a bound (P-16, P-19).

**Strongest reading.** Fe–Ru mixing is well above 25% (in the paper's simulation scale); "substantial" is supported, the attribution to Mn–Ge mixing is not, and 50% is an upper value, not a measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a) lower inset, p. 4
- **Would settle it:** Simulated I111/I200 for a range of disorder fractions compared with the measured noise floor.
- **Summary:** Two simulated levels bound Fe–Ru mixing from below; the paper itself says the fraction is undetermined.

### A-06: near-stoichiometric composition

**Check.** Fig. 1(d) gives Mn 29.5 ± 6.0, Fe 22.0 ± 3.6, Ge 23.9 ± 3.8, Ru 24.6 ± 4.0 at.%. Recomputing at.% from the listed wt.% reproduces these values (Mn 29.5, Fe 22.0, Ge 23.8, Ru 24.6; calculation). All four lie within their stated errors of 25%. The central values are Mn-rich and Fe-poor (Mn1.18Fe0.88). EDX errors of this size cannot exclude an off-stoichiometry that would place Mn on Fe sites; that alternative bears on the interpretation claims, not on this one (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All elements are within their large stated EDX errors of 25 at.%; central values are Mn-rich.

### A-07: Y-I ground state and lattice parameter

**Check.** SI Table S1 lists total energies −127.428 (Y-I), −126.287 (Y-III) and −123.041 eV (Y-II), so Y-I is lowest by 1.14 eV per cell. The relaxed a = 5.88 Å (Table S2) is within 0.3% of experiment. The paper does not say whether the energies refer to the same cell and magnetic state, but a gap of this size is unlikely to reverse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table S1 puts Y-I lowest by 1.14 eV, and the relaxed a agrees with experiment within 0.3%.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-05
- Registry changes made in this phase: none
