# Group B: Lithium quantities

### B-01: Total Li from NDP

**Claim (verbatim).** "yielded a total lithium areal density of 2.21 ± 0.08 × 10^16 atoms cm−2" (p. 4)

**Internal evidence.** The Li inventory also follows from the ToF-ERDA figures, as the integral of concentration over depth. Fig. 2 gives about 3.5 × 10^17 and the 0 V curve of Fig. 3 about 5.1 × 10^17 at/cm2. Rough check on Fig. 3: 0.21 × 2.4 × 10^18 = 5.0 × 10^17. These are 16 and 23 times the NDP value. The NDP value corresponds to only about 7 nm of dense LiCoO2 (3.1 × 10^22 Li/cm3), while the Co layer in Fig. 2 is about 1500 × 10^15 at/cm2 wide, some 120 to 150 nm. The paper does not compare the two methods or mention the difference. The two pristine ERDA integrals also differ from each other by a factor of about 1.5.

**Literature.** The neutron reaction detects 6Li only. If the value were an uncorrected 6Li density, then at the recalled natural abundance of about 7.6% the total would be about 2.9 × 10^17, close to Fig. 2. This is a hypothesis; the paper does not say what correction was made.

**Alternatives.** A missing isotope correction, a wrong exponent, or a different sample; nothing in the paper decides between them. A wrong depth unit in the figures is unlikely, because the 450 nm thickness on p. 3 agrees with the depth scale (A-02).

**Standard practice.** When two methods are combined to give an absolute scale, their agreement on the total is the basic check (P-25). The claim needs it.

**Strongest reading.** NDP gave a precise count in its own units; it is not the total Li inventory of the stack in Figs. 2 and 3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, p. 5; Fig. 3, p. 6; p. 4
- **Would settle it:** The NDP spectrum, the isotope correction applied, and the integrated ERDA areal density for the same sample.
- **Summary:** The paper's own ERDA profiles integrate to 16 to 23 times this areal density, and the difference is not mentioned.

### B-02: Absolute amount of redistributed Li

**Claim (verbatim).** "Based on the lithium areal density calibrated by the NDP method, this fraction represents 2.06 × 10^15 Li atoms per cm−2." (p. 5)

**Internal evidence.** The product is right: 0.093 × 2.21 × 10^16 = 2.06 × 10^15. But the loss of Li from the cathode region at +1 V can be read straight from Fig. 3 as about 4.7 × 10^16 at/cm2 (9.2% of 5.1 × 10^17). That is 23 times the stated amount and about twice the whole NDP inventory.

**Literature.** None cited.

**Alternatives.** The same causes as for B-01.

**Standard practice.** An absolute amount should be checked against the profile it describes (P-16).

**Strongest reading.** A fraction of about 9% moved. The absolute amount is uncertain by a factor of about 20.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3, p. 6; p. 5
- **Would settle it:** Resolve the NDP/ERDA disagreement and restate the amount.
- **Summary:** Fig. 3 itself shows about 4.7 × 10^16 at/cm2 leaving the cathode, some 23 times the stated amount.

### B-03: Number of atoms and charge

**Claim (verbatim).** "this corresponds to approximately 1 × 10^14 lithium atoms, equivalent to a reversible ionic charge of 1.7 ×10−5 C" (p. 5)

**Internal evidence.** The arithmetic holds: 2.06 × 10^15 × 0.05 cm2 = 1.03 × 10^14 atoms, times 1.602 × 10^-19 C = 1.65 × 10^-5 C. The input does not (B-02). With the amount read from Fig. 3 the charge would be about 3.8 × 10^-4 C. No charge or current was measured.

**Literature.** An earlier study of bias-driven layers recorded the current with the profile to obtain the charge, and warned that leakage and polarization make that comparison ambiguous [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Integrating the current during the bias step would test the number directly (P-26).

**Strongest reading.** The conversion is correct for its input; the input is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: p. 5; Fig. 3, p. 6
- **Would settle it:** The integrated current during the +1 V step.
- **Summary:** Correct arithmetic on an areal density that the profiles contradict; no charge was measured.

### B-04: The 9.3% fraction

**Claim (verbatim).** "Quantitatively, the redistributed lithium corresponds to approximately 9.3% of the total lithium content in the system." (p. 5; abstract; pp. 6, 8)

**Internal evidence.** The number can be reproduced. In Fig. 3 the Li lost from the shallow side at +1 V, relative to the first 0 V curve, is about 9.2% of the total. The summed gain on the deep side is about 11%, or 14% if the second 0 V curve is the reference. The same calculation applied to curves that should be equal gives a floor: 5.1% loss and 4.1% gain for the second 0 V curve, 7.4% and 4.4% for −1 V. Part of that floor is reading error, but it shows how far the summed method responds to scatter. The coarser measure, Li shallower than 3300 × 10^15 at/cm2, changes by −8% at +1 V and by +2 to +3% at 0 V and −1 V, so the effect itself is real.

**Literature.** None cited.

**Alternatives.** Counting noise and small depth-scale shifts add to a summed difference and inflate it.

**Standard practice.** A two-figure value needs its definition and an uncertainty, here from the two 0 V runs already in hand (P-3, P-20).

**Strongest reading.** At +1 V roughly 8 to 14% of the Li moves deeper, with a run-to-run floor of several per cent. The paper says "approximately" and its own Fig. 3 returns the value, so the amplitude survives; what does not is the second figure, which needs an uncertainty and a definition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 6; p. 5
- **Would settle it:** The definition of the 9.3%, counts in the raw spectra, and its spread over repeated 0 V and +1 V runs.
- **Summary:** Fig. 3 reproduces about 9%, but reference choice and run-to-run scatter shift it by several per cent and no uncertainty is given.

### B-05: Total Li is conserved

**Claim (verbatim).** "Integration of the lithium signal across the LCO and LAGP layers shows that the total lithium content remains constant within experimental uncertainty." (p. 5; abstract)

**Internal evidence.** The four curves of Fig. 3 integrate to 512, 522, 506 and 496 × 10^15 at/cm2 (0 V, +1 V, 0 V, −1 V), equal within about ±3%, the reading uncertainty. The integration here runs over the whole plotted depth and not only LCO and LAGP; a narrower window would lose part of the +1 V tail. The paper quotes no integrals and no uncertainty.

**Literature.** Not needed.

**Alternatives.** ERDA concentrations are usually normalised to 100 at.%, which could hide a common scale change, but not a loss of Li relative to the other elements.

**Standard practice.** The four integrals with uncertainties should be tabulated; this is optional for the verdict.

**Strongest reading.** The Li total in the profiled depth is the same in all four states to a few per cent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 6
- **Summary:** The four curves in Fig. 3 integrate to the same total within about 3%.

### B-06: NDP and ERDA are linked

**Claim (verbatim).** "The combination of these complementary measurements therefore links the locally resolved changes in the lithium depth profile to the independently determined total lithium inventory." (p. 8; abstract)

**Internal evidence.** No comparison of the two totals is given, and they differ by a factor of 16 to 23 (B-01). NDP was done once, "Prior to the application of an electric voltage" (p. 3), so it cannot test conservation under bias or confirm the redistribution. The conclusion of conservation rests on ERDA alone (B-05).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Because NDP is non-destructive, as the paper says, it could be repeated at each bias (P-12).

**Strongest reading.** NDP was measured on the pristine structure and used as a multiplier for the ERDA fraction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: pp. 3-4, 8; Figs. 2, 3
- **Would settle it:** NDP repeated at 0, +1 and −1 V on the sample profiled by ERDA, with both totals compared.
- **Summary:** The two totals disagree by more than ten times, and NDP was not repeated under bias.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-05
- Registry changes made in this phase: none
