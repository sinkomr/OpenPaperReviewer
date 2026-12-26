# Group E: Bath-temperature mitigation

### E-01: Higher bath temperature lowers Pe and L

**Claim (verbatim).** "elevated bath temperatures reduce TES electrical power and loop gain (abstract)"

**Internal evidence.** Eq. 1 and the power balance Pe = Pbath(Tb) − Popt, with Pbath falling as Tb rises.

**Literature.** Standard bolometer physics; consistent with stability improving with Tb for some designs [C-002].

**Alternatives.** α could change with current as Tb changes, partly offsetting; not expected to reverse the trend.

**Standard practice.** A measured Pe(Tb) would be good but optional.

**Strongest reading.** Holds at fixed operating resistance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-002
- **Summary:** Follows from the power balance.

### E-02: Stability and scatter improve

**Claim (verbatim).** "Measurements performed at elevated bath temperatures show improved detector stability, reduced detector-to-detector scatter (§5, p. 7)"

**Internal evidence.** No stability or scatter measurement is shown.

**Literature.** Sonka et al. [C-002] saw stability improve with Tb for some detector types, on other devices.

**Alternatives.** Fewer biased detectors at high Tb could reduce apparent scatter by selection.

**Standard practice.** Stable-bias range and NET distribution against Tb (P-5, P-7).

**Strongest reading.** Expected from the physics; not shown for these receivers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §5, Fig. 4
- **Would settle it:** Stable fraction and per-detector NET distributions at each temperature.
- **Summary:** Neither stability nor scatter data are shown.

### E-03: Optimum near 400 mK and saturation

**Claim (verbatim).** "The receiver NET reaches a minimum near 400 mK and increases at higher temperatures as an increasing fraction of detectors saturate (Fig. 4 caption)"

**Internal evidence.** BA150 has points at 300, 400, 425, 450 mK; BA220 at 300, 400, 450. The lowest NET sampled is at 400 mK. No point lies between 300 and 400 mK, no error bars, no saturated fraction.

**Literature.** None needed.

**Alternatives.** Weather or loading differences between runs; loss of responsivity rather than saturation.

**Standard practice.** Repeatability and detector yield against temperature (P-12).

**Strongest reading.** NET is lower at 400 mK than at the other temperatures sampled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Points between 300 and 400 mK, repeats, and yield at each temperature.
- **Summary:** Optimum coarsely sampled; saturation not shown.

### E-04: About 10% lower NET

**Claim (verbatim).** "reducing NET by approximately 10% (abstract)"

**Internal evidence.** Fig. 4: 10.6% (BA150) and 6.9% (BA220) at 400 mK; the points agree with the legend. No uncertainty, number of data sets, observing conditions or weighting.

**Literature.** No independent source.

**Alternatives.** Sky loading and noise vary between data sets; a few-percent difference could come from that. Changes in which detectors pass cuts also move receiver NET.

**Standard practice.** Repeats under matched conditions with an uncertainty (P-2, P-12).

**Strongest reading.** Single comparisons give about 11% at 150 GHz and 7% at 220 GHz, with unknown uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Repeated, interleaved temperature settings with uncertainty and yield.
- **Summary:** 7% at 220 GHz; no uncertainty on either.

### E-05: 10% for both receivers

**Claim (verbatim).** "with improvements of approximately 10% for both the BA2-150 and BA3-220/270 receivers (§5, p. 7)"

**Internal evidence.** Fig. 4 legend and points give 10.6% and 6.9%, and the caption says the BA3 improvement is smaller.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Text should match the figure (P-6).

**Strongest reading.** About 11% and 7%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 legend and caption
- **Would settle it:** Correcting the text to 10.6% and 6.9%.
- **Summary:** The figure shows 6.9% for BA3.

### E-06: Combined strategies give 10%

**Claim (verbatim).** "Together, these approaches improve detector stability and reduce the receiver NET by approximately 10%. (§6, p. 8)"

**Internal evidence.** The 10% is the temperature scan alone. No data combine both settings.

**Literature.** Ref. [4] [C-001] reports about 9% from rate alone at 150 GHz, so the combined gain need not equal either number.

**Alternatives.** The two gains overlap (both act on aliased noise), so they cannot simply be added.

**Standard practice.** A measurement with both settings applied (P-5, P-6).

**Strongest reading.** Raising the bath temperature alone gave 7-11%; no effect of the two approaches together is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, §6; C-001
- **Would settle it:** NET at 400 mK with the short row length against the original configuration.
- **Summary:** No combined measurement exists in the paper.

### E-07: Photon noise explains the smaller 220 GHz gain

**Claim (verbatim).** "The improvement is smaller for the BA3-220/270 receiver because the higher optical loading results in a larger photon-noise contribution (Fig. 4 caption)"

**Internal evidence.** No loading or noise budget.

**Literature.** Higher loading at 220/270 GHz from the South Pole is expected; not verified here.

**Alternatives.** Different α, γ or fraction of aliased noise at 220/270 GHz would also give a smaller gain.

**Standard practice.** A budget for each receiver (P-2).

**Strongest reading.** A reasonable explanation, not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 caption
- **Would settle it:** Photon, detector and aliased noise for each receiver at both temperatures.
- **Summary:** Explanation given without numbers.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
