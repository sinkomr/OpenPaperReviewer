# Phase 3: Group A, Fabrication and CMP

### A-01: Smooth, uniform planarised surfaces

**Claim (verbatim).** "produces smooth and uniform surfaces" (Abstract)

**Internal evidence.** Fig. 4 shows a flat SiO2/trilayer top surface around a 2 µm line, with a groove along the structure (explained on p.4 by shadowing) and a slurry particle. Fig. 8 shows many particles on 1 µm junctions. Figs. 6-7 give radial film thickness at 5 mm steps: after CMP the structured wafer still spans 501-588 nm (read at 350 dpi). No roughness (AFM) or step-height profile across a structure is shown.

**Literature.** The CMP-free baseline [C-001] is not a surface-metrology comparison.

**Alternatives.** A surface can look flat in top-view SEM and retain tens of nm of step or dishing.

**Standard practice.** P-13: a step-height or AFM profile across a trilayer line after CMP is the usual evidence.

**Strongest reading.** CMP locally levels the SiO2 with the trilayer, apart from an edge groove; radial uniformity is a few percent by one definition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Figs. 6-8, p.4-5
- **Would settle it:** AFM or profilometer traces across junction structures on wafer centre and edge, with rms roughness and residual step.
- **Summary:** Local planarisation is shown in one SEM image with a groove and residue; surface smoothness is not measured.

### A-02: CMP is much faster than lift-off

**Check.** Only the 70 s polish time is given (p.4); no lift-off duration, or total time including post-CMP cleaning, is given for comparison. The statement is plausible but not shown. A timing for both routes would make it testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Process times for both routes.
- **Summary:** No lift-off time is measured or cited.

### A-03: Non-uniformity values

**Claim (verbatim).** "was about 5 % for both the wafer without structures and the wafer with structures. For WTWNU we found values of around 6 % and 1 %" (2.1, p.4)

**Internal evidence.** Recomputed from points read off the plots. Fig. 6: MRR 120-144 nm/min, std/mean 5.1%. Fig. 7: MRR 68,101,93,101,90,95,89,94,86,92,91,85,49 nm/min, std/mean 16%. It is 5.6% without the two ±30 mm points, but a 5 mm exclusion on a 76 mm wafer removes only radii beyond about 33 mm, so those points belong to the stated region. Std/mean of the after-CMP thickness is 4.0% (Fig. 6) and 4.6% (Fig. 7), but that thickness includes 250 nm of thermal oxide (p.4). WTWNU values are given with no data or wafer count.

**Literature.** The usual definition of WIWNU as std/mean of removal is recollection here (benchmark not opened).

**Alternatives.** A different definition (range/2·mean, remaining film) gives different numbers.

**Standard practice.** P-12: definition, points used and wafer number should be stated.

**Strongest reading.** About 5% on the unstructured wafer; for the structured wafer the figure depends on an unstated definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, p.4-5
- **Would settle it:** The WIWNU formula, the points entering it, and the per-wafer data behind WTWNU.
- **Summary:** Fig. 7 removal rate varies by 16% over the stated region; about 5% follows from the remaining total thickness, not from removal.

### A-04: Production polish recipe gives excellent uniformity

**Claim (verbatim).** "polish the wafer for 70 s, for which we were able to achieve excellent uniformity within a wafer (WIWNU) and from wafer to wafer (WTWNU)" (2, p.4)

**Internal evidence.** 70 s at 128 nm/min removes about 150 nm. Fig. 6 shows removal of about 229-276 nm (about 115 s at its plotted MRR of about 135 nm/min); Fig. 7 shows about 90-195 nm at about 90 nm/min (about 110 s). The structured-wafer MRR (mean 87 nm/min) differs from the quoted 128 nm/min.

**Literature.** None needed.

**Alternatives.** The figures may be calibration runs with a different time; the text does not say.

**Standard practice.** P-13: show the uniformity at the recipe used for wafers A and B.

**Strongest reading.** Uniformity of a few percent was seen on test wafers at unstated polish times.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4, Figs. 6-7
- **Would settle it:** Polish times for Figs. 6-7 and a thickness map after the 70 s recipe.
- **Summary:** Figs. 6-7 correspond to longer polishes than 70 s, so uniformity at the production recipe is not shown.

### A-05: Residual SiO2 films on wide structures

**Check.** Reported with its dependence on structure size but with no figure or table. It motivates polishing with the resist in place. Thickness versus lateral size would show it. It may well be true (pattern-dependent removal), but it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Residual thickness against structure width.
- **Summary:** No image, profile or numbers are shown.

### A-06: Nb stress slightly compressive

**Check.** Fig. 2 shows a compressive map with mean -116 ± 11 MPa inside 20 mm, measured on a 200 nm film (the bottom layer is 125 nm; a small difference that does not change the sign expected).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 gives -116 ± 11 MPa.

### A-07: Vertical etch sidewalls

**Check.** Fig. 3, a tilted SEM view, shows steep Nb and resist sidewalls. No angle is quoted; nothing later depends on it quantitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3 shows steep sidewalls.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
