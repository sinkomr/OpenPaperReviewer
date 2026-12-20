# Group C: Two-photon photocurrent and the narrow sub-gap peaks

## Evidence shared by this group: Fig. 2a set against Fig. A5

The "2PA PR" of Fig. 2a is the photocurrent divided by the laser power spectrum of Fig. A5 (Sec. II E: "The photocurent spectrum is normalized by the power spectrum that is obtained separately after the objective ... ( Fig. A5)"). Both curves were digitized from 600 dpi crops. Reading uncertainty: ± 3 nm and ± 0.05 nA/W for Fig. 2a; ± 1.5 nm and ± 10 % for Fig. A5. The last column is the photocurrent implied by multiplying the two, that is the quantity before normalization.

| Photon energy (eV) | Wavelength (nm) | What it is in Fig. 2a | PR (nA/W) | Laser power, Fig. A5 (mW) | Implied current PR × P (pA) |
|---|---|---|---|---|---|
| 1.153 | 1075.5 | peak 1 | 2.98 | 0.48 (minimum of 0.44 at 1073 nm) | 1.4 |
| 1.190 | 1042 | baseline | 0.33 | 5.1 (local maximum) | 1.7 |
| 1.223 | 1013.5 | peak 2 | 1.16 | 1.0 (minimum of 0.87 at 1010 nm) | 1.2 |
| 1.260 | 984 | baseline | 0.32 | 7.4 (local maximum) | 2.4 |
| 1.312 | 945 | peak 3 | 0.86 | 2.8 (minimum of 2.2 at 938 nm) | 2.4 |
| 1.350 | 918 | baseline | 0.31 | 14 | 4.3 |
| 1.403 | 884 | peak 4 | 0.44 | 21 (step at ≈ 880 nm) | 9.1 |
| 1.492 | 831 | peak 5 | 0.56 | 30 | 17 |
| 1.600 | 775 | rising edge | 0.83 | 26 | 22 |
| 1.700 | 729 | rising edge | 1.42 | 17 | 25 |
| 1.800 | 689 | rising edge | 2.88 | 7.3 | 21 |

Three things follow from the table.

1. Peaks 1, 2 and 3 sit at 1075.5, 1013.5 and 945 nm. The laser power spectrum has its three deep minima at 1073, 1010 and 938 nm. The differences (2.5, 3.5 and 7 nm) are within or close to the combined reading uncertainty, while the minima are 60 to 70 nm apart.
2. Across those peaks and the baseline between them the implied current stays between 1.2 and 2.4 pA, while the power changes by a factor of 17 (0.44 to 7.4 mW). The peaks are therefore not in the current: they appear where a nearly constant current is divided by a small power.
3. From 831 nm to 689 nm the implied current stays between 17 and 25 pA while the power falls from 30 to 7 mW, so the steep rise of the PR towards 1.8 eV is likewise produced mostly by the fall of the divisor.

### C-01: One-photon photocurrent

**Claim (verbatim).** "Here we report one-photon absorption (1PA) ... induced photocurrents in CuScP2 S6" (Abstract, p. 1)

**Internal evidence.** Fig. 1a (bottom) shows the photoresponsivity of the biased lateral device rising from zero near 2.1 to 2.2 eV to ≈ 3.5 µA/W at 4.0 eV under a continuous lamp of 5 to 92 µW (Fig. A4). The onset agrees with the reflectance feature at 2.38 eV and with published gap values (B-01). The source wavelength, linewidth and power were calibrated at every step (Appendix 3; P-5), which is a careful piece of method. The implied currents are ≈ 170 pA at 4.0 eV (3.5 µA/W × ≈ 48 µW) and a few pA at the DB1 to DB4 shoulders (0.05 µA/W × ≈ 55 µW ≈ 3 pA).

**Literature.** None needed.

**Alternatives.** The dark current of this device at the 3 V working bias is of order 100 pA and unstable (Fig. 1b; Q-25), and the paper does not say how it was removed (P-8). This matters for the pA-level shoulders, not for the existence of an above-gap photocurrent of over 100 pA.

**Standard practice.** One device is shown (P-19). Linearity in power was not tested, but at microwatt continuous power an interband photocurrent with an onset at the gap is the ordinary reading.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; Fig. A4; Appendix 3
- **Summary:** A calibrated photocurrent spectrum with an onset at the gap is shown for the biased lateral device.

### C-02: Two-photon-absorption-induced photocurrent

**Claim (verbatim).** "Here we report ... (2PA) induced photocurrents in CuScP2 S6" (Abstract, p. 1)

**Internal evidence.** What is shown is a current of 1 to 25 pA in the lateral device at 3 V when a femtosecond laser is tuned from 1.15 to 1.82 eV, below the 2.35 eV gap (Fig. 2a with Fig. A5). The label "2PA" rests only on the photon energy being below the gap. The defining property of a two-photon current, growth as the square of the power, was not measured (Q-2). The paper's own figures speak against it where they can be tested: between 1042 nm and 1075 nm the power falls from 5.1 to 0.48 mW, by a factor of 10.5, which should reduce a two-photon current by a factor of about 110; the implied current goes from 1.7 to 1.4 pA. Between 984 and 1013.5 nm the power falls by 7.3 and the current by 2. The apparent exponents are ≈ 0.1 and ≈ 0.4. Dividing by power, and not by its square, is itself the normalization for a linear response (P-23).

The one-photon spectrum does not exclude a linear sub-gap response of this size. Below 2 eV its points scatter by 0.03 to 0.08 µA/W, that is 30 to 80 nA/W (Fig. 1a), while the "2PA" responsivity is 0.3 to 3 nA/W. A linear response ten to a hundred times below the lamp measurement's floor would produce the whole of Fig. 2a (Q-3).

**Literature.** A two-photon photocurrent is identified by its "nearly perfect quadratic dependence on excitation intensity", and trapped carriers and impurity bands change the exponent [C-008, abstract]. The paper reports emissive defect levels at 1.3 and 2.0 eV (B-08), inside the scanned range.

**Alternatives.** One-photon absorption by defect or tail states; two-step absorption through the defect levels; and, for the 1 to 2 pA signal beyond 930 nm, drift of a dark current that jumps by about 100 pA in the I-V curve (Fig. 1b; Q-25). Nothing in the paper excludes any of them.

**Standard practice.** Photocurrent against power at several wavelengths, with the fitted exponent (P-22); the unnormalized current (P-9); a dark or blocked-beam trace (P-6). None is shown.

**Strongest reading.** A photocurrent of 1 to 25 pA is measured under femtosecond excitation at photon energies below the gap. That it is caused by two-photon absorption is not shown, and at the long-wavelength end the figures are inconsistent with a quadratic response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. A5; Fig. 1a; Sec. II E; C-008
- **Would settle it:** Photocurrent against laser power on logarithmic axes at fixed wavelengths (for example 800, 950 and 1040 nm), with the dark current shown.
- **Summary:** A sub-gap photocurrent is shown, but no power dependence; where testable, the implied current barely changes with power.

### C-03: A secondary two-photon edge near 3.0 eV

**Claim (verbatim).** "the 2PA PR spectrum shows a secondary transition edge at ≈ 3.0 eV that can be attributed to a higher energy transition for which the probability of 2PA is enhanced" (Sec. III C, p. 4)

**Internal evidence.** The PR rises from ≈ 0.6 nA/W at 1.55 eV to ≈ 2.9 nA/W at 1.80 eV. Over the same range the laser power falls from about 29 to 7 mW (Fig. A5), and the implied current is nearly flat at 17 to 25 pA (point 3 above). The "edge" is therefore a feature of the ratio. Whether the material's response rises here depends on the exponent: for a linear response the rise in the ratio is real; for a quadratic one the proper ratio, current over power squared, would rise even faster. The paper gives no means to decide.

**Literature.** None opened.

**Alternatives.** Linear absorption in the band tail and at the 1.78 and 2.0 eV defect levels of Table I, which lie at exactly these photon energies.

**Standard practice.** As for C-02 (P-22, P-23).

**Strongest reading.** The normalized signal rises above 1.5 eV; the unnormalized current does not. An assignment to an enhanced two-photon transition near 3.0 eV is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2a; Fig. A5; Table I
- **Would settle it:** The power exponent at 700 to 800 nm, and the spectrum normalized accordingly.
- **Summary:** The rise in the ratio coincides with falling laser power; the implied current is flat and the process order is unknown.

### C-04: Three narrow features at 1.15, 1.23 and 1.31 eV

**Check.** The plotted spectrum does have its three largest narrow maxima at 1.153, 1.223 and 1.312 eV (digitized, ± 0.004 eV), which round to the stated values, and the values in Table II's "Total Transition Energy" column are twice the photon energies (2.30, 2.46, 2.62, 2.80, 2.98 eV; P-16). The claim is judged here only as a description of the plotted curve. Whether the features belong to the sample is C-05. Peaks 4 and 5, called "weaker", stand 0.05 to 0.07 nA/W above the baseline, about the thickness of the trace.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Table II
- **Summary:** The plotted normalized spectrum has maxima at the stated energies; Table II's doubling is correct.

### C-05: Sub-gap multiphoton excitonic transitions

**Claim (verbatim).** "sub-band gap multiphoton excitonic transitions" (Abstract, p. 1)

**Internal evidence.** The claim rests on the narrow peaks of Fig. 2a: their "narrow linewidth and proximity ... to the band edge" and their even spacing (Sec. III C). Set against Fig. A5, the peaks do not survive as features of the sample. Peaks 1, 2 and 3 lie at 1075.5, 1013.5 and 945 nm; the three deep minima of the normalizing power spectrum lie at 1073, 1010 and 938 nm. The peak heights follow the inverse of the power: 2.98, 1.16 and 0.86 nA/W where the power is 0.48, 1.0 and 2.8 mW. The implied current across peaks and baseline is flat at 1.2 to 2.4 pA. A constant current of 1 to 2 pA divided by Fig. A5 reproduces the positions, the ordering of heights and the narrow widths of peaks 1 to 3 without any resonance in the sample. A genuine two-photon resonance would behave the other way: with current growing as power squared, the plotted ratio is proportional to the power, so it would dip at a power minimum unless the two-photon cross-section rose more than tenfold at exactly the three wavelengths where the laser happens to be weak.

Peaks 4 and 5 are bumps of 0.05 to 0.07 nA/W, at the noise of the trace; peak 4 (884 nm) falls on a step in the power curve near 880 nm. The spectrum stops at peak 1 because the laser stops there, so peak 1 has no low-energy side.

The paper itself says it "cannot conclusively determine the exact origins of peaks 1-5" (p. 5). The abstract and the conclusions ("a series of sharp excitonic 2PA PR peaks") drop that caveat.

**Literature.** Refs. [19]-[30] concern exciton enhancement of non-linear response and two-photon selection rules in general; only their records were checked. They do not bear on whether these peaks are real.

**Alternatives.** A normalization artefact: a current that does not follow the laser power (dark-current offset or drift, or a strongly saturated response) divided by a power spectrum with deep minima. The table above supports this reading and nothing in the paper excludes it. No dark trace, no unnormalized current and no second device or second scan is shown (P-6, P-9, P-10, P-19).

**Standard practice.** Show the raw current with the power spectrum on the same axis; repeat the scan at constant power; and confirm any peak by its power exponent (P-22, P-23).

**Strongest reading.** The normalized spectrum has narrow maxima where the laser power is lowest. No excitonic transition, and no feature of the sample, is established by them.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2a; Fig. A5; Sec. II E; Sec. III C
- **Would settle it:** The unnormalized photocurrent plotted against wavelength beside the laser power, and one scan repeated with the power held constant.
- **Summary:** Peaks 1 to 3 coincide with the minima of the normalizing laser power; the implied photocurrent is flat across them.

### C-06: A slope of 85.4 ± 2.2 meV

**Check.** A least-squares line through the five photon energies of Table II against peak number has slope (−2 × 1.15 − 1.23 + 1.40 + 2 × 1.49) / 10 = 0.085 eV; the digitized positions give 0.0858 eV. The quoted 85.4 meV is reproduced (P-16). The ± 2.2 meV is the formal error of a five-point fit in which two points are bumps at the noise level and all five are positions in a normalized curve; it is not an uncertainty on a property of the sample (P-4). The number is judged here as arithmetic only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II; Fig. 2c
- **Summary:** The slope follows from the tabulated peak positions.

### C-07: The spacing is the energy of the phonon modes involved

**Claim (verbatim).** "which corresponds to the energy of the involved phonon modes" (Sec. III C, p. 5)

**Internal evidence.** 85.4 meV is 689 cm⁻¹ (1 meV = 8.066 cm⁻¹); with ± 2.2 meV, 671 to 707 cm⁻¹. The paper's own Raman spectrum (Fig. A1) has its highest feature in the ν-PS3 band near 615 cm⁻¹ (≈ 76 meV) and is flat from about 630 cm⁻¹ to the end of the axis at 700 cm⁻¹. No vibration is shown at the required energy, and the paper names no mode. A sum of two lower modes could give 689 cm⁻¹, but the peaks would then not be sidebands of a two-photon transition: those are spaced by the phonon energy in total energy, 2 × 85.4 = 170.8 meV (1378 cm⁻¹, the differences in Table II's right-hand column), above even twice the highest mode shown (≈ 1230 cm⁻¹).

**Literature.** None opened.

**Alternatives.** The spacing is that of the minima of the laser's power spectrum (C-05): 1073, 1010 and 938 nm are 1.156, 1.228 and 1.322 eV, steps of 72 and 94 meV, averaging 83 meV.

**Standard practice.** A phonon assignment is checked against the measured vibrational spectrum (P-14). In the non-centrosymmetric structure the paper adopts, every mode is Raman-active, so a mode cannot be hidden from Fig. A1 by selection rules.

**Strongest reading.** Five positions in the normalized spectrum are roughly evenly spaced. The spacing matches no phonon in the paper's Raman data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. A1; Table II; Fig. 2c; Fig. A5
- **Would settle it:** A Raman or infrared spectrum extending beyond 1400 cm⁻¹, after the peaks themselves have been confirmed.
- **Summary:** 85.4 meV is 689 cm⁻¹, above the highest Raman mode shown (about 615 cm⁻¹); in total two-photon energy it is 1378 cm⁻¹.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 and C-05 (F-01, F-02)
- Registry changes made in this phase: none
