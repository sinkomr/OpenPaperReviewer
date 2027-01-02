# Scrutiny, group B: SnTe/FeTe measurements

### B-01: Sample #1 transition temperatures

**Check.** The Halperin-Nelson curve in Fig. 1f follows the data at low resistance. The Aslamazov-Larkin fit is only in Fig. S4a. No fit window or uncertainty is given for either, although ΔT is the paper's control variable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Show the fits with their windows and uncertainties for every sample.
- **Summary:** TBKT's fit is shown; the Aslamazov-Larkin fit that fixes Tc,m, and hence ΔT, is not supplied.

### B-02: Sample #1 gamma near TBKT

**Claim (verbatim).** "As T approaches TBKT, γ increases sharply, reaching ≈ 23.00 × 10-3 A-1T-1m at T = 12.03 K (Fig. 1g)." (p. 5, Figs. 1e, 1g)

Fig. 1g shows the rise. Cross-check at T = 12.10 K, H = 1 T, I0 = 0.5 mA:

- Fig. 1d: R2w = 1.05 mOhm.
- Fig. 1f: Rxx(12.10 K) is about 0.65 Ohm (the drawn line spans 0.25 to 1.06 Ohm), so Rw = 2 Rxx is about 1.3 Ohm.
- Hence R2w/Rw is about 0.8e-3 (0.5e-3 to 2e-3).
- Figs. 1e, 1g: 15e-3 at 12.03 K and 1 T; scaled to 12.10 K by gamma or the (T - TBKT)^-1.5 fit, about 10e-3 to 12e-3.

The two differ by a factor of about 14 (about 5 to 25 across the line width). Taking Rxx in place of Rw still leaves about 7.

**Strongest reply.** Panels e and g agree with each other (they imply a Hall-bar width near 0.5 mm), and Fig. 1f may come from another run: d and e require Rxx near 0.05 Ohm, which panel f reaches near 11.9 K, so a temperature offset of about 0.2 K would remove the mismatch. The paper states no such offset, and gives no current for Fig. 1f. A larger current would be expected to raise R near TBKT, not lower it. The width cancels in this comparison.

**Strongest reading.** gamma rises steeply toward TBKT; its absolute size is not yet secured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 1e, 1f, 1g
- **Would settle it:** Tabulate Rw and R2w at each temperature at the same current, with the Hall-bar width and length.
- **Summary:** The sharp rise is shown, but the absolute size of R2ω/Rω cannot be reconciled with panels d and f.

### B-03: no signal below TBKT

**Check.** Rxx is zero below the transition, so the ratio is undefined there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1f, 1g
- **Summary:** Rxx is zero below the transition, so the ratio is undefined there.

### B-04: Samples #2 and #3 values

**Check.** 12.40 - 8.70 = 3.70 K and 11.30 - 4.00 = 7.30 K; the gamma maxima 5.19e-3 and 2.37e-3 agree with Fig. 2b, d. No uncertainties are given. Sample #3's TBKT = 4.0 K comes from a long resistive tail and is the least constrained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** The values agree with Fig. 2; the same applies to Sample #3 (7.30 K, 2.37e-3).

### B-05: trend across three SnTe films

**Check.** The ordering is clear in the three samples. It does not isolate ΔT: they were grown with different Sn/Te flux ratios and their normal-state Rxx differs (about 36, 65 and 78 Ohm, Figs. 1f, 2a, 2c), so TBKT, resistance and composition change together.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1g, 2b, 2d
- **Summary:** The three measured maxima fall from 23 to 5.2 to 2.4 as ΔT rises from 1.4 to 7.3 K.

### B-06: SnTe thickness series

**Check.** Only unlabelled circles in Fig. 4 might correspond to these films; no table links m, ΔT and gamma.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Supply Table S1.
- **Summary:** The seven-film series is only in the unsupplied supplement.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
