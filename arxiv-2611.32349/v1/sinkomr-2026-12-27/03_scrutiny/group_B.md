# Scrutiny, group B: WAXS

### B-01: stable WAXS at 98 Gy/s

**Check.** Vector read-out: all ten curves agree to within 0.03 of the peak height above the 1.25 Å^-1 level, and the main-band change from first to last block is +0.001. "Lowest" is a wording slip: 24 Gy/s is lower (Table 1), and at 24 Gy/s Fig. 3A shows a small shift (-0.0027 Å^-1) (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The vector WAXS curves change by no more than about 3 % of the peak height over time.

### B-02: water peak falls and shifts

**Check.** Vector read-out: main-band height falls monotonically by 0.22 (409) and 0.26 (1704) of the first-block peak height; a parabola fit moves the maximum by -0.018 and -0.025 Å^-1 (Fig. 3A, Lorentzian fit: -0.022 and -0.033). The "narrows" part is judged separately in B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3A
- **Summary:** Height and position changes are clear in the vector data at 409 Gy/s and above.

### B-03: water peak narrows

**Claim (verbatim).** "The primary maximum decreases and narrows over time" (Results, p4)

**Internal evidence.** No width is given. Re-fitting the vector curves for q > 1.6 Å^-1 (first to last block, 409 Gy/s): Lorentzian plus constant gives HWHM 0.38 to 0.41 Å^-1 (broader); plus linear background 0.35 to 0.32 (narrower). At 1704 Gy/s: 0.38 to 0.42, and 0.31 to 0.27.

**Literature.** None needed.

**Alternatives.** A changing sloping background alone alters the apparent width.

**Standard practice.** Report the fitted width with the background model (P-5).

**Strongest reading.** The peak shape changes; narrowing is model dependent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Widths from a stated peak-plus-background model after empty-cell subtraction.
- **Summary:** No width is reported, and the sign of a width change depends on the assumed background.

### B-04: low-q WAXS rise

**Claim (verbatim).** "Additionally, a general increase in the range of 1.2 Å−1 < q < 1.6 Å−1 is observed." (Results, p4-5; Summary, p8; Fig. 2)

**Internal evidence.** The sentence covers 409 and 1704 Gy/s. Vector read-out of the 1.22-1.55 Å^-1 band, first to last block, in units of the peak height: +0.085 at 1704 (monotonic), +0.008 at 409 (at most +0.016 in any block), +0.003 at 98 Gy/s; the block-to-block scatter of the control is up to 0.007. At 409 Gy/s the water peak falls by 0.22 with essentially no low-q rise. The 835 Gy/s WAXS curves are not shown (P-7, P-9).

**Literature.** None needed.

**Alternatives.** Changes in background or normalization, or in window or gas scattering, at one spot.

**Standard practice.** Difference curves with error estimates and background subtraction (P-2, P-5).

**Strongest reading.** At 1704 Gy/s, in one series, WAXS intensity at 1.2-1.6 Å^-1 rises with time.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Background-subtracted difference curves for every dose rate, with repeats.
- **Summary:** The rise is clear only at 1704 Gy/s; at 409 Gy/s it is marginal, about a tenth as large.

### B-05: 1.3 Å^-1 feature

**Claim (verbatim).** "The small peak in this region, located at q ≈ 1.3 Å−1 is associated to the polymer building blocks rather than water." (Results, p5; Fig. 2)

**Internal evidence.** The feature is present unchanged at 98 Gy/s. No reference, background or concentration series is given.

**Literature.** None cited.

**Alternatives.** Polyimide windows, air path or detector features; a 4 % polymer is expected to contribute weakly (P-3).

**Standard practice.** Empty-cell and solvent patterns.

**Strongest reading.** A small feature at 1.3 Å^-1 exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Empty-cell and water-only WAXS on the same setup.
- **Summary:** No empty-cell, buffer or window measurement shows that the feature comes from the polymer.

### B-06: slope divided by dose rate

**Claim (verbatim).** "If the values of the slopes are divided by the respective dose rate, this dependence disappears, as shown in the inset." (Results, p5; Fig. 3B)

**Internal evidence.** Slopes from Fig. 3B (vector), in 1e-5 Å^-1 s^-1: -0.22 (24 Gy/s), 0.00 (98), -2.36 (409), -3.41 (835), -3.39 (1704). Divided by dose rate, in Å^-1 Gy^-1: -9.0e-8, 0.0, -5.8e-8, -4.1e-8, -2.0e-8. Between 409 and 1704 Gy/s m/D changes by a factor 2.9, and m is the same at 835 and 1704 although the dose rate doubles. The inset is drawn on an axis of order 1e-5, so values of order 1e-8 all sit at zero (P-6, P-7).

**Literature.** None needed.

**Alternatives.** None: this is arithmetic on the plotted values. The error bars in Fig. 3B are a few per cent to ten per cent, far smaller than the differences.

**Standard practice.** Plot m/D on its own scale.

**Strongest reading.** The slope grows from about zero to 409 Gy/s and saturates above about 835 Gy/s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3A, 3B
- **Would settle it:** Replot the inset with its own scale.
- **Summary:** The paper's own slopes give m/D varying from about -9 to -2 x 1e-8; the inset axis is over 100 times too coarse to show it.

### B-07: shift correlated with dose rate

**Claim (verbatim).** "This demonstrates that the q-shift observed in the WAXS maxima is directly correlated with the applied dose rate." (Results, p5)

**Internal evidence.** See B-06. A positive association exists between 98 and 835 Gy/s; 24 Gy/s shifts more than 98 Gy/s, and 835 and 1704 Gy/s give nearly identical curves (largest difference 0.0009 Å^-1). The "direct correlation" rests on the inset (B-06). One spot per condition.

**Literature.** None needed.

**Alternatives.** Saturation may mean that another quantity (accumulated dose, gas formation, water displacement) controls the shift (P-4).

**Standard practice.** Repeats at each rate and a dose-axis plot (P-9).

**Strongest reading.** A time-dependent shift appears at 409 Gy/s and above (nominal values, A-03), larger at 835 than at 409 Gy/s and unchanged at 1704.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3A, 3B
- **Would settle it:** Repeated series at each rate, plotted against both time and dose.
- **Summary:** The shift rate grows with dose rate up to about 835 Gy/s but is not proportional to it and does not grow beyond.

### B-08: crystalline PEG reflections

**Claim (verbatim).** "crystalline PEG exhibits Bragg peaks at q ≈ 1.35 Å−1 and q ≈ 1.6 Å−1, which relate to the (210) and (032)* reflexes." (Results, p5)

**Internal evidence.** None; the statement is imported.

**Literature.** Both sources were not opened [C-005, C-006]. From recollection (unverified), the strong monoclinic PEO reflection near 1.35 Å^-1 is indexed (120), not (210).

**Alternatives.** Not applicable.

**Standard practice.** Quote indices as in the source.

**Strongest reading.** Crystalline PEG has strong reflections near these q values (recollection).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p5; C-005; C-006
- **Would settle it:** A check of the indices against Ref. 25.
- **Summary:** Neither source could be opened; the first index is probably (120), from recollection only.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
