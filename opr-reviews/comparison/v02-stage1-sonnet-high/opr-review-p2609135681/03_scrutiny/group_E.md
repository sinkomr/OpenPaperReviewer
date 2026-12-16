# Group E: Characteristic temperature T0, Tc and the decoupling claim

### E-01: T0 increases monotonically with R□ over four orders of magnitude

**Claim (verbatim).** "with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude" (Abstract; Sec. III p5; Fig. 7)

**Internal evidence.** Fig. 7 (25 films, three power densities) shows T0 rising from ≈5e-5 K (R□ ≈ 20 Ω/□) to ≈0.65 K (R□ ≈ 700 Ω/□): 4.1 decades in T0 over 1.5 decades in R□ (a log-log slope of ≈2.7). The trend is clear. "Monotonically" is not literally true of the scatter: at R□ ≈ 550 to 650 Ω/□ T0 ranges from ≈0.065 to ≈0.65 K (one decade) and at ≈200 Ω/□ from ≈2e-3 to ≈1e-2 K. The "four orders of magnitude" belongs to T0, not R□ (see A-04). T0 is a slope of ln R against T^-1/4, so with a fixed small fractional change in R over the window, a correlation between T0 and R□ is expected for any smooth R(T); the correlation is not independent of the analysis. The values themselves are subject to D-04 (T0 ≪ T), and the fit window is 15 to 50 K or 5 to 50 K (D-05).

**Literature.** None needed beyond the standard definition of T0.

**Alternatives.** A smooth, small temperature coefficient of resistance that grows with R□ would give the same trend without hopping.

**Standard practice.** Uncertainties on T0 and a stated fit window (P-3, P-18, P-23).

**Strongest reading.** T0, the slope parameter of the T^-1/4 fit, rises with R□ across 25 films with up to a decade of scatter at fixed R□.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** T0 with uncertainties for each film in a table, with a fixed stated fit window.
- **Summary:** A rising T0-R□ trend with up to a decade of scatter over 1.5 decades of R□.

### E-02: T0 spans ~1e-5 to ~1e-1 K

**Check.** Fig. 7 shows T0 from ≈5e-5 K to ≈0.65 K: 4.1 decades, so "nearly four orders" holds, but the end points (1e-5 and 1e-1 K) are off by factors 5 and 6.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 7 axis
- **Summary:** The span matches; the quoted end points differ from Fig. 7 by factors 5 to 6.5.

### E-03: Larger T0 means smaller localization length

**Check.** In the Mott model T0 ∝ 1/(N(EF)ξ³), so larger T0 means smaller ξ; that is the textbook relation (C-011, not opened). It is correct within the model, but the paper gives no ξ_loc. My estimate (D-04) is that these T0 give ξ_loc of tens to hundreds of nanometres, so the relation is applied where VRH is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 7; C-011
- **Would settle it:** an independent localization length (for example from magnetoresistance).
- **Summary:** True inside the Mott model, which D-04 does not establish.

### E-04: T0 scaling confirms disorder-driven localization

**Claim (verbatim).** "the monotonic scaling of the characteristic hopping temperature T0 with sheet resistance confirms disorder-driven localization as the governing mechanism in the normal state" (Conclusion p6)

**Internal evidence.** The scaling is a correlation (E-01) between two outputs of the same resistance measurement (T0 from the slope of ln R(T), R□ from R at one temperature), so it cannot by itself confirm a mechanism. It rests on D-04 (T0 ≪ T), on a scatter of up to a decade, and on no independent disorder measure (kF·l, mean free path, composition). "Confirms" is stronger than "consistent with".

**Alternatives.** Weak localization/interaction corrections and granular tunnelling also scale with R□; fluctuation superconductivity enters near the low end of the fit window. None is separated.

**Standard practice.** Independent evidence for localization (magnetoresistance sign and scale, Hall, dimensional analysis) (P-8, P-13, P-24).

**Strongest reading.** The T^-1/4-slope parameter correlates with R□; the paper shows no measurement that confirms the mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04, E-01
- **Basis:** paper: Fig. 7; paper: Fig. 5
- **Would settle it:** magnetoresistance and Hall data showing localization, with ξ_loc from the data.
- **Summary:** A correlation of two resistance-derived quantities cannot confirm the mechanism.

### E-05: Tc has no systematic dependence on T0

**Claim (verbatim).** "Tc exhibits no systematic dependence on T0" (Abstract; Sec. III p5; Fig. 8)

**Internal evidence.** Fig. 8 shows 17 films, Tc 2.1 to 3.8 K against T0 ≈ 2e-3 to 0.125 K. I digitised the points (±0.05 K, ±10 % in T0): the rank correlation is ≈ -0.06, i.e. no pooled trend. Three limits: (i) only films with Tc above about 1.7 K can appear, so the non-superconducting films and the 4 sccm film (Tc ≈ 0.1 to 0.3 K, Fig. 1), which are the high-R□ end where T0 is largest, are absent; the sample is selected on the quantity plotted; (ii) Tc clusters by power density (≈3.2 to 3.8 K for 2.41 W/cm², ≈2.2 to 2.9 K for 3.29 and ≈2.1 to 2.2 K for the 4.39 W/cm² series), i.e. another growth parameter, not T0, orders Tc, and within the 2.41 W/cm² series Tc falls with T0 (3.8, 3.45, 3.2 K for T0 ≈ 0.06, 0.07, 0.10 K); (iii) Fig. 1 itself shows Tc suppression with rising N2 flow and, by Fig. 7's colour scale, T0 and R□ rise with p(N2), so a Tc-T0 correlation would be expected in the full set. Fig. 8 has 3, 11 and 3 films per power, Fig. 7 has 5, 5 and 15, and Fig. 8's third power (4.39 W/cm²) is not in Fig. 7; it is not stated whether Fig. 8 films are room-temperature only.

**Literature.** Tc suppression with sheet resistance is the standard test for disordered nitrides, and the same group's TiN paper plots Tc scaled by thickness against R□ for several nitrogen flows [C-001]; no Tc-R□ plot appears here.

**Alternatives.** A selection effect from the Tc ≥ 1.7 K cut and confounding by power density.

**Standard practice.** All films shown, with those below the measurement limit marked as upper bounds, and Tc against R□ as well as T0 (P-7, P-12, P-22, P-30).

**Strongest reading.** Among 17 films with Tc ≥ ≈2 K, Tc shows no monotonic dependence on T0 between ≈2e-3 and ≈0.12 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; paper: Fig. 1; paper: Fig. 7
- **Would settle it:** Tc (or its upper bound) against T0 and R□ for all 25 films, with the Tc criterion stated.
- **Summary:** True for the 17 superconducting films with Tc ≥ 2 K; the plotted set excludes the suppressed films.

### E-06: Superconducting and non-superconducting films share one T0-R□ trend

**Claim (verbatim).** "Superconducting samples fall on the same trend as non-superconducting films, indicating that superconductivity emerges from a common disorder-controlled electronic landscape rather than from a distinct transport regime." (Sec. III p5)

**Internal evidence.** Fig. 7 does not mark which films are superconducting, so the statement cannot be read off it. Fig. 8's films (T0 ≥ ≈2e-3 K) are a subset of Fig. 7's range, but with a different power-density set (4.39 versus 4.82 W/cm²). "Common landscape" is not a testable statement as written.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 legend; paper: Fig. 8 legend
- **Would settle it:** Fig. 7 with superconducting films marked.
- **Summary:** Fig. 7 does not distinguish superconducting from other films.

### E-07: Decoupling between localization physics and the superconducting energy scale

**Claim (verbatim).** "indicating a decoupling between localization physics and the superconducting energy scale" (Abstract; Sec. III-IV p5-6)

**Internal evidence.** The inference needs (a) T0 to measure localization (D-04: it does not establish this), (b) Tc to be compared across the whole set (E-05: the set is selected on Tc and Tc is ordered by power density), and (c) an absence of Tc-R□ dependence (not shown; Fig. 1 shows Tc suppression with N2 flow). A lack of correlation inside a narrow, selected range of a parameter that may not represent localization does not show decoupling. The stated mechanism (E-08) is untested.

**Literature.** Suppression of Tc by disorder in thin nitride films is common and is the usual starting expectation [C-001 plots Tc scaled by thickness against R□ for TiN]; no ZrN source reports decoupling. Refs. 32 to 36 on ZrNx hopping are in the list but not cited.

**Alternatives.** Power density or composition sets Tc independently of the T0 fit; T0 does not measure localization; Tc selection effect.

**Standard practice.** A tier-3 claim needs a test that excludes these: Tc and T0 on films that differ only in one parameter, with all films plotted (P-12, P-13).

**Strongest reading.** Within the superconducting films shown, T0 does not rank-order Tc.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 8; paper: Fig. 1; paper: Fig. 7
- **Would settle it:** Tc and R□/T0 for all films (including non-superconducting ones as bounds), at fixed power, with a measured localization length.
- **Summary:** A null correlation in a Tc-selected set, using a T0 that D-04 does not validate, is not evidence of decoupling.

### E-08: Pairing in column interior; hopping through intercolumnar boundaries

**Claim (verbatim).** "Pairing is therefore set by the local environment of the column interior, while hopping transport is governed by the highest-resistance path through the film, namely the intercolumnar boundaries." (Sec. III p5)

**Internal evidence.** C-08 and C-10 give ξ ≈ 5 to 7 nm against columns 21 to 34 nm wide, so a column can hold an order parameter; that does not show pairing is set by the column interior. A film with boundaries that carry most of the resistance (R□ varying 25-fold, B-06) and zero resistance at ≥ 2 K requires strong inter-column coupling, in which case the network and Tc would also depend on the boundary resistance. No measurement addresses the picture (for example columns' local Tc by STM or magnetometry versus transport Tc). If boundaries set the resistance, T0 measures boundary tunnelling and not Mott VRH of extended states, which again points to D-04.

**Literature.** None opened.

**Alternatives.** Percolative superconductivity with Josephson or proximity coupling; composition gradients.

**Standard practice.** A direct test of the picture (P-8, P-13).

**Strongest reading.** The column width exceeds the coherence length, which makes a within-column order parameter possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04, E-07
- **Basis:** paper: Fig. 3d; paper: Fig. 4
- **Would settle it:** local probes (STM, scanning SQUID) of the order parameter within and between columns.
- **Summary:** Ratio of ξ to column width allows, but does not show, the column-interior picture.

### E-09: Resistive transition marks phase coherence, not pairing

**Claim (verbatim).** "in a granular film the resistive transition marks the onset of phase coherence across the columnar array rather than the loss of pairing within columns" (Sec. III p5)

**Internal evidence.** Broadening of R(T) in field (Fig. 4a) is standard in any type-II film (flux motion, fluctuations) and is shown for one film. Nothing distinguishes phase coherence from pair breaking. The statement also undermines the paper's own use of the resistive midpoint as Hc2 for ξ (C-08): if the midpoint marks network coherence, it is not the pair-breaking field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-08
- **Basis:** paper: Fig. 4a; paper: Sec. III p4
- **Would settle it:** I-V or magnetisation measurements showing a Tc, and Hc2, different from the resistive one.
- **Summary:** An untested granular-film interpretation that conflicts with the resistive-midpoint Hc2 used for ξ.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-07 (F-01, F-02)
- Registry changes made in this phase: none
