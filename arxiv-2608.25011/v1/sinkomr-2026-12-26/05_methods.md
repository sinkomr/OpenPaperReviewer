# Phase 5: Methods deep-dive

## Topic 1: High-rate noise spectra and the aliasing prediction

**What the paper does.** Records single-detector noise at about 400 kHz with multiplexing off, predicts the 13.7 kHz aliased spectrum and overlays it on multiplexed data (§3, Fig. 2b).

**What standard practice requires.** The same method was used on Keck Array detectors [C-005]. The folding, filters and signal band should be stated, and the comparison shown over that band (about 0.1-1 Hz [C-005, C-008]).

**Assessment.** Sound in design, and the strongest evidence in the paper: a directly measured spectrum predicts an independently acquired one at low frequency. Gaps: folding and filtering not described; multiplexed trace departs from the prediction above about 500 Hz without comment; comparison starts near 2 Hz; one detector at one bias.

**Claims affected.** B-04, B-05, B-06.

**What would close it.** The processing described, the overlay from 0.1 Hz, and the ratio of predicted to measured noise for all detectors.

## Topic 2: α, loop gain and stability

**What the paper does.** States that α was extracted from load curves at several bath temperatures (§4, Eq. 9).

**What standard practice requires.** α with its dependence on bias, and for a stability argument L and γ, usually from complex impedance [C-002, C-003].

**Assessment.** Gap: no result is shown. γ, on which the stability limit of Eq. 7 depends, is not mentioned as measured. A companion preprint reports α about five times the design value on unreleased control devices [C-004].

**Claims affected.** B-03, C-01 to C-06, F-01.

**What would close it.** α(R/Rn), L and γ for the deployed detector types.

## Topic 3: Receiver NET against bath temperature

**What the paper does.** Normalised NET at 300, 400, (425,) 450 mK at "the nominal operating resistance" (Fig. 4).

**What standard practice requires.** Matched or calibrated observing conditions, detector yield, repeats and uncertainties (unverified judgement).

**Assessment.** Gap: none of these is stated. The measurement is on the fielded receivers, which is the relevant test, and the caption states that saturation limits the high-temperature end.

**Claims affected.** E-03, E-04, E-05, E-06, E-07.

**What would close it.** Interleaved repeats with uncertainty, yield per temperature, and a noise budget.

## Topic 4: Sample and selection

**What the paper does.** Shows "representative" detectors (Figs. 2, 3; §4).

**What standard practice requires.** Number of detectors, receiver, module and how examples were chosen.

**Assessment.** Gap: none stated; no 270 GHz result is identified although the title names that band. Fig. 3 usefully shows that detectors differ.

**Claims affected.** B-02, B-05, B-07, C-03.

**What would close it.** A table of detectors by receiver and band, and population distributions.

## Topic 5: Completeness and availability

**What the paper does.** §1 announces multiplexing-parameter studies and SQUID settling-time measurements; §4 and §5 describe α, stability and scatter results.

**What standard practice requires.** Each reported result shown or cited; a data availability statement.

**Assessment.** Gap: the settling-time, rate, α, stability and scatter results do not appear; no data or code statement. Settling time and rate results exist for 150 GHz in ref. [4] [C-001].

**Claims affected.** C-01, D-01, D-03, D-04, E-02.

**What would close it.** The missing figures, or citations placed at those sentences.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topic 3; E-04 |
| P-3 | Controls and alternatives measured | departs | C-03, C-06 |
| P-4 | Processing of spectra described | not enough detail to tell | Topic 1 |
| P-5 | Conclusions match shown results | departs | D-04, E-06, B-06 |
| P-6 | Values consistent across paper | departs | E-05 |
| P-7 | Sample sizes and selection | departs | Topic 4 |
| P-8 | Prediction matches over signal band | not enough detail to tell | B-04, B-05 |
| P-9 | Settling limit and rate effect | departs | D-01 to D-04 |
| P-10 | α, L, γ measured | departs | Topic 2 |
| P-11 | Excess noise sources separated | departs | B-05, C-06 |
| P-12 | NET comparisons matched and repeated | not enough detail to tell | Topic 3 |

## Effect on verdicts

No verdict changed.
