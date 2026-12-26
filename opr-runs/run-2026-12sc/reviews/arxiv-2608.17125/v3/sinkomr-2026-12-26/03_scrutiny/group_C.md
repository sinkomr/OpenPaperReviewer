# Phase 3: Group C

### C-01: 70 mK from a 120 mK bath

**Claim (verbatim).** "we have measured the effective phonon temperature of a 3.9 mm x 3.9 mm x 0.65 mm silicon chip driven down to 70 mK from a bath temperature of 120 mK" (Abstract, p. 1; Fig. 8)

**Internal evidence.** Fig. 8b reaches 70 mK at a single sample near 0.22 uA. The neighbouring samples read about 102 mK (0.15 uA) and 90 mK (0.30 uA), the positive branch from 0.3 to 0.8 uA stays between 87 and 96 mK, and the negative branch bottoms near 86 mK. The horizontal 'coldest temperature' line is drawn through that one sample. Fig. 12a, the paper's own optimum-cooling curve, shows -12 mK at 100 mK bath and -19 mK at 125 mK, so about -17 mK (about 103 mK) at 120 mK. Fig. 10 is in line: at 125 mK the voltage rise is 6.3 uV, and with a local slope of 0.29 to 0.47 uV/mK (from the neighbouring zero-bias readings) that is 14 to 22 mK. A drop of 50 mK appears nowhere else. Fig. 8a reads about 115 mK at zero current, so relative to its own zero the sustained drop is about 20 to 28 mK.

**Literature.** Low-temperature NIS thermometers are prone to distortion by leakage and Andreev current [C-001].

**Reply from the paper.** The model in Fig. 8 gives 71 to 72 mK at 0.1 to 0.24 uA, but its leak parameter was fitted to these data and the neighbouring samples lie 18 to 30 mK above it.

**Alternatives.** A noise excursion, a sweep glitch or the Andreev feature near zero current would each produce one low sample. A different chip or cool-down could explain part of the difference from Fig. 12a; the paper does not say which device each figure uses.

**Standard practice.** A minimum is normally quoted from repeated, averaged points with an uncertainty (P-2, P-6).

**Strongest reading.** Narrower statement established: the chip thermometer read below the 120 mK bath, about 87 to 96 mK in Fig. 8 and about 103 to 111 mK in Figs. 10 and 12a. The value 70 mK is not established and is at odds with Fig. 12a.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b; Fig. 12a; Fig. 10, 125 mK
- **Would settle it:** Repeated, averaged sweeps at 120 mK bath with scatter; a stable 70 mK plateau would reverse this.
- **Summary:** Cooled below the 120 mK bath, but 70 mK is one noisy sample; other data give about 100 mK.

### C-02: 174 mK from 271 mK rejection

**Claim (verbatim).** "down to 174 mK from a 271 mK rejection temperature (a cooling of -97 mK)." (Abstract, p. 1; Fig. 12a; p. 15)

**Internal evidence.** The measured part is Fig. 12a solid points: -76 mK at 250 mK bath, so 174 mK. The 271 mK rejection value is not measured on this device; it is computed from the optimum input power (about 650 nW, Fig. 12b) and the boundary-resistance calibration of another chip pair whose chips were thermally shorted by epoxy (Figs. 11, 12a). With sigma A = 0.52 mW/K^4 from Fig. 11, T_hot = (0.25^4 + 650e-9/5.2e-4)^(1/4) K = 268 mK, close to the plotted 271 mK (calculation). Changing sigma A by 20 % moves the throw by a few mK.

**Literature.** Nguyen et al. report 305 to 200 mK and 250 to 150 mK phonon cooling against cryostat temperature [C-003].

**Reply from the paper.** Page 15 says no RuOx thermometer was on the hot chip and calls the value corrected by the earlier calibration. The abstract states it without that caveat, and the p. 15 comparison uses it, so the limitation is not carried into the conclusions.

**Alternatives.** Differences in epoxy and wire bonding between the two packages change the inferred temperature; a local trap temperature above the chip temperature would enlarge the true throw.

**Standard practice.** Hot-side temperature is normally read on the device under test (P-14); no uncertainty is given (P-2).

**Strongest reading.** Measured: 76 mK below a 250 mK bath. Estimated: about 95 mK below the hot chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12a; p. 13; p. 15
- **Would settle it:** A thermometer on the hot chip of the working cooler during the Fig. 12 run.
- **Summary:** The 97 mK figure includes an inferred, uncalibrated-on-device hot-side rise of about 20 mK.

### C-03: summary gives 250 mK as cold temperature

**Check.** -97 mK from 271 mK is 174 mK, as the abstract says; 250 mK is the bath temperature of that point in Fig. 12a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract; Fig. 12a; p. 17
- **Would settle it:** Correct to 174 mK.
- **Summary:** Bath temperature written as cold temperature.

### C-04: largest power at largest bath temperature

**Check.** Fig. 12b peaks at about 1600 at 375 mK and falls to about 750 to 900 at 425 and 450 mK. Its axis is also labelled mW where nW must be meant (chain power of order a microwatt, Fig. 13a).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12b
- **Would settle it:** Correct the sentence and the axis unit.
- **Summary:** Fig. 12b peaks at 375 mK, not at the hottest point.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: splits or merges, or none: none
