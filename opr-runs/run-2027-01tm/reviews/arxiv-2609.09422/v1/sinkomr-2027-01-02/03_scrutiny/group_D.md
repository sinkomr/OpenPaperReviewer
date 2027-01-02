# Phase 3: Group D, temperature dependence and gaps

### D-01: Peaks between strong states do not move

**Check.** Fig. 4a, b show the maxima at about 7.5-8 and 5.5 kΩ nearly unchanged, apart from the EQAH region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 4a, b.

### D-02: Activation-plus-hopping against T² at 2/5

**Claim (verbatim).** "we found a reasonable agreement between our data and the first model, while the second model always deviates noticeably from our data" (p. 9)

**Internal evidence.** ED Table 1: R² = 0.9986 against 0.9785. A refit of points digitized from Fig. 4c reproduces this (0.9963 against 0.9787) and the paper's Δ (271 µeV).

**Literature.** Activation gaps are usually read from a range in which ln R is linear in 1/T [C-008].

**Alternatives.** The same points are also fitted well by b + aT^2.82 (R² = 0.9987, three parameters) and by activation + T² + constant (0.9991), so the comparison with T² alone does not select activation.

**Standard practice.** Compare several backgrounds and penalize parameter number; the two models have 2 and 4 (P-16).

**Strongest reading.** The four-parameter model describes the data and a fixed T² law does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c; ED Table 1
- **Summary:** True as a comparison of these two models; it does not by itself show activation.

### D-03: T² description at half filling

**Check.** ED Table 1 gives R² = 0.9948 for aT² + b at 1/2, and Fig. 4d shows it; the activation model gives 0.9967, which the text acknowledges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The T² fit describes the ν = 1/2 data.

### D-04: Only three fractions favour activation at 0 T

**Claim (verbatim).** "only 2/5, 3/5, and 2/3 FCIs are well described by thermal activation plus hopping conduction. As these are the only fractions where the R² value for the thermal activation plus hopping fits exceeds that of T² fits" (p. 18)

**Internal evidence.** ED Table 1 gives a higher R² for activation at 4/9 (0.9981 against 0.9958), 5/11 (0.9977 against 0.9959), 5/9 (0.9971 against 0.9957) and 4/7 (0.9983 against 0.9943), besides 2/5, 3/5 and 2/3. Only 3/7 and 6/11 favour T². The margin at 2/3 (0.0013) is smaller than at 4/7 (0.0040).

**Literature.** No outside source bears on a table reading.

**Alternatives.** A different table would be needed for the sentence to hold; my digitized refits of the ED Fig. 6 points also favour activation at 4/9, 5/11, 5/9 and 4/7.

**Standard practice.** A selection rule should be the one actually applied (P-12).

**Strongest reading.** The three chosen fractions are those whose neighbouring maxima do not move with temperature; the R² criterion does not single them out.

**Severity.** The choice of states does not rest on the false sentence alone: p. 18 gives the neighbouring maxima as a second criterion, and the main text (p. 8) and the Fig. 4 caption select the states on that basis. Correcting the sentence leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Table 1
- **Would settle it:** A corrected criterion, applied to all fractions, with gaps or upper bounds for each.
- **Summary:** Seven fractions, not three, have the higher R² for the activation fit.

### D-05: Table reading at 2 T

**Check.** ED Table 2 agrees: activation has the higher R² for all columns except 2/3 (0.9982 against 0.9988).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches ED Table 2.

### D-06: Transport gaps of three states

**Claim (verbatim).** "we estimated the transport gap sizes in three fractional Chern insulator states … Δ, reaching ~0.25 meV (~ 3 K) for the most robust FCI states" (abstract; p. 9)

**Internal evidence.** Fig. 4e: 272 ± 9, 152 ± 4, 217 ± 14 µeV at 0 T for 2/5, 3/5, 2/3. The error bars are not defined and A, B, T0 are not given. The activated term matters only above about 0.25 K, and from there to 0.55 K the measured Rxx rises only about fourfold. Points digitized from ED Fig. 6 reproduce the quoted zero-field gaps (269, 151, 217 µeV). For 2/5 they give: Mott instead of Efros–Shklovskii 276; constant background 229; linear plus constant 305; T² plus constant 359; only T ≤ 0.45 K 225; only T ≥ 0.1 K 296; plain Arrhenius above 0.35 K 164 µeV. The coarser digitization of Fig. 4c gives 221, 317 and 441 for the three backgrounds. For 3/5 the constant, linear and T² backgrounds give 109-162 and for 2/3 181-395 µeV (ED Fig. 6).

**Literature.** Transport gaps are conventionally taken from an Arrhenius range [C-008]; none exists here.

**Alternatives.** Metallic temperature dependence underlies all fillings (the paper says so, p. 17), so the background choice is not determined by physics.

**Standard practice.** Quote a model spread and an Arrhenius plot with a linear range; give all fit parameters (P-2, P-7, P-16).

**Strongest reading.** The three states have activation-like scales of order 0.1-0.4 meV under the models tried.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, e; ED Figs. 6, 7; p. 17
- **Would settle it:** Data over a range where ln Rxx is linear in 1/T, or a gap from a second probe (bias or capacitance).
- **Summary:** The quoted values depend on an unforced background choice; the spread is far larger than the error bars.

### D-07: Gap at 2/3 above 3/5

**Check.** Fig. 4e gives 217 ± 14 against 152 ± 4 µeV at 0 T. The order survives the alternative backgrounds tried (2/3 181-395, 3/5 109-162 µeV, larger for 2/3 model by model), although the values do not. Two points are only weak support for a V shape, and "consistent with" claims no more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ordering is stable across the refits.

### D-08: Comparison with other FQH gaps

**Check.** GaAs FQH gaps of a few kelvin are typical (recollection; refs. 39-47 not opened). Monolayer graphene gaps of about 2-25 K at 10 T [C-008] exceed 3 K; bilayer data cited are compressibility measurements [C-010]. The comparison is order-of-magnitude and tolerates the model spread of D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-008
- **Summary:** Order-of-magnitude comparison holds.

### D-09: Dielectric constants from DFT

**Claim (verbatim).** "bilayer graphene has a dielectric constant of < 3 while pentalayer is more than 8" (p. 9)

**Internal evidence.** Asserted with ref. 59.

**Literature.** The cited work computes a field-dependent effective constant over 0.05-0.10 V/Å: about 2.7 for the bilayer, and for the pentalayer about 7.9 at 0.05 V/Å falling to about 6.1 at 0.10 V/Å; near the 0.09 V/Å used here it is about 6.4 [C-007].

**Alternatives.** Extrapolation to zero field could exceed 8, but the source does not give it and the device is at large field.

**Standard practice.** A literature value should be quoted with its condition (P-9).

**Strongest reading.** Bilayer below 3; pentalayer about 6-8, increasing with layer number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Quote the value at the experimental field.
- **Summary:** The cited Fig. 17 gives about 6-8 for the pentalayer, not more than 8.

### D-10: Self-screening as the cause of smaller gaps

**Check.** Offered as a suspicion. No estimate of the screening seen by carriers in a surface-polarized band is made, and moiré-band geometry, disorder and the Chern band itself are other causes of smaller gaps. The dielectric input is overstated (D-09).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Gaps in devices with different layer number or screening environment.
- **Summary:** A stated conjecture with no test.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
