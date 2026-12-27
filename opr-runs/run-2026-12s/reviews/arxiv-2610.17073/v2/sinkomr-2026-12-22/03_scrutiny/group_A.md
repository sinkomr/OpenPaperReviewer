# Phase 3: Group A, Samples, ferroelectric switching and measurement setup

### A-01: Onset of ferroelectricity in transport

**Check.** Fig. 1b shows the dR/dT extremum near 35 K; Bréhin et al. report a resistance minimum near 35 K on a related Ca-STO 2DEG [C-003]. The arrow in Fig. 1a sits near 45 K, at the resistance minimum rather than at the steepest slope (note only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-003
- **Summary:** The dR/dT extremum at about 35 K is visible and matches the earlier Ca-STO 2DEG report.

### A-02: Carrier density and its anomaly

**Check.** Fig. 1c shows 2.21e13 cm-2 at 2 K and a minimum of 1.94e13 near 35 K. No uncertainty or Hall-analysis description is given (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c shows 2.2e13 cm-2 at 2 K and a minimum near 35 K.

### A-03: Polarization changes density and conductance

**Check.** Fig. 1d shows about 16 kΩ and 13 kΩ at 0 V on the two branches, so conductance differs as stated. No Hall density is shown for the two states (Fig. 1c is a temperature sweep). Narrower statement: P↑ has the higher sheet conductance. Showing n(P↑) and n(P↓) would settle it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Remanent resistance difference is shown; a carrier-density difference between the two states is not.

### A-04: Hysteresis direction excludes trapping

**Check.** After positive gate voltage the resistance at 0 V is lower, whereas electron trapping would raise it. This standard argument holds for the sense of the loop. Reference [26] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** The loop sense in Fig. 1d is the ferroelectric one, not the trapping one.

### A-05: Switching voltage

**Check.** Fig. 1f shows an open P–V loop with finite remanence at ±80 V. The loop is not saturated and the gate-current peaks are very broad, so the remanent states may be minor-loop states (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Summary:** P-V loop at ±80 V is open with finite remanence.

### A-06: Reproducibility of remanent states

**Claim (verbatim).** "This procedure was repeated several times throughout the experiment, confirming the stability and reproducibility of the non-volatile polarization states." (Sec. II, p.3)

**Internal evidence.** One P–V loop is shown (Fig. 1f). No overlay of loops recorded between spectra, no repeated XLD or XMCD spectra for the same state, and no count of cycles is given in the main text or SI.

**Literature.** Not applicable.

**Alternatives.** Drift of the remanent state (relaxation, x-ray illumination) is not excluded by shown data.

**Standard practice.** A careful poling experiment shows the loops before and after and repeats at least one spectrum per state (P-9).

**Strongest reading.** The authors report repeating the procedure; the data are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 1f shows one loop
- **Would settle it:** Overlaid loops and repeated spectra for each remanent state.
- **Summary:** No repeated loops or spectra are shown.

### A-07: TFY is reliable under gate

**Claim (verbatim).** "Moreover, TFY detection is insensitive to gate-induced changes in the sample drain current that might affect TEY measurements, enabling reliable XMCD acquisition as a function of the back-gate voltage along the P–Vgate hysteresis loop." (Sec. II, p.3)

**Internal evidence.** Self-absorption is argued negligible for 2 uc of EuTiO3, which is reasonable. Saturation is, however, only one way fluorescence yield differs from absorption. No comparison of TFY with TEY or transmission is shown, although Eu XLD was taken in TEY (SI Fig. S4).

**Literature.** Van Veenendaal and Benoist state that no exact sum rules have been derived for fluorescence yield, that the total decay must be only weakly polarization dependent for integrals to follow absorption, and that numerical evaluation finds strong polarization dependence for late rare earths [C-001]. The related Bréhin study measured Eu M5,4 XMCD in TEY [C-003].

**Alternatives.** A polarization-dependent fluorescence decay gives a finite integral q with no orbital moment. Nothing in the paper excludes it.

**Standard practice.** Use TEY or transmission for sum rules, or validate TFY on an Eu2+ reference (P-10, P-11).

**Strongest reading.** TFY avoids drain-current artefacts under gate and gives usable spectral changes; its integrals are not validated as moments.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, SI Note 1; C-001; C-003
- **Would settle it:** Eu M4,5 XMCD in TEY at Vg=0 for both remanent states, or a TFY reference measurement on an Eu2+ film.
- **Summary:** Gate insensitivity is sound, but reliability for sum-rule analysis is not shown: yield spectra need not equal absorption.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
