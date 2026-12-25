# Group E: Exciton-mediated scattering

### E-01: Tenfold exciton enhancement

**Claim (verbatim).** "where tuning the laser near the exciton resonance enhances the signal roughly tenfold due to the exciton’s large oscillator strength" (Abstract; p. 6; Fig. 3d)

**Internal evidence.** Fig. 3d: about 190 against 10 at 0.1 mW, 1300 against 90 at 1 mW (ratio 14–19, ±30 % reading). The 90 meV band is not seen at 908 nm. Background near 7000 counts/s at 908 nm against about 90 at 633 nm, so contrast is lower. Both are linear in power. The phonons gain between about 40 and 10⁴ times, so the gain is not specific to magnons.

**Literature.** Resonant enhancement near excitons is established practice; no quantitative model is given.

**Alternatives.** Differences in filters, detector efficiency, absorption depth and collection between the two setups.

**Standard practice.** Correct for system response and state the integration windows (P-2, P-5). (P-2, P-5, P-9)

**Strongest reading.** Near-exciton excitation gives a much larger count rate for the 45 meV band.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d, Fig. 1b
- **Would settle it:** Response-corrected cross-sections on the same setup, and a resonance profile of the band.
- **Summary:** Raw counts of the one 45 meV band are about 15–20 times higher at 908 nm; the comparison is uncorrected, on a much larger background, and the cause is not tested.

### E-02: Raman peaks fixed while luminescence moves

**Check.** Shown for features below about 52 meV between 905 and 915 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Shown for features below about 52 meV between 905 and 915 nm.

### E-03: Suppression of high shifts by the resonance condition

**Claim (verbatim).** "This decay with increasing Raman shift reflects the stringent resonance condition set by the narrow exciton line" (p. 6)

**Internal evidence.** Qualitative only.

**Literature.** None cited.

**Alternatives.** At 908 nm a 90 meV shift emits near 972 nm, where silicon detector efficiency falls (my arithmetic; the detector is not specified); background.

**Standard practice.** Response correction. (P-2, P-4)

**Strongest reading.** The high-energy bands are not seen at 908 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Response-corrected spectra.
- **Summary:** No resonance profile or detector-response correction is given.

### E-04: Same field response in both excitation channels

**Claim (verbatim).** "The magnetic response is thus identical whichever channel we excite through, confirming the magnon origin of the signal." (pp. 6–7; Fig. 4)

**Internal evidence.** Fig. 4c reaches its floor near 0.8 T and loses half by about 0.45 T; Fig. 2c is at about 0.6–0.7 at 0.8–0.9 T. Fig. 4a shows the Ag lines losing most of their brightness with field. The text's own explanation (detuning) contradicts 'identical'. The Ag lines in Fig. 4 sit about 2 meV below Figs. 1 and 3 (13, 29, 41 against 15, 31, 43 meV), unexplained.

**Literature.** Not applicable.

**Alternatives.** Detuning from the exciton resonance.

**Standard practice.** Track the exciton and re-tune, or normalise to phonons. (P-8, P-13)

**Strongest reading.** Both channels lose intensity in a field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 4a,c
- **Would settle it:** Field sweep with the laser kept at constant detuning; check the Raman-shift calibration of Fig. 4.
- **Summary:** At 908 nm the band is gone by about 0.8 T, against about 2 T at 633 nm, and phonon lines also weaken strongly.

### E-05: Quartic canting envelope in Fig. 4c

**Claim (verbatim).** "Integrated intensity of Mop−ac max versus B, with the quartic canting envelope (solid line)." (Fig. 4c caption)

**Internal evidence.** [1−(B/2.1 T)²]² is 0.89 at 0.5 T, 0.73 at 0.8 T and 0.60 at 1.0 T. The line in Fig. 4c is at about half of its range near 0.45 T and at the floor by 0.8 T. It is therefore not the stated envelope with the paper's Bsat.

**Literature.** Not applicable.

**Alternatives.** A different Bsat or an extra detuning factor; neither is stated.

**Standard practice.** State the plotted function and fitted parameters. (P-8)

**Strongest reading.** The data decrease smoothly to a floor. The text (p. 7) says the peak "diminishes before Bsat because the field shifts the exciton energy", so no conclusion rests on the line being the quartic envelope; the caption needs correcting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Eq. S39
- **Would settle it:** State the function and parameters of the line, or replot with Eq. S39.
- **Summary:** The plotted line falls to its floor at 0.8 T, where Eq. S39 with Bsat = 2.1 T still gives 0.73.

### E-06: Interlayer charge-transfer exciton

**Claim (verbatim).** "the exciton-mediated two-magnon emission is consistent with, and most naturally explained by, the presence of an interlayer CT exciton" (p. 7)

**Internal evidence.** No charge-transfer resonance, Stark shift or other signature is shown.

**Literature.** [C-007] discusses field-induced charge-transfer admixture in CrSBr excitons theoretically.

**Alternatives.** Virtual intermediates are off-shell and imply no bound state; band-mediated excitation shows the same bands without it.

**Standard practice.** Direct spectroscopy of the state. (P-4, P-6)

**Strongest reading.** Nothing about a CT exciton is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: p. 7; C-007
- **Would settle it:** Electro-absorption or resonance Raman identifying a second, dipole-forbidden level.
- **Summary:** No measurement is sensitive to a charge-transfer state; the argument rests on the unestablished assignment.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
