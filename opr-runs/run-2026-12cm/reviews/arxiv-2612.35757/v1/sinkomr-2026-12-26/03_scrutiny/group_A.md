# Phase 3: Group A

### A-01: backside illumination

**Check.** Fig. 1a and Sec. II describe the fibre, 785 nm laser and backside geometry. No blocked-light control against stray light reaching the front face is described; that is noted under methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Setup is shown and described.

### A-02: recombination depth

**Claim (verbatim).** "A substantial majority of the photoexcited electron-hole pairs recombine within the first few hundred microns of the 780 µm thick silicon substrate"

**Internal evidence.** Asserted with citation [36]; no calculation of the carrier profile at 3.1 K is shown.

**Literature.** [36] is about lifetime measurement by quasi-steady-state photoconductance in thick silicon [C-005]; its abstract does not give a depth at cryogenic temperature. Full text not reached (OpenAlex: no open copy; arXiv title search: none).

**Alternatives.** Carriers could be transported differently at 3 K (ballistic or drift in stray fields), or excitons could form; nothing in the paper tests this.

**Standard practice.** P-4: a diffusion-length estimate with a cryogenic lifetime and mobility would normally support the statement.

**Strongest reading.** Most pairs are generated near the back face and some carriers or secondary excitations reach the front.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** A transport estimate at 3 K, or the passage of [36] relied on.
- **Summary:** The cited source was readable only as an abstract, which does not address this.

### A-03: conversion to charge

**Check.** Conversion by peak spacing is standard [34]; per-dot spacings are not tabulated (P-5), which affects no conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard conversion, visible in Figs. 1c and 5.

### A-04: illumination produces jumps

**Claim (verbatim).** "We find that photon absorption in the substrate results in discrete jumps in the offset charge"

**Internal evidence.** Fig. 2a: about 0.9 s^-1 (P1) and 0.6 s^-1 (PS) at the highest power against near zero in the dark. Fig. 3: 2136 jumps in the light and 560 in ten-times longer dark time.

**Literature.** Consistent with illumination-induced charging reported by [22] [C-007].

**Alternatives.** Heating: 10^13 photons × 1.58 eV ≈ 2.5 µJ over 1 s ≈ 2.5 µW, small but not measured. Stray light reaching the front face would also make jumps; it changes where carriers come from, not that light causes jumps.

**Standard practice.** P-6: the dark interval is a control. No blocked-path or below-gap control.

**Strongest reading.** The claim as written, for light delivered through the backside fibre.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Jump rate during pulses far exceeds the dark rate.

### A-05: linear rate

**Claim (verbatim).** "the rate of measured offset charge jumps during the 1 s illumination period increases linearly, consistent with the expected number of electron-hole pairs generated per pulse."

**Internal evidence.** Lines 0.13γ and 0.08γ against read points: P1 residuals +0.11, +0.12, +0.02, −0.03 s^-1 with bars 0.14, 0.10, 0.10, 0.09; PS within bars. A power law through the end points would give exponents near 0.7 (P1) and 0.9 (PS), so linearity is not tightly constrained. Error bars are not defined.

**Literature.** None needed.

**Alternatives.** Sublinearity from dead time or trap filling is allowed by the data.

**Standard practice.** P-3, P-21: define the error bars.

**Strongest reading.** Rate rises with photon number and is compatible with proportionality.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Linear through origin within the plotted error bars.

### A-06: jump size independent of power

**Claim (verbatim).** "we observe that |ΔQ0| for P1 (PS) averages 0.17 e (0.082 e), and the extracted ΔQ0 are all independent of the number of electron-hole pairs generated per pulse."

**Internal evidence.** Read from Fig. 2a lower panel: P1 0.12±0.01, 0.16±0.01, 0.17±0.02, 0.18±0.03 e (monotonic; first and last differ by about 2σ, first and third by about 2σ). PS 0.07–0.10 e without trend. The text's 0.17 e compares with the dashed line near 0.16 e.

**Literature.** None.

**Alternatives.** More than one trapping event per resolved step at high power, or a changing device state, would raise the mean.

**Standard practice.** P-3: a fit of mean against power with uncertainty.

**Strongest reading.** No strong power dependence; a weak rise for P1 is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Trend fit of |ΔQ0| against photon number with standard errors.
- **Summary:** PS is flat; P1's mean rises from about 0.12 to 0.18 e.

### A-07: single-charge events

**Claim (verbatim).** "The increase in jump rate therefore appears to arise from an increase in the rate of single charge trapping events, and the likelihood is low of a charge jump arising from multiple simultaneous trapping events."

**Internal evidence.** At ≤1 s^-1 and 36 ms stability time, the Poisson chance of a second independent event inside one step is of order 0.04. This assumes events spread evenly over the pulse. Some jumps reach 0.5 e, above the simulated single-electron interface maximum of about 0.25 e (Fig. 4b).

**Literature.** Lou et al. attribute large correlated jumps in gamma-irradiated devices to many traps filling at once [C-009], a different source of carriers.

**Alternatives.** Bursty trapping of several carriers within the rise time.

**Standard practice.** P-8.

**Strongest reading.** Most steps are probably single events; a few percent may not be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3
- **Would settle it:** Step-time statistics at the full 250 Hz bandwidth.
- **Summary:** Coincident events in one window are unlikely at these rates, but large steps are not tested.

### A-08: P1 rate above PS

**Check.** Fig. 2a and the Fig. 2b totals (640 vs 403 jumps in the light) support this for the P1/PS pair. It does not extend to every top-row dot: summed over Fig. 3, PS has more jumps than the five top-row sites together (1111 vs 1025).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** P1 exceeds PS at every power in Fig. 2a.

### A-09: dark jumps

**Check.** Fig. 3: 560 dark jumps over 10 s periods against 2136 over 1 s periods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Counts printed in Figs. 2b and 3.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
