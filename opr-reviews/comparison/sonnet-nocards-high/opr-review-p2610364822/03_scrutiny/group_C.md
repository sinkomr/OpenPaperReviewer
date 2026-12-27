# Group C: Transport, resistivity and field calibration

### C-01: No granular anisotropy in transport

**Check.** Figs. 14-15 show curves of the same shape, the same onset (8.2 K) and the same normal-state R (about 1.56e-4 ohm) at 0, 45 and 90 degrees for fields up to 1 T. Only three angles are measured and the sample is a strip cut from a quenched pellet, so the null result is limited to these orientations; the statement is worded as absence of evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Resistivity of 1e-24 ohm cm 'found'

**Claim (verbatim).** "we found values close to ρCu 20 wt %Nb ≈ 10− 24 Ωcm for the resistivity" (Sec. IV Conclusion, p. 34; Sec. II.III, p. 21)

**Internal evidence.** Sec. II.III introduces 1e-24 ohm cm as the value 'close to' what superconductors have 'for example, information on these values'; it is a literature figure (an upper bound from persistent-current decay), not a result of these measurements. The measured quantity is R about 1.56e-4 ohm in the normal state, falling to zero within the noise of the ac resistance measurement (Figs. 14-15); the sensitivity limit is not stated and cannot approach 1e-24 ohm cm for a strip of this size.

**Literature.** Refs. [36] and [40] were not opened (C-015); the number is not attributed to a measurement of this paper.

**Alternatives.** Not applicable.

**Standard practice.** Report the voltage resolution and the resistivity upper limit it implies (P-3, P-11).

**Strongest reading.** Within the instrument resolution (not stated) the strip has no measurable resistance below its transition.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.III p. 21 (value taken from refs. [36], [40]); C-015
- **Would settle it:** State the resolution of the resistance measurement and the resistivity bound it implies.

### C-03: Eq. 20 resistance of the strip

**Claim (verbatim).** "1×10− 24 Ωcm × 0.20 cm … ≈ 5 ×10− 24 Ω" (Sec. II.III, p. 21, Eq. 20)

**Internal evidence.** With the printed inputs, 1e-24 x 0.20 / (0.01 x 0.40) = 5e-23 ohm, not 5e-24 ohm. Also the geometry is swapped: for a strip of l x w x t = 0.40 x 0.20 x 0.01 cm with current along l, L = 0.40 cm and A = 0.20 x 0.01 cm², which gives 2e-22 ohm.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** Recompute derived numbers (P-16).

**Strongest reading.** The expected resistance for rho = 1e-24 ohm cm is about 2e-22 ohm; nothing in the paper depends on it.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 20 (recomputation)
- **Would settle it:** Correct the arithmetic and the geometry.

### C-04: Maxwell mixing estimate rho_Cu(1 - 3f)

**Claim (verbatim).** "Now considering that at temperatures T ≈ T c , ρ Nb =0, the equation 24 is simplified to" (Sec. II.III, p. 22, Eqs. 21-26)

**Internal evidence.** Setting k1 = 0 in the paper's own Eq. 21 gives rho_alloy = rho_Cu (1 - f)/(1 + 2f), which equals rho_Cu (1 - 3f) only to first order in f. For f = 0.2 the first is 0.571 rho_Cu, the second 0.4 rho_Cu, so Eq. 26 (8.48e-10 ohm cm) would be 1.21e-9 ohm cm. In Eq. 21 f must be the volume fraction of the inclusions (about 0.2 here); the paper writes 'fraction of Nb by weight'. The result is then compared with the 1e-24 ohm cm of C-02, which refers to a different regime (below Tc), and no conclusion is drawn.

**Literature.** Ref. [41] (Maxwell, 1873) was not opened; the algebra follows from the paper's Eq. 21.

**Alternatives.** Not applicable.

**Standard practice.** State the validity limit of a mixing rule and compare it with measured normal-state resistivity (P-16).

**Strongest reading.** Eq. 21 with rho_Nb = 0 gives 0.57 rho_Cu for f = 0.2.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 21 (algebra)
- **Would settle it:** Redo the algebra from Eq. 21, or drop the section.

### C-05: Cubic T dependence of the resistivity of Cu

**Claim (verbatim).** "in normal metals such as Cu and other metals, the dependence of the resistance (resistivity) with temperature, for temperature values considered low, is cubic as suggested by Debbye's theory [43]" (Sec. II.III, p. 22)

**Internal evidence.** The statement is offered to explain why the Maxwell value (8.48e-10 ohm cm, normal state) differs from 1e-24 ohm cm (superconducting state); the two numbers refer to different states of the Nb, and a temperature law for Cu would not bridge fifteen orders of magnitude. The paper's own Fig. 14b shows R constant at about 1.56e-4 ohm between 8 and 10 K, that is, no cubic temperature dependence in the normal state.

**Literature.** Ref. [43] (Kittel) was not opened; no source is shown to state a cubic law for the resistivity of Cu.

**Alternatives.** At low temperature the resistivity of a dirty metal is dominated by the residual term, as Fig. 14b shows.

**Standard practice.** Explanations tested against the paper's own data (P-12).

**Strongest reading.** The explanation is not tested and Fig. 14b shows a flat normal-state resistance.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 14b (R flat from 8 to 10 K)
- **Would settle it:** Drop the argument, or show R(T) of Cu in the same strip above Tc.

### C-06: Critical current densities

**Claim (verbatim).** "( H ) ≈ 406 A / cm at T =2 K" (Sec. II.III, p. 24; Figs. 16-18)

**Internal evidence.** The text gives Jc(Cu20wt%Nb, 2 K) = 406 A/cm² and Jc(Cu10wt%Nb, 4 K) = 152.5 A/cm². Fig. 16 (2 K) crosses the 1e-7 V line at about 0.17-0.18 A for the lowest fields, which for the cross-section 0.20 x 0.01 cm² of Table 1 is about 85-90 A/cm²; 406 A/cm² would need about 0.81 A, beyond the largest current in the figure (about 0.19 A). At 4 K Fig. 18 (right) gives Ic of about 0.16 A (78 A/cm²), in line with Ic(0) = 156 mA, while Fig. 17 for the same label gives an onset near 0.04 A. No I-V curve of the Cu10wt%Nb sample is shown. The criterion is a bare 1e-7 V with no tap spacing, and the noise in Fig. 18 is about 3e-8 V, a third of the criterion.

**Literature.** C-003 (full text) states that Ic is conventionally defined by a threshold electric-field criterion, not a bare voltage.

**Alternatives.** A different cross-section from Table 1 (see A-09) would rescale Jc.

**Standard practice.** Ic by an electric-field criterion with tap spacing and cross-section stated (P-22).

**Strongest reading.** Jc is of order 10^2 A/cm² at 2-4 K (about 85 A/cm² at 2 K from Fig. 16 with the Table 1 cross-section).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-09
- **Basis:** paper: Fig. 16 axis and Table 1 cross-section; Figs. 17 vs 18; C-003
- **Would settle it:** Ic and the cross-section for each sample with an electric-field criterion and the voltage-tap spacing.

### C-07: Hall-sensor calibration of the applied field

**Claim (verbatim).** "A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample." (Abstract; Sec. II.III, pp. 19-20, 24)

**Internal evidence.** The only numbers are two residual-field readings of the PPMS magnet (0.19 and 0.23 Oe, mean 0.21 Oe, which is arithmetically right), subtracted from the nominal zero. The sensor type, sensitivity, offset, linearity, resolution, driving current (it is wired in series with the sample, which carries up to hundreds of mA), position relative to the strip and the field history before calibration are not given; the calibration data are not supplied. No Hall data are shown, and the magnetometer (MPMS) used for M(H) has no such calibration. Establishing a 24 Oe period needs a field axis known to about 1 Oe.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** Instrument calibration with reference, resolution and uncertainty (P-5, P-25).

**Strongest reading.** A Hall sensor was used and the PPMS residual field at one point was found to be about 0.2 Oe; the accuracy of the field axis is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.III pp. 19-20 (two readings only)
- **Would settle it:** Hall calibration data (sensitivity, offset, linearity, repeatability) and the field uncertainty over 0-250 Oe.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07
- Registry changes made in this phase: none
