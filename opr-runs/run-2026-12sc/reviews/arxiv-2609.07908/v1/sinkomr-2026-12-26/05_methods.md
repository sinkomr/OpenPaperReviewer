# 05 Methods

## Topic 1: Pulsed-NMR calibration chain
**What the paper does.** Tip angle from the decay of FID amplitude over a pulse train (Fig. 3c); α = A0/θ (Fig. 3d).
**What standard practice requires.** A calibration with all field points, stated fit model and uncertainty [C-001].
**Assessment.** Sound in principle: determining θ from saturation avoids relying on the B1 field. Gaps: offset in the fit not stated, 12 of 22 fields shown, χ² ≈ 48/11, α(f) not treated.
**Claims affected.** A-03, A-04, A-05.
**What would close it.** Per-field table of α with the fit model.

## Topic 2: Spin response function and signal model
**What the paper does.** Takes λ(ω) from a carrier sweep with 40 µs pulses (Fig. 4) and uses Eq. (1).
**What standard practice requires.** A lineshape free of the excitation bandwidth and a formula consistent with its normalization [C-001].
**Assessment.** Gap. Fig. 4 is dominated by the pulse (FWHM ≈33 kHz predicted, ≈35 kHz fitted, against a 9 kHz line).

Calculation. Unit-area Lorentzian, frequency in Hz; λ(Δ) in µs.

| Offset Δ from field point | λ used (Fig. 4, 35 kHz) | λ for a 9 kHz line | Mxy/(MzΩ), absorption (λ9/2) | Mxy/(MzΩ), magnitude |
|---|---|---|---|---|
| 0 | 18.4 | 70.7 | 35 | 35 |
| 10 kHz | 13.8 | 11.9 | 6.0 | 14.5 |

If the analysis set Mxy/(MzΩ) = λ_used, then against Bloch response for a 9 kHz line it understates the signal 1.9× on resonance, and midway between field points overstates it 2.3× (absorption only) or is within 5 % (magnitude). So the net effect on g_d depends on which response and combination rule were coded. This is a calculation from the paper's numbers under a Lorentzian assumption; a CSA-shaped line would change the figures.
**Claims affected.** A-11, B-01, D-03.
**What would close it.** Lineshape with pulses ≳300 µs, and the coded formula.

## Topic 3: Statistics and limit setting
**What the paper does.** χ² PSD, matched filter, Gaussian model (Fig. 5), 3.355σ threshold.
**What standard practice requires.** Exclude the coupling whose expected SNR equals the target (5) [C-002, C-001].
**Assessment.** Threshold sound; the stated conversion uses the threshold value; no formula, so the absolute scale cannot be reproduced.

Order-of-magnitude check (assumptions: T_pickup chain as calibrated, signal power V²/2, Fig. 5's σ ≈ 0.0226 µV² at 4757 kHz):

| g_d (GeV⁻²) | V, λ = 18.4 µs (µV) | SNR | V, λ = 35 µs (µV) | SNR |
|---|---|---|---|---|
| 4e-4 | 0.12 | 0.32 | 0.23 | 1.2 |
| 8e-4 | 0.24 | 1.3 | 0.46 | 4.7 |
| 1.6e-3 | 0.48 | 5.2 | 0.92 | 19 |

SNR scales as g_d² λ². Falsifier: a documented normalization of the filtered PSD, or a combined data set larger than Fig. 5's, that gives SNR 5 at 4e-4.
**Claims affected.** C-06, D-03.
**What would close it.** One worked field point from raw PSD to g_d.

## Topic 4: Filtering and vetoes
**What the paper does.** Two-step Savitzky-Golay, matched filter, field-dependence and rescan vetoes, injection (Fig. 6).
**What standard practice requires.** End-to-end injection at threshold-level coupling [C-002].
**Assessment.** The attenuation measurement and 9 % correction are sound. Vetoes are not injection-tested; filter parameters not given.
**Claims affected.** C-01, C-04, C-05, D-03.
**What would close it.** Recovery fraction at g_d ≈ 4e-4 through the whole chain.

## Topic 5: Consistency of reported ranges and quantities
**What the paper does.** Quotes bands, masses and integration times in text and abstract.
**What standard practice requires.** One value per quantity, matching the figures.
**Assessment.** Gap: mass range, band edges, calibration band, 68 blocks, T2* versus linewidth, 3.335σ versus 3.355σ, ρDM.
**Claims affected.** A-07, B-04, C-06, C-07, D-01, D-02.
**What would close it.** Corrected text.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Data and analysis detail sufficient to repeat.
**Assessment.** Gap.
**Claims affected.** D-03.
**What would close it.** Spectra, field list and analysis code in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and reproducibility | departs | Topic 6; D-03 |
| P-2 | Uncertainties carried to g_d | departs | D-03, D-05 |
| P-3 | Nulls and tested vetoes | departs | C-04 |
| P-4 | Filtering specified and robust | not enough detail to tell | Topic 4; C-01 |
| P-5 | Conclusions match figures | departs | D-01, D-02, D-03 |
| P-6 | Numbers consistent | departs | Topic 5 |
| P-7 | Scatter and threshold statistics | departs | A-03, A-04, C-03 |
| P-8 | Limit at target SNR | not enough detail to tell | C-06 |
| P-9 | Injection at claimed sensitivity | departs | C-05 |
| P-10 | Lineshape free of excitation width | departs | A-11 |
| P-11 | Formula matches normalization | departs | B-01 |

## Effect on verdicts

No verdict changed.
