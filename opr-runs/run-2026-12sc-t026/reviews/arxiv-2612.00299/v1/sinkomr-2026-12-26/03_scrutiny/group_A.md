# Group A: Instrument, calibration and data

### A-01: first deployment on an HVeV detector

**Check.** Figs. 1 and 3 show the system operating on the HVeV device. Refs. 19 and 26, the system's design papers, were opened and searched; neither reports an HVeV deployment [C-002, C-003]. No wider priority search was made.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The deployment is shown; "first" met no counterexample in the two system papers opened.

### A-02: beam spot of about 100 µm

**Check.** No measurement is shown in the paper. Ref. 26 reports a 4σ width of 90 µm at 625 nm from a room-temperature CCD image of the focusing unit [C-003], which agrees with "~100 µm"; the spot at the detector at 15 mK is not measured (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the 90 µm warm bench value in ref. 26.

### A-03: quantised peaks

**Check.** Fig. 4 left shows resolved peaks spaced by about 100 eV at 100 V, as Eq. 1 predicts for one electron charge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks are plainly resolved.

### A-04: bias polarisation and its correction

**Claim (verbatim).** "this long duration of HV bias had polarized our detector by trapping ionized charges, effectively reducing the applied HV bias." (App. A2, p.13)

**Internal evidence.** Fig. 10 shows a steady fall of the fitted equivalent voltage, with slopes of -188 to -220 mV/h. The text says about 100 V to 80 V in 5-6 days; 144 h at 0.2 V/h is 29 V, which agrees roughly. By about 300 h the plotted values are near 40-50 V, so the correction factor α = V_applied/V_equivalent reaches about 2.

**Alternatives.** A drift in TES bias point or parasitic load (which Fig. 2's caption invokes) would also lower amplitudes. A change in peak spacing relative to the zero peak separates gain from voltage only if the gain is fixed; the paper holds calibration constants from the start of the run.

**Standard practice.** Periodic reference-pixel gain monitoring or grounding cycles would separate the two (P-4, P-6). The effect of the correction on per-pixel fit results is not shown.

**Strongest reading.** The effective amplitude falls steadily under bias, and space charge is a natural cause; it is not isolated from gain drift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, App. A2, Fig. 2 caption
- **Would settle it:** A grounding/flush cycle that restores the initial peak positions.
- **Summary:** The decline is shown; its attribution to space charge is plausible but not isolated from gain drift.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
