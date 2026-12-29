# Phase 3: Group C, Decomposition and derived quantities

### C-01: Photoselection by aligned absorption and axial emission gives partial 

**Check.** For axial dipoles and absorption by pump-aligned tubes the emission is partially polarized, consistent with the axial selection in ref. 11 [C-001]. It assumes no excitation transfer between tubes before emission.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Photoselection by aligned absorption and axial emission gives partial polarization, if orientation memory survives.

### C-02: An extra cos²β emission distribution halves the anisotropy of an axial

**Claim (verbatim).** "The spectral density of the interband radiation emitted by the film IIB(ω) depends on both the frequency and the angle between the direction of the CNT and the laser electric field" (S.2, Eqs. S.7–S.8, p. 6)

**Internal evidence.** Eqs. S.7–S.8 average the emitted polarization over an angle β to the tube with weight cos²β and then project on the polarizer with a second cos². The integrals are correct and give parallel:perpendicular = 5:3, so that (S.14) reads fraction = 4B/(2A+B). For a dipole along the tube axis the projection is applied once: <cos²α cos²(α−φ)> = 1/4 + cos2φ/8, that is 3:1, and the fraction is 2B/(2A+B), exactly half. The paper gives no reason for the β distribution.

**Literature.** Ref. 11 computes transitions polarized along the tube axis [C-001].

**Alternatives.** A smaller anisotropy than 3:1 could arise from orientation memory loss, but that would need to be stated and measured; it is not what β is defined as.

**Standard practice.** The assumed angular distribution should be justified and its effect on the result shown (P-5).

**Strongest reading.** Under the stated β weighting the algebra holds; the weighting is unsupported for an axial dipole.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S.2; C-001
- **Would settle it:** A justified angular emission model, or both results quoted.
- **Summary:** An extra cos²β emission distribution halves the anisotropy of an axial dipole and so doubles the inferred interband fraction.

### C-03: This holds only because thermal emission is assumed isotropic and no o

**Claim (verbatim).** "We see that the only polarization-sensitive term results from the interband transitions." (S.2, after Eq. S.11, p. 7)

**Internal evidence.** Eq. S.11 contains two channels by construction: isotropic thermal and interband. The statement is a property of the model, not a finding about the film.

**Literature.** Plasmon-type intraband response along finite tubes is strongly polarized and dominates the THz conductivity peak of CNT films [C-006]; ref. 11 itself notes that view [C-001].

**Alternatives.** Tubes aligned with the pump absorb more and can be hotter than others, emitting polarized thermal radiation; hot-carrier intraband emission along the tube; calibration error (B-04). None is tested.

**Standard practice.** Each alternative needs a measurement that separates it (P-4, P-13): pump-probe delay, power dependence, or a control film without narrow-gap tubes.

**Strongest reading.** Interband emission would contribute a polarized term; it is not shown to be the only one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: S.2; C-006
- **Would settle it:** The same measurement on a semiconducting-enriched or armchair/metallic-free control film.
- **Summary:** This holds only because thermal emission is assumed isotropic and no other polarized channel is included.

### C-04: The plotted interband part exceeds the total near 1.6–2.3 THz and is n

**Claim (verbatim).** "interband contribution signal spectrum compared to that of the optically stimulated emission" (Fig. 2b and caption, p. 3)

**Internal evidence.** Point by point, IB/total in Fig. 2b is 1.25 at the first bin, 1.06 at the second and 1.13 near 2.25 THz: a part larger than the whole, which needs negative thermal emission. Applying Eq. S.14 to Fig. 2a (least squares A + B cos²φ per bin) reproduces the shape (correlation 0.98) but lies lower by about 0.13: summed below 6 THz 34 % against 46 % plotted, whole band 28 % against 41 %. The frequency axis of Fig. 2b (1.56–7.44 THz, step 0.12) also differs from that of Fig. 2a (1.625–7.75 THz, step 0.125) for the same 50 points; the deposited grid is 1.60–7.63 THz.

**Literature.** No source needed.

**Alternatives.** An unstated estimator (for example B taken from the maximum minus minimum, which is biased upward by noise) could explain the offset.

**Standard practice.** Uncertainty band and stated fit procedure are absent (P-2, P-5).

**Strongest reading.** An anisotropy-derived curve with large, unquantified error; its values above 1 show the decomposition fails at low frequency.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b, S.2
- **Would settle it:** Release of the analysis script with A, B and their errors per bin.
- **Summary:** The plotted interband part exceeds the total near 1.6–2.3 THz and is not what Eq. S.14 gives from Fig. 2a.

### C-05: The fraction rests on a residual anisotropy smaller than the calibration mismatch

**Claim (verbatim).** "significant fraction of the emission in the former case occurs due to interband transitions in quasimetallic carbon nanotubes stimulated by optical excitation of charge carriers." (Abstract, p. 1)

**Internal evidence.** The unpolarized pumped spectrum matches the 80 °C spectrum in shape and size: computed from [C-007], the ratio is 0.97 overall and 0.93, 0.99, 0.98, 0.98 in four successive bands. The overall size was matched by the choice of temperature; the shape was not. The paper assigns 30–100 % of the low-frequency signal and about 10–30 % of the high-frequency signal to a second mechanism with a different spectrum, yet the total still looks like a warm body. The fraction depends on B-04, C-02 and C-04, each of which fails.

**Literature.** No source reports this emission; ref. 11 proposes it as a scheme [C-001].

**Alternatives.** Purely thermal emission with a calibration residual; photothermal anisotropy; intraband or plasmonic hot-carrier emission [C-006]. Order of magnitude (reviewer estimate, not a basis): the Fig. 2c interband power needs about 5×10⁻³ photons per absorbed pump photon into π sr, while the free-space radiative rate of a band-edge dipole (velocity ≈ v_F, 4 THz) is about 3×10⁶ s⁻¹; matching this needs non-radiative lifetimes of nanoseconds, long compared with the picosecond thermalization of ref. 11.

**Standard practice.** A tier-3 claim needs a signature that thermal emission cannot give: a gap-related spectral feature, a fast time response, or dependence on tube type (P-6, P-13).

**Strongest reading.** The pumped film emits much like the same film heated to 80 °C; an additional interband part is not demonstrated and not excluded.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-05, B-06
- **Basis:** paper: Figs. 1b, 1c, 2b, S.2; C-007
- **Would settle it:** A control film without quasimetallic tubes, measured identically, together with pump-rotation.
- **Summary:** The fraction rests on a residual anisotropy smaller than the calibration mismatch, a model that doubles it, and a decomposition that gives an unphysical low-frequency result.

### C-06: Above 6 THz the anisotropy is mostly below twice its fit error

**Claim (verbatim).** "This contribution is observed for frequencies up to 7 THz" (Abstract, p. 1)

**Internal evidence.** In the fit to Fig. 2a, B is below twice its standard error in most bins above 6 THz and about zero above 7.3 THz. The body and conclusions say "about 6 THz" / "below approximately 6 THz" (pp. 2–3); abstract and introduction say 7 THz. No noise floor is shown.

**Literature.** None needed.

**Alternatives.** Noise and calibration residual.

**Standard practice.** A frequency limit needs an uncertainty or noise floor (P-2, P-10).

**Strongest reading.** A non-zero residual anisotropy is plotted up to about 7 THz; it is not shown to be interband emission or significant at the top end.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Error bars on B(ω) from repeated scans.
- **Summary:** Above 6 THz the anisotropy is mostly below twice its fit error; the text elsewhere says about 6 THz.

### C-07: The absorption spectrum said to be in the SI is not there

**Check.** Sec. 3 says transmission and reflection were measured up to 15 THz and shown in the SI. S.1–S.3 contain no such data. The only 30 % in the SI is the 800 nm absorption inferred from 70 % transparency (after Eq. S.6). The THz value scales Fig. 2c and η linearly.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, SI
- **Would settle it:** The measured THz absorptivity spectrum.
- **Summary:** The absorption spectrum said to be in the SI is not there.

### C-08: Fig. 2c is a calculated blackbody difference scaled by signal ratios, 

**Claim (verbatim).** "The spectrum of the interband contribution intensity is shown in the figure 2c where it is compared to overall emission spectrum" (Sec. 3, p. 3)

**Internal evidence.** The total curve equals 0.3 × π(2 mm)² × π sr × [B(353 K) − B(298 K)] × (pumped/heated signal ratio): median ratio of digitized curve to this expression 1.06, correlation 0.98. Band integrals are 26.5 µW (digitized) and 26.9 µW (calculated). Thus g corresponds to emission from one face into the whole hemisphere (π sr projected), not to what a collimating mirror collects, and the absolute scale is not measured.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Calculated quantities should be labelled as such, with g stated (P-2). Sec. 3 (Eqs. 2–3 and the text after them, p. 3) does say that Fig. 2c is obtained by calibrating against the heated film with Planck's law and 30 % absorptivity; what is missing is g and A(ν). The effect on the efficiency is rated under C-09, and the interband split under C-04 and C-05.

**Strongest reading.** Fig. 2c is an estimate of the power radiated into a hemisphere under assumed absorptivity and temperature, split using the disputed fraction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Eqs. 2–3; C-007
- **Would settle it:** State g and A(ν); or calibrate the detector with a blackbody of known area.
- **Summary:** Fig. 2c is a calculated blackbody difference scaled by signal ratios, not a measured power spectrum, and its geometry is not stated.

### C-09: Integrating Fig. 2c gives about 8 µW of 0.5 W, that is 1.7×10⁻⁵, about

**Claim (verbatim).** "we get a rough estimation of the interband emission efficiency of ~10-6" (Sec. 3, p. 3; Conclusions)

**Internal evidence.** Integrating the digitized interband curve of Fig. 2c from 1.53 to 7.46 THz gives 8.3 µW (reading uncertainty about ±15 %). Hence η = 8.3×10⁻⁶ W / 0.5 W = 1.7×10⁻⁵. A check by eye: about 1.4 aW/Hz × 6×10¹² Hz = 8×10⁻⁶ W. A smaller collection solid angle could give 10⁻⁶, but Fig. 2c carries the hemispherical scale (C-08). Not treated as a headline claim: neither title nor abstract relies on it.

**Literature.** None needed.

**Alternatives.** An unstated collection factor of about 1/17.

**Standard practice.** State the solid angle and show the arithmetic (P-9).

**Strongest reading.** Under the paper's own Fig. 2c the figure would be about 2×10⁻⁵, conditional on the disputed fraction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Eq. 1
- **Would settle it:** The collection factor used.
- **Summary:** Integrating Fig. 2c gives about 8 µW of 0.5 W, that is 1.7×10⁻⁵, about 17 times the quoted value.

### C-10: True only for the measured band into a hemisphere

**Check.** Fig. 2c integrates to 26.5 µW, or 1.8×10⁻⁴ of 150 mW. S.3 gives 9.6 mW (6 %) of net thermal radiation over all frequencies and both faces. The narrower statement, about 10⁻⁴ in 1.6–7.5 THz, holds; as written it conflicts with S.3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, S.3
- **Would settle it:** State the band and solid angle.
- **Summary:** True only for the measured band into a hemisphere; S.3 gives 6 % for all thermal radiation.

### C-11: (1/3)×(15 meV/1.5 eV) = 0.33 %

**Check.** Arithmetic is correct given one photon of 15 meV per absorbed pump photon and one third of tubes metallic-type. Armchair tubes are gapless, so the eligible fraction is smaller, which keeps the bound.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** (1/3)×(15 meV/1.5 eV) = 0.33 %.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-09
- Registry changes made in this phase: none
