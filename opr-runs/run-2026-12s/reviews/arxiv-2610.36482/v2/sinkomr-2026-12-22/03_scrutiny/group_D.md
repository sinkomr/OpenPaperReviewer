# Group D: Transport

### D-01: no anisotropy

**Claim (verbatim).** "there is no evidenceof granular anisotropy in the magneto transport" (Sec. II.III, p. 21)

**Internal evidence.** Figs. 14-15: onset is the same at 0°, 45°, 90°. At 2 K the residual R at 500-1000 Oe is lower at 90° than at 0° by tens of percent (e.g. about 1.0e-5 against 1.5e-5 Ω at 500 Oe; reading ± 0.2e-5). Field sets differ between angles and θ relative to the current is not defined.

**Literature.** [C-005] reports orientation-independent critical current in a 3D contact array, so approximate isotropy is plausible.

**Alternatives.** Sample-shape demagnetization in a strip should itself give some angle dependence.

**Standard practice.** Compare identical fields, with θ defined against current and faces (P-11).

**Strongest reading.** The overall behaviour is similar at the three angles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 14-15; C-005
- **Would settle it:** R(θ) at fixed T and H.
- **Summary:** Similar, but not the same, at common fields.

### D-02: normal resistance

**Check.** Figs. 14-15 show a normal-state R of about 1.56e-4 Ω at all three angles, consistent with the axis scales.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 14-15
- **Summary:** The plotted saturation matches.

### D-03: resistivity of 1e-24 Ω cm

**Claim (verbatim).** "we found values close to ρCu 20 wt %Nb ≈ 10− 24 Ωcm for the resistivity." (Sec. IV)

**Internal evidence.** No measurement gives this: 1e-24 Ω cm is a textbook upper limit quoted from [36], [40] and inserted into Eq. 19. The conclusion presents it as 'found'. The R = 0 data of Fig. 14 resolve only about 1e-6 Ω. Eq. 20 also evaluates to 5e-23 Ω, not 5e-24, and interchanges length and cross-section.

**Literature.** [36], [40] not opened.

**Alternatives.** Zero within noise is all the data show.

**Standard practice.** Quote an upper bound from the voltage noise and current (P-10, P-15).

**Strongest reading.** Below the noise floor, the resistance is zero.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 19-20; Sec. IV; Fig. 14
- **Would settle it:** Persistent-current decay or a stated voltage-noise bound.
- **Summary:** A literature bound is reported as a measured result.

### D-04: Maxwell mixing limit

**Check.** With ρ_Nb = 0 the paper's Eq. 22 gives ρ_Cu(1 − f)/(1 + 2f) = 0.571 ρ_Cu = 1.21e-9 Ω cm; (1 − 3f) is only the small-f expansion and turns negative for f > 1/3. f is also set to a weight fraction, and ρ_Cu is far below the value implied by the measured R (about 0.8 µΩ cm from 1.56e-4 Ω, A = 0.002 cm², L ≤ 0.4 cm) (P-10).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 21-26
- **Summary:** The simplification is wrong.

### D-05: cubic temperature law

**Check.** The law is offered to explain the gap between a Maxwell estimate and a zero resistance; a superconducting path does not depend on any normal-metal T law, and clean-metal phonon resistivity goes as T⁵ with a T² or constant term at low T (recalled, not checked) (P-5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 23
- **Summary:** The explanation does not address the difference.

### D-06: critical current densities

**Claim (verbatim).** "tofind the value of the critical current density for the two samples … The … values … obtained … were" (Sec. II.III, p. 25 (values: J_c ≈ 406 A/cm² for Cu20wt%Nb at 2 K; ≈ 152.5 A/cm² for Cu10wt%Nb at 4 K))

**Internal evidence.** J_c × w × t: 406 A/cm² × 0.002 cm² = 0.81 A for Cu20 at 2 K, but Fig. 16 reaches the 1e-7 V criterion at zero field near 0.17 A (85 A/cm²). No Cu10 V(I) data are shown for 152.5 A/cm²; Figs. 17-18, cited for it, are labelled Cu20. Table 1 masses divided by volumes give 22 and 26 g/cm³, against about 9 for Cu or Nb, so dimensions or masses are also wrong.

**Literature.** None needed.

**Alternatives.** A different cross-section would rescale J_c: 406 A/cm² is what 0.163 A (Fig. 18, 0 Oe, 4 K) would give over 4e-4 cm², but the paper states no such section, and Table 1, given as the dimensions of the measured strips (Sec. II.I), makes it 0.002 cm².

**Standard practice.** Show I_c, area and criterion for each value (P-9, P-10).

**Strongest reading.** Cu20 carries about 0.17 A at 2 K and zero field before 0.1 µV appears.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.III p. 25; Table 1; Figs. 16-18
- **Would settle it:** Corrected dimensions and the Cu10 V(I) curves.
- **Summary:** The plotted currents and sample size do not give the quoted J_c.

### D-07: extraction of I_c

**Claim (verbatim).** "we make an estimation for the value of the critical current in the Cuxwt%Nbsamples" (Sec. II.III, p. 24-25, Figs. 16-18)

**Internal evidence.** The criterion is stated (1e-7 V). But Figs. 17 and 18 (Cu20, 4 K) disagree: in Fig. 17 the curves for 0-20 Oe take off between about 40 mA (0 Oe) and 30 mA (20 Oe); in Fig. 18 the zero-field crossing is 0.163 A and falls to 0.095 A by 14 Oe. Fig. 17's 66-86 Oe panel has its own zero line and no labelled voltage scale. Fig. 18 labels one axis A and another mA. Fig. 16 (2 K) gives V(I) every 5 Oe up to 200 Oe, but no I_c(H) is compiled from it or from the others.

**Literature.** None needed.

**Alternatives.** Thermal offsets, lead configuration or contact heating; not discussed.

**Standard practice.** Subtract offsets, state ac or dc, show forward and reverse currents (P-17, P-19).

**Strongest reading.** V(I) curves were taken and a voltage criterion chosen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 16-18
- **Would settle it:** The table of I_c(H,T) with offset treatment.
- **Summary:** The V(I) sets conflict and no I_c values are presented.

### D-08: residual field

**Check.** The average of 0.19 and 0.23 Oe is 0.21 Oe, but the calibration data are said to be in supplementary material that is not there (P-8).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 19
- **Would settle it:** The calibration data.
- **Summary:** Calibration data not supplied.

### D-09: unprecedented oscillations

**Claim (verbatim).** "which is unprecedented result for this type of arrangement … superconducting grains dispersed in normal matrix." (Sec. II.III, p. 25)

**Internal evidence.** No I_c(H) oscillation is shown, and no comparison with earlier work is made.

**Literature.** The paper's own ref. [23d] is titled 'quantum interference in a granular superconductor'; its abstract [C-005] reports critical currents of a 3D Josephson contact array in field, and [C-006] states that such systems have quantum interference properties. Neither abstract mentions periodic oscillations.

**Alternatives.** Not applicable.

**Standard practice.** A priority claim needs the earlier array literature discussed (P-13).

**Strongest reading.** None established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 25; C-005; C-006
- **Would settle it:** The data, and a comparison with [23] and with Cu-Nb and network literature.
- **Summary:** Novelty is asserted for a result that is not shown.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
