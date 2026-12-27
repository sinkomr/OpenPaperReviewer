# Group C: Transport measurements

### C-01: No granular anisotropy

**Check.** Figs. 14-15 show R(T,H) of Cu20wt%Nb for θ = 0°, 45° and 90° at the same fields. The onset and the shape of the transitions are the same. At 2 K, R(500 Oe) is 1.5, 1.6 and 1.0 and R(1000 Oe) is 2.8, 3.1 and 2.3 (× 10⁻⁵ Ω, ± 0.2) for the three angles, so the 90° curves lie 20-35 % lower. The statement of "no evidence" holds to that level; the definition of θ relative to the strip and the current is not given, and with a thin strip some orientation dependence from demagnetization would be expected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 14-15, p. 20
- **Would settle it:** the angular dependence of R at a fixed T, H on a common scale, with the geometry stated.
- **Summary:** The curves are alike in shape and onset, and differ by 20-35 % at fixed field between 90° and the other angles.

### C-02: Normal-state resistance

**Check.** Fig. 14a plateau at 15.6 × 10⁻⁵ Ω and the zoom of Fig. 14b (1.563 × 10⁻⁴ Ω) agree with 1.56 × 10⁻⁴ Ω. The text calls the values "normalized", which does not fit a value in ohms. The scatter in Fig. 14b is about 3 × 10⁻⁷ Ω (0.2 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plateau of Fig. 14 is 1.56 × 10⁻⁴ Ω.

### C-03: Resistivity ≈ 10⁻²⁴ Ω·cm

**Claim (verbatim).** "we found values close to ρCu 20 wt %Nb ≈ 10− 24 Ωcm for the resistivity" (p. 34)

**Internal evidence.** The number is not a result of the measurement: Eqs. 19-20 insert a literature value "ρ ≈ 10⁻²⁴ Ω·cm" ([36], [40], not opened) into R = ρL/A. Eq. 20 has the geometry reversed (L = 0.20 cm, A = 0.01 × 0.40 cm²; the strip is 0.40 cm long, 0.20 cm wide, Table 1) and its own inputs give 5 × 10⁻²³ Ω, not 5 × 10⁻²⁴ Ω; with the stated geometry the result is 2 × 10⁻²² Ω. What the data bound is much weaker: the scatter in Fig. 14b is about 3 × 10⁻⁷ Ω, which corresponds to ρ ≲ 1.5 × 10⁻⁹ Ω·cm for L = 0.40 cm and A = 0.002 cm², comparable to the 2.12 × 10⁻⁹ Ω·cm of Cu used in Eq. 26. The normal plateau of 1.56 × 10⁻⁴ Ω implies ρ ≈ 8 × 10⁻⁷ Ω·cm on the same geometry (contacts and leads included), about 900 times the 8.48 × 10⁻¹⁰ Ω·cm of Eq. 26.

**Literature.** Not applicable beyond the cited books.

**Alternatives.** Not applicable.

**Standard practice.** A resistivity bound is given as the voltage resolution divided by the current and geometry (P-3, P-14, P-16).

**Strongest reading.** The resistance falls to zero within about 3 × 10⁻⁷ Ω (ρ ≲ 10⁻⁹ Ω·cm); 10⁻²⁴ Ω·cm is not measured here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 14b, Table 1, Eqs. 19-20
- **Would settle it:** a four-probe measurement stating the voltage resolution and tap geometry.
- **Summary:** The quoted resistivity is a literature value inserted into an equation with an arithmetic and geometry error; the data bound it at about 10⁻⁹ Ω·cm.

### C-04: The mismatch is explained by a cubic temperature dependence

**Check.** The gap between 10⁻²⁴ and 8.48 × 10⁻¹⁰ Ω·cm (about 15 orders of magnitude) is attributed to a cubic temperature dependence of low-temperature resistivity (Debye), against a linear one in Maxwell's formula (pp. 22-23). Eq. 25 has no temperature dependence apart from the value of ρ_Cu, both numbers refer to T ≲ Tc, and a change of a power law cannot span 15 orders of magnitude. The two numbers differ because one is a superconducting-state bound and the other the normal Cu in series with superconducting spheres, so a continuous superconducting path is the point, not the exponent. Eq. 25, ρ_Cu(1 - 3f), is also the small-f limit of the printed Eq. 22 (with ρ_Nb = 0 it gives ρ_Cu(1 - f)/(1 + 2f) = 0.571 ρ_Cu for f = 0.2, not 0.4 ρ_Cu).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 21-22, Eqs. 22-26
- **Would settle it:** drop the comparison, or compare with a percolation model for a connected superconducting path.
- **Summary:** The explanation offered does not bear on the discrepancy, and Eq. 25 is a small-f approximation used at f = 0.2.

### C-05: Critical current density

**Claim (verbatim).** "( H ) ≈ 406 A / cm 2 at T =2 K" (p. 24)

**Internal evidence.** Fig. 16 puts Ic(0 Oe, 2 K) at the 10⁻⁷ V criterion at about 0.17 ± 0.01 A. Dividing by the Cu20wt%Nb strip cross-section (0.20 × 0.01 cm² = 0.002 cm², Table 1) gives ≈ 85 A/cm²; at 4 K Ic(0) = 156 mA (p. 30) gives 78 A/cm². The value 406 A/cm² would need 0.81 A, or a cross-section of 4 × 10⁻⁴ cm². The second value, 152.5 A/cm² at 4 K for Cu10wt%Nb, has no V(I) data in the paper (Table 1 cross-section 0.15 × 0.016 = 0.0024 cm² would need 0.37 A).

**Literature.** Roberge and Fihey (C-005, abstract) report critical current densities below 10 A/cm² for slowly cooled samples and a critical Nb concentration of 10-12 wt%; the comparison is not drawn in the paper.

**Alternatives.** Not applicable.

**Standard practice.** Show the current, the area and the criterion behind each Jc (P-3, P-4, P-16).

**Strongest reading.** Jc of about 80-85 A/cm² for Cu20wt%Nb at 2 and 4 K from the stated Ic and geometry; the quoted values cannot be reproduced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 16, Table 1, p. 30
- **Would settle it:** the current and area used for each Jc.
- **Summary:** The stated Ic and geometry give about 85 A/cm², not 406 A/cm², and the Cu10wt%Nb value has no data.

### C-06: Hall-sensor calibration of the applied field

**Check.** The residual field of the magnet was read twice with the Hall sensor (0.19 and 0.23 Oe) and 0.21 Oe was subtracted (p. 20). The calibration is stated at nominal zero field only and the field history before it is not. Remnant fields of up to 25 Oe have been reported for a 70 kOe MPMS3 magnet after high-field use (C-006, full text), and the samples here were taken to 90 kOe. The sensor is "connected in series" with the sample carrying up to 0.2 A (p. 24), its material, sensitivity, resolution and position relative to the sample are not stated, and the Hall sensor itself (0.2 × 0.01 mm² cross-section) cannot carry that current as a series element. For features of 10-25 Oe the field accuracy is the requirement (P-5, P-23).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 20, 24; C-006
- **Would settle it:** the sensor specification, its resolution, and the Hall field versus nominal field at several fields after a stated field history.
- **Summary:** A zero-field calibration is described; accuracy at 10-25 Oe after a high-field history and the wiring are not.

### C-07: Measured fields up to 90 kOe

**Check.** Figs. 14-15 span 0-10 kOe (R(T), θ = 0°), at most 8 and 3 kOe at 45° and 90°; V(I) curves cover 0-200 Oe (Figs. 16-18). Nothing between 10 and 90 kOe is shown, although the abstract and conclusion state 90 kOe and Hc2 = 15 kOe lies in the unshown range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 14-18, Abstract
- **Would settle it:** the data above 10 kOe.
- **Summary:** The shown transport data reach 10 kOe, not 90 kOe.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
