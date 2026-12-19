# Group C: Raman under pressure and Grüneisen parameters

### C-01: Monotonic blue shift under pressure

**Check.** Fig. 4b (x = 0.7) shows A1g1, Eg2 and A1g2 rising monotonically with pressure through all eight points to 6.8 GPa. Fig. 3 (x = 0.2 and 0.9) shows the bands moving to higher wavenumber with pressure at the selected pressures. Pradhan et al. [18] (opened) also report rising Eg2 and A1g2 below the 8 GPa transition for Bi2Te3. The paper shows frequency-versus-pressure plots only for x = 0.7; for x = 0.2 and 0.9 the statement rests on the spectra and Table I slopes. (P-10, P-19)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Monotonic blue shift is visible in Figs. 3 and 4 and matches [18].

### C-02: Pressure range set by the phase boundary

**Check.** The R-3m → C2/m limit near 8 GPa is the transition reported for Bi2Te3 by [18] (full text: "rhombohedral … to monoclinic … structural transition at ~ 8 GPa"), and the maximum pressures here are 7.2 (x = 0.2), 6.8 (0.7) and 7.8 GPa (0.9). The statement that the range was set from the companion diffraction study [8] could not be checked (C-006, record only). Note that the range includes the pressure of the electronic topological transition reported in [18] (3.6 GPa); see C-06. (P-24, P-26)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 7–8 GPa limit matches the Bi2Te3 transition in [18]; the BST boundary itself rests on [8].

### C-03: Table I summarises the results

**Check.** Table I prints B0, ω0, ∂ω/∂P and γT, but no β (second-order) coefficient, no uncertainty on any of them, and only Fig. 4b shows a fit (x = 0.7). The ω0 values for x = 0, 0.7, 1 differ from Fig. 1b: A1g2 132.1 / 159.2 / 166.4 against 133.9 / 157.1 / 165.3 (differences 1.8, 2.1, 1.1 cm⁻¹); the end members come from [33] and [32] and the x = 0.7 value matches the ambient point in the pressure run (Fig. 4b, about 159.3). So two ambient measurements of the same sample give A1g2 values 2.2 cm⁻¹ apart, which shows the repeatability the later comparison has to live with. The Sb2Te3 γT values in Fig. 5 (2.56, 1.02, 0.68 read from the plot, ± 0.02) are 2–3 % above Table I (2.50, 1.00, 0.66); this corresponds to B0 of about 41 GPa against 40 GPa in the table. The other four compositions agree between Fig. 5 and Table I to within the reading. (P-3, P-9, P-16, P-20)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 1b, Fig. 4b, Fig. 5
- **Would settle it:** fit parameters with uncertainties for every composition and one stated ω0 convention.
- **Summary:** Table I gives point values with no uncertainties and differs from Fig. 1b and Fig. 5 at the 1–3 % level.

### C-04: The γT formula

**Check.** The formula is the standard definition with the isothermal bulk modulus (B0/ω0)(∂ω/∂P). I recomputed all fifteen γT entries of Table I from the printed B0, ω0 and ∂ω/∂P; each agrees to ± 0.01 (e.g. A1g1, x = 0.7: 43.6 × 4.87 / 66.5 = 3.19). The formula uses the slope at zero pressure, α in ω = ω0 + αP + βP², which is what Table I should show. (P-17)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard definition; all fifteen Table I values recompute.

### C-05: Fixing B0′ = 4 "minimizes the effect" of B0 variation

**Claim (verbatim).** "it minimizes the effect of the variation in the B0 values determined from different experimental studies" (p. 13)

**Internal evidence.** Fixing B0′ removes the B0–B0′ correlation inside one fit, which is the stated aim, and applies the same constraint to all five datasets. It does not remove differences caused by different pressure ranges, media, samples and composition; B0 appears with no uncertainty, and γT is proportional to B0. For scale: Bi2Te3 B0 is 45.0 GPa here and 36.1 GPa in the average used by [18] (full text, C-002), a ratio of 0.80, so the choice of B0 can move γT by up to about 25 %. The comparison across x = 0.2, 0.7, 0.9 uses one source ([8]) and is the more secure part; B0 values 45.9, 43.6, 42.8 GPa lower γT slightly at x = 0.7 and 0.9 relative to x = 0.2 and so do not create the x = 0.7 maximum. The end-member B0 values come from [34] and [35] (not opened).

**Literature.** Angel et al. (C-010, record only) give the standard guidance that B0 and B0′ are correlated; the paper's choice is consistent with it, but uncertainties on B0 should still be carried (P-27).

**Alternatives.** Compositional offsets in B0 from different laboratories.

**Standard practice.** Uncertainties on B0 and ∂ω/∂P propagated to γT (P-4, P-27). The Fig. 5 bars may include them; the origin is not stated.

**Strongest reading.** A common fixed-B0′ refit is a reasonable way to compare B0 across datasets; its uncertainty is not given, and for the end members the comparison is cross-laboratory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12–13, Table I; C-002
- **Would settle it:** B0 with uncertainty from each P–V dataset and γT recomputed over that range.
- **Summary:** A fixed-B0′ refit is sensible but unquantified; B0 spreads between sources of about 25 % are not carried.

### C-06: γT determined as a function of composition

**Claim (verbatim).** "the corresponding Grüneisen parameters for the three observed Raman-active modes (…) as a function of composition were determined" (Abstract)

**Internal evidence.** Table I and Fig. 5 have five compositions, of which three (x = 0.2, 0.7, 0.9) were measured under pressure here and two (x = 0, 1) come from other laboratories and samples ([33], [32] for the Raman slopes, [34], [35] for B0), possibly in other pressure media and with other pressure scales (not checked: sources unopened). So the "function of composition" has three own points and no data at x = 0.5 or 0.8, where ambient spectra exist. The slopes ∂ω/∂P come from second-order fits over 0–7 GPa (eight points for x = 0.7; the number for x = 0.2 and 0.9 is not stated); for x = 0.7 only two points lie below 2.5 GPa (Fig. 4b), and the fitted range includes the pressure of an electronic topological transition that [18] (opened) reports at 3.6 GPa for Bi2Te3 with a new Raman mode near 107 cm⁻¹; the other Raman study of Bi2Te3 [33] (cited in [18]) does not see the new mode. No sign of such a mode is visible at the selected pressures of Fig. 3 for x = 0.2 and 0.9, but the paper does not discuss it. No repeat DAC runs are reported (P-20).

**Literature.** C-002 above; [33] and [32] unopened (C-003, C-015).

**Alternatives.** Between-laboratory offsets in the end members; sample-to-sample variation; effect of the transition on the fitted α.

**Standard practice.** Replicate runs, a stated pressure uncertainty, the same medium for compared datasets (P-24, P-26, P-27).

**Strongest reading.** γT of three modes at three compositions measured here, with two literature end members for context.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 4b, Fig. 5; C-002
- **Would settle it:** pressure runs at x = 0.5 and 0.8 and repeats at x = 0.7; end members measured in the same medium.
- **Summary:** Three own compositions plus two literature end members, with fits that cross a reported transition and no repeats.

### C-07: A1g1 and Eg2 γT peak at x = 0.7

**Check.** Table I: A1g1 2.72, 2.59, 3.19, 2.70, 2.50; Eg2 1.55, 1.48, 1.83, 1.47, 1.00 for x = 0, 0.2, 0.7, 0.9, 1. The x = 0.7 values are the highest of the five compositions for both modes, by 0.5–0.6 (A1g1) and 0.35 (Eg2) over x = 0.2 and 0.9, against plotted bars of about ± 0.11 and ± 0.07 (Fig. 5). These differences are 4–5 times the bars, so within the plotted uncertainty the statement holds for the compositions measured. It is a maximum among five points, with nothing at x = 0.5 or 0.8, so its location between 0.2 and 0.9 is not determined (C-09 treats the implication). The slope feeding A1g1 and Eg2 at x = 0.7 (4.87, 4.52) is 14–36 % above those at x = 0.2 and 0.9 (3.57, 4.29; 3.34, 3.80), a large jump over a small change of composition. (P-11, P-21, P-23)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Highest of the five compositions for A1g1 and Eg2 by 4–5 times the plotted bars; sampling is coarse.

### C-08: A1g2 γT "practically composition independent"

**Claim (verbatim).** "while the one of the … appears practically composition independent" (p. 13)

**Internal evidence.** Table I A1g2 γT: 0.99, 1.06, 0.74, 0.98, 0.66. The value at x = 0.7 is 25–30 % below the neighbours (1.06 and 0.98) and x = 1 is 33 % below x = 0; the plotted bars are about ± 0.05 (Fig. 5), so the range 0.66–1.06 is about eight times the bar. A1g2 has its minimum where A1g1 and Eg2 have their maxima. The statement is contradicted by Table I and Fig. 5.

**Literature.** None needed: a matter of reading the paper's own table.

**Alternatives.** None; the numbers are as printed.

**Standard practice.** Text should match the figure (P-18).

**Strongest reading.** A1g2 γT is flat between x = 0 and x = 0.2 and 0.9, and is lower at x = 0.7 and x = 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 5
- **Would settle it:** none needed; the text should say that A1g2 γT is lowest at x = 0.7 among the measured compositions.
- **Summary:** Table I gives A1g2 γT from 1.06 to 0.66 with a dip at x = 0.7, not composition independence.

### C-09: "Clear maximum" of the average γT at x = 0.7

**Claim (verbatim).** "The average Grüneisen parameter exhibits a clear maximum for BST-07."

**Internal evidence.** The average is the unweighted mean of the three modes (the paper does not say so). From the printed Table I γT entries: 1.753, 1.710, 1.920, 1.717, 1.387 for x = 0, 0.2, 0.7, 0.9, 1 (1.757, 1.711, 1.922, 1.717, 1.389 if recomputed from B0, ω0 and the slopes); the plotted values (Fig. 5) are 1.75, 1.71, 1.92, 1.72, 1.42. The x = 0.7 value is 0.21 (12 %) above the mean of the neighbouring x = 0.2 and 0.9 values. The Fig. 5 bars on the average are about ± 0.14–0.15, so the difference from either neighbour is about one combined standard deviation (√(0.15² + 0.14²) ≈ 0.20). The bar on the average is about twice the arithmetic mean of the three mode bars (about ± 0.07) and no combination rule is stated, so I cannot say whether the bars are reliable. Phase 7 check: the quadrature sum of the three mode bars (√(0.11² + 0.07² + 0.05²) = 0.14) matches the plotted average bar, while the error of a mean of three independent values would be that sum divided by three, about 0.05; on that reading the 0.21 difference is about three combined standard deviations (0.21/√(0.05² + 0.05²) = 3.2; 3.6 against the mean of both neighbours). Which reading the authors used cannot be told from the paper; so "about one standard deviation" is what the plotted bars give, and about three is what the mode bars would give. Neither includes B0, replicate runs or the sample-to-sample scatter that the 14–36 % slope jumps between neighbouring compositions (C-07) suggest. The maximum is carried by A1g1 (+0.18 to the average) and Eg2 (+0.12), against a drop from A1g2 (−0.10); a different choice of weights would move it (for A1g1 and Eg2 alone the contrast is larger; adding the acoustic modes, which the paper says matter most for conduction, is not possible with these data). The x = 0.5 and 0.8 compositions are missing, so "maximum for BST-07" means "highest of the five". "Clear" is not supported by the plotted bars and the bar rule is unstated.

**Literature.** [13] (C-001, content unverified) reports macroscopic Grüneisen parameters of about 1.5 (Bi2Te3) and 1.7 (Sb2Te3) per its abstract as quoted in a web-search excerpt; if so, the macroscopic γ is larger for Sb2Te3, the opposite order to the three-mode average here (1.76 against 1.39–1.42), which suggests the Raman-mode average is not a proxy for macroscopic γ. This is context only, not a basis.

**Alternatives.** Within-laboratory slope scatter, B0 errors, and effects of an electronic topological transition on the fitted slope; none excluded by replicates.

**Standard practice.** An effect claimed as "clear" should exceed its uncertainty, with effect sizes and a stated combination rule (P-21, P-22, P-4).

**Strongest reading.** The mean of the three mode γT is highest at x = 0.7 among the five compositions, by about 12 % over the two nearest, which is one standard deviation on the plotted bars (about three if the mode bars are propagated).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 5, Table I
- **Would settle it:** x = 0.5 and 0.8 pressure runs, repeat runs at each composition, and γT uncertainties from the fits and B0, with a stated averaging rule.
- **Summary:** Highest three-mode mean of five compositions, by about one plotted bar (about three if the bar is not divided by three); "clear" and the location are not shown.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06 (C-09), C-08 (D-05), C-09 (D-02, D-04)
- Registry changes made in this phase: none
