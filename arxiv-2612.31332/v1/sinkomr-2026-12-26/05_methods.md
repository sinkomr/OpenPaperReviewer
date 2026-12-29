# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and controls

**What the paper does.** OD 2e-5 THF solution spin-coated on untreated exfoliated hBN; controls on bare and THF-coated flakes (SI p. 18); 25-fold more concentrated deposit (Fig. S10); PS and SiO2 references.
**What standard practice requires.** Controls quantified at the same settings (unverified judgement).
**Assessment.** Sound in design: blank, concentration and substrate controls are all present. Gap: no counts of spots per area, no control ZPL histogram at 12 K, no flake thickness or number of flakes.
**Claims affected.** A-05, A-06, D-05.
**What would close it.** Blank-flake statistics at 12 K with identical selection.

## Topic 2: Spectroscopy and linewidth

**What the paper does.** 600 lines/mm grating, PyLoN CCD; 10-30 s integrations.
**What standard practice requires.** Instrument response stated and line fits (unverified judgement).
**Assessment.** Gap: no resolution value, no fit; plotted examples are about 1-3 meV wide.
**Claims affected.** C-10.
**What would close it.** Lamp or laser line on the same grating; higher-dispersion grating.

## Topic 3: Vibronic intensity analysis

**What the paper does.** ZPL/VBL ratio histograms (Fig. 6e, f; Fig. S2).
**What standard practice requires.** Integrated Franck-Condon weights, as in ref 12 [C-007], at matched temperature.
**Assessment.** Gap: amplitude ratios only (p. 9), no integrated weights, 12 K data compared with a 300 K solution line, n = 29 of 132 with no selection rule.
**Claims affected.** E-01, E-02, E-03, E-04, E-07.
**What would close it.** Area-based weights with a PS reference at 12 K.

## Topic 4: Count-rate statistics and noise

**What the paper does.** 10 ms bins, histograms, Mandel Q, Welch PSD and a 1/f + Lorentzian + white fit.
**Assessment.** Largely sound: the Welch procedure and model are described. Gaps: fit amplitudes and uncertainties absent; corner frequencies at or below 0.1 Hz not resolvable; Q without bin width or shot-noise comparison.
**Claims affected.** B-08, B-10, C-05, C-07, C-09.
**What would close it.** Parameter table; dwell-time analysis.

## Topic 5: Temperature comparison

**What the paper does.** Different spots at 300 K (0.9 kW/cm2) and 12 K (1.8 kW/cm2).
**Assessment.** Gap for mechanism, not for the observed difference. Intensity differs by a factor of 2, which matters for blinking and bleaching.
**Claims affected.** D-02, D-03, C-06.
**What would close it.** Same-spot series at one intensity.

## Topic 6: Statistics, consistency and availability

**Assessment.** Sample sizes for ZPL and lifetime are stated and match the histogram totals. Text and figures disagree in several ranges (B-04, B-07, C-12, C-13, C-16, A-05). No data or code statement.
**Claims affected.** As listed.
**What would close it.** Deposit spectra, traces and selection lists.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | B-04, B-08, Topic 2 |
| P-3 | Quantified controls | departs | Topic 1; A-06 |
| P-4 | Filters stated and applied | departs | A-05 |
| P-5 | Evidence matched to claim | departs | E-01, A-04 |
| P-6 | Numbers consistent | departs | Topic 6 |
| P-7 | n and subset selection | departs | E-02; Topic 3 |
| P-8 | Single-emitter check for statistics | not enough detail to tell | D-01 |
| P-9 | Linewidth with response function | departs | C-10 |
| P-10 | Integrated vibronic weights | departs | Topic 3 |
| P-11 | Test against hBN defect pattern | departs | A-07 |
| P-12 | PSD parameters and ranges | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
