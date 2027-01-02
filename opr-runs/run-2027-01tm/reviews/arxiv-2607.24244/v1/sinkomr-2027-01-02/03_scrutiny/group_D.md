# Group D: Magnetotransport

### D-01: Non-saturating linear MR

**Claim (verbatim).** "In thin NWs, a non-saturating linear magnetoresistance is observed in the presence of an external magnetic field applied perpendicular to the NW-axis." (Introduction, p. 4; Abstract; Figs. 5a, S23)

**Internal evidence.** Fig. 5a,b (90 nm, four-terminal), S22 (two-terminal) and S23 (76 nm) show linear MR above a low-field curved region up to 14 T.

**Literature.** Linear MR is reported in many systems [C-007].

**Alternatives.** Contact effects are unlikely to explain four- and two-terminal agreement in shape.

**Standard practice.** Replicated on a second wire (P-11).

**Strongest reading.** Linear, non-saturating MR above roughly 2 T in the thin wires up to 14 T and 50 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5a,b, S22, S23
- **Summary:** Two wires show MR linear from a few tesla to 14 T without saturation.

### D-02: Constant derivative

**Claim (verbatim).** "The field-independent constant differential feature of the curve emphasizes the linear MR in this NW." (Results, p. 16; Fig. 5a inset)

**Internal evidence.** MR ∝ B² (Fig. 5c, slope 2, 0.3-1.6 T) means d(MR)/dB ∝ B. Reviewer estimate from Fig. 5c: the derivative is about 2 × 0.7 % / 1 T = 1.4 %/T at 1 T, close to its high-field value of about 1.6 %/T, but below 1 T it must fall linearly to zero; Fig. 5a itself rounds off at B = 0. Fig. S23b is likewise flat to zero field. The ordinate has no numbers and no derivative method is given.

**Literature.** Not applicable.

**Alternatives.** Smoothing or a fit-based derivative would flatten the low-field part.

**Standard practice.** State the numerical derivative method and axis values (P-7).

**Strongest reading.** The derivative is constant at high field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a inset, Fig. 5c
- **Would settle it:** The derivative recomputed from raw MR with a labelled axis.
- **Summary:** The inset is flat down to B = 0, while Fig. 5c shows quadratic MR below about 1.6 T, where the derivative must fall towards zero.

### D-03: Crossover field values

**Claim (verbatim).** "Bc does not show a clear temperature scaling but increases nearly three times in the measured temperature range of T = 1.8 to 50 K and has values of 0.14 T and 0.34 T at 1.8 and 50 K, respectively" (Results, p. 16; Fig. 5c,d)

**Internal evidence.** In Fig. 5c the data follow slope 2 from 0.3 to about 1.6 T and slope 1 above about 1.8 T; the arrow labelled B_c sits near 1.75 T. A crossover at 0.14 T would lie left of all plotted data. Fig. S23c (76 nm) is also curved to about 2 T. As a numerical remark, 10^0.143 = 1.39 and 10^0.342 = 2.20, so the Fig. 5d numbers read as log10(B/T) would match Fig. 5c; the axis is labelled in tesla. Fig. 5c does not state its temperature.

**Literature.** Not applicable.

**Alternatives.** No alternative reading of the log axis (ticks 1 and 10) gives 0.14 T.

**Standard practice.** The fit and crossover for each temperature should be shown (P-3, P-10).

**Strongest reading.** A crossover of order 1-2 T exists.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Log-log plots with fits for all five temperatures, and the B_c values in tesla.
- **Summary:** Fig. 5c places the quadratic-to-linear crossover near 1.75 T and is quadratic from 0.3 to 1.6 T, ten times above the quoted 0.14 T.

### D-04: Super-linear MR at room temperature

**Check.** The 300 K data rise faster than linearly with fitted slope 1.47 over the upper decade.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Summary:** The 300 K data rise faster than linearly with fitted slope 1.47 over the upper decade.

### D-05: Exponent rises with diameter

**Claim (verbatim).** "NWs with d ≤ 90 nm manifest linear MR with exponent (n) = 1, whereas in thicker NWs (d ≥ 90 nm) the exponent increases from n = 1 with its value being n ≈1.3 and 1.6 for d ≈ 125 and 620 nm NWs respectively." (Results, p. 16; Fig. 5f)

**Internal evidence.** Fig. 5f gives n = 1.0, 1.0, 1.33, about 1.66. Raw curves, fit ranges and errors for the two thicker wires are absent.

**Literature.** Diameter dependence in other wires is cited to [28, 53-56], not opened beyond records.

**Alternatives.** Differences in mobility between wires could change the exponent; the 125 nm wire also has five times lower ρ(2 K).

**Standard practice.** One wire per diameter (P-11).

**Strongest reading.** In these four wires the two thicker ones have larger exponents.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f
- **Would settle it:** MR curves and fits for all four wires.
- **Summary:** Four points are plotted; the MR curves of the 125 and 620 nm wires are not shown.

### D-06: Not Abrikosov quantum linear MR

**Check.** Linearity from about 2 T lies far below the quantum-limit field expected for a metal of this kind (reviewer estimate: over 50 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 18, Fig. 5a
- **Summary:** Linearity from about 2 T lies far below the quantum-limit field expected for a metal of this kind (reviewer estimate: over 50 T).

### D-07: Not disorder-induced MR

**Claim (verbatim).** "Thus, we can suggest that the linear MR in thin TaSiAs NWs is neither due to … nor due to inhomogeneous mobility (Parish-Littlewood model)" (Results, p. 18; disorder part)

**Internal evidence.** (i) With B_c = 1.4 and 2.2 T the same relations give n ≈ 1.8e25 and 2.4e25 m^-3 (ρ = 49 and 58 µΩ cm), a factor of 1.3 rather than the "more than two-fold" rise called implausible. (ii) One-band Drude is applied to a calculated band structure with several bands at E_F (Fig. 3c). (iii) In the random-resistor model the crossover is set by 1/μ for weak disorder and by 1/Δμ for strong disorder [C-006, C-008]. (iv) Disorder-driven linear MR does persist to 300 K in the cited Cd3As2 case [C-005], but one material does not make persistence a requirement (reviewer's judgement), and surface-state linear MR also persists to room temperature, in Bi2Se3 ribbons [C-007]. (v) The belt argument: NB01 MR is about 50 % at 14 T (Fig. S24), larger than the wire's 23 %, and nonlinear. The Abrikosov half of the sentence is judged in D-06.

**Literature.** As above.

**Alternatives.** Defect- or interface-induced mobility fluctuations, which the authors say cannot be excluded on p. 18.

**Standard practice.** Hall data and mobility analysis (P-14).

**Strongest reading.** The data do not decide for or against a classical origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. 5c,d, S24; C-006; C-005; C-007; C-008
- **Would settle it:** Hall measurements giving n and μ, compared with corrected B_c.
- **Summary:** The classical origin is rejected using crossover fields Fig. 5c contradicts, a one-band density estimate, and criteria that do not discriminate.

### D-08: Linear MR from surface states

**Claim (verbatim).** "but likely due to their magnetotransport being predominantly carried by surface states with linear energy dispersion" (Results, p. 18; Conclusions, p. 19)

**Internal evidence.** No angle dependence, oscillations or gating. The slab states (Fig. 3e) have no shown linear Dirac dispersion at E_F.

**Literature.** In Bi2Se3 ribbons the two-dimensional origin was shown by the dependence on the perpendicular field component, with quantum oscillations [C-007].

**Alternatives.** Disorder (D-07), open orbits and other bulk-band effects; linear bulk bands cross E_F in the calculation (p. 18).

**Standard practice.** Angle-dependent MR (P-13).

**Strongest reading.** Linear MR is observed; its carrier channel is unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Fig. 5; C-007
- **Would settle it:** MR with the field rotated about and away from the wire axis.
- **Summary:** The attribution rests on excluding alternatives that are not excluded; no test specific to surface states was made.

### D-09: Room-temperature change of mechanism

**Claim (verbatim).** "This super-linear behavior at room temperature is likely to arise from a change in the scattering mechanism from low-temperature surface-dominated magnetotransport to high-temperature bulk-like phonon scattering." (Results, p. 16)

**Internal evidence.** Only the exponent changes are shown (Figs. 5b,e).

**Literature.** None.

**Alternatives.** A lower mobility at 300 K (μB ≪ 1) gives near-quadratic MR in ordinary conductors.

**Standard practice.** Temperature series between 50 and 300 K and a mobility measurement.

**Strongest reading.** The field dependence changes between 50 K and 300 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** Hall mobility against temperature.
- **Summary:** No measurement separates surface from bulk at either temperature.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
