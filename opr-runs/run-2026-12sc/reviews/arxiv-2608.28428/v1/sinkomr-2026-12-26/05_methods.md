# Phase 5: Methods deep-dive

## Topic 1: Photon-number and power calibration

**What the paper does.** Probe and pump powers from nominal attenuation plus 6 dB; n̄ from Eq. S2, n̄p from Eq. S6 (p.4, p.13).

**What standard practice requires.** Input–output relations between launched power and photon number [C-002]; ideally an in-situ calibration.

**Assessment.** Gap. The few-dB uncertainty is stated. Eq. S2 as printed lacks one power of frequency and carries Z0/Zr, taken from [C-011], which S6 does not have. The paper reports no in-situ calibration. The agreement of the measured K with the model curves, whose parameters come from the linear shift, supports the scale used (see F-01).

**Claims affected.** F-01, F-04, B-02, B-05, E-05.

**What would close it.** An AC-Stark or equivalent calibration, or a derivation of Z0/Zr, and error bars that include the power scale.

## Topic 2: Kerr extraction

**What the paper does.** δω = 2Kn̄ + K′n̄² fitted to power sweeps (S3); main text says K ≈ δω/n̄.

**What standard practice requires.** One convention for K in the Hamiltonian, the fit and the model [C-001].

**Assessment.** Sound as a method (bare-resonator control, Fig. S4b); gap in notation: the S3 factor 2 and the sign of K′ do not match the plotted fit.

**Claims affected.** F-02, B-01.

**What would close it.** The fit function as used, and fit uncertainties.

## Topic 3: Gain extraction of g3

**What the paper does.** Lorentzian fit to on/off ratio, then Eq. S5 with gain kept near 10 dB or lower.

**What standard practice requires.** The degenerate-gain expression with signal detuning [C-001] and, for a lossy port, κe and κ.

**Assessment.** Sound choice to use modest gain; gap: lossless formula applied to a resonator whose pump-off reflection dips by several dB; detuning term written as δp².

**Claims affected.** F-03, C-02, C-03, E-07.

**What would close it.** Refit with measured κe/κ at each flux.

## Topic 4: Amplifier characterisation

**What the paper does.** Pump map, compression sweep, ΔSNR from 400 VNA points (Sec. E).

**What standard practice requires.** Bandwidth at 3 dB, gain referenced to the incident signal, and noise referenced to a calibrated input.

**Assessment.** Partly sound (compression and detuning dependence shown); gap: stated bandwidth does not match Fig. S5c; gain and ΔSNR are relative to pump-off. The paper says the chain is uncalibrated.

**Claims affected.** E-04, E-06, E-07.

**What would close it.** Fitted linewidth; calibrated input and noise measurement.

## Topic 5: Model and fits

**What the paper does.** Effective short-junction Andreev model, one or two channels, λ free; separate parameters for double-junction K and g3 (Tables S1, S2).

**What standard practice requires.** Stated free parameters with uncertainties [C-003, C-004, C-005].

**Assessment.** Sound as a qualitative description; gap: Δ described as fixed but differs in Table S1; no parameter uncertainties; main-text c_n sign.

**Claims affected.** A-04, A-08, D-01, D-02, E-02.

**What would close it.** A fit table with free and fixed parameters marked.

## Topic 6: Sampling, replication and availability

**What the paper does.** One device, two junctions, six single-junction gate settings (I–VI) and two double-junction settings. No data or code statement.

**What standard practice requires.** Stated numbers of devices and cooldowns; accessible data.

**Assessment.** The two junctions reproduce the behaviour, which is a strength; one device; data not available. Fig. 2 and S7 show distinct data; marker positions mirrored about π agree closely but are not exact copies.

**Claims affected.** none (caveat on generality).

**What would close it.** Data deposit; second device.

Cosmetic points noted while reading: "Gothemburg", "Plank", "piched-off"; Eq. S10 has c̃2 where c̃3² is meant; Sec. E cites Fig. S5b for a trace in S5c; Supp [2] has no address.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties given and propagated | departs | Topics 1, 5; A-07 |
| P-3 | power calibration and effect | departs | Topic 1; F-01, F-04 |
| P-4 | control without junctions | complies | A-02, B-01 |
| P-5 | alternatives to 3WM gain | complies | C-01, E-08 |
| P-6 | processing described, robust | not enough detail to tell | Topic 5; A-08 |
| P-7 | headline statements match results | departs | E-04; B-04 gate zero inferred, not swept |
| P-8 | values agree across paper | departs | B-05, A-08, E-04, F-02 |
| P-9 | separate panels, separate data | complies | Topic 6 |
| P-10 | devices and cooldowns | departs | Topic 6 |
| P-11 | photon-number formulas | departs | F-01 |
| P-12 | Kerr convention | departs | F-02, D-02 |
| P-13 | gain formula | departs | F-03 |
| P-14 | gain reference and bandwidth | departs | C-02, E-06, E-07 |

## Effect on verdicts

No verdict changed.
