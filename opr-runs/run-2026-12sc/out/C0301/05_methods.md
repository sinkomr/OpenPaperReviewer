# Methods deep-dive

## Topic 1: Power calibration and Kerr extraction

**What the paper does.** Quotes on-chip pump powers; the chain has 3 × 20 dB of attenuators (Fig. 1c). Fits Eqs. 3 and 5 to the pumped shifts (Sec. 3.1). The initial nc formula has ħ where h is needed.

**What standard practice requires.** A stated input-line attenuation, with its uncertainty, behind any photon number [C-002].

**Assessment.** Gap. Cable and component losses and the calibration are not given; no uncertainty on K, nc or Q. K scales inversely with the assumed power. The plotted data are consistent with the model's slope. The lumped-element cross-check does not recompute from the printed formula.

**Claims affected.** B-02, B-03, E-04.

**What would close it.** Cryogenic line calibration, fit uncertainties, and the L, C, Z0 used.

## Topic 2: Gain measurement

**What the paper does.** VNA transmission with a CW pump, pump frequency stepped by 6 kHz; gain quoted against the off-resonant baseline (Sec. 3.3, Fig. 4).

**What standard practice requires.** Pump-off reference, stated probe power, compression and noise measurements where amplifier performance is claimed [C-015], [C-014].

**Assessment.** Partly sound: the reference is stated and the gain and width recompute from Fig. 4(b). Gap: one trace, probe power and applied field not stated for Fig. 4, no repeat; the maximum depends on the step size next to the fold. Noise and saturation are not measured and are presented as future work.

**Claims affected.** D-03, D-05, F-01, F-02.

**What would close it.** Repeated finer sweeps with pump-off traces, probe-power dependence, noise and compression.

## Topic 3: Model against data

**What the paper does.** Computes Fig. 4(c) from the caption's parameters and compares by eye.

**What standard practice requires.** Matched line cuts or residuals.

**Assessment.** Gap. The jump frequency and topology agree; signal-dip depth (about 0.5 dB model, 10–15 dB data) and width at 15 dB gain (about 165 against 316 kHz) do not (my calculation from Eqs. 3–6).

**Claims affected.** E-01, E-02.

**What would close it.** Overlays, and a pump-dependent loss term if needed.

## Topic 4: Origin of the nonlinearity and controls

**What the paper does.** One resonator, no SQUID-free control, no f0-versus-flux curve.

**What standard practice requires.** Flux tuning to show the SQUID's participation [C-004].

**Assessment.** Gap. At the gain point the Kerr model implies a peak current near 1.7 mA and a self-shift of about 0.88 MHz, both beyond what two 330 µA bridges at zero flux in an assumed 50 Ω λ/4 resonator provide as Josephson elements (block D-06).

**Claims affected.** D-06.

**What would close it.** Flux dependence of gain and shift; the same sweep on a bare resonator of the chip.

## Topic 5: Internal consistency and reporting

**What the paper does.** See the listed locations.

**What standard practice requires.** One value per quantity, labelled axes.

**Assessment.** Gaps, none affecting a headline by itself: pump frequency in Fig. 3(c) against the text (C-04); unlabelled x ticks in Fig. 3(c); κint 76 against 38 kHz (A-07); "applied magnetic field at 15 mT" (Sec. 1) should read 15 mK; "45 dBm power difference" should be 45 dB; "50 kHz" blue detuning is measured from a rounded f0 (Fig. 2a gives a dip to pump spacing near 75 kHz at low power, which includes a small shift); reference [36] repeats [3].

**Claims affected.** A-07, C-04.

**What would close it.** Corrections to text and figure.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data for Figs. 2–4.

**Assessment.** Gap.

**Claims affected.** None changes verdict.

**What would close it.** Raw traces and the fitting script in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | B-03; Topic 1 |
| P-3 | One value per quantity | departs | C-04, A-07; Topic 5 |
| P-4 | Derived numbers recompute | departs | B-03, E-04; Topics 1, 3 |
| P-5 | Figures match text | departs | C-04; Topic 5 |
| P-6 | Panels show separate data | complies | no duplication seen |
| P-7 | Control measurement | departs | D-06; Topic 4 |
| P-8 | Alternatives tested | departs | D-06, B-07 |
| P-9 | Evidence proportionate | departs | D-06, E-01 |
| P-10 | Conclusions match results | departs | E-02, F-01, F-02 |
| P-11 | Values beyond limits | departs | D-06 |
| P-12 | Processing described | not enough detail to tell | B-04; Topic 1 |
| P-13 | Devices and repeats | departs | one resonator, no repeats; Topic 2 |
| P-14 | Uncertainties | departs | Topic 1 |
| P-15 | Power calibration | departs | B-02; Topic 1 |
| P-16 | Gain reference | not enough detail to tell | D-03; Topic 2 |
| P-17 | Noise and compression | departs | F-01; Topic 2 |
| P-18 | Line attenuation for K | departs | Topic 1 |
| P-19 | Flux tuning shown | departs | D-06; Topic 4 |

## Effect on verdicts

No verdict changed.
