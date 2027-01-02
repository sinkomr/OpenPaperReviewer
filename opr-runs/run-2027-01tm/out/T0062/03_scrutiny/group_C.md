# Phase 3: Group C, Transport and anomalous Hall data

### C-01: Metallic behaviour

**Claim (verbatim).** "Magneto-transport measurements demonstrate metallic behavior" (Abstract p. 1)

**Internal evidence.** The stack's rho_xx rises from about 142.4 to 151.4 uOhm cm. The 5 nm Pt buffer stays in the milled Hall bar as far as the text says, and is not discussed.

**Literature.** The same group's paper on Fe3Sn states that this buffer can shunt and corrects the transverse data by a factor of up to 1.19 [C-007]. Pt films near 5 nm have about 25 uOhm cm (annealed, on TiN) [C-004].

**Alternatives.** Pt alone is metallic. With an assumed 50 nm thickness, the stack sheet resistance is 30 Ohm/sq and 5 nm Pt at 25-100 uOhm cm is 50-200 Ohm/sq, i.e. 15-60% of the current.

**Standard practice.** Measure a bare Pt control or model the parallel layers (P-10).

**Strongest reading.** The film-plus-buffer stack is metallic. The authors could reply that shunting is modest on this buffer. Their own Fe3Sn films, which are more conductive than this stack at low temperature (72 against 142 uOhm cm), still needed a correction of up to 19% [C-007], and no correction or estimate is given here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 2-3, Fig. 3(b); C-004; C-007
- **Would settle it:** rho(T) of a bare Pt(5 nm)/Al2O3 control.
- **Summary:** Metallicity and resistivity are of a stack with a conducting Pt layer.

### C-02: Resistivity comparable to other kagome metals

**Claim (verbatim).** "is comparable to other transition-metal based kagome materials, such as Fe3 Sn2 [18] and Fe3 Sn [10]" (Results p. 3)

**Internal evidence.** About 150 uOhm cm (printed as "uOhm", a unit slip).

**Literature.** Fe3Sn films give about 144 uOhm cm at 300 K [C-007]; Fe3Sn2 crystals are within a factor of about 2-3 [C-008, read from its sigma_xx curve].

**Alternatives.** None needed.

**Standard practice.** None.

**Strongest reading.** Same order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Summary:** Comparable in order of magnitude.

### C-03: Residual resistivity ratio

**Claim (verbatim).** "The small residual resistivity ratio RRR = ρ300K /ρ2K = 1.08" (Results p. 3)

**Internal evidence.** Read from the enlarged Fig. 3(b): rho(300 K) = 151.4 +/- 0.2, rho(2 K) = 142.4 +/- 0.2 uOhm cm, ratio 1.063 +/- 0.002. A ratio of 1.08 would need rho(2 K) near 140.2, below the plotted curve.

**Literature.** None.

**Alternatives.** The plotted curve may be from another device.

**Standard practice.** Quote from the plotted data.

**Strongest reading.** RRR about 1.06.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** State the two resistivities and the device.
- **Summary:** The figure gives 1.06.

### C-04: Disorder-dominated scattering

**Claim (verbatim).** "suggests that a temperatureindependent scattering mechanism dominates the electron transport" (Results p. 3)

**Internal evidence.** A 6% rise over 300 K means the stack's scattering is mostly temperature independent; grain boundaries are offered only as a suspicion.

**Literature.** [33] (RuO2 films) was not opened.

**Alternatives.** Pt/film parallel conduction also shapes rho(T).

**Standard practice.** None required for a hedged statement.

**Strongest reading.** Static disorder dominates the stack resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Thickness series with grain size from STEM.
- **Summary:** Holds for the stack; the film alone is not isolated.

### C-05: Field-symmetric offset is AMR

**Claim (verbatim).** "This characteristic dependence of ρST R (ϕE ) on the direction of the bias current is consistent with the presence of AMR [34]" (Results p. 4, Fig. 3(c),(d))

**Internal evidence.** Fig. 3(c) shows the offsets are constant in field, including far above the 0.4 T saturation where M points along the field, out of plane. AMR/planar-Hall terms from in-plane magnetization scale with m_x m_y (reviewer's derivation from the standard form rho_xy proportional to m_x m_y), which vanishes when M is along z. The transport field direction is not stated; this takes it to be out of plane, as a Hall measurement with a saturating AHE implies. A field-independent offset over -2.5 to 2.5 T therefore does not come from a magnetization that the field rotates, and the argument that it breaks C3z does not follow. The caption of Fig. 3(a) says the magnetization is "fixed along Mx". That would need an in-plane moment unaffected by 2.5 T out of plane, but the in-plane loop of Fig. 2(f) is soft (coercivity about 0.2 kOe) and no separate hard magnetic phase is shown.

**Literature.** In Fe3Sn the same group reads a similar pi-periodic term as AMR, with its own symmetry analysis [C-007]; [34] not opened [C-012].

**Alternatives.** Non-magnetic causes: contact or arm misalignment of the circular Hall bar (rho_xx pick-up of about 2%), substrate-step or strain anisotropy. None is tested.

**Standard practice.** Same measurement with field rotated in plane and on a non-magnetic control (P-3).

**Strongest reading.** A pi-periodic, field-independent transverse offset of about 2% of rho_xx exists.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c),(d)
- **Would settle it:** Rotate a saturating in-plane field, and measure a non-magnetic control device of the same geometry.
- **Summary:** An offset that survives out-of-plane saturation is not in-plane-magnetization AMR.

### C-06: OHE subtraction

**Claim (verbatim).** "we fit the high-field (B > 1 T) linear region" (Results p. 4)

**Internal evidence.** The standard separation rho_xy,AS = R0 B + rho_AHE above saturation (0.4 T) is sound.

**Literature.** Standard practice.

**Alternatives.** None.

**Standard practice.** Show R0(T).

**Strongest reading.** The anomalous part is separable by this fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3(e)
- **Summary:** Standard and applied above saturation.

### C-07: Carrier density

**Claim (verbatim).** "reveals p-type dominated carrier transport at room temperature with a carrier density n = 5.01 × 1022 cm−3" (Results p. 4; abstract)

**Internal evidence.** The Hall analysis is in the supplement, which was not available, so the number cannot be checked. n = 5.01e22 cm^-3 means R0 = 1/(ne) = 1.25e-10 m^3/C, a slope of 0.0125 uOhm cm/T, about 1% of rho_AHE over 1-2.5 T, so the fit is delicate; no uncertainty is given.

**Literature.** Pt is a metal in parallel with its own Hall response [C-004 for its conductivity].

**Alternatives.** Two-layer and multiband conduction both break n = 1/(e R0) for the film.

**Standard practice.** Two-layer correction and a fit over the full 7 T range (P-10).

**Strongest reading.** A small positive high-field Hall slope of the stack, if the supplement shows it. The main text mentions no correction for the Pt layer, but whether the supplement makes one cannot be known.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2, 4
- **Would settle it:** R0 from data to 7 T with the Pt layer corrected using a control.
- **Summary:** The Hall analysis is not available, and a stack value with a Pt layer need not be the film's.

### C-08: rho_AHE nearly temperature independent

**Claim (verbatim).** "saturation value of ρAHE ≈ 2µΩcm is nearly temperature-independent" (Results p. 4, Fig. 3(e), 4(d))

**Internal evidence.** The inset gives 1.981 (lowest T) to 1.940 uOhm cm (300 K), a 2% change. The text cites Fig. 3(d) where 3(e) is meant. These are resistivities of the stack; the film's own rho_AHE differs by the unknown current split.

**Literature.** For Fe3Sn on the same buffer the group corrects transverse resistivities for the shunt (factor up to 1.19, nearly temperature independent) [C-007].

**Alternatives.** Temperature-dependent Pt shunting can offset changes in the film.

**Standard practice.** Correct for the buffer (P-10).

**Strongest reading.** The stack rho_AHE is constant to 2%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(e); C-007
- **Would settle it:** Buffer-corrected rho_AHE(T).
- **Summary:** Constant for the stack, not shown for the film.

### C-09: sigma_AHE about 90, temperature independent

**Claim (verbatim).** "a temperature-independent anomalous Hall conductivity of σAHE ≈ 90 Ω−1 · cm−1 , extending from 2 K up to room temperature" (Abstract p. 1)

**Internal evidence.** Recomputed with sigma = rho_AHE/rho_xx^2: 1.981/142.4^2 gives 98 at 2 K and 1.940/151.4^2 gives 85 Ohm^-1 cm^-1 at 300 K (+/-0.5 from reading), a 13% fall. The parallel Pt layer does not bias this much: sheet Hall conductances add, so t_tot sigma_meas = t_f sigma_f if Pt has no AHE, giving sigma_f = sigma_meas when the 50 nm film thickness was used (reviewer's derivation; 10% higher if 55 nm was used). No uncertainty or thickness error is given.

**Literature.** No outside source needed.

**Alternatives.** Proximity-induced AHE in Pt is neglected (speculation that it is small).

**Standard practice.** Uncertainty and sample count (P-2, P-7).

**Strongest reading.** The stack's sigma_AHE is about 85-98 Ohm^-1 cm^-1 between 2 and 300 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-01
- **Basis:** paper: Fig. 3(b),(e)
- **Would settle it:** sigma(T) table with uncertainties and buffer correction.
- **Summary:** The magnitude holds; it falls 13% with T and is not yet tied to Co3Sn.

### C-10: Second device reproduces

**Claim (verbatim).** "Measurements on another device that reproduce this observation are presented in the supplementary materials" (Results p. 4)

**Internal evidence.** The supplement was not provided and arXiv has no ancillary files.

**Literature.** None.

**Alternatives.** A second device from the same film is not an independent growth.

**Standard practice.** Replicate growths.

**Strongest reading.** Nothing can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supply the supplement; say whether the device is from another growth.
- **Summary:** Evidence not available.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-08, C-09
- Registry changes made in this phase: none
