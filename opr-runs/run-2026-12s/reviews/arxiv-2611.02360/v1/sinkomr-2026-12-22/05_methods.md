# Phase 5: Methods

## Topic 1: SdH acquisition and samples

**What the paper does.** Four-probe magnetoresistance, two facilities with overlapping 15-17.5 T ranges, two samples at both (p. 2).

**What standard practice requires.** Cross-check between instruments and samples.

**Assessment.** Sound: overlap and two samples reproduce the main low-field frequencies (Figs. 1-3, S3). Gap: the "several other samples" and sample O have no data.

**Claims affected.** A-06, A-07.

**What would close it.** Per-sample table.

## Topic 2: Background subtraction, Fourier and short-time Fourier analysis

**What the paper does.** Smooth background (unspecified), FFT, STFT with a stated 0.0859 T^-1 window.

**What standard practice requires.** State background, window shape and width, and test robustness (Fourier resolution is 1/window; unverified judgement beyond that).

**Assessment.** Gap. The stated window equals the whole record (D-05). The review's reanalysis of the vector trace reproduces the inset spectra and, with a 0.0215 T^-1 Hann window, Fig. 4(b); some features (χ sweep) depend on the window (D-03). The Fig. 4(a) trace keeps a large slowly varying background, which affects low frequencies.

**Claims affected.** D-02 to D-05.

**What would close it.** Code or parameters, and spectrograms for two or three widths.

## Topic 3: Assignment to DFT orbits

**What the paper does.** GGA+SOC with the magnetic structure constrained; overlay of five bands (Fig. 3b), Table I.

**What standard practice requires.** Angle and mass agreement, with band shifts stated [C-006].

**Assessment.** Gap: dense predicted spectrum, no quantitative agreement measure, no alternative structure (C-01). Sound: angle dependence is measured over 200° and shown with the calculation.

**Claims affected.** C-01, C-02, C-05, E-01.

**What would close it.** Figure of merit against alternatives; calculated masses per orbit versus angle.

## Topic 4: Effective masses

**What the paper does.** LK fits of amplitude vs T (Fig. S4), masses with uncertainties.

**What standard practice requires.** State field window and effective field; show data without unexplained shifts.

**Assessment.** Mostly sound: the fitted lines reproduce the masses with a common effective field of 9.4-9.7 T. Gap: field value and vertical offsets unstated; calculated frequencies and masses have no uncertainty.

**Claims affected.** C-04, C-05.

**What would close it.** State B_eff, the fit window and offsets.

## Topic 5: Identifying a field-induced transition

**What the paper does.** One angle's spectrogram and a smoothed dρ/dB.

**What standard practice requires.** Exclusion of magnetic breakdown [C-012] and harmonics, masses of new orbits, and ideally a second probe, as in the cited examples [C-010, C-011].

**Assessment.** Gap.

**Claims affected.** D-04, D-06, D-08, E-02.

**What would close it.** High-field temperature and angle dependence; magnetization or Hall measurement; field-polarized DFT.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**Assessment.** Gap; the review could recover one trace only because the figure is vector graphics.

**Claims affected.** none directly.

**What would close it.** Deposit raw ρ(B,T,φ).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data location stated | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 2 |
| P-3 | Uncertainties carried through | departs | Topic 4 |
| P-4 | Field and angle calibration | not enough detail to tell | Topic 1 |
| P-5 | Comparison without the effect | departs | D-08 |
| P-6 | Alternatives measured | departs | D-06 |
| P-7 | Unprocessed data shown | complies | Figs. 1a, 4c |
| P-8 | Robust to processing | departs | D-03, D-04 |
| P-9 | Evidence proportionate | departs | D-06 |
| P-10 | Conclusions match results | departs | C-05, E-01, E-02 |
| P-11 | Same samples everywhere | departs | A-07 |
| P-12 | Numbers recompute | departs | C-03, D-05 |
| P-13 | Figures match text | complies | B-01, B-04 |
| P-14 | Sample numbers stated | departs | A-06 |
| P-15 | Scatter fits measurement | complies | C-04 |
| P-16 | Harmonics and breakdown tested | departs | D-04, D-06 |
| P-17 | Independent corroboration | departs | D-06 |
| P-18 | STFT window and resolution | departs | D-05 |
| P-19 | Assignment discriminating | departs | C-01 |
| P-20 | LK fit details | departs | C-04 |

## Effect on verdicts

No verdict changed.
