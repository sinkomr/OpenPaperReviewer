# Phase 5: Methods deep-dive

## Topic 1: TES readout and charge calibration

**What the paper does.** Laser-quantised peaks at 1590 nm, ETF pulse integral and template fit (Sec. III, App. C).

**What standard practice requires.** Resolved quantised peaks with Poisson statistics [C-003].

**Assessment.** Sound. The quantised scale is self-calibrating and the ETF integral of the Fig. 5(d) pulse (about 13 eV) agrees with 3 pairs at eps_NTL near 0.087. Gap: the two analyses differ in width by about a factor of two (Fig. 2 against Fig. 3(c)) and which one gives each quoted number is not stated; laser zero-photon events are absent from Fig. 3(c) without explanation; with the bin width of about 0.026 e-h visible in Fig. 3(c), the laser counts sum to about 1.7e5, more than the 72,000 pulses of a 2 h run at 10 Hz (the background curve sums to about 5e6, consistent with the quoted rate).

**Claims affected.** B-02, B-04, B-05, C-01.

**What would close it.** State method, bin width, cuts and live time for each figure.

## Topic 2: Resolution and efficiency against bias

**What the paper does.** Eqs. (1)-(2), eps_NTL at 15 and 90 V, 0.06 pair at 90 V.

**What standard practice requires.** Data and uncertainties behind fitted laws (JCGM 100, card C-UNCERTAINTY).

**Assessment.** Gap: no plot or table against bias. the 0.06 pair quoted at 90 V matches the one-pair width from Eq. (1) and eps_NTL = 0.08, while the zero-pair width would be 0.045; the text calls it the baseline resolution.

**Claims affected.** B-04, B-05, B-08, E-02, E-03.

**What would close it.** Width, eps_NTL and tail fraction against bias.

## Topic 3: Heat-only rejection

**What the paper does.** NTD-triggered 11 h at 70 V; ionization against E_NTD (Fig. 4).

**What standard practice requires.** Leakage and efficiency against energy, and comparison with earlier Ge heat-ionization results [C-001]; a claim about the low-energy excess in the energy range where it is reported [C-004].

**Assessment.** Sound as a qualitative two-channel separation. Gap: no leakage number; eVee axis hides that 120 eVee is about 2.8 keV of phonon energy for heat-only events (E_NTD in eVee = E_phonon/(1 + V/3 - small ETF term), about 23 at 70 V). The TES channel's passive insensitivity to bulk phonon-only events is a further suppression the paper describes but does not test against the excess. Fig. 3(a) uses 8 h 20 min and Fig. 4 uses 11 h at 70 V, with no run-selection rule.

**Claims affected.** D-01, D-02, D-05, D-06, D-07.

**What would close it.** Leakage fraction against energy; run selection; NTD resolution measurement.

## Topic 4: Position dependence

**What the paper does.** Field simulation; rank-ordering of K events (Fig. 6); flat eps_NTL line.

**What standard practice requires.** A measured or simulated position dependence, with statistics (unverified judgement).

**Assessment.** Gap: the Fig. 6 distance axis is assumed, the value within 1 mm rests on one or two steps (a handful of events at most), and the flat eps_NTL line is not a measurement against distance. Sound: eps_NTL calibration correctly neglects recoil energy (Eq. D2), and the 9-10% L and K widths bound overall non-uniformity including saturation.

**Claims affected.** E-01, A-03.

**What would close it.** Collimated or multi-point illumination, or a phonon and charge-transport simulation.

## Topic 5: Attributions of backgrounds and tails

**What the paper does.** Names bonding-pad collection, far-infrared photons, tunnel ionization, SU-8 charging, trapping.

**What standard practice requires.** A measurement whose outcome differs between alternatives (card C-CONTROLS), as in bias and intensity scans for Si [C-003].

**Assessment.** Gap: none is tested with shown data. Part of the 2 e-h background peak may be accidental pile-up: the 2/1 area ratio in Fig. 3(c) is about 0.011, the order of 500 Hz times a few tens of µs. The effective resolving time of the integral analysis is not given, so this is not quantified; a time-structure analysis would test it. Sound: Fig. 7 documents space-charge degradation and the stability of peak positions well.

**Claims affected.** B-07, C-02, C-03, D-03, E-03.

**What would close it.** Controlled variations of IR load, bias polarity and regeneration time.

## Topic 6: Availability and consistency

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data and a repeatable analysis (card C-AVAILABILITY).

**Assessment.** Gap: no repository; cuts and trigger efficiency unstated. Mass 40.5 g is inconsistent with 30 mm x 10 mm (37.6 g). The text says TES rise and decay are about three orders of magnitude shorter than NTD; 10 µs against 2 ms is 200x, 20 µs against 60 ms is 3000x.

**Claims affected.** B-01.

**What would close it.** Data deposit; corrected mass or dimensions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 6 |
| P-3 | Uncertainties stated | departs | B-05, B-10 |
| P-4 | Uncertainties propagated | complies | B-09 |
| P-5 | Calibration described | complies | Topic 1 |
| P-6 | Controls for effects | departs | Topic 5 |
| P-7 | Choices protected from expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | departs | Topic 5 |
| P-9 | Processing steps described | not enough detail to tell | Topic 1 |
| P-10 | Raw data shown | complies | Fig. 3(b), B-01 |
| P-11 | Robust to processing | departs | Topic 1; B-02 |
| P-12 | Evidence for tier-3 | departs | D-01, D-06; B-03 |
| P-13 | Independent evidence lines | complies | A-01 |
| P-14 | Conclusions match results | departs | D-01, D-06 |
| P-15 | Same values everywhere | departs | Topic 6; B-04 |
| P-16 | Numbers recompute | departs | B-04, A-04 |
| P-17 | Figures match text | complies | E-05; Topic 1 caveats |
| P-18 | Sample size stated | departs | E-01; one device |
| P-19 | Exclusions and scatter | not enough detail to tell | Topic 3 |
| P-20 | Position dependence measured | departs | Topic 4 |
| P-21 | Quantised laser calibration | complies | Topic 1 |
| P-22 | Heat-only rejection quantified | departs | Topic 3 |
| P-23 | Excess claimed in its range | departs | D-01 |
| P-24 | Tail contributions quantified | departs | B-07 |

## Effect on verdicts

No verdict changed.
