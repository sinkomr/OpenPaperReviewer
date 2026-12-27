# Methods deep-dive

## Topic 1: Nutation measurement

**What the paper does.** Echo amplitude against RF power at fixed pulse length at 50, 35, 5 K; FID at 75 K; sine fits (Fig. 3, p.8).

**What standard practice requires.** A shift in nutation is read as quadrupolar only after the RF field at the sample is known at each temperature, and offset effects are excluded. A detuned spin nutates faster [C-011]. The last requirement is my judgement where no source was opened.

**Assessment.** Gap. No tp, H1, calibration, reference nucleus, tuning record or uncertainties; the 75 K point uses a different sequence; free fit offsets leave non-zero signal at zero drive. Sound: the data maxima move monotonically and the selective-excitation factor is correct.

**Claims affected.** C-01, C-02, C-03, C-04, E-01, E-02, E-04, E-05.

**What would close it.** Calibrated gamma B1/2pi at each temperature from a cubic reference, the same sequence throughout, a simulated nu_Q.

## Topic 2: Line shape and hyperfine scale

**What the paper does.** Gaussian-profile extraction of mode and moments, satellite excluded (pp.7-8, Fig. 2).

**Assessment.** Gap: no powder-pattern model with K and EFG tensors. My order-of-magnitude estimate: from K = -0.303% at 75 K, -0.161% at 300 K, chi = 1/690 and 1/1345 mol/emu, A = (dK/dchi) x N_A mu_B = -1.1 T/muB (two-point reading, about ±20%). A net field spread of 20 kHz is 7 mT. A 0.2 muB moment would give up to 640 kHz if transferred fields added, so partial cancellation at the Ca site or a smaller moment is implied. The paper refers to a moment analysis in Methods that is not there. For I = 7/2 the first-order powder standard deviation is 0.77 nu_Q (bound about 26 kHz from 20 kHz if satellites are observed). The second-order central-transition standard deviation is 0.91 nu_Q^2/nu_0, which would allow about 0.7 MHz if every satellite were outside the spectrum.

**Claims affected.** B-05, B-06, B-08, B-10, E-09, E-10.

**What would close it.** Spectra at two fields and a tensor fit.

## Topic 3: Sample

**What the paper does.** One enriched polycrystal; XRD with about 14% BaCO3 (Fig. 5) described as trace (p.6); no naturally abundant data.

**Assessment.** Gap: mass balance, mass correction and occupancies missing. Sound: XRD shows a cubic double perovskite and CW constants agree with literature.

**Claims affected.** A-01 to A-04, A-07, B-03, E-05.

**What would close it.** Full Rietveld table, a mass balance, a second sample.

## Topic 4: Consistency of figures, equations and text

**Assessment.** Gap (wording and labels). Fig. 1c's K^-1 axis reads '10^3 1/%': K = -73 kHz / 22.77 MHz = -0.32%, so K^-1 is about -3.1 per % or -0.31 x10^3 (dimensionless). Eq. (4) prints M(inf)[2 - a exp(...)]; recovery should saturate at M(inf), that is [1 - a exp(...)], as Fig. 4c shows. Sound: chi^-1 matches the quoted CW constants, and M(H) matches chi within about 15%.

**Claims affected.** B-04 (verdict unaffected).

**What would close it.** Correct the label and equation.

## Topic 5: T1 analysis

**What the paper does.** Stretched exponential saturation recovery; activated fit below T* (Fig. 4).

**Assessment.** Sound for the trend. Gaps: constant term and fit range unstated; intrinsic I = 7/2 multi-exponential recovery not discussed (my simulation for central-transition saturation gives an apparent beta of about 0.87).

**Claims affected.** D-02, D-04, D-05, D-06, E-14.

**What would close it.** State the fitted function; fit with the I = 7/2 recovery law times a distribution.

## Topic 6: Applied field

**What the paper does.** All NMR at 7.95 T.

**Assessment.** Gap: field-induced quadrupole not considered, although the paper cites a study of it [C-005]; symmetry allows a term linear in H times the octupole [C-007].

**Claims affected.** E-02, E-04, E-07.

**What would close it.** Field dependence of the EFG.

## Topic 7: Data availability and uncertainties

**Assessment.** Data on request; no code. Error bars appear on T1, beta and sigma, but not on nutation maxima, mode, or the gap.

**Claims affected.** C-04, D-04.

**What would close it.** Deposit spectra, nutation and recovery curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs (on request only) | Topic 7 |
| P-2 | Uncertainty and calibration | departs | Topics 1, 7 |
| P-3 | Controls and alternatives | departs | C-04, E-02 |
| P-4 | Processing described | not enough detail to tell | Topics 2, 5 |
| P-5 | Evidence proportionate | departs | E-01 to E-05 |
| P-6 | Internal consistency | departs | A-02, Topic 4 |
| P-7 | Sample number and scatter | departs (one sample) | E-05 |
| P-8 | Nutation control | departs | C-04 |
| P-9 | tp, H1, nu_Q given | departs | Topic 1 |
| P-10 | Field-induced quadrupole excluded | departs | Topic 6 |
| P-11 | K and EFG tensor fit | departs | Topic 2 |
| P-12 | Stretched versus multi-exponential | departs | Topic 5, D-05 |

## Effect on verdicts

No verdict changed.
