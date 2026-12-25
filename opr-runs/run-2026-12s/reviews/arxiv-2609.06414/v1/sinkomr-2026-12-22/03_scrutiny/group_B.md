# Group B: Channel transport and contacts

### B-01: Hall transport values

**Check.** 1/(q ns µ) = 1/(1.6e-19 × 3.2e12 × 132) = 14.8 kΩ/sq. No uncertainty or Hall geometry is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Summary:** The three values are mutually consistent.

### B-02: Mobility below prior reports

**Check.** 132 cm2/Vs against 162 and 180 cm2/Vs in the cited work [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** [38] reports 162–180 cm2/Vs at room temperature.

### B-03: Cause of the low mobility

**Claim (verbatim).** "likely due to the presence of a parallel conduction in the β-(Al0.19Ga0.81)2O3 delta-doped layer" (Sec. III, p.2)

**Internal evidence.** Hall ns (3.2e12) and C-V total charge (3.3e12 cm^-2) agree, which gives no sign of a large second carrier population but cannot exclude a small one.

**Literature.** [38] discusses barrier conduction as a mobility limiter [C-005]; that does not establish it here.

**Alternatives.** Interface roughness, remote impurity scattering with a 5 nm spacer, lower channel quality: none excluded.

**Standard practice.** Temperature-dependent or multi-carrier Hall. (Checklist P-7.)

**Strongest reading.** Parallel conduction is one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-005
- **Would settle it:** Temperature-dependent Hall on this wafer.
- **Summary:** No measurement separates parallel conduction from other scattering.

### B-04: C-V sheet charge

**Check.** Area under Fig. 2b from −3 to 0 V ≈ 0.52 µC/cm2; 0.52e-6 / 1.6e-19 = 3.3e12 cm^-2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Integrating the plotted curve reproduces the value.

### B-05: No parasitic channel

**Claim (verbatim).** "The C-V profile shows the absence of parasitic channels at the substrate/epi interface." (Sec. III, p.2)

**Internal evidence.** Capacitance falls to near zero below −3 V and stays there to −6 V; the transfer curve also pinches off (Fig. 3b).

**Literature.** None needed.

**Alternatives.** A deep or slow trap-dominated layer would not respond at 100 kHz.

**Standard practice.** Apparent carrier profile against depth. (Checklist P-7.)

**Strongest reading.** No conducting channel remains below −3 V at 100 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Show N(depth) extracted from the C-V data.
- **Summary:** Full depletion is visible, but no depth profile is shown.

### B-06: TLM channel values

**Check.** Unweighted refit of the nine points read from Fig. 2a: Rsh = 16.7 ± 0.7 kΩ/sq, Rc = 9.8 ± 5.5 Ω·mm (standard errors). The value is reproduced; the precision implied by three digits is not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** A refit of the plotted points gives the same value, with a large uncertainty.

### B-07: Interface resistance dominates

**Check.** 0.12 Ω·mm (metal) plus 57 Ω/sq over a few µm (under 0.3 Ω·mm) against 9.8 ± 5.5 Ω·mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, III, Fig. 2a
- **Summary:** Metal/regrowth and n++ sheet terms are far smaller than the total.

### B-08: RON fit agrees with TLM

**Claim (verbatim).** "The parasitic resistance and sheet resistance agrees closely with the values from TLM measurements" (Sec. III, p.2)

**Internal evidence.** Sheet resistance 17.4 vs 16.6 kΩ/sq (5%). 2Rc + Rsh(LSG + LG) = 19.9 + 16.6 kΩ/sq × (1.5 + LG) = 61 Ω·mm for LG = 1 µm or 78 Ω·mm for LG = 2 µm, not 71.57. The text says RON was fitted against LSD but defines the intercept as independent of LGD; with a fit against LSD the intercept at zero would be 2Rc only (about 20 Ω·mm). The fitted data are not shown.

**Literature.** None needed.

**Alternatives.** The fit was against LGD and the text mislabels the axis (hypothesis).

**Standard practice.** Show the fit and its data (P-2). (Checklist P-2, P-13.)

**Strongest reading.** Fitted and TLM sheet resistances agree; parasitic terms agree to roughly ±15%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Plot RON against the fitted length with all devices.
- **Summary:** Sheet resistances agree; the parasitic expression does not reproduce 71.57 Ω·mm.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
