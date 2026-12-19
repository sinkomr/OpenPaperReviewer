# Group D: Tuning by excitation energy and twist angle

Re-read: p. 7 and Fig. 4 (rendered at 220 dpi); pp. 7–9 and Fig. 5a,b (rendered at 220 dpi).

### D-01: C2,1 intensity at 2.28 eV is ~30 times that at 2.41 eV

**Claim (verbatim).** "For example, in t(2+1)LG-CW (θ = 12.5°), the σ+σ− intensity of the C2,1 phonon at 2.28 eV is about 30 times larger than that at 2.41 eV." (p. 7)

**Internal evidence.** Only in Supplementary Fig. S6 (not supplied). Main-text figures show DoCP, not absolute intensities; whether intensities were normalized for laser power, detector response and the wavelength dependence of the Raman cross-section is not stated.

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; Supplementary Fig. S6 not supplied
- **Would settle it:** Fig. S6 with the normalization procedure.

### D-02: C2,1 DoCP nearly zero at 2.18 eV, 0.70 at 2.33 eV

**Check.** Fig. 4c1 shows a small peak (≈0.15) at 2.18 eV and Fig. 4c3 ≈0.7 at 2.33 eV; Fig. 4d1 gives ≈0.1 and ≈0.7 with small error bars. "Nearly zero" is a fair description of ≈0.1 against ≈0.7. The CCW sample at 2.18 eV also reads ≈ +0.1 (not opposite), which is within "nearly zero".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: t(4+1)LG C-mode behaviour across 2.18–2.41 eV

**Claim (verbatim).** "In t(4+1)LG-CW (θ = 12.5°), the DoCP of the C4,1 and C4,2 phonons reverses sign, whereas that of the C4,3 phonon evolves from nearly zero to nearly unity across 2.18–2.41 eV" (p. 7)

**Internal evidence.** Values read from Fig. 4d4–d6 for the CW sample (circles): C4,1 ≈ +0.2, +0.5, 0.0, −1.0 (sign reverses, yes); C4,2 ≈ +0.5, +0.2, 0.0, −0.35 (reverses, yes); C4,3 ≈ −0.05, −0.8, −0.95, −0.65. For C4,3 the CW DoCP goes from nearly zero to nearly −1, not to "unity", and it falls back to ≈ −0.65 at 2.41 eV. It is the CCW sample whose C4,3 goes to ≈ +0.75.

**Strongest reading.** C4,1 and C4,2 reverse sign; the C4,3 DoCP magnitude rises from ≈0 to ≈0.95 (negative for CW) by 2.33 eV.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4d4–d6
- **Would settle it:** Correct the sign ("to nearly −1") or state that the magnitude is meant.

### D-04: opposite twist senses give nearly opposite DoCP at each excitation energy

**Claim (verbatim).** "Moreover, at each excitation energy, samples with opposite twist senses exhibit nearly opposite DoCP values, as expected from the symmetry relation between the corresponding stacking geometries established above." (p. 7)

**Internal evidence.** In Fig. 4d (values read from the figure), CW and CCW are close to mirror images for C2,1 at 2.28–2.41 eV, for C3,1 at all four energies, and for C4,3 at 2.28–2.41 eV. They are not nearly opposite for C4,1 at 2.33 eV (≈0.0 vs ≈ −0.35), C3,2 at 2.28 eV (≈ −0.35 vs ≈ +0.05), C4,2 at 2.41 eV (≈ −0.35 vs ≈ +0.1), and C2,1 and C4,3 at 2.18 eV (both samples ≈ +0.1 and ≈ −0.05, i.e. near zero with the same sign). The stated error bars (two sites per sample) are a few hundredths, so these differences are larger than the quoted uncertainty (P-20). For the symmetry relation, the CW and CCW sums should be zero; here several are 0.25–0.4 from zero.

**Literature.** None.

**Alternatives.** A twist-angle difference of a few tenths of a degree between the CW and CCW samples would shift their resonance profiles (Fig. 5b1 shows ≈0.1 eV per degree), and so break exact antisymmetry at a given Eex; different substrate doping or strain would do the same. The paper neither measures the angle difference (A-06) nor discusses the deviations.

**Standard practice.** P-18, P-20: compare differences with uncertainties; P-30: verify the twist angle of each sample of a pair.

**Strongest reading.** Opposite twist senses give DoCP of opposite sign or near zero at most energies and modes, and near-exact opposite values in the clearest cases; exact antisymmetry "at each excitation energy" does not hold within the quoted error bars for several points.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d1–d6
- **Would settle it:** An independent measurement of the twist angle of each CW/CCW pair, or DoCP profiles over a finer Eex grid to show that the profiles are mirror images shifted in energy.

### D-05: small Eex changes reshape relative magnitudes and phases of the tensor elements

**Claim (verbatim).** "As a result, even a small change in excitation energy across the resonance range can substantially reshape the coherent Raman response, leading to pronounced changes in the relative magnitudes and phases of the complex Raman tensor elements" (p. 7)

**Internal evidence.** Given Eq. 3 (C-01), any change of DoCP with Eex is a change of Im(ce*)/(|c|²+|e|²), so the observed swings of the DoCP over 0.1–0.2 eV (Fig. 4d, Fig. 5b1) imply changes in the relative magnitudes or phases of c and e. The tight-binding calculation reproduces the main structure (Fig. 5b2). The microscopic derivation (Supplementary Note 4) is not supplied, but the claim follows from the data together with Eq. 3. Third-order perturbation theory as the framework is standard [C-003, C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 3; Fig. 4d; Fig. 5b

### D-06: DoCP at 2.47 eV changes from −0.90 to 0.54 as θ goes from 11.0° to 13.2°

**Check.** Fig. 5a shows C2,1 DoCP spectra at 2.47 eV: θ = 11.0° minimum ≈ −0.88, 12.0° ≈ +0.25, 13.2° ≈ +0.52; Fig. 5b1 at 2.47 eV gives ≈ −0.90 (11.0°) and ≈ +0.54 (13.2°). Consistent with the text. One sample per angle, with the angle values depending on A-06; the observation as stated (three labelled samples) holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: profiles blueshift with twist angle, tracking the vHS

**Claim (verbatim).** "all three samples display a similar DoCP evolution, whereas the entire DoCP profile undergoes a nearly systematic blueshift with increasing twist angle (Fig. 5(b1)). This behavior is consistent with a shift of the underlying vHS resonance range and shows that the DoCP profile directly tracks the twist angle dependent resonant electronic structure." (p. 8)

**Internal evidence.** Fig. 5b1: maxima (arrows) at ≈2.18, ≈2.28 and ≈2.41 eV and minima at ≈2.47, ≈2.60 and ≈2.71 eV for 11.0°, 12.0°, 13.2°: shifts of ≈0.10–0.13 eV between neighbouring angles, the same sign and similar size for maxima and minima, and the overall profile shape (rise, maximum, drop through zero, minimum) repeats. This is a clear systematic shift (recomputed: max 2.18→2.28→2.41, min 2.47→2.60→2.71 eV). In twisted bilayer graphene a smaller rotation angle gives a reduced saddle-point (vHS) energy [C-007], and the vHS energies of twisted stacks depend on twist [C-001], so the direction is as expected. The 12.5° data of Fig. 4d1 (maximum near 2.33 eV) fall between the 12.0° and 13.2° maxima, a consistency check across figures that the paper does not point out. Fig. S7 (t(4+1)LG) is not supplied. Error bars from three sites per sample are small.

**Alternatives.** Twist-angle-dependent C-mode frequency or interlayer coupling: the C2,1 frequency barely changes in Fig. 5a, so it cannot cause a 0.1 eV shift in Eex. Sample-to-sample doping differences: not excluded by the paper; in the reviewer's judgement (not verified against a source) substrate doping is unlikely to move the visible-range resonance by 0.1 eV. The angle values themselves rest on A-06.

**Strongest reading.** As written; "directly tracks" is a fair reading for a shift-with-shape-preserved, given that the angles are as labelled.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b1; Fig. 4d1; C-007; C-001

### D-08: tight-binding DoCP–Eex profiles "agree well" with experiment

**Claim (verbatim).** "the calculated DoCP–Eex profiles, obtained from the tight-binding calculations (see Methods), agree well with the experimental results for t(2+1)LG-CW and t(4+1)LG-CW at θ = 13.2° (Fig. 5(b2) and Fig. S8)" (pp. 8–9)

**Internal evidence.** Fig. 5b2 (values read from the figure): the calculated maximum (≈1.0 at ≈2.37 eV) and minimum (≈ −0.9 at ≈2.71 eV) are close in energy to the measured maximum (0.69 at 2.41 eV) and minimum (−0.90 at 2.71 eV), and the shoulder near 2.5–2.6 eV appears in both. At the edges they disagree: at ≈2.28–2.33 eV the calculation is ≈ −0.6 to 0.2 while experiment is ≈0.05 and 0.2; at ≈2.81 eV the calculation is ≈ +0.3 while experiment is −0.45. The calculated maximum (≈1.0) exceeds the measured (0.69). No goodness-of-fit measure, no list of fitted or adjustable parameters (broadening, energy shift), and no Methods are supplied (P-2, P-35). Fig. S8 (t(4+1)LG) is not supplied.

**Strongest reading.** The calculation reproduces the positions of the main maximum and minimum of the t(2+1)LG profile between ≈2.35 and ≈2.75 eV; outside that range and in magnitude it does not; the t(4+1)LG comparison cannot be judged.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b2; Fig. S8 not supplied
- **Would settle it:** The tight-binding method, parameters and any energy shift or broadening applied, with Fig. S8.

### D-09: nearly full-range DoCP control from −1 to 1

**Claim (verbatim).** "By tuning the excitation energy and twist angle, we achieve nearly full-range control of the degree of circular polarization of interlayer shear phonons, from −1 to 1" (Abstract)

**Internal evidence.** Measured extremes (read from figures): C2,1 in t(2+1)LG-CW, 11.0°: from +0.88 (2.18 eV) to −0.90 (2.47 eV); 13.2°: +0.69 to −0.90 (Fig. 5b1). Across all modes: C4,1 CW ≈ −1.0 at 2.41 eV and C3,1 CW ≈ +0.9 at 2.18 eV (Fig. 4d). So the measured DoCP spans about −1.0 to about +0.9, and a single sample (11.0°) spans −0.90 to +0.88 by excitation energy alone. "Control" here means selecting a sample (twist angle) and a laser line; it is not continuous tuning in one device, but nothing in the claim says otherwise. Values are bounded by ±1 (P-13 complies). Error bars in Fig. 5b1 are a few hundredths.

**Literature.** No benchmark for DoCP of chiral phonons in graphene stacks; none needed.

**Alternatives.** An instrumental helicity asymmetry that varied with wavelength would shift DoCP values; at the extremes a ±0.9 swing within one sample and one optical set-up, with the sign reversal between CW/CCW at fixed energy (Fig. 4c), cannot be produced by such an asymmetry. The 1LG calibration at each wavelength (A-01) would close this completely.

**Standard practice.** P-21: uncertainties shown in the figures; P-36, P-38 partly addressed.

**Strongest reading.** As written: about −0.9 to +0.9 for C2,1 in one sample, about −1.0 to +0.9 across samples and modes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b1; Fig. 4d

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-09 (F-01)
- Registry changes made in this phase: none
