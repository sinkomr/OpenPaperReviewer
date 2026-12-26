# Phase 5: Methods deep-dive

## Topic 1: CW X-band measurement

**What the paper does.** EMX-Plus, 9.8 GHz, 100 kHz modulation, 1 G amplitude, 2 mW, 0.01 ms time constant (Sec. II). These settings are stated, which is sound.

**What standard practice requires.** An empty-resonator and substrate background; for broad lines in metals, a line-shape model with both rotating components [C-008].

**Assessment.** Gap: no background or control spectrum, no y-axis labels, no conversion time; a "non-saturating" power is asserted without a power series. The 1 G modulation exceeds the smallest B_min values.

**Claims affected.** B-02, D-01, D-03, C-02.

**What would close it.** Empty rod, unoxidized Bi, power and modulation series.

## Topic 2: Field sweep and instrumental lag

**What the paper does.** Estimates lock-in lag only.

**What standard practice requires.** A standard sample against rate and direction (unverified judgement).

**Assessment.** Gap. Fig. 2 shows a forward-backward offset equal to about 14 G of field (digitized: 0.09-0.11 units at a slope of 0.0066 units/G). How zero field was reached and the magnet history are not given. A lag of this size would be invisible on the upper part of Fig. 1 (above 3500 G: at most 10 G × 4×10^-4 units/G = 0.004 of 4.9 units), so the absence of visible lag in the high-field wing does not test it.

**Claims affected.** A-03, B-04, C-05, C-06, C-09.

**What would close it.** DPPH and empty-rod series; independent teslameter.

## Topic 3: Extraction of B_min and the power-law fit

**What the paper does.** 15 points, linear fit in log-log (Fig. 4).

**What standard practice requires.** Extraction rule, error bars, repeats.

**Assessment.** The fit is reproducible from the plot (sound). Gap: extraction and uncertainties not described; rates stop near 70 G/s.

Values digitized from Fig. 4 (reading uncertainty about 2 % in V and B_min):

| V (G/s) | 1.0 | 2.0 | 2.5 | 4.0 | 5.0 | 6.3 | 8.0 | 10 |
|---|---|---|---|---|---|---|---|---|
| B_min (G) | 0.57 | 0.89 | 1.10 | 1.61 | 1.98 | 2.35 | 2.75 | 3.21 |
| B_min/V (s) | 0.57 | 0.45 | 0.44 | 0.40 | 0.40 | 0.38 | 0.34 | 0.32 |

| V (G/s) | 12.5 | 14 | 20 | 25 | 50 | 63 | 70 |
|---|---|---|---|---|---|---|---|
| B_min (G) | 3.64 | 4.47 | 5.72 | 6.35 | 9.48 | 9.78 | 15.1 |
| B_min/V (s) | 0.29 | 0.31 | 0.29 | 0.25 | 0.19 | 0.16 | 0.22 |

**Claims affected.** A-04, B-06, C-02, C-03, C-06.

**What would close it.** Publish the table and raw traces with repeats.

## Topic 4: Sample preparation and characterization

**What the paper does.** Melt growth after [11], air oxidation.

**What standard practice requires.** Phase, thickness, composition, magnetometry of the measured specimen.

**Assessment.** Gap: none reported; number of crystals unstated.

**Claims affected.** A-01, B-03, E-02, E-03, D-01.

**What would close it.** XRD/Raman, XPS, SQUID, several crystals.

## Topic 5: Line-shape analysis and theory comparison

**What the paper does.** Eq. (5) bound; exponent compared with 3/4.

**What standard practice requires.** A fitted line shape with a resolved resonance; a named universality class with its published exponents [C-001] [C-002].

**Assessment.** Gap: the linewidth does not follow from the stated inputs, and the theory value is not that of the named classes.

**Claims affected.** C-04, C-05, D-03, D-04.

**What would close it.** Multi-frequency data; correct exponents.

## Topic 6: Availability

**What the paper does.** Data on request only.

**Assessment.** Gap: a few traces and 15 points could be deposited.

**Claims affected.** none.

**What would close it.** Deposit raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis described | departs | Topic 3 |
| P-3 | Uncertainties stated | departs (only β) | C-03, C-06 |
| P-4 | Uncertainty propagation | departs | C-06, D-05 |
| P-5 | Near-zero field calibration | departs | Topic 2 |
| P-6 | Controls | departs | Topic 1 |
| P-7 | Alternatives measured | departs | C-09, D-01 |
| P-8 | Processing and raw data | not enough detail to tell | Topic 3 |
| P-9 | Evidence in proportion | departs | E-03, C-05 |
| P-10 | Values beyond usual ranges | departs | D-04, C-04 |
| P-11 | Consistency of values | departs | A-04, B-06, C-02 |
| P-12 | Recomputation | departs for D-03, C-07; complies for C-03, C-11 | group C, D |
| P-13 | Figures readable | departs (no y axes, no legend in Fig. 3) | B-02 |
| P-14 | Sample number | departs | Topic 4 |
| P-15 | Scatter | complies | C-03 |
| P-16 | Broad-line analysis | departs | D-03 |
| P-17 | Metallic substrate loss | departs | D-01 |
| P-18 | Magnet lag control | departs | A-03 |
| P-19 | Theory exponent traced | departs | C-04 |

## Effect on verdicts

No verdict changed.
