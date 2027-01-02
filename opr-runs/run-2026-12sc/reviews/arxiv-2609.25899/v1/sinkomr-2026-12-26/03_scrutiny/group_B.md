# Group B: superconductivity

### B-01: transition near 20 GPa, onset Tc about 2.6 K at 65.2 GPa

**Claim (verbatim).** "reveal a superconducting transition that emerges near 20 GPa, with onset Tc increasing to approximately 2.6 K at 65.2 GPa" (abstract)

**Internal evidence.** Fig. 1b,e show resistance drops that grow with pressure in two crystals; the first clear drop is at 22.3 GPa in S#1 (see B-03), and Fig. 4a gives Tc rising from about 1.75 to about 2.6 K, with the two samples agreeing to about 0.3 K where they overlap. Field suppression is shown at 44.3 and 65.2 GPa.

**Literature.** No earlier report found (E-01).

**Alternatives.** A filamentary or impurity phase could give a resistance drop; zero resistance (B-02) and the two crystals argue against an accident of one contact set. No magnetic measurement of volume fraction is given, which is optional for the claim as worded.

**Standard practice.** Onset criterion is named ("normal-state extrapolation"); no pressure calibration is stated (P-3).

**Strongest reading.** As written, with "near 20 GPa" read as between about 16 and 22 GPa at a 1.5 K floor.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b,c,e,f; Fig. 4a
- **Summary:** Two crystals show pressure-induced drops with field suppression and zero resistance at the top pressures.

### B-02: zero resistance above 63 GPa

**Check.** Fig. 1e,f show the 63.3 and 65.2 GPa curves of S#2 reaching zero near 1.7 K, at the bottom of the measured range. One crystal and two pressures (P-8), which the claim's wording fits.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Zero resistance is visible at 63.3 and 65.2 GPa in S#2.

### B-03: downturn at 19.7 GPa

**Claim (verbatim).** "a weak resistance downturn develops at 19.7 GPa near the lowest accessible temperature" (p. 3)

**Internal evidence.** In Fig. 1b the legend colour of 19.7 GPa belongs to a curve that stays within about 0.01 of R/R4K = 1 down to 1.5 K, overlapping the 15.6 GPa curve. The first curve that turns down (to about 0.95) has the 22.3 GPa colour; the next (about 0.85) the 25.5 GPa colour. This was read from the embedded figure image by colour. Fig. 4a nevertheless plots a Tc point at 19.7 GPa.

**Literature.** Not applicable.

**Alternatives.** The legend and curve colours could be mismatched, or the downturn could be smaller than the line width.

**Standard practice.** An enlarged panel of the onset pressures would show it (P-4).

**Strongest reading.** A first clear downturn at 22.3 GPa; anything at 19.7 GPa is at or below about 1 percent and not visible in the figure. A change that small is not excluded, so the figure fails to show the claim rather than contradicting it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 4a
- **Would settle it:** the 15.6, 19.7 and 22.3 GPa data on an expanded R scale.
- **Summary:** The curve coloured as 19.7 GPa shows no visible downturn; the first one is at 22.3 GPa.

### B-04: field response confirms superconductivity

**Check.** Fig. 1c,f show the drops moving to lower temperature and vanishing by about 1 T at 44.3 and 65.2 GPa, the expected behaviour (P-6). It tests the two highest-pressure states, not the weak drops near onset, which the sentence's "the pressure-induced resistance drops" extends to by continuity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Field suppression is shown in both crystals at high pressure.

### B-05: onset values 2.3 and 2.6 K

**Check.** Consistent with Fig. 1b,e and Fig. 4a. The Hc2 insets use a different, unstated criterion (zero-field points 2.2 and 2.3 K), which the paper should say (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values match the figures for the onset criterion.

### B-06: Ginzburg-Landau upper critical fields

**Claim (verbatim).** "Fitting the temperature-dependent upper critical field to the Ginzburg-Landau (GL) model yields zero-temperature values μ0Hc2(0) of approximately 2.1 T at 44.3 GPa for S#1 and 2.8 T at 65.2 GPa" (p. 4)

**Internal evidence.** The dashed curves in the insets of Fig. 1c,f coincide, within about 0.05 T at the four points read on each, with H(t) = H0 (1 - t^2), t = T/Tc, with H0 = 2.1 and 2.8 T and Tc = 2.18 and 2.31 K. The usual GL interpolation H0 (1 - t^2)/(1 + t^2) with the same H0 lies 0.1-0.45 T below them. Least-squares fits of that GL form to the inset points (read from the figure) give H0 about 3.6 T (S#1) and 4.6-4.8 T (S#2). Both forms fit the points about equally well (rms 0.02-0.04 T), because data reach only t = 0.8. Figure: figures/hc2_fit_forms.png.

**Literature.** WHH theory [C-007] is the standard alternative extrapolation; from the S#2 slope (about -2.2 T/K) the dirty-limit orbital value 0.69 Tc |dHc2/dT| is about 3.5 T.

**Alternatives.** The authors may mean the parabolic form by "GL"; then the numbers are right for that form and the label is wrong or ambiguous.

**Standard practice.** State the formula and give the spread between extrapolations (P-11).

**Strongest reading.** Hc2(0) lies between roughly 2 and 5 T depending on the extrapolation; 2.1 and 2.8 T are the parabolic values, the low end.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,f insets; p. 4; C-007
- **Would settle it:** the formula used, or measurements to lower temperature.
- **Summary:** The plotted fits are parabolas; the common GL form gives values about 1.7 times larger.

### B-07: coherence lengths

**Check.** The arithmetic is right: 2.1 T gives 12.5 nm and 2.8 T gives 10.8 nm (P-7). With the GL-form values of B-06 they would be about 9.5 and 8.3-8.5 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 4
- **Would settle it:** as B-06.
- **Summary:** Correct arithmetic on a model-dependent Hc2(0).

### B-08: comparison with NbIrTe4 coherence length

**Claim (verbatim).** "These values are comparable to the approximately 12 nm GL coherence length reported for the pressure-induced superconducting state of NbIrTe4" (p. 4)

**Internal evidence.** Citation only.

**Literature.** Only the abstract of [20] could be read [C-004]; it gives no coherence length. The publisher page did not load (503 and a block page); no repository copy was found.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** the full text of [20].
- **Summary:** The source value could not be checked.

### B-09: no transition above 1.5 K below 20 GPa

**Claim (verbatim).** "Below Pc1 ~ 20 GPa, the sample remains in the ambient-pressure OR structure, and no superconducting transition is detected above 1.5 K." (p. 7)

**Internal evidence.** Fig. 1b shows only 15.6 GPa (and 19.7) of the pressures below 22 GPa at low temperature; Fig. 1e starts at 29.0 GPa and S#2 traces end near 1.65 K. Full-range curves in Fig. 1a,d cannot resolve a partial drop.

**Literature.** Not applicable.

**Alternatives.** A transition below 1.5 K, which the paper itself allows.

**Standard practice.** Show the null traces at the lower pressures (P-4, P-9).

**Strongest reading.** No drop above 1.5 K in S#1 at 15.6 GPa; for other low pressures the statement is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b,e
- **Would settle it:** low-temperature traces for all pressures below 20 GPa, with each sample's lowest temperature.
- **Summary:** The null is shown for few of the low pressures.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
