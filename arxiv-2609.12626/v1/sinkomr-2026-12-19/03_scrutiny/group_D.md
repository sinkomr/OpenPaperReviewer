# Group D: Quantification and conservation of lithium

Same reading method and uncertainties as in group C (integrals ± 10 x 10^15 at/cm^2, i.e. about ± 2% of the 520 x 10^15 inventory). Red minus black: gain 58, loss 53. Green minus black: gain 22, loss 33. Blue minus black: gain 23, loss 44 (all x 10^15 at/cm^2, ± 10).

### D-01: 9.3% of the Li is redistributed

**Claim (verbatim).** "an applied bias of ±1 V results in a reversible redistribution of approximately 9.3% of lithium in the interface region" (abstract, p. 2; p. 5: "approximately 9.3% of the total lithium content in the system")

**Internal evidence.** The derivation of 9.3% is not shown: no window, no uncertainty. Recomputed from Fig. 3: the gain (58) and loss (53) of the +1 V profile against the first 0 V profile are 11% and 10% of the ERDA inventory (520), reading uncertainty ± 2 percentage points; 9.3% is consistent with that, as a fraction of the ERDA-integrated Li. Three limits follow. (i) The same comparison between the two nominal 0 V profiles gives a gain of 4% and a loss of 6% of the inventory (blue against black: 4% and 8%), so the scatter between unbiased profiles is of the order of half the quoted effect, and the 9.3% has an unquantified uncertainty of several percentage points. (ii) The effect is seen at +1 V only; at −1 V the profile equals the 0 V ones (C-04), so "±1 V" is not shown. (iii) The abstract says "in the interface region" and the text and conclusion say "of the total lithium content"; the redistributed Li spans most of the stack (C-02), so the two denominators differ.

**Literature.** None needed.

**Alternatives.** Beam-induced drift and run-to-run scatter, as in C-01.

**Standard practice.** An effect size with an interval, stated integration windows and repeats (P-3, P-4, P-21, P-22).

**Strongest reading.** About 10% (8 to 12%) of the Li inventory integrated from the ERDA profile appears in different depth ranges in the +1 V profile than in the first 0 V profile; one comparison, no uncertainty, at +1 V only.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3, p. 5, abstract
- **Would settle it:** the integration windows and the fraction with uncertainty from repeated profiles at +1 V, at −1 V and at 0 V.
- **Summary:** About 10% of the ERDA Li inventory differs between the +1 V and 0 V profiles, but the 0 V repeats differ by 4 to 8%, the −1 V effect is absent and the denominator varies.

### D-02: Total Li content conserved

**Claim (verbatim).** "Integration of the lithium signal across the LCO and LAGP layers shows that the total lithium content remains constant within experimental uncertainty." (p. 5; abstract: "while conserving its total content")

**Internal evidence.** No window and no uncertainty are given. From Fig. 3, the inventory over the plotted 0 to 6500 range is black 520, red 524, green 509, blue 498 (± 10): constant to about ± 4%. Over the LCO and LAGP layers only (up to ~3500 x 10^15 at/cm^2) the red profile is lower than black by about 40 x 10^15, i.e. 8%: the paper's own description of the window gives a loss. The conserved total therefore includes Li in the 3500 to 6500 range, where Fig. 2 places Fe2O3, the lower Cu collector and the substrate (D-03). The inventory also reads lower after the +1 V profile (524, then 509 and 498), a fall of about 5% that is about twice the reading uncertainty and is not monotonic over all four profiles.

**Literature.** None needed.

**Alternatives.** Cumulative beam loss (the 4 to 5% fall), a different integration window, or reading noise.

**Standard practice.** State the window, repeat the integration and give the uncertainty (P-3, P-11, P-22).

**Strongest reading.** The ERDA Li inventory over the plotted 0 to 6500 range is the same in the four conditions to about ± 4%; it is not conserved within the LCO and LAGP layers alone.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3, p. 5
- **Would settle it:** the inventory in each stated window for each profile, with uncertainty, and a post-bias NDP measurement of the total.
- **Summary:** The full-range Li inventory agrees to about 4% across conditions, but the stated LCO+LAGP window gives an 8% loss at +1 V.

### D-03: No Li lost into the collector or substrate

**Claim (verbatim).** "The applied electric field therefore does not extract lithium from the analyzed structure or induce measurable lithium losses into the current collector or substrate." (p. 5)

**Internal evidence.** The excess Li under +1 V is at 3500 to 6500 x 10^15 at/cm^2 (+45), with +30 at 4000 to 5000. In Fig. 2 the lower Cu collector peaks at 4080 (35.8 at.%, width ~1000) and Al rises from ~4000, so that is the depth range of the collector and the substrate. The red curve is still above the others at the end of the plot (about 2 at.% against about 1.6 at 6000 to 6500, rising to about 3 at the last points) and ends at the axis limit. NDP was not repeated after bias, so the post-bias total is not measured independently. The depth resolution (B-04) does not allow the ERDA profile to say whether the Li at 4000 to 5000 is in Fe2O3, in Cu or at the Cu/Al2O3 boundary.

**Literature.** [13] (C-001) reports a significant loss of Li-Li and He-Li coincidence counts from multiple scattering in the battery sample (coincidence ERDA, abstract level); it gives no figures for this geometry.

**Alternatives.** The Li is in the Fe2O3 anode (an ordinary battery outcome); at the Fe2O3/Cu interface; or in the Cu collector.

**Standard practice.** An independent post-bias total (P-13, P-26).

**Strongest reading.** Within the ERDA window, the Li total is unchanged to about ± 4%; the figure places the excess in the same depth range as the lower Cu collector and substrate and cannot exclude it from them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2 and 3, p. 5
- **Would settle it:** NDP on the same sample after the bias sequence, and a depth profile of Li with the Fe, Cu and Al signals overlaid at a resolution that separates the Fe2O3 from the collector.
- **Summary:** The +1 V Li excess lies at the depths of the lower Cu collector and substrate, and no post-bias total is measured.

### D-04: 2.06 x 10^15 Li atoms per cm^2

**Claim (verbatim).** "Based on the lithium areal density calibrated by the NDP method, this fraction represents 2.06 × 1015 Li atoms per cm−2." (p. 5)

**Internal evidence.** The arithmetic is right: 0.093 x 2.21 x 10^16 = 2.06 x 10^15 cm^-2. The inputs are not consistent. The 9.3% is a fraction of the ERDA inventory of Fig. 3, which integrates to 5.2 x 10^17 cm^-2, so 9.3% of it is 4.8 x 10^16 cm^-2, and the profile differences give 5.1 to 5.6 x 10^16 (mean of gain and loss, 58 and 44 to 53 x 10^15, by two readings). Multiplying the ERDA-derived fraction by the NDP total therefore understates the amount the paper's own profile moves by a factor of 23 to 27 (about 20 to 30 with the reading uncertainty). Either the NDP total, or the ERDA concentration scale, or the depth scale is off by that factor (A-04, B-05); the paper does not say which. Order of magnitude: 5 x 10^16 Li cm^-2 is 3.1 x 10^22 Li cm^-3 x 16 to 18 nm of LCO, a tenth of the Li in a ~170 nm LCO layer; 2.06 x 10^15 is 0.7 nm.

**Literature.** None needed.

**Alternatives.** A misprint in the NDP value (a factor of 10 would not remove the gap); different sample spots for NDP and ERDA; an NDP number that is the 6Li areal density and not the total (dividing by the natural 6Li abundance, about 7.5%, recalled and not checked, gives about 2.9 x 10^17 and leaves a factor of about 1.7; the paper says "total lithium" and gives no abundance).

**Standard practice.** Absolute scales from two methods should be shown to agree on the same sample (P-4, P-17, P-26, P-29).

**Strongest reading.** The ERDA profile in Fig. 3 moves about 10% of its own Li inventory; the absolute figure derived by scaling with the NDP total is not consistent with that profile.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3, p. 4, p. 5
- **Would settle it:** an NDP and ERDA measurement on the same spot, and the layer thicknesses and densities.
- **Summary:** The 2.06e15 cm^-2 conflicts by a factor of about 25 with the paper's own ERDA Li profile; the relative 9.3% stands in a narrower form.

### D-05: Reversible ionic charge of 1.7 x 10^-5 C

**Claim (verbatim).** "equivalent to a reversible ionic charge of 1.7 ×10−5 C" (p. 5)

**Internal evidence.** Recomputed: 2.06 x 10^15 cm^-2 x 0.05 cm^2 (5 mm^2) = 1.03 x 10^14 atoms, times 1.602 x 10^-19 C = 1.65 x 10^-5 C, as printed. It inherits the factor of D-04: with the ERDA-based 4.7 to 5.6 x 10^16 cm^-2 the charge is 3.8 to 4.5 x 10^-4 C (5.6 x 10^16 x 0.05 x 1.602 x 10^-19 = 4.5 x 10^-4 C), 23 to 27 times larger. No current, charge or capacity is measured in the paper, so the number is a conversion of an atom count and not a charge that was observed passing. The paper calls it "physically significant" without a comparison.

**Literature.** None needed.

**Alternatives.** None for the arithmetic.

**Standard practice.** Compare the converted charge with the measured transient (P-15, P-27).

**Strongest reading.** 1.7 x 10^-5 C is the Li count of D-04 expressed as charge; the D-04 count is inconsistent with Fig. 3, and no measured charge exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 5; Fig. 3
- **Would settle it:** the current-time record during the bias, integrated, against the Li count.
- **Summary:** The charge is a conversion of D-04 (23 to 27 times too small by Fig. 3) and no charge was measured.

### D-06: Only a limited mobile population; the rest immobile

**Claim (verbatim).** "the interface selects only a limited population of mobile lithium ions, while the majority of lithium remains immobile on the timescale of the experiment" (p. 6)

**Internal evidence.** The profiles show a net change of about 10% of the Li; that cannot say that the other 90% is immobile, because ions that exchange positions leave the profile unchanged. The timescale of the experiment (bias time, measurement time) is not given. No mobility measurement is made.

**Literature.** None needed.

**Alternatives.** Equilibrium: the net change reflects the field-induced gradient, not the mobile fraction.

**Standard practice.** Time-dependent profiles or an isotopic tracer (P-27, P-28).

**Strongest reading.** At most about 10% net of the Li changed position between the 0 V and +1 V profiles; mobility is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 6 (no timescale)
- **Would settle it:** profiles after different bias times, or a 6Li/7Li exchange experiment.
- **Summary:** A net 10% change does not show that the other 90% is immobile, and the timescale is not stated.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: D-04 set to non-headline (the abstract and conclusion carry D-01's 9.3%, not this derived absolute number).
