# Group B: Field-odd lattice response in rocking curves, strain and tilt

### B-01: Field-odd shift of the Bragg peak

**Check.** Fig. 2b shows the rocking curves at ±0.14 MV/cm; the peak positions read from the enlarged inset are ≈ 31.3719°, 31.3724° and 31.3729° (each ± 0.0001°), i.e. a shift of ±5 × 10⁻⁴° (± 0.5 × 10⁻⁴°) against a linewidth parameter of 0.007°. Fig. 2c shows I_Odd with antisymmetric lobes of ≈ ± 0.3 of the peak height and scatter of ≈ ± 0.05 in the wings, a signal-to-scatter of about 6, and the green curve (−2Δφ0 dI/dφ) follows the lobes. Two things are not stated: the delay at which the curves were taken and how "+" and "−" field were obtained (Q-1), and any uncertainty on Δφ0. Neither changes that a field-odd shift is present; both matter for what it is a shift of (see B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A field-odd peak shift of ≈ 5 × 10⁻⁴° is clear in Fig. 2b,c; the measurement protocol is incompletely stated.

### B-02: Linear shift with field

**Check.** The inset of Fig. 2b has three points: −0.14, 0 and +0.14 MV/cm. A line through them tests that the response is odd (the zero-field point lies at the mean of the two), not that it is linear: a cubic term would also pass through three points. The paper's prompt time-domain response (Fig. 3a) includes a term b E² in addition to a E, so the response is not purely linear in the time domain either. Linearity of the field-odd shift would be established by a scan over several field strengths at fixed delay, which the paper does for the optical channel (Fig. 4c,f,i) but not for X-ray diffraction.

**Strongest reading.** The peak shift is odd in the field; linearity is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset, p. 4
- **Would settle it:** the peak position at four or more field amplitudes (for example by attenuating the THz with the wire-grid pair used in related work), at the same delay.
- **Summary:** Three points show an odd response but cannot show linearity; the d33 value needs one field only.

### B-03: Strain of order 10⁻⁵

**Check.** The formula Δc/c = −cot φ Δφ0, with Δφ0 = 5 × 10⁻⁴ degrees = 8.7 × 10⁻⁶ rad and φ = 31.3724°, gives 1.43 × 10⁻⁵ (recomputed), as stated "on the order of ~10⁻⁵". Cross-check: the longitudinal peak displacement is ΔQz = Q cot φ Δφ0 = 5.276 × 1.64 × 8.7 × 10⁻⁶ ≈ 7.5 × 10⁻⁵ Å⁻¹, consistent with the "10⁻⁴" quoted in Supp. Note 1. Caveats: (i) Δφ0 is the shift of a rocking-curve maximum and so also contains any tilt of the lattice about the rotation axis (B-05); (ii) φ0 = 31.3724° with the stated 10 keV corresponds to c = 14.29 Å, whereas the c constant of LiNbO3 is ≈ 13.87 Å (unverified here; C-013) and would put the (0012) peak near 32.4°; using that angle changes cot φ by 4%, immaterial for an "order of magnitude" statement but an unresolved inconsistency (Q-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic reproduces 1.4 × 10⁻⁵ and agrees with the reciprocal-space shift; strain versus tilt is not separated.

### B-04: A transient lattice deformation along the polar axis

**Claim (verbatim).** "We observe a transient lattice deformation along the polar axis" (Abstract; pp. 4–6)

**Internal evidence.** The field-odd longitudinal displacement ΔQz of the (0012) peak (Fig. 2d, and the rocking-curve shift) and the time-resolved ΔI/I0 that follows E_THz(t) (Fig. 3a) show that the c-axis spacing at the probed depth changes with the THz field. The paper itself states that the response "comprises both lattice strain and lattice reorientation", with a field-even part of the same size (Supp. Note 2).

**Literature.** Field-induced c-axis strain in ferroelectric crystals under THz drive has been observed by time-resolved X-ray scattering in a thin-film system (C-002); nothing contradicts a prompt c-axis response here.

**Alternatives.** A rocking-curve shift could also come from a tilt; the reciprocal-space map shows both a Qz and a transverse response, so a pure-strain reading is not guaranteed, but the longitudinal (Qz) separation is present in Fig. 2d.

**Standard practice.** Several fields, delays and a control are normal (P-6, P-23); only one field amplitude and an unspecified delay are shown. These matter for B-05, not for the qualitative observation.

**Strongest reading.** A field-odd c-axis deformation of order 10⁻⁵ at 0.14 MV/cm (free-space amplitude) occurs together with a lattice tilt and a field-even response.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d; Fig. 3a; Supp. Note 1
- **Summary:** A field-odd c-axis lattice response is evident in the rocking curves and maps, accompanied by tilt and a field-even part.

### B-05: Effective converse piezoelectric coefficient of approximately 1 pm/V

**Claim (verbatim).** "yielding an effective converse piezoelectric coefficient of approximately 1 pm/V" (Abstract; p. 4)

**Internal evidence.** Arithmetic: 1.43 × 10⁻⁵ divided by 0.14 MV/cm = 1.4 × 10⁷ V/m is 1.02 pm/V (recomputed; it agrees). Three things decide what this number is:
1. *Which field.* E_THz is the free-space waveform measured by EO sampling at the sample position (Methods p. 14; Fig. 1b caption). The THz is p-polarized and incident at 58.6° from the c axis (normal) on a z-cut crystal (Supp. Note 5), so the free-space field has a normal (c-axis) component 0.85 E_THz, but the normal component of D is continuous, so inside a crystal with ε33 ≈ 30 (the paper's own value, Supp. Note 9) the c-axis field is about ε33 times smaller. Solving the interface for a lossless uniaxial slab, the field along c inside is |Ez|/E_THz = 0.042–0.046 (assumptions: ε33 = 28.6–30 from Table S1 and Supp. Note 9; in-plane ε between 28.6 and 43, a range not given in the paper; plane wave; no absorption). The strain per unit internal c-axis field is then 1.0 pm/V ÷ 0.044 ≈ 23 pm/V (range 22–24), above both static values quoted in the paper (6 and 16 pm/V). The sign of the paper's comparison flips under this correction. The sensitivity is dominated by ε33 (1/ε33) and not by the in-plane constant. The in-plane internal component (≈ 0.23–0.27 of E_THz by the same calculation) is not treated by the paper and could also contribute to Δc/c through other tensor elements; 23 pm/V is the figure per internal c-axis field on the paper's own assumption that Δc/c = d33 E with the c-axis field alone, so the point is that 1 pm/V is not comparable with a static d33, not that 23 pm/V is the coefficient.
2. *Strain versus tilt.* Δφ0 is a rocking-curve peak shift, which equals the Bragg-angle change plus any lattice tilt about the rotation axis. The paper's own tilt estimate (0.0016°) is three times Δφ0 (0.0005°) and the Qx–Qy map is diagonal, so an in-plane (Qx) tilt component that would add directly to Δφ0 exists but is not quantified (Fig. 2f; Supp. Note 1).
3. *No uncertainty, one field, one unspecified delay* (Q-1, Q-3).

**Literature.** The static values 6 and 16 pm/V [37], [38] are not opened (C-006, C-007); the paper's own pair differs by a factor of 2.7.

**Alternatives.** The response need not be quasi-static piezoelectricity at all (the paper later assigns half of it to a coherent 1.7 THz component, C-07); an "effective d33" has no frequency-defined meaning in that case.

**Standard practice.** A piezoelectric coefficient is quoted with the field inside the sample, with an uncertainty, from a field scan (P-3, P-22, P-23).

**Strongest reading.** A c-axis strain of 1.4 × 10⁻⁵ is observed at a free-space THz amplitude of 0.14 MV/cm, a ratio of 1 pm/V to the incident amplitude. That the material's effective piezoelectric coefficient is 1 pm/V, or smaller than static, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 (d33 = Δc/c ÷ E_THz); Fig. 1b; Supp. Note 5 (58.6°); Supp. Note 9 (ε33 = 30); Fig. 2e,f
- **Would settle it:** the internal c-axis field from the interface equations (or a measured reference of known d33 in the same geometry) together with the longitudinal (Qz) displacement alone, at several fields with an uncertainty.
- **Summary:** The 1 pm/V figure is referenced to the free-space field, about 22 times larger than the c-axis field inside; with the internal field it would be ≈ 23 pm/V.

### B-06: "Smaller than the reported static values"

**Claim (verbatim).** "This value is smaller than the reported static values of approximately 6 pm/V [37] and 16 pm/V [38], but the observed linear field dependence is consistent with a converse piezoelectric response." (p. 4)

**Internal evidence.** The comparison inherits B-05: with the internal c-axis field the effective coefficient would be ≈ 23 pm/V, not smaller than 6 or 16 pm/V (calculation under the stated assumptions). The second half ("linear field dependence") rests on three points (B-02).

**Literature.** The two cited sources could not be opened (C-006, C-007: metadata only); the review uses only the values as the paper gives them.

**Alternatives.** Clamped versus free coefficients, and the THz regime itself, could also make a lower value physical, but the paper does not discuss this.

**Strongest reading.** At the free-space field amplitude, the strain ratio (1.0 pm/V) is numerically lower than the static d33 values (6 and 16 pm/V), which is all that holds as written; that this implies a reduced piezoelectric response of the material is not established, because the two quantities refer to different fields. The linear-field-dependence half rests on three points (B-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p. 4; Fig. 1b; Supp. Note 5; Supp. Note 9
- **Would settle it:** the same as for B-05.
- **Summary:** The "smaller than static" comparison compares a free-space-field ratio with coefficients defined for the field in the crystal.

### B-07: Transverse lattice tilt of about 0.0016°

**Claim (verbatim).** "reveal an accompanying lattice tilt of approximately 0.0016° (Supplementary Note 1)" (p. 6)

**Internal evidence.** Fig. 2e shows a field-odd pair of lobes along Qy. The paper takes the separation of the lobes (read from the enlarged panel: 3.5 × 10⁻⁴ Å⁻¹ ± 0.5 × 10⁻⁴; the paper says 3 × 10⁻⁴) as the displacement between the + and − peaks. For a small shift δ of a peak of width W, the odd difference I(+) − I(−) ≈ −2δ dI/dQ has lobes separated by about 0.85 × the peak FWHM whatever δ is, with δ setting only the amplitude. The same panel type, Fig. 2d, has lobes about 1 × 10⁻³ Å⁻¹ apart along Qz (± 0.2 × 10⁻³) and a Bragg peak ≈ 2 × 10⁻³ wide, while the longitudinal displacement is given as "on the order of 10⁻⁴" from the rocking curve. So lobe separation ≈ 10 × the displacement along Qz, and the transverse "displacement" derived from lobe separation has no reason to be a displacement. The transverse signal exists (the lobes are asymmetric); its size is not established.

**Alternatives.** Piezoelectric shear (d15-type terms of the 3m point group) in an in-plane field would tilt planes and is not compared with the observation; this comparison was not made here either.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e; Supp. Note 1
- **Would settle it:** peak position along Qy from fits of I(+E) and I(−E) separately, with uncertainties.
- **Summary:** A transverse field-odd response is present; its quoted 0.0016° comes from a lobe separation, not a fitted displacement.

### B-08: Field-even response

**Check.** Supp. Fig. S1a shows I_Even with scatter of ≈ ± 0.2 and an isolated point near −0.45; the "orange" curve (peak intensity 1 → 1.08, width 0.007° → 0.006°) is a two-parameter hand-fit that follows the broad lobes; the second-derivative curve for a pure shift is small (blue). So an even response of the same order as the odd one is plausible, but the data do not distinguish an intensity-and-width change from other even terms, and the field-even part is also sensitive to how ± were obtained (Q-1).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Supp. Fig. S1a; Supp. Note 2
- **Would settle it:** fits of I(0), I(+E), I(−E) for peak height, width and position with uncertainties.
- **Summary:** An even response of odd-comparable size is visible; its description as narrowing and intensity gain rests on a hand-tuned curve through scattered data.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05 (E-04, F-01), B-04 (F-02)
- Registry changes made in this phase: none
