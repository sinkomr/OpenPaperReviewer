# Group E: Cryogenic subthreshold spectroscopy

### E-01: Extraction formula

**Check.** Derived here: V_G - V_FB = psi + q(n_s + n_T)/C_ox gives dV_G/dpsi = 1 + (q/C_ox)(dn_s/dpsi + D_eff). SS = (dV_G/dpsi)(dpsi/dlog I). With the same dpsi/dlog I for measurement and defect-free reference, SS_exp/SS_ref = (C_ox/q + n_s' + D_eff)/(C_ox/q + n_s'), which rearranges to the printed equation. The equation also requires C_ox, n_s' and SS_ref to be right; see E-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The formula follows from the model's charge balance when measured and reference curves share the same current-to-energy map.

### E-02: Mapping onto energy

**Claim (verbatim).** "Combining these effects enables measured subthreshold characteristics to be mapped onto an energy-resolved defect-state spectrum referenced to the MoS2 conduction-band edge." (abstract; p. 10, Fig. 5)

**Internal evidence.** The map I_d to E_F - E_C comes from the model; V_FB, tail width and mobility are not given. Thermal bound: for any DOS, n = integral of D f, and dn/dE_F = integral of D f(1-f)/kT <= n/kT. So with I proportional to n_s (Fig. 4a), each decade of current needs at least kT ln10 = 59.5 meV at 300 K. The 300 K curve of Fig. 5c spans 1e-12 to 1e-7 A (five decades, >= 298 meV); the 300 K spectrum spans -0.382 to -0.150 eV (232 meV). p. 10 says model quantities are evaluated at each experimental current, which implies the whole range. But the spectrum's flat low end lacks the SS upturn seen near 1e-12 A, so the lowest points may be trimmed; from 1e-11 A the requirement is 238 meV, only marginally above the span. This is an indication, not proof. At 7 K the map implies 25-30 meV/dec, a tail width of 11-13 meV.

**Literature.** Monolayer MoS2 tail widths inferred elsewhere are about 100 meV [C-009]; computed room-temperature values are tens of meV [C-007], and temperature dependent.

**Alternatives.** If tail states conduct by hopping with lower mobility, current is not proportional to n_s and E_F positions shift.

**Standard practice.** List calibration parameters, propagate their uncertainty, check the zero against an independent measurement (P-2, P-3, P-4).

**Strongest reading.** Within an assumed model, structure in SS can be assigned a relative energy below the model's E_C; absolute energies are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 5c, 5d
- **Would settle it:** The calibration parameters and the I_d-E_F table used for Fig. 5d.
- **Summary:** A model-dependent mapping is defined, but its calibration is not given or independently checked, and the 300 K axis appears steeper than thermal statistics allow.

### E-03: Integrated defect density

**Claim (verbatim).** "At 7 K, distinct defect features are resolved with an integrated electrically active defect density of approximately 6×1012 cm-2." (abstract; Fig. 5d)

**Internal evidence.** The digitized 7 K spectrum integrates to (6.5 ± 0.5)e12 cm-2, matching the label. The model's balance (Fig. 4a) integrates exactly to ∫D_eff dE = (C_ox/q)(ΔV_G - Δψ) - Δn_s, with C_ox/q = 3.9 ε0/(1.2 nm q) = 1.80e13 cm-2 V-1. Between the matched first and last peaks (1e-12 A at -0.20 eV, 5e-8 A at -0.056 eV) ΔV_G = 0.65 V (Fig. 5b), giving 9.2e12 against a plotted 5.9e12. Over the whole plotted window (Δψ = 0.174 eV, ΔV_G up to 0.77 V if it reaches the noise floor) it gives up to 1.07e13. Δn_s is small (4e10 cm-2 for mobility 10 cm2/Vs; 4e11 for mobility 1). Agreement needs EOT about 2 nm. At 300 K the balance gives 6-9e12, depending on the lowest current used, against 3.6e12.

**Literature.** Not a literature question.

**Alternatives.** A smaller true C_ox (the EOT is stated, not measured: A-03); a reference SS and energy map from different parameters; or effects outside the model. The paper does not allow these to be told apart, so it is not known whether the density or the EOT is wrong.

**Standard practice.** Uncertainty from C_ox, tail width and integration limits (P-3, P-4, P-9). The value also depends on the window and is not a total density.

**Strongest reading.** The plotted spectrum integrates to about 6e12 cm-2; the trapped density is of order 1e13 cm-2, between about 6e12 and 1.1e13, until C_ox is measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 5b, 5d; EOT 1.2 nm (p. 2, Fig. 5b)
- **Would settle it:** C_ox of this device, SS_ref(I_d), E_F(I_d), and the recomputed integral.
- **Summary:** The plot integrates to 6.5e12, but gate charge balance with the stated EOT gives 0.9-1.1e13 cm-2; only the order of magnitude is established.

### E-04: Peak densities

**Check.** Fig. 5d peaks are about 0.35, 0.3, 0.65, 1.2, 1.6 and 1.8 (x1e14). The two highest exceed 1e14 by up to 80 %. The scale of all of them is subject to E-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** Tabulated peak values.
- **Summary:** The plotted peaks reach about 1.8e14, above the stated value.

### E-05: 300 K versus 7 K spectra

**Check.** Seen directly in Fig. 5d. The peaks are features of the extracted quantity; their physical origin is C-07. The 7 K curve also differs from the 300 K curve between peaks (lower by a few times near -0.18 eV), which thermal averaging of one D(E) over a 91 meV window would not fully explain; the paper does not test that consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5d shows a smooth 300 K curve and a 7 K curve with several repeatable peaks.

### E-06: Candidate origins

**Check.** Cited levels: electron polarons about 2 eV below the a-HfO2 conduction band [C-011]; oxygen-vacancy levels 1.22-2.02 eV below it (HfO2 on Si) [C-012]; a sulfur-vacancy-pair state 0.23 eV below MoS2 E_C by DLTS, single vacancies deeper [C-003]. With a HfO2/MoS2 conduction offset of about 2 eV (not stated in the paper, not verified here) the first two can fall near E_C; the DLTS level lies just outside the window. Refs 45 and 46 are one paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-011; C-012
- **Would settle it:** The band offset used and a level alignment diagram with numbers.
- **Summary:** The cited levels are measured from other band edges; no band offset is given to place them in the -0.38 to -0.05 eV window.

### E-07: Origins not assignable

**Check.** A transfer curve gives an energy-dependent response, not an atomic identity. The cited ref. 42 [C-004] in fact does assign species from electrical data plus TCAD, so it is a weak support for the sentence; see the reference file.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Energy and density from transfer curves do not identify a defect; the statement is appropriately cautious.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
