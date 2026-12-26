# Phase 5: Methods deep-dive

## Topic 1: Cross-sample comparison of the dynamic signal

**What the paper does.** Shows OD-FMR maps for tAu = 0, 10, 25 nm with different colour scales (Fig. 2).

**What standard practice requires.** Equal (or recorded) optical power, microwave power and lock-in settings, and a signal normalized to transmitted power. This is the reviewer's judgement from the logic of the comparison, not an outside benchmark.

**Assessment.** Gap. None of the settings is stated, and the absolute signal falls about 13-fold from no mirrors to 25 nm Au. The within-sample resonance of the signal is sound.

**Claims affected.** B-01, B-04, E-06.

**What would close it.** Rotation angle or normalized signal for the three samples under identical conditions.

## Topic 2: Optical resonance measurements and finesse

**What the paper does.** OR spectra beside each map; linewidths and finesse (p.4). Recording transmission in situ at the same spot is a strength.

**What standard practice requires.** Fitted widths with uncertainties; finesse from the measured FSR; consistency with the Airy response [C-001].

**Assessment.** Gap: finesse uses the calculated FSR; the uncoated-sample values do not fit a lossless slab; Fig. 2a's panel is annotated as magneto-optical signal; 0.05 nm steps are coarse against 0.10 nm lines.

**Claims affected.** A-01, A-04 to A-06, A-08, B-10.

**What would close it.** Transmission in volts, fine steps, fits with errors, and a transfer-matrix curve.

## Topic 3: Magnetic resonance linewidth and field axis

**What the paper does.** Fits each wavelength scan to a Lorentzian and plots amplitude against H (Fig. 3b).

**What standard practice requires.** A stated width definition and a multi-mode fit of the field response (mathematics of a Lorentzian response).

**Assessment.** Gap: no fit; 5 Oe matches only the half-power width; Fig. 3b and 3c amplitudes differ (23 against 14 µV at 583 Oe). Resonance fields sit 40-50 Oe below the Kittel values with Ms = 1750 Oe, without comment; no field calibration is given. The slope with frequency is sound.

**Claims affected.** B-07, B-11.

**What would close it.** Complex-Lorentzian multi-mode fit; field calibration.

## Topic 4: Polarization splitting

**What the paper does.** Two spectra, E parallel and perpendicular to M, peak differences and a sinusoid (Fig. 5).

**What standard practice requires.** Peak-fit method, uncertainties, repeats, and a no-sample or second-spot control.

**Assessment.** The alternation is visible and reproducible from Fig. 5b (sound). Gap: splitting (at most 0.041 nm) is below the 0.05 nm step and under half the linewidth; sample, fit method and repeats are not stated; no control for the beam path.

**Claims affected.** D-01, D-02, D-03, D-06, E-05.

**What would close it.** Finer scans over 30 nm on two samples and without a sample.

## Topic 5: Sample reporting and availability

**What the paper does.** States layer thicknesses and Au thicknesses; no data or code statement. Fig. 1c gives 10 µm YIG, text 11 µm.

**What standard practice requires.** Data availability and sample identification per figure.

**Assessment.** Gap: no data statement; one sample per condition apparently; Fig. 5 sample unstated; no uncertainties.

**Claims affected.** Limits confidence generally.

**What would close it.** Deposit raw spectra and list the sample for each figure.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topics 2-4 |
| P-3 | Controls for cavity and birefringence | departs | B-01, D-01; Fig. 2a is a partial control |
| P-4 | Alternatives tested | departs | D-05 to D-09, B-03 |
| P-5 | Fitting described and robust | not enough detail to tell | Topics 3, 4 |
| P-6 | Conclusions matched to results | departs | E-05, E-06 |
| P-7 | Values agree and recompute | departs | A-04, A-06, B-10, D-05 |
| P-8 | Figures show what text says | departs | A-08 |
| P-9 | Number of samples and spots | departs | Topic 5 |
| P-10 | Normalized cavity comparison | departs | Topic 1 |
| P-11 | Linewidth definition | departs | B-11 |
| P-12 | Airy consistency | departs | A-05, A-06 |
| P-13 | Splitting against linewidth | departs | E-05 |

## Effect on verdicts

No verdict changed.
