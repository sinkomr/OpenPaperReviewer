# Group E: Nanogap (Type-B) arrays

### E-01: Gaps in Type-B arrays

**Check.** Fig. 4 shows the gaps at alternate junctions in three junctions of each design. Gap sizes and their spread are not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 shows gaps at every other junction in both designs.

### E-02: BI against AI resistance

**Claim (verbatim).** "the Rj values of the Type-BI arrays are approximately a factor of two larger than those of the Type-AI arrays" (Sec. 3.1.3, p. 14, Fig. 5a)

**Internal evidence.** 6.0/3.75 = 1.6 at 400 µC/cm², 2.8/1.8 = 1.55 at 1300, about 1.85 at 1000.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Quote a range.

**Strongest reading.** BI arrays are 1.5 to 1.85 times more resistive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Tabulated values.
- **Summary:** Plotted ratios are about 1.5 to 1.85.

### E-03: SQUID halving

**Claim (verbatim).** "This behaviour is indeed observed when comparing the average Rj values of the Type-BI and Type-BII devices" (Sec. 3.1.3, p. 14, Fig. 5a)

**Internal evidence.** 4.35/6.0 = 0.73 at 400 µC/cm², 1.85/2.8 = 0.66 at 1300.

**Literature.** Not needed.

**Alternatives.** Unequal junctions in the SQUID loops, or a series term.

**Standard practice.** State the measured ratio.

**Strongest reading.** BII resistance is lower than BI, by less than the factor of two expected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Area measurements of both designs.
- **Summary:** BII/BI is about 0.65 to 0.75, not one half.

### E-04: Resistance increase from gaps

**Claim (verbatim).** "The observed increase in Rj is therefore most naturally attributed to the presence of the nanoscale gaps in the Type-B geometry, which modify the effective tunnel-barrier properties." (Sec. 3.1.3, p. 14)

**Authors' reply.** A parallel pair should show half the single-junction resistance, but Type-BII is close to Type-AI, so its junctions too are raised, by about a factor of two (p. 14; Fig. 5a). The paper also calls the 1 to 4 Å/s difference, comparable to run-to-run variability, "modest" (p. 6), smaller than the 1.5 to 1.85 seen here. Both points favour a real effect of the Type-B geometry; they do not isolate the gaps from the other differences.

**Internal evidence.** The paper states that A and B were fabricated in separate runs. Fig. 1 gives BI 400 nm islands, no excess strips and a 100×200 nm² nominal junction, against 800 nm and 100×100 nm² for AI, while Fig. 5 labels the set 100×100 nm².

**Literature.** Not needed.

**Alternatives.** Run-to-run oxidation; different junction overlap area in the parallel geometry.

**Standard practice.** Gap and no-gap junctions on one chip.

**Strongest reading.** Junctions made in the Type-B geometry are more resistive than the Type-AI junctions of another run; gaps are a likely but not isolated cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1.3, Figs. 1, 5a
- **Would settle it:** Co-deposited arrays of both orientations with measured areas.
- **Summary:** Both Type-B designs are more resistive than expected, but run, island geometry and metal strips also differ from Type-AI.

### E-05: Three critical voltages

**Check.** The peaks in Fig. 5c and steps in Fig. 5b sit at these voltages within reading accuracy. These are single arrays without uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b,c
- **Summary:** Match the steps and dI/dV peaks in Fig. 5b,c; one array of each type.

### E-06: Asymmetric switching

**Claim (verbatim).** "the pronounced asymmetry (diode-like behaviour) exhibited by the Type-B arrays indicate that the nanoscale gaps substantially modify the local transport properties of the junctions." (Sec. 3.1.3, p. 16)

**Internal evidence.** BI: +5.4 and -4.6 mV. BII: +0.72 and -0.68 mV.

**Literature.** Ref. [15] describes switching distributions of a few per cent in hysteretic devices [C-001].

**Alternatives.** Sweep-direction hysteresis, switching statistics, offset-charge rearrangement, bias asymmetry.

**Standard practice.** Repeat sweeps in both directions on several devices.

**Strongest reading.** One BI array shows asymmetric thresholds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** Switching histograms for both polarities.
- **Summary:** One trace each; asymmetry is about 17 % for BI and 6 % for BII, with no repeat sweeps.

### E-07: Gaps change the scaling

**Claim (verbatim).** "In contrast, the deliberate introduction of nanoscale gaps into the junctions introduces additional junction-to-junction structural variations that systematically modify the normalized scaling behaviour." (Abstract)

**Internal evidence.** Fig. 5d shows BI and BII above the AI data at low w; this is clear beyond digitisation error. The two gap designs differ strongly from each other (BI has slope 0.54, BII 1.74), and Type-B differs from Type-A in run, island length, strips and, for BI, nominal area. No gap-free Type-B or graded-gap series exists.

**Literature.** Ref. [15] reported significantly reduced critical voltages in SQUID chains compared with single-junction chains [C-001]; here BI, a single-junction chain, sits high, so that does not explain BI.

**Alternatives.** Run-to-run disorder, geometry-dependent capacitance, or BI junction yield and inhomogeneity unrelated to gaps.

**Standard practice.** A control that differs only in the gap.

**Strongest reading.** The two Type-B designs of one run scale differently from the Type-A arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 5d
- **Would settle it:** Same-chip arrays with and without gaps, ideally with graded gap size.
- **Summary:** Type-B data clearly differ from Type-A, but gaps are not isolated from other differences and their variation is not measured.

### E-08: Interchanged intervals

**Claim (verbatim).** "Comparing the Type-AI and Type-BI arrays over the Bloch-bandwidth interval −4.22 ≲ ln(w) ≲ −2.37, the corresponding local logarithmic slopes are found to be" (Sec. 3.1.3, p. 16)

**Internal evidence.** Table 3: BI spans ln w -3.05 to -1.33, BII -4.22 to -2.37. The slopes 0.54 (BI) and 1.75 (BII) are reproduced only with the five points of each family (0.54 ± 0.11, 1.74 ± 0.07). The accompanying AI slopes (2.36, 2.38) were not reproduced over either interval (2.7 and 2.3, ±0.2).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Give intervals matching the data.

**Strongest reading.** Each Type-B slope is correct over that family's own range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3, Fig. 5d
- **Would settle it:** Correct the intervals and recompute the AI slopes.
- **Summary:** The stated interval holds only two BI points; it is the BII range, and the BI range is given to BII.

### E-09: BI has larger critical voltages

**Claim (verbatim).** "This interpretation is consistent with the substantially larger critical voltages observed for the Type-BI arrays." (Sec. 3.1.3, p. 16)

**Internal evidence.** At ln w = -3.05 BI has ln v ≈ -5.0 against about -7.2 for AI; at -1.33 about -3.95 against about -3.3.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the range.

**Strongest reading.** BI is higher than AI over the low-w part of its range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** Devices of both types at matched w.
- **Summary:** Scaled BI values exceed AI only below about ln w = -1.9 and fall below it above.

### E-10: BI fit fails

**Check.** Refitting gives R² < 0 with Λ running to the largest value tried. α = 4/(3 - 2K) cannot go below 4/3 for K ≥ 0, so a slope of 0.54 is outside the model. The reference to Fig. 5(c) should read 5(d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5d, Eq. 4
- **Summary:** Reproduced: no Λ fits, since the slope is below the model's minimum of 4/3. The panel meant is 5(d).

### E-11: BII renormalised stiffness

**Claim (verbatim).** "the nanoscale gaps renormalise the collective depinning response while remaining within the regime over which the pinned Luttinger-liquid description provides a physically meaningful interpretation." (Sec. 3.1.3, p. 16)

**Internal evidence.** Keff = 0.33 follows from αeff = 1.75 through Eq. 6, which is not the model's K (C-06). The arithmetic also disagrees: Eq. 6 gives 0.36 for 1.75, not 0.33. A refit gives R² = 0.995 with Λ ≈ 9.4 and a smaller prefactor, so the BII data do not by themselves require a renormalisation.

**Literature.** Ref. [15] notes a possible non-trivial interplay of flux and charge in SQUID chains [C-001].

**Alternatives.** Different effective Λ or prefactor in SQUID chains.

**Standard practice.** Fit with K(w).

**Strongest reading.** BII data are compatible with Eq. 4 with different parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Eqs. 4-6, Fig. 5d
- **Would settle it:** Independent Λ for BII.
- **Summary:** Rests on reading Eq. 6 as a stiffness; BII data are fitted well by Eq. 4 with a different Λ.

### E-12: Table 3 inference

**Claim (verbatim).** "These observations further indicate that the distinct critical-voltage scaling exhibited by the nanogap devices cannot be explained solely by changes in the microscopic electrodynamic properties of the arrays." (Sec. 3.1.3, p. 17, Table 3)

**Internal evidence.** Table 3 uses one Λ for all three designs, so its ΔK0 values again only reflect the ln w mismatch of the pairing. A difference in capacitance to ground between designs, the obvious electrodynamic change, is excluded by assumption.

**Literature.** Not needed.

**Alternatives.** A different Λ for Type-B arrays.

**Standard practice.** Measure Λ per design.

**Strongest reading.** Nothing about electrodynamic differences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Eqs. 1-3, Table 3
- **Would settle it:** Gate periodicity or independent capacitance for each design.
- **Summary:** K0 at matched ln w is fixed by definition and cannot show whether electrodynamic properties changed.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07
- Registry changes made in this phase: none
