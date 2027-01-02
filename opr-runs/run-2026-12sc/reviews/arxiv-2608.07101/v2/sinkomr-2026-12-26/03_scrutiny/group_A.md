# Group A: Films, transport and calibration

### A-01: no intermediate metal

**Check.** Fig. 1c,d shows R(T) falling for films up to 16.5 kΩ and rising for those near 18 kΩ and above, with no saturating plateau. The statement is limited to the measured temperatures (down to about 0.3-0.5 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Curves are either superconducting-like or insulating-like, within the temperatures measured.

### A-02: Tc falls with RN

**Check.** The transition moves monotonically down with Rmax in Fig. 1c, and Tc0 in Fig. 3e falls from about 11 K to 1 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen directly in Fig. 1c and Fig. 3e.

### A-03: critical resistance bracket

**Claim (verbatim).** "The SIT occurs at a critical value of RN : 16 kΩ < Rc < 18 kΩ" (p. 2; Fig. 1d)

**Internal evidence.** Fig. 1c shows a film with Rmax ≈ 16.5 kΩ whose R(T) has fallen to a few kΩ at the lowest temperature drawn (about 0.4 K). No TBKT or Js is given for it, although Fig. 3e gives it Tc0 ≈ 1.0 K. The next curve, about 18 kΩ, turns insulating-like.

**Literature.** No citation needed.

**Alternatives.** The 16.5 kΩ film could end resistive; nothing shown excludes it.

**Standard practice.** A bracket normally shows zero resistance, or a finite Js, on the superconducting side (P-14).

**Strongest reading.** Rc lies above 15.5 kΩ (finite Js and TBKT) and below about 18 kΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; paper: Fig. 3e
- **Would settle it:** R(T) of the 16.5 kΩ film down to base temperature.
- **Summary:** The upper bound rests on an insulating curve; zero resistance is not shown for the film at the lower bound.

### A-04: Eq. 1 fits to the SIT

**Claim (verbatim).** "results in an excellent fit even very close to the SIT (Extended Data Fig. 1 and [20]), with good agreement between data and theory over 3 − 4 orders of magnitude in R□" (p. 2)

**Internal evidence.** Fig. S8 shows fits at RN = 4.1 and 12.3 kΩ over several decades. ED Fig. 1 shows fitted parameters, not fits; its inset gives C/C* between about 0.15 and 0.5 against an expected value of order 1.

**Literature.** Eq. 1 is the Halperin-Nelson form [11], not reopened here.

**Alternatives.** A three-parameter exponential can follow a broadened R(T) over some decades whatever the mechanism.

**Standard practice.** Fits at the highest disorder used (15.5 kΩ) would be shown.

**Strongest reading.** Eq. 1 describes R(T) over several decades up to at least RN = 12.3 kΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; paper: ED Fig. 1c
- **Would settle it:** The Fig. S8 comparison for the 13-15.5 kΩ films.
- **Summary:** Fits are shown for 4.1 and 12.3 kΩ only; none of the films above that is shown.

### A-05: Tc0 from fluctuation fit

**Check.** Fig. S7 shows the fluctuation-conductivity curve reaching zero near the centre of the linear segment in both examples (moderate and strong disorder).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S7 shows the two estimates close for both examples.

### A-06: TBKT constrained to a few percent

**Claim (verbatim).** "confirming that the central fit-parameter TBKT is constrained to a few percent of TBKT ." (SI p. 19, Fig. S8)

**Internal evidence.** Fig. S8b,d shows that shifting TBKT by ±30 mK bends the line, so the fit is locally well determined. ED Fig. 1a gives dc and ac values that differ: about 0.55 against 0.62 (12.3 kΩ) and 0.19 against 0.26 (15.5 kΩ), in the units of the other figures. The p. 19 text calls the agreement excellent. The ED Fig. 1a axis, labelled TBKT [K], runs from 0.01 to 1, a factor of ten below Figs. 2 and 3.

**Literature.** [21] reports dc/ac agreement in less disordered films [C-001].

**Alternatives.** The fit window below Tc0 and finite-size rounding can shift the dc value; no window test is shown.

**Standard practice.** An uncertainty that includes the dc-ac difference (P-2).

**Strongest reading.** TBKT is known to a few percent for moderate disorder and to roughly 10-30 % for the most disordered films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1a; paper: Fig. S8
- **Would settle it:** A table of dc and ac TBKT with fit windows, and a corrected ED Fig. 1a axis.
- **Summary:** The dc and Js values of TBKT differ by about 10 to 30 % near the SIT.

### A-07: TLS loss product

**Claim (verbatim).** "yielding F δTLS = 0.191, consistent with previous tudies on substrates of similar composition [52]." (SI p. 18)

**Internal evidence.** Eq. S.9 at hf ≪ kBT gives Δf/f = (FδTLS/π) ln(T2/T1). In Fig. S5 the dashed fit rises from about 2.411 MHz at 0.05 K to 2.437 MHz at 0.54 K (400 dpi crop), so FδTLS = π × (Δf/f) / ln(T2/T1) is about 0.012-0.014, or 0.017-0.020 after the factor 1.4. With 0.191 the rise over the same range would be (0.191/1.4/π) ln 11 = 10 %, about 0.25 MHz, ten times what is plotted.

**Literature.** [52] is a thesis and was not opened.

**Alternatives.** A decimal slip for 0.0191 would explain it; that value matches the plotted fit.

**Standard practice.** Quoted fit parameters should reproduce the plotted fit (P-12).

**Strongest reading.** A TLS term of about 0.02 (after the factor 1.4) was fitted and removed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5; paper: Eq. S.9
- **Would settle it:** The fitted value as used, and which temperature reference was used with the capacitance calibrated at 2Tc0.
- **Summary:** The fit in Fig. S5 implies about 0.02, ten times smaller; probably a decimal slip for 0.0191.

### A-08: Tc0 error bars

**Claim (verbatim).** "Tc0 plotted and discussed in the main text is obtained by defining Tc0 = Tcenter , where the error bars are smaller than the symbol sizes." (SI p. 19)

**Internal evidence.** The error is defined as one quarter of the width of the linear segment. In Fig. S7b the segment runs from about 1.0 to 2.0 K with centre 1.48 K, so δTc0 ≈ 0.25 K, or ±17 %. On the logarithmic axis of Fig. 3e the Tc0 symbols span about ±10 % (reading from a 450 dpi crop).

**Literature.** None.

**Alternatives.** The authors may have used a narrower segment for the plotted points; the figure does not show it.

**Standard practice.** Plot the error bars (P-2).

**Strongest reading.** Tc0 is known to roughly ±10-20 % at strong disorder; the deficit in C-04 (factor 1.2 to 2.2) is larger than this at the highest disorder.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7b; paper: Fig. 3e
- **Would settle it:** Tc0 with its error bar for each film.
- **Summary:** The stated rule gives about ±17 % for the strongly disordered example, larger than the plotted symbols.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
