# Methods deep-dive

## Topic 1: cryogenic four-port measurement and fixture compensation

**What the paper does.** Room-temperature UOSM calibration, then compensation of the cold cables with a four-port short measured at 4 K (§IV-A).

**What standard practice requires.** A correction checked on a standard that was not used to derive it, with an uncertainty on the corrected transmission (unverified judgement, P-18).

**Assessment.** Gap. The quoted residuals (0.008 dB, 0.06°) are on the correction standard. A single-standard correction leaves match and tracking errors, which the paper states. The only spread shown, between port combinations, is about ±4° and ±0.2 dB, larger than the margins by which the measured values relate to the stated bounds. Stating the ripple limitation openly and showing port-to-port error bars are sound.

**Claims affected.** B-01, B-02, C-01, C-02, C-03.

**What would close it.** A cold thru or known two-port; an error budget for |S31|, |S41| and phase.

## Topic 2: hybrid design and modelling

**What the paper does.** Equal-ripple synthesis (Table I), FEM extraction (Table II), transmission-matrix model, full-wave optimisation (§II).

**What standard practice requires.** Enough geometry and parameters to reproduce the model (unverified judgement).

**Assessment.** Sound in structure: Table I recomputes as a 3 dB equal-ripple design with 0.31 dB ripple, and the measured imbalance stays within about twice that. Gaps: subsection lengths not stated; L′, C′ units wrong; Z0e quoted as 207.0 against 205.7 Ω; SiO₂ given as 400 nm in Fig. 4 and 350 nm in §III; final full-wave geometry and capacitor values not reported.

**Claims affected.** A-03, A-05, B-03.

**What would close it.** A layout table with final dimensions and as-built values.

## Topic 3: derived performance figures (bounds and loss)

**What the paper does.** Quotes bounds on imbalance; shows transmission (Fig. 6).

**What standard practice requires.** Bounds read from the data, with uncertainty; a stated insertion loss.

**Assessment.** Gap. The phase bound is exceeded by about 1° in the plotted data; the amplitude bound holds to rounding; no loss figure is given although up to about 1 dB excess follows from Fig. 6a. The simulated phase itself reaches about 96°, above the 5° design target.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** A table of maximum imbalance and loss by sub-band.

## Topic 4: receiver image-rejection measurement

**What the paper does.** Kerr three-ratio method with CW tone and hot/cold loads, every 50 MHz, at one LO frequency (§IV-B).

**What standard practice requires.** Correct formulas, a stated uncertainty method, and separation of the component under test from the rest of the chain (unverified judgement; [C-004] shows that reflections elsewhere in the chain can dominate IRR).

**Assessment.** Partly sound: a system-level measurement with error bars and M_DSB shown is a strong check of usability. Gaps: Eqs. 16–17 wrong as printed; error-bar propagation only named; data end at 19.5 GHz; one LO, one hybrid, so the hybrid's share of the IRR cannot be isolated; the 10 K noise-temperature offset does not match Fig. 8a (about 18 K).

**Claims affected.** D-01, D-04, D-05, D-08.

**What would close it.** Data to 20 GHz, a second LO setting, a reference-hybrid run or cascade model.

## Topic 5: replication, availability and consistency

**What the paper does.** Reports one device; no data or code statement.

**What standard practice requires.** Numbers of devices and cooldowns; data for the headline figures.

**Assessment.** Gap, not decisive for a device demonstration: results should be read as one device's. No claim of reproducibility or yield is made. Text and figures differ in the places listed above and in the port labels: Eqs. 14–15 use S21 and S31, while Fig. 6 plots S31 and S41 and Fig. 7 gives S21 as isolation. The equations need S31 and S41. The abstract's "10–20 dB" differs from the body.

**Claims affected.** C-01, C-02, D-09.

**What would close it.** Publish S-parameters and IRR tables; state sample count; fix labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 5 |
| P-2 | model reproducible | departs | A-05; Topic 2 |
| P-3 | uncertainties with origin | departs | B-02, D-01; Topic 3 |
| P-4 | calibration uncertainty carried | departs | Topic 1 |
| P-5 | calibration validated | departs | B-01; Topic 1 |
| P-6 | control measurement | departs | D-08 |
| P-7 | alternatives tested | departs | B-03, D-07, D-08 |
| P-8 | processing steps described | not enough detail to tell | Topics 1, 4 |
| P-9 | raw data, robustness | not enough detail to tell | Topic 1 |
| P-10 | independent lines of evidence | complies | E-06 |
| P-11 | conclusions match results | departs | C-02, D-08, D-09 |
| P-12 | values beyond limits | complies (no such value apart from mislabelled units) | A-03 |
| P-13 | same values everywhere | departs | A-05, D-09; Topic 2 |
| P-14 | numbers recompute | departs | A-03, D-04, D-05 |
| P-15 | figures match text | departs | C-02, D-05, D-06 |
| P-16 | number of devices | departs | Topic 5 |
| P-17 | averaging and hedges stated | departs | D-02 |
| P-18 | independent cold standard | departs | B-01; Topic 1 |
| P-19 | loss closed | departs | C-03 |
| P-20 | compared with ideal synthesis | complies | A-01; Topic 2 |
| P-21 | reflections separated from balance | departs | D-08 |
| P-22 | IRR formulas correct | departs | D-04 |

## Effect on verdicts

No verdict changed.
