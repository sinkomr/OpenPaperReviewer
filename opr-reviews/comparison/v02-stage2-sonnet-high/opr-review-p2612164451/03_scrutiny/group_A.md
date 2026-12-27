# Group A: Structure, growth and composition

### A-01: Coherent strain from the reciprocal space map

**Claim (verbatim).** "the film and substrate share an identical in-plane wavevector component (Qx), verifying coherent strain" (Sec. III.A, p. 4; Fig. 1e)

**Internal evidence.** Fig. 1e shows the faint STA (103) peak directly below the STO (103) peak (Qx/2π ≈ 2.56 nm^-1 for both, read ±0.05). The text gives in-plane 3.908 Å against STO 3.905 Å, a 0.08% difference, and out-of-plane 4.046 Å. I recomputed the (103) positions: Qz/2π = 3/4.046 Å = 7.41 nm^-1 for the film and 7.68 nm^-1 for STO, matching the plot. One film only is mapped. The other thicknesses are covered by the constant c in Fig. S4a, an indirect test. The text quotes c = 4.02-4.04 Å for the series and 4.046 Å from the RSM; the difference (≤ 0.026 Å) is small.

**Literature.** Standard for coherent perovskite films. [30] reports films on LSAT that are nearly relaxed (a ≈ 0.402 nm) [C-002], a different mismatch.

**Alternatives.** Partial relaxation with a Qx offset smaller than the peak width; not excluded by one map but unlikely at a 0.08% difference.

**Standard practice.** An RSM on the thickest film would test the series; optional (P-20).

**Strongest reading.** The mapped film is coherently strained to STO; the other films have a constant c.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, p. 4; Fig. S4a
- **Summary:** One RSM shows an in-plane match with STO; thickness series inferred from constant c.

### A-02: Rocking curve compared with the literature

**Check.** FWHM 0.08° is shown in Fig. 1c (Lorentzian fit) and in Fig. 1f for six films (0.078-0.086°, read ±0.003°); the same plot is repeated as Fig. S4c, which the caption of neither flags as a repeat (not a second measurement). The value is narrow for a 2.5%-mismatched film. The comparison with [30] could not be checked: [30] gives FWHM against thickness only in a figure (Fig. 1f of the preprint), which I did not read; its text says the FWHM changes with thickness [C-002], whereas the paper's values do not change from 8.3 to 56.8 nm. "Best values in the literature" is therefore not verified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1c, 1f; C-002
- **Would settle it:** the FWHM values of [30] and of [28] next to these.
- **Summary:** A narrow rocking curve is shown; the comparison with the literature was not verified.

### A-03: Bulk lattice parameter taken from [33]

**Check.** The sentence presents a = 4.007 Å as what "previous structural studies indicate". The source [33] is titled "Theoretical studies of the paramagnetic perovskites MTaO3"; only its record was reached [C-008]. [30] (opened) states that its 0.4007 nm value comes from "Density functional theory calculations" [C-002]. The value is a calculated one, and the paper itself says that experimental reports on single-crystal STA are scarce. [30] measured a = 0.402 and c = 0.406 nm in films, so the calculated value is within about 0.4% of the measured thin-film values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-002; C-008
- **Would settle it:** an experimental lattice parameter, or the wording "calculated".
- **Summary:** The bulk lattice parameter is a computed value, described as structural findings.

### A-04: Epitaxial strain of about −2.5%

**Check.** (3.905 − 4.007)/4.007 = −2.55%, compressive, as stated. It depends on A-03 only through the computed bulk value; with [30]'s film value of 4.02 Å the result would be −2.9%. The expanded out-of-plane 4.046 Å is expected for compression. The cell volume 3.908² × 4.046 = 61.8 Å^3 is 4% smaller than 4.007^3 = 64.3 Å^3, which the paper does not comment on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic correct; strain relative to a computed bulk value.

### A-05: "Critical thickness ∼80 nm as demonstrated in earlier studies [30]"

**Claim (verbatim).** "indicating that the films remain fully strained below the critical thickness for relaxation ∼ 80 nm as demonstrated in earlier studies [30]" (p. 3; Fig. S4a)

**Internal evidence.** c is constant at 4.025-4.04 Å across 8.3-56.8 nm (Fig. S4a), consistent with no large relaxation; a constant c is indirect (RSM for one film only).

**Literature.** [30] was read in full (preprint) [C-002]. It reports SrTaO3 on LSAT (a_s = 3.868 Å), not on STO. Its films, 5.8-74 nm, have a = 0.402 ± 0.002 nm, close to the calculated bulk value, which is not a strained state. It reports degradation of crystallinity above ≈ 25 nm, with a polycrystalline or amorphous surface layer at 74 nm. It gives no critical thickness of 80 nm. The cited statement is not in the source.

**Alternatives.** Relaxation depends on the mismatch (−2.5% here against about −3.5% for the calculated bulk value on LSAT in [30]); a number from LSAT does not transfer.

**Standard practice.** Series of RSMs or a relaxation threshold measured on STO.

**Strongest reading.** In this study c does not change up to 56.8 nm, so no large relaxation is seen; the "∼80 nm as demonstrated" is not supported by [30].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-01
- **Basis:** paper: p. 3, Fig. S4a; C-002
- **Would settle it:** RSMs of the 8.3 and 56.8 nm films.
- **Summary:** Constant c supports no large relaxation; the cited 80 nm is not in [30].

### A-06: Lattice parameter against growth conditions

**Claim (verbatim).** "Furthermore, c monotonically decreases as pO2 increases … reflecting improved crystallinity and stoichiometry at higher deposition temperatures and reduced oxygen pressures." (p. 3; Fig. S4b, S4d)

**Check.** Fig. S4d: c falls from ≈ 4.025 to ≈ 4.012 Å as pO2 rises from 3×10^-5 to 3×10^-3 torr; as stated. The text also says c decreases "as Td decreases from 750 °C to 600 °C [Fig. S4(b)]". Fig. S4b shows the opposite: c ≈ 4.063 Å at 600 °C, 4.046 at 675 °C and 4.025 at 750 °C, i.e. c decreases as Td increases; the caption of S4b agrees with the figure, the main text does not. The inference "improved crystallinity" is not tested: no rocking curve against Td or pO2 is shown, and a smaller c at higher pO2 is the usual oxygen-vacancy trend, not a crystallinity measure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 against Fig. S4b, S4d
- **Would settle it:** rocking curves for the Td and pO2 series.
- **Summary:** The pO2 trend holds; the Td direction in the text contradicts Fig. S4b; crystallinity not tested.

### A-07: Smooth, defect-free films with homogeneous composition

**Check.** AFM (Fig. S5a-c) gives Ra = 0.31, 0.43, 0.54 nm at 600, 675, 750 °C and four thickness values of 0.41-0.69 nm (Fig. S5d), all below 1 nm, as stated (the plot labels Ra, the caption says rms). A few particles are visible. SEM and an elemental map are claimed ("homogeneous elemental distribution", "pinholes") but no SEM image or map is shown in the paper or SI.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. S5
- **Would settle it:** the SEM and EDX data.
- **Summary:** Sub-nanometre roughness is shown; the SEM and elemental claims have no data.

### A-08: XPS survey and "stoichiometric" Sr, Ta, O

**Check.** The survey spectrum (Fig. S6a) shows Sr, Ta and O lines and no other labelled element, which supports the absence of other elements within XPS detection. "Stoichiometric" and "without secondary phases" are not supported by it: no atomic ratio is given, and XPS cannot see a secondary phase in a buried film; XRD (Fig. S3) is the better evidence for phases, none visible. The O 1s fit has a vacancy component, and the Ta4+ fraction implies reduced films (A-09).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. S6
- **Would settle it:** Sr:Ta:O ratios with sensitivity factors.
- **Summary:** Elements identified; stoichiometry not quantified.

### A-09: Ta4+ fraction of about 10.7%

**Check.** Fig. 2c shows a lower-binding-energy shoulder; the fit gives 10.7% Ta4+, with a monotonic fall to ≈ 5.6% at 3×10^-3 torr (Fig. 2d, read ±0.3%). Fit constraints are stated (equal FWHM, 4:3 area ratio). No uncertainty, film thickness or probing depth is given, and air exposure can alter the surface. A fraction near 11% of 1.55×10^22 cm^-3 is 1.7×10^21 cm^-3, close to the Hall density of the 11.4 nm film (≈ 2×10^21 cm^-3, Fig. S9c), a consistency check in the paper's favour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A reasonable deconvolution; no uncertainty given.

### A-10: pO2 governs oxygen stoichiometry and valence

**Check.** Three pressures at one temperature give 5.6, 7.9 and 10.7% Ta4+ in a monotonic order (Fig. 2d); no repeat samples or error bars. XPS probes the top few nanometres of an air-exposed film. For the statement "pO2 effectively governs" the evidence is adequate as a trend, not as a precise law, and the word "demonstrating" is strong for three points (P-20).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A monotonic trend across three pressures.

### A-11: Transport "correlates directly" with XPS

**Claim (verbatim).** "This metallic transport behavior correlates directly with our XPS results" (p. 4; Figs. 2, 3)

**Internal evidence.** Between pO2 = 3×10^-4 and 3×10^-5 torr, Ta4+ changes from ≈ 7.9% to 10.7% (×1.35) while ρ(300 K) falls by ×370 and ρ(2 K) by ×4.7×10^4 (Fig. 3a, read from the log plot, factor ≈ 1.5). The film at 3×10^-3 torr has an XPS spectrum but no resistivity curve. A trend in the same direction is shown; a direct (quantitative) correlation is not. By [28], the 2 K resistivity of STA/STO is set largely by parallel channels in the substrate [C-001], so the film's Ta4+ content cannot be the only variable.

**Strongest reading.** Lower growth pressure gives more Ta4+ and a lower resistivity, in the same direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 2d, 3a; C-001
- **Would settle it:** Ta4+ fraction and resistivity for at least four pressures on the same samples, and a film on an insulating substrate.
- **Summary:** Same-direction trend; the size of the resistivity change is not matched by the Ta4+ change.

### A-12: "Resolve the microscopic link between oxygen vacancy formation and metallic transport"

**Check.** The paper shows an XPS Ta4+ trend (A-09, A-10) and resistivities of two to four films (Fig. 3). No vacancy measurement (O 1s fit is shown for one film only), no spatial resolution and no doping-level calculation is shown. "Resolve the microscopic link" overstates what the data show; the narrower statement stands as in A-10 and A-11.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-11
- **Basis:** paper: p. 2, Figs. 2, 3
- **Summary:** A Ta4+/resistivity trend, no microscopic resolution.

## Group A summary

- Verdicts: 4 Supported, 8 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (strain and quality), A-09/A-10 (carrier doping)
- Registry changes made in this phase: A-10 and A-11 set to headline no (they appear in the conclusions, not in the abstract).
