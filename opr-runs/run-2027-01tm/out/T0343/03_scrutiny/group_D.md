# Group D: band structure and transport

### D-01: ARPES shows E_F moving down with Sb

**Check.** Fig. 5 shows an electron pocket at x = 0.14-0.17, weak intensity at E_F at 0.20 (two samples) and hole bands at E_F from 0.22. Between 0.22 and 0.26 the order is harder to judge from the spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The spectra show the n-to-p shift.

### D-02: Hall sign changes from n to p

**Check.** Fig. 6c and d show negative slope below x ≈ 0.2 and positive above, with both signs among samples near 0.20-0.21.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The Hall data show the sign change.

### D-03: Neutrality at x ≈ 0.20

**Claim (verbatim).** "The CNP occurs at a minimized Sb-doping level (x ~ 0.20), as confirmed by both ARPES and Hall effect measurements." (p. 12)

**Internal evidence.** Fig. 6d has the density minimum (6-7×10^17 cm^-3) at x ≈ 0.20-0.21 with both carrier signs; Fig. 5 agrees. Two independent methods.

**Literature.** Earlier self-flux crystals reach neutrality near x = 0.26 [C-006] to about 0.3 [C-011], and 0.315 (x = 0.63 in MnBi2−xSbxTe4) [C-009].

**Alternatives.** Composition scales differ between groups by EDX calibration; the difference of 0.06 or more is likely larger than that.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hall and ARPES both place neutrality near x = 0.20.

### D-04: The shift of neutrality is caused by fewer defects

**Claim (verbatim).** "This CNP shift is a compelling consequence of the reduced defect density achieved via OCVT synthesis." (p. 9)

**Internal evidence.** The argument needs far fewer Bi/Sb on Mn sites than in crystals neutral at x = 0.26-0.35, but those crystals' defect levels are not measured on the same footing. The plotted literature includes self-flux crystals at x = 0.26 with Msat like the OCVT ones (Fig. 4b and Source Data [C-001]), and ref. 8 crystals are neutral near x = 0.26 [C-006]; the source data do not say which point is from which study. Supplementary Note 13 [C-001] shows that the authors' off-stoichiometric self-flux (x = 0.37) and failed CVT (x = 0.26) crystals remain n-type: growth conditions do move neutrality, but no defects were counted in them.

**Alternatives.** Te-rich and Mn-excess conditions changing other donors and acceptors; iodine incorporation from the transport agent (a possible donor, not looked for); differing composition scales. None is tested.

**Standard practice.** Defect counts by one method on crystals from both routes (P-6).

**Strongest reading.** Growth route changes the neutrality composition; fewer donor antisites is a plausible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: p. 9, Fig. 4b; C-001; C-006
- **Would settle it:** STM or neutron defect counts and iodine analysis on OCVT and self-flux crystals of equal x.
- **Summary:** The cause of the shift is asserted, not isolated from other explanations.

### D-05: Two-band fits used data above TN

**Claim (verbatim).** "To minimize errors, we used nonlinear Hall data above TN for more reliable fits" (p. 9)

**Internal evidence.** Supplementary Note 10 [C-001] fits sample S5, the source of the 7×10^17 cm^-3 value, at 20 K and 30 K; TN is about 24.7 K, so 20 K is below it. The Note says "close to or above TN". The 20 K result (7.08/7.02×10^17, 1039/1050 cm²/Vs) appears in Fig. 6d beside 2 K single-slope values; a 50 K fit of sample S7 (1074 and 1833) does too.

**Strongest reading.** Fits used data close to or above TN, as the supplement words it, and Note 10 reports no magnetic-transition features in the Hall data at 20 K; the 30 K fit gives 7.8×10^17, so the density scale stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A statement of the temperature of every point in Fig. 6d.
- **Summary:** The quoted density comes from a 20 K fit, below TN, and Fig. 6d mixes temperatures.

### D-06: Minimum density and record mobility at x = 0.20

**Claim (verbatim).** "at an optimized doping level of x = 0.20, we achieve a minimum carrier density (7×1017 cm-3) and a record-high carrier mobility (2519 cm2/V·s)." (p. 3)

**Internal evidence.** Fig. 6d places the 2519 point at x ≈ 0.213, hole type, n = 1.63×10^18 cm^-3 (Source Data [C-001] confirm both). The lowest densities are 6.0×10^17 (x = 0.202, 1413 cm²/Vs) and 7.0×10^17 (x = 0.211, a 20 K two-band fit with 1039-1050 cm²/Vs).

**Alternatives.** The wording can be read as "around x = 0.20" (as on p. 9), but Table 1 lists x = 0.20 and 0.21 separately and the density and mobility quoted together belong to different crystals, whose densities differ by more than a factor of two.

**Strongest reading.** Crystals near x = 0.20-0.21 show densities down to about 6×10^17 cm^-3, and others mobilities up to the quoted value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6d; C-001
- **Would settle it:** Nothing further; a per-sample table would make it explicit.
- **Summary:** The two values come from different samples; the 2519 sample has 1.6×10^18 cm^-3.

### D-07: Record mobility

**Claim (verbatim).** "the maximum mobility reaches 2519 cm2/V·s, significantly exceeding previously reported values for both pristine MnBi2Te4 and Mn(Bi1-xSbx)2Te4" (p. 9)

**Internal evidence.** Mobility is R_H/ρxx(0), with R_H from the high-field FM state and ρ from the zero-field AFM state. Fig. 6b shows large MR for some samples (−46 % at x = 0.19, +135 % at 10 T at x = 0.21). For the x = 0.21 sample (n = 1.58×10^18, close to the record sample's 1.63×10^18) the Source Data [C-001] give 2220 cm²/Vs by the paper's formula and about 950 with ρxx at 10 T; the second number also contains ordinary orbital MR, so it shows how strongly the result depends on the choice and is not a corrected mobility. The record sample's ρ(H) is not shown. In the paper's favour, a two-band fit at 50 K, in one magnetic state, gives 1833 cm²/Vs (Supplementary Note 10), above every bulk value in Table 2. Note 11 argues that the formula underestimates mobility; that holds where MR is negative, not where it is positive.

**Literature.** Ref. 8 uses the same R_H/ρxx(0) formula for its FM values, about 1100 cm²/Vs [C-006], and Table 2 lists up to 1250 for bulk crystals, so the bulk comparison is like for like. Hu et al. report 2500 cm²/Vs (field-effect estimate) in a gated six-layer CVT MnBi2Te4 device [C-002]; Table 2 is restricted to bulk, but the conclusion says "the highest reported to date" without that restriction.

**Alternatives.** Part of the excess over 1833 can come from combining two magnetic states (P-21); one sample, no uncertainty on geometry or slope.

**Strongest reading.** OCVT bulk crystals reach mobilities above earlier bulk values (1833 cm²/Vs in a one-state fit); 2519 is the value of one sample by a formula that mixes states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6b, 6d, p. 9, Table 2; C-001; C-002; C-006
- **Would settle it:** ρxx(B) and ρyx(B) for the record sample, with the conductivity tensor analysed in one magnetic state.
- **Summary:** Above earlier bulk values, but 2519 mixes magnetic states and is not a record over all reports.

### D-08: Mobility peaks where density is lowest

**Check.** Fig. 6d: densest-to-dilute trend with mobility rising towards x ≈ 0.20-0.21 from both sides. Values near compensation share the limits noted in D-07, and the panel shows only "selected samples with high mobility".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The trend is visible in the selected samples.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
