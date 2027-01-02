# Group D: Device A in the long-wave infrared

### D-01: Weyl nodes above Fermi level

**Check.** Xing et al. state that the Weyl points and Fermi arcs lie 50-100 meV above the Fermi energy [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010
- **Summary:** The preprint of Ref. [14] states 50 to 100 meV.

### D-02: Absorption larger for E parallel to b

**Check.** Reviewer transfer-matrix estimate at 130 nm, 11 µm, with εa ≈ −40+200i and εb ≈ 13+27i (read from Fig. S3B; SiO2 index recalled) gives absorption 0.18 (a) and 0.25 (b), ratio 0.71, against about 0.65 in Fig. 3D. The permittivities come from Ref. [12], not these flakes (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D, S3B
- **Summary:** An independent transfer-matrix estimate with permittivities read from Fig. S3 reproduces the sign and approximate ratio.

### D-03: a-polarized light does not reach SiO2

**Check.** Fig. 3C (11 µm) plots |Re E|² for E ∥ a of about 0.1 at depth 0 (the SiO2 side), roughly two thirds of its top-surface value and over a third of the E ∥ b value there. The reviewer estimate gives a bottom-to-top intensity ratio near 0.5 at 11 µm and 0.4 at 9 µm. The weak SiO2 feature for E ∥ a needs another explanation, such as the weaker effect of the substrate on a strongly reflecting film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Would settle it:** Absorption computed with and without the SiO2 resonance for both polarizations.
- **Summary:** The paper's own Fig. 3C shows a substantial E-parallel-a field at the SiO2 interface of the 130 nm flake.

### D-04: Edge current larger for E parallel to b at each wavelength

**Check.** Points read from Fig. 3J at 400 dpi: 0.72, 1.05, 0.80, 0.83, 0.68 (±0.02) at 7.84, 9.17, 10, 11, 12.5 µm. No error bars are given, so 1.05 may be unity within noise; the statement 'At each wavelength Ib > Ia' (SI S4) is still not what is plotted. The main text's general statement (Sec. D) holds at the other four.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3J
- **Would settle it:** Ratios with uncertainties from repeated maps.
- **Summary:** Fig. 3J plots |Ja|/|Jb| = 1.05 at 9.17 µm, so the ordering holds at four of five wavelengths.

### D-05: Calculated gradient larger for E parallel to b

**Check.** With the same geometry and thermal parameters the gradient scales with absorbed power, which is larger for E ∥ b (D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D, 3G
- **Summary:** Follows from the computed absorption with identical heat transport.

### D-06: LWIR response fully explained by PTE

**Claim (verbatim).** "This agreement indicates that the wavelength- and polarization-dependent photocurrent originates from the linear optical anisotropy of TaIrTe4 and is fully explained by the PTE mechanism, with no evidence of anomalous contributions from nonlinear effects such as the BPVE." (Sec. D, p. 9)

**Internal evidence.** Measured against predicted (read from Fig. 3J): 0.72/0.55 at 7.84 µm (+31 %), 1.05/0.70 at 9.17 µm (+50 %), 0.80/0.77 (+4 %), 0.83/0.70 (+19 %), 0.68/0.71 (−4 %). The predicted curve peaks near 9.7 µm; the data are highest at 9.17 µm. The comparison is a ratio of edge current to maximum temperature gradient, not a current simulation, and has no error bars. The ratio tests the absorption anisotropy only.

**Literature.** J. Ma et al. assign a much larger low-power E ∥ a response at 4 µm to shift current; 7-13 µm data do not test that window. At 10.6 µm they report a response linear in power and, under rotating circular polarization, a CPGE component [C-006], which the linear-polarization maps here do not probe.

**Alternatives.** Any mechanism proportional to absorbed power (including a nonlinear one scaling with absorption) would give a similar polarization ratio. Power dependence, which separates them in part, was not measured.

**Standard practice.** P-3, P-12, P-15: ratios need uncertainties; mechanism exclusion needs a discriminating measurement.

**Strongest reading.** Over 7.8-12.5 µm the off-axis-edge polarization ratio roughly follows the absorption anisotropy, consistent with a dominant thermal mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3J
- **Would settle it:** Power dependence and repeated ratios with error bars at all five wavelengths, against a current simulation.
- **Summary:** Five ratios without uncertainties differ from the prediction by up to about 50 %, which allows thermal dominance but not 'fully explained' or exclusion of BPVE.

### D-07: PTE extends to the LWIR

**Claim (verbatim).** "We have shown that the PTE mechanism of photocurrent generation in TaIrTe4 extends to the LWIR spectral range" (Discussion, p. 11)

**Internal evidence.** Device A shows the off-axis-edge current at five wavelengths; device B shows the step-localized pattern at 7.7 and 12 µm. Any absorbed IR light heats the flake, and an anisotropic thermopower then gives these currents.

**Literature.** Lai et al. report a TaIrTe4 response up to 10.6 µm [C-007].

**Alternatives.** Other contributions may coexist (D-06); that does not remove a thermoelectric one.

**Standard practice.** P-8: two devices, several wavelengths.

**Strongest reading.** As written: the mechanism operates in the LWIR. Exclusivity is a separate claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3H, 5J-K, S5
- **Summary:** Edge currents at 7.7-12.5 µm have the sign and locations of the visible thermoelectric pattern on two devices.

### D-08: Contacts have opposite polarization dependence

**Check.** Fig. 4C gives ratios of about 1.24-1.75, all above 1, opposite to the edge. Extraction and uncertainty are not described (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Summary:** Measured I90/I0 exceeds one at all five wavelengths.

### D-09: FDTD agrees with contact trend

**Check.** Neither size nor wavelength shape matches. Multiplying by the flake absorption ratio of Fig. 3D (about 0.55-0.68) would give about 1.4-1.7 and might close much of the gap, but the paper does not do this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Would settle it:** Contact current simulated with the FDTD heat source.
- **Summary:** Only the sense of the anisotropy agrees; predicted 2.4-2.6 falls smoothly while measured 1.2-1.75 dips at 9 µm.

### D-10: Thickness crossover reconciles literature

**Claim (verbatim).** "This thickness-dependent crossover in polarization response further supports the PTE origin of the photocurrent and reconciles the apparently contradictory results across the literature." (Sec. D, pp. 9-10)

**Internal evidence.** Fig. S9 computes 30 nm only. The reviewer estimate confirms absorption ratio a/b of about 1.4 at 60 nm and crossover near 90 nm at 11 µm, so the optics are sound.

**Literature.** Ref. [2], cited for thin flakes, is a TaAs study [C-005]. J. Ma et al. assign the giant low-power E ∥ a excess at 4 µm to shift current, but at higher power name PTE among the dominant mechanisms, with an anisotropy ratio of 1.92, and find the 10.6 µm response linear in power [C-006]. That is compatible with a thermal reading outside the low-power 4 µm regime, which absorption anisotropy in the LWIR does not address. Lai et al. report wavelength-dependent anisotropy up to 10.6 µm [C-007]. Thicknesses in the prior works were not verified.

**Alternatives.** A thickness-independent nonlinear or contact mechanism could also give E ∥ a excess; agreement in the sign of one ratio does not select PTE.

**Standard practice.** P-5, P-8: a thin-flake control on the same set-up would test it.

**Strongest reading.** Thickness-dependent absorption anisotropy can account for the sign of the E ∥ a excess reported near 10 µm for thin flakes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9; C-006; C-007
- **Would settle it:** Measure a flake of 30-60 nm with the same set-up at the same wavelengths.
- **Summary:** The absorption crossover is a plausible model result, but no thin flake was measured, and it does not address the low-power 4 µm response that prior work assigns to shift current.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
