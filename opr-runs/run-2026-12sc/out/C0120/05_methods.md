# Methods deep-dive

## Topic 1: Linear calibration and fit

**What the paper does.** Fits path factors (delay times cubic complex polynomial) together with the device model; noise thermometry fixes the absolute scale (Methods).

**What standard practice requires.** A reference independent of the device, or an explicit background/leakage term [C-001, C-002].

**Assessment.** Sound for transmission ratios (reciprocity fixes them); gap for reflection-based parameters. The transmission-only argument for extra loss (A-03) survives it.

**Claims affected.** A-03, A-04, A-05, A-07.

**What would close it.** Switched cryogenic standards, or a leakage term in the fit.

## Topic 2: Swept CW nonlinear measurement

**What the paper does.** Up and down sweeps, about 1 ms per point, step correction of 0.88 dB, transient frequencies excluded from fits.

**What standard practice requires.** Report which history produces each state and remove event-triggered states from performance figures.

**Assessment.** Sound for the peak (two sweep directions agree). Gap: the upward-sweep window above about 0.2 dBm opens at the 10.016 GHz switching event (origin unclear per Methods), and the text does not say which sweep the bandwidth uses; Fig. 5d shows similar widths for both.

**Claims affected.** B-01, B-02.

**What would close it.** Bandwidth per sweep direction, and with a fixed-frequency turn-on.

## Topic 3: Drive-ratio and power scale

**What the paper does.** Linear calibration (0.5 dB port offset), collapse (2.43 dB), fitted ρ (3.8 dB), reflection Kerr slopes.

**What standard practice requires.** One drive ratio, or an explanation.

**Assessment.** Gap, disclosed: 1.4 dB disagreement; the Kerr slopes differ by the same 1.4 dB; the pulsed shift is 3.3 dB; chip power at the maximum recomputes to -40.9 dBm, not -42 dBm; photon number disagrees with power balance.

**Claims affected.** A-09, B-06, C-06.

**What would close it.** Independent input calibration of both branches and a power-balance measurement of stored energy.

## Topic 4: Pulsed measurements

**What the paper does.** Separate pulses per direction, bypass normalisation, route offset removal, grid maxima against time.

**What standard practice requires.** Loss and contrast at one stated operating point for each width.

**Assessment.** Sound time resolution and floor checks; gap in that pulse forward loss (-9.6 dB) is not carried to abstract or conclusions, and the 2 µs statement conflicts with Fig. 5e.

**Claims affected.** C-01, C-02, C-05.

**What would close it.** Pulse-integrated transmission per width.

## Topic 5: Sample and configuration

**What the paper does.** One device; two configurations (DC port bonded or not) with 18 dB different CW contrast.

**What standard practice requires.** State which configuration each claim holds in.

**Assessment.** Stated in the body; summaries combine both. No second device or cooldown is reported.

**Claims affected.** B-07, C-01, D-05.

**What would close it.** A second chip, and the bonded-state CW maps.

## Topic 6: Availability

**What the paper does.** Data and analysis code on request; supplement and software referenced but absent from arXiv.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap.

**Claims affected.** A-07, C-06, C-07, D-03.

**What would close it.** Upload the supplement and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter and residuals against noise | not enough detail to tell | A-09; Topic 1 |
| P-2 | Uncertainties on headline numbers | departs | B-01: in text, not abstract |
| P-3 | Data and code availability | departs | Topic 6 |
| P-4 | Controls and nulls | complies | A-01, D-01 |
| P-5 | Processing and raw data | departs | Topic 1; raw not shown |
| P-6 | Values consistent and recomputable | departs | B-06, C-02 |
| P-7 | Independent calibration, leakage | departs | Topic 1 |
| P-8 | Alternative models, uncertainties | departs | A-04: no parameter uncertainties |
| P-9 | Values tied to operating point | departs | A-10, D-02 |
| P-10 | Per configuration and sweep | departs | B-02, Topic 5 |
| P-11 | Pulsed traces and resolution | departs | C-02 |
| P-12 | Pulse forward loss with contrast | departs | C-01 |
| P-13 | Devices and cooldowns | departs | Topic 5: one |
| P-14 | Supplementary material | departs | Topic 6 |
| P-15 | Scoped comparative statements | departs | E-03 |

## Effect on verdicts

No verdict changed.
