# 05 Methods

## Topic 1: TLS frequency-shift fit

**What the paper does.** Eq. 1, fitted to up and down sweeps from about 0.1 K, with a high-temperature cut (Sec. III.A, Fig. 2).

**What standard practice requires.** The same expression with F accounted for, as in [C-002].

**Assessment.** Sound for the example shown: Eq. 1 with F = 1 reproduces the plotted curve and value. Fitting frequency rather than Q avoids power dependence and conductor-loss offsets. Gap: fits for the low-loss films are not shown, and the cut rule is not stated.

**Claims affected.** B-01, B-03, D-02.

**What would close it.** All fits with residuals; tan δ against upper cut temperature.

## Topic 2: Geometry and filling factor

**What the paper does.** Microstrip, 300 nm film, F ≈ 1 (Sec. II).

**What standard practice requires.** Strip width and a computed F, or a parallel-plate capacitor as in [C-002].

**Assessment.** Gap, small: width, computed F and measured thickness are absent. Ratios between films are insensitive; absolute values scale as 1/F.

**Claims affected.** A-01, D-02.

**What would close it.** Width and an electromagnetic calculation of F.

## Topic 3: Replication and uncertainty

**What the paper does.** σ over three to four resonators, pooled across samples for some recipes (Sec. III.B).

**What standard practice requires.** Counts of chips and depositions per recipe.

**Assessment.** Gap: σ omits run-to-run, sweep-rate, cut and F terms. The main effects (2.5 to 32 times) are much larger than these are likely to be.

**Claims affected.** B-05, D-01, D-02.

**What would close it.** A repeated deposition of at least the biased 21/30 recipe.

## Topic 4: Controls and film characterisation

**What the paper does.** Matched bias pairs at two ratios; identical resonator stack; index and stress (Sec. II, Table I).

**What standard practice requires.** Composition and bond measurements where mechanism is discussed [C-001].

**Assessment.** Sound for the process comparisons. Gap for mechanism: no Si:N, H content or N–H. The a-Si:H film is from a different recipe.

**Claims affected.** C-05, D-03, D-05.

**What would close it.** FT-IR and RBS/ERD on the same films.

## Topic 5: Literature comparison

**What the paper does.** Fig. 4 plots tan δ against deposition temperature, marking method and material.

**What standard practice requires.** Material, temperature and measurement regime stated for each point, and relevant low-temperature results included.

**Assessment.** Gap: it mixes single-photon values, a high-power upper bound [C-007] and frequency-shift fits without marking which; ref. [12] is missing.

**Claims affected.** E-03, E-04.

**What would close it.** Add [12]; add a column or marker for measurement regime.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results or a stated reason.

**Assessment.** Gap: frequency-temperature data and fit code are not available.

**Claims affected.** B-01, B-04.

**What would close it.** Deposit the sweeps and fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainty coverage | departs | B-05; Topic 3 |
| P-3 | isolating comparisons | complies | D-01; Topic 4 |
| P-4 | processing described and robust | departs | B-03, B-04; Topic 1 |
| P-5 | conclusions match results | departs | E-03 |
| P-6 | internal consistency | departs | C-03 |
| P-7 | units of replication | departs | B-05; Topic 3 |
| P-8 | Eq. 1 reproduces plot | complies | B-01 |
| P-9 | cut-off and quasiparticle shift | not enough detail to tell | B-03 |
| P-10 | filling factor and thickness | not enough detail to tell | A-01; Topic 2 |
| P-11 | composition measured | departs | D-03, D-05; Topic 4 |
| P-12 | comparable literature values | departs | E-03, E-04; Topic 5 |

## Effect on verdicts

No verdict changed.
