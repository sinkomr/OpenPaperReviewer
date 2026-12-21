# Group D: Transport measurements

### D-01: Micro-Hall sensor used to calibrate the applied field

**Check.** The method is stated and two readings of the residual field are given: 0.19 and 0.23 Oe, mean 0.21 Oe (p. 20). The calibration data themselves are "elsewhere or at the supplementary material", and none were supplied. The sensor resolution, the field history before the reading, and the calibration of the sensor are not stated. The residual-field correction is described in the transport section; the magnetization and ac-susceptibility runs of Figs 1-6 (H = 1 to 5 Oe) are made on other platforms (MPMS, PPMS) and no calibration for them is described, although at 1-5 Oe a residual field of a few tenths of an Oe is a sizeable fraction (P-3, P-5, P-9). The sensor is also said (p. 24) to be "connected in series" with the sample, which would put the sample current through it; that is not a normal arrangement and is not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 20, p. 24
- **Would settle it:** the calibration data, with the sensor resolution, and the residual field of the platform used for Figs 1-6.
- **Summary:** The step is described and two numbers are given; the data are not supplied and nothing shows it was applied to the low-field magnetic runs.

### D-02: No evidence of granular anisotropy in magnetotransport

**Check.** Figs 14-15 show R(T,H) at θ = 0, 45° and 90°, each in a different figure with a different set of fields and a different excitation control (Fig. 14: ac mode "without strict control" of the excitation field and frequency; Fig. 15: controlled). The shapes are said to be the same for all orientations (p. 20). The comparison is therefore not like for like and no overlay of the same field at the three angles is given. In a thin strip (0.01 cm thick, 0.2 cm wide) the demagnetising factor changes strongly with θ, so identical curves would themselves need explaining. The claim is also said to be "confirmed by the structural analysis" by SEM, which is not shown. The statement is an absence of evidence from a non-controlled comparison (P-6, P-19).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 14-15, p. 20-21
- **Would settle it:** R(T) at one field and one excitation, at three angles, on one overlaid plot.
- **Summary:** The curves look alike at the three angles, but the field sets and excitation differ between figures, so no like-for-like comparison is shown.

### D-03: J_c from Figs 17-18 for the two samples

**Check.** The values J_c = 406 A/cm² (2 K, Cu20wt%Nb) and 152.5 A/cm² (4 K, Cu10wt%Nb) are given with a 1e-7 V criterion. Three problems. (1) Figs 16-18 are all labelled Cu20wt%Nb, so no I-V data for Cu10wt%Nb are shown. (2) With the Table 1 cross-section of 0.2 cm × 0.01 cm = 2e-3 cm², 406 A/cm² corresponds to 0.81 A, which is above the largest current in the figures (0.18 A at 2 K); the plotted I_c of about 0.16 A at 4 K gives 78 to 90 A/cm², not 152.5. Using a cross-section of 0.1 cm × 0.01 cm would give 156 A/cm², near 152.5, but the paper does not say so. (3) Figs 17 and 18 both show Cu20wt%Nb at 4 K, yet Fig. 17 has I_c of about 35 to 40 mA, independent of field from 1.9 to 20 Oe, and Fig. 18 has I_c falling from about 0.16 to 0.10 A over 0 to 16 Oe: a factor of 4 apart for the same sample and conditions. Which one holds is not stated (P-3, P-17, P-29).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs 16-18, Table 1, p. 24 (read from rendered figures, recomputed)
- **Would settle it:** the I-V curves for both samples with the voltage criterion and the cross-section used.
- **Summary:** The stated J_c values do not follow from the plotted currents and the stated cross-section, and Figs 17-18 disagree by a factor of 4.

### D-04: Low-temperature resistivity is cubic by Debye theory, not linear by Maxwell

**Check.** Asserted with citations to [43] and [41], which I did not open. Maxwell's treatise formula (the model of [41]) concerns the effective resistivity of a mixture at one temperature, not the temperature dependence. In my own knowledge the low-temperature electron-phonon resistivity of a normal metal follows a T⁵ law (Bloch-Grüneisen) and the Debye T³ law is for the lattice specific heat. This is recall, not checked in this run, so I do not base a stronger verdict on it. The sentence is used to explain the gap between 1e-24 and 8.48e-10 Ω cm, which is a gap between an assumed bound and a mixture formula (D-05), not a temperature law (P-14, P-17).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 23, Eqs 21-26
- **Would settle it:** the cited page of [43], and R(T) of the Cu matrix measured separately.
- **Summary:** The temperature law is asserted without support, and the comparison it is used for mixes a temperature dependence with a mixing rule.

### D-05: Resistivity near 1e-24 Ω cm

**Check.** The value is not a measurement: it is taken from the literature bounds ([36], [40]) and inserted into Eq. 20 (p. 21), so the claim "we found values close to ... for the resistivity" misdescribes it. Eq. 20 is also wrong as printed: with L = 0.2 cm and A = 0.01 × 0.4 cm² it gives 5e-23 Ω, not 5e-24 Ω; with the sample dimensions stated just before (l × w × t = 0.40 × 0.20 × 0.01 cm, current along l), R = 1e-24 × 0.40/0.002 = 2e-22 Ω. A resistance of that size is far below what a four-point measurement can resolve. The measured normal-state R = 1.56e-4 Ω gives about 7.8e-7 Ω cm for the same geometry, against about 2e-9 Ω cm for Cu (P-3, P-17).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 21, Eq. 20 (recomputed); paper: Conclusion p. 33
- **Would settle it:** a measured upper bound on the zero-resistance state (voltage resolution and current).
- **Summary:** The 1e-24 Ω cm is an assumed literature bound, not a finding, and Eq. 20 does not reproduce from its own inputs.

### D-06: Normal-state resistance of 1.56e-4 Ω

**Check.** Read from the y-axis of Fig. 14b (1.551 to 1.563 × 10⁻⁴ Ω) for H = 0 and θ = 0. The text says the values are "normalized", which does not agree with a quantity in ohms; the plateau is a plain read-off and the number stands as a reading of the figure. It is not used for a claim of consequence except the resistivity comparison in D-05 (P-3, P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A value that matches the plotted plateau; the word "normalized" in the text is unclear but does not change the number.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03 (E-02)
- Registry changes made in this phase: none
