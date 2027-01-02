# 03 Scrutiny, group E: Calculations and Fermi level

### E-01: Hall density rises eightfold, so the chemical potential moves deeper into the valence band

**Check.** The sign and size of the change in nH (B-02) establish that EF moves down. That it moves away from the nodes follows if the nodes lie near the band touching, as in the paper’s and published calculations. How far it moves is judged in E-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hall density rises eightfold, so the chemical potential moves deeper into the valence band.

### E-02: The number rests on one calculated spherical pocket and no independent check

**Claim (verbatim).** "For pristine samples, the Fermi level is situated at −30 meV, while for sample irradiated with maximal dose of 7 C/cm2 Fermi level is located at −130 meV, resulting in a relative shift of 100 meV" (p.12; Abstract)

**Internal evidence.** S3: kF along Γ–X of the calculated bands, n = VF/(4π³) for one sphere. The Γ8 states give two hole bands; how both are counted is not said. No uncertainty.

**Literature.** Hirschberger et al. infer EF = 3.1 meV from thermopower for a GdPtBi sample with nH ≈ 1.8×10¹⁸ cm⁻³, with m* ≈ 1.8 m0, and a much smaller SdH cyclotron mass of 0.23 m0 in field [C-001].

**Alternatives.** With EF ∝ n^(2/3)/m*, scaling the thermopower value gives about 4 meV pristine and 16 meV at 7 C/cm² (shift ≈ 12 meV). A 0.23 m0 mass gives a shift near 100 meV. So the value depends on the mass by about a factor of 8. The authors could reply that the measured 0.23 m0 reproduces their −30 and −130 meV closely (about 31 and 123 meV). That mass was measured in field; the zero-field estimate from the same source is 1.8 m0.

**Standard practice.** Quantum oscillations or thermopower on these crystals (P-17).

**Strongest reading.** EF moves down; 100 meV is a light-band model estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: p.S3, Fig. S3
- **Would settle it:** SdH or thermopower on one pristine and one irradiated piece.
- **Summary:** The number rests on one calculated spherical pocket and no independent check.

### E-03: The DOS curves overlap in Fig. S3a

**Check.** Fig. S3a shows the five curves nearly coincident, within the model used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The DOS curves overlap in Fig. S3a.

### E-04: No node positions or chiralities are shown, and the field direction is not given

**Claim (verbatim).** "six pairs of Weyl nodes exist in the vicinity of Γ point, in accordance with the findings of Ref. [10]. Furthermore, we also found that an increase in magnetic field strength leads to the gaping of Weyl nodes" (p.12)

**Internal evidence.** Fig. 6 shows bands along L–Γ–X–W only. "Six pairs" and their loss with field cannot be checked from it.

**Literature.** Shekhar et al. find six pairs away from high-symmetry lines for moments along [001] [C-002].

**Alternatives.** Nodes away from the plotted lines can move or annihilate in pairs; a single node cannot simply gap.

**Standard practice.** List nodes with energy and chirality for each field.

**Strongest reading.** Published calculations give six pairs for one moment direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-002
- **Would settle it:** Table of nodes against field and direction.
- **Summary:** No node positions or chiralities are shown, and the field direction is not given.

### E-05: The 2.5 T and 5 T curves are the same data, and the peak is at −37 meV

**Claim (verbatim).** "There is a pronounced peak with the maximum close to 50 meV below the Fermi level for 2.5 and 5 T, but as magnetic field increases further the peak blurs and AHC becomes smaller." (p.13, Fig. 7)

**Internal evidence.** In the vector graphics, the curves of Fig. 7a and 7b coincide after a horizontal offset: rms 0.007 pt, 99.7 % of vertex heights identical. Fig. 6 shows a band splitting of about 0.09 eV at 5 T that grows with field, so half that field cannot give the same AHC. The peak is at −37 meV.

**Literature.** None needed.

**Alternatives.** One file plotted twice, or one calculation run with the same Zeeman term.

**Standard practice.** P-5.

**Strongest reading.** Curves exist for one low field, and for 7.5 T and 10 T; the statement is not shown for both 2.5 and 5 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7a,b
- **Would settle it:** Recompute and replot the 2.5 T and 5 T curves.
- **Summary:** The 2.5 T and 5 T curves are the same data, and the peak is at −37 meV.

### E-06: The calculation does not reproduce the observed trend, and the observed magnitudes are artefact-dominated

**Claim (verbatim).** "attributed to the energy-dependent nature of the Berry curvature, which arises from avoided band crossing." (Abstract)

**Internal evidence.** Calculated AHC at E = −30 meV is about 73 (2.5/5 T), 36 (7.5 T), 50 (10 T) Ω⁻¹cm⁻¹; at −130 meV about 40, 50, 53. Reported Δσ instead rises from 77 to 174 on the first irradiation. The reported values are not reliable (D-01), so no quantitative comparison stands. Curve 2.5 T or 5 T is wrong (E-05). The calculation assumes full polarization and does not separate Weyl from avoided-crossing contributions.

**Literature.** Zhu et al. make this kind of attribution for TbPtBi [C-005]; that does not transfer without a matching calculation.

**Alternatives.** Temperature-dependent ρxx; canting angle changing with field; skew scattering that grows with irradiation.

**Standard practice.** A calculation at the experimental moment configuration compared with correctly extracted σA (P-8).

**Strongest reading.** Calculated AHC in this model depends on energy.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7, p.13, Fig. S2; C-005
- **Would settle it:** Correct extraction, then AHC against EF and canting angle.
- **Summary:** The calculation does not reproduce the observed trend, and the observed magnitudes are artefact-dominated.

### E-07: No decomposition of the Berry curvature is shown; the wording is tentative

**Claim (verbatim).** "Hence, the AHE may be mainly dominated by avoided band crossing in GdPtBi, particularly in the case of irradiated samples." (p.13)

**Internal evidence.** No momentum-resolved Berry curvature or node-versus-crossing decomposition.

**Literature.** None.

**Alternatives.** Weyl nodes away from EF can still contribute through the Fermi sea.

**Standard practice.** Berry-curvature maps at each EF.

**Strongest reading.** A possibility the paper raises.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.13
- **Would settle it:** Momentum-resolved Berry curvature.
- **Summary:** No decomposition of the Berry curvature is shown; the wording is tentative.

### E-08: Both are tens of Ω⁻¹cm⁻¹ or above, but the measured side is unreliable

**Claim (verbatim).** "In general, the values of AHC obtained from theoretical calculations are of the same order of magnitude as obtained from Hall effect analysis." (p.13)

**Internal evidence.** Calculated 20–90, reported 70–180, same-ρxx estimate up to about 25 Ω⁻¹cm⁻¹.

**Literature.** None.

**Alternatives.** Order-of-magnitude agreement is weak evidence.

**Standard practice.** P-9.

**Strongest reading.** Calculation and data are within an order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7
- **Would settle it:** As D-01.
- **Summary:** Both are tens of Ω⁻¹cm⁻¹ or above, but the measured side is unreliable.

### E-09: No calculated quantity is matched to the measured fields or magnitudes

**Claim (verbatim).** "The magnitude of AHE and the magnetic field values at which AHE peaks vary in a complex manner with irradiation dose change, consistent with theoretically calculated anomalous Hall conductivity." (Conclusions, pp.13–14)

**Internal evidence.** Fig. 7 gives AHC against energy at four fields with full polarization; it predicts no Bmax. No overlay with the data is made.

**Literature.** None.

**Alternatives.** Any non-monotonic data would look "consistent" with a non-monotonic curve.

**Standard practice.** Calculated and measured σA at each EF (P-9).

**Strongest reading.** Both vary non-monotonically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 7
- **Would settle it:** One plot of measured and calculated σA against EF.
- **Summary:** No calculated quantity is matched to the measured fields or magnitudes.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
