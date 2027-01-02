# Phase 5: Methods deep-dive

## Topic 1: Transport maps, quantization and filling calibration

**What the paper does.** Four-terminal Rxx, Rxy symmetrized and anti-symmetrized at ±50 mT (Figs. 1, S3-S6); ν = n/n_M with a ≈ 12.7 nm (p. 3).

**What standard practice requires.** Line cuts or field loops for each claimed Chern number, and a Středa (field-dispersion) test before assigning a filling and C; Zheng et al. apply that test to related states [C-006].

**Assessment.** Gap. The loops for C = 2 and C = -1 are sound. No fan diagram, no line cut for C = -2, no calibration of n, D or twist angle, and n_M = 0.73e12 cm⁻² differs from the 0.716e12 that a = 12.7 nm gives.

**Claims affected.** B-01, B-03.

**What would close it.** Landau fans and a stated density calibration.

## Topic 2: Noise spectroscopy

**What the paper does.** Preamplifier, 1 ms samples, FFT, band integration over 3-30 Hz, Lorentzian plus white floor (p. 19).

**What standard practice requires.** Stated record length and averaging, background spectrum, fit range; for a sliding lattice, a search for washboard peaks [C-002].

**Assessment.** Sound in its controls by position and bias: the noise is absent below threshold and outside the region (Figs. 3D, S8), so it is tied to the sample. Gap in attribution: no narrow-band signature, record length and fit parameters unstated, and corner frequencies below the band quoted as values.

**Claims affected.** C-02, C-09.

**What would close it.** Longer records, wider band, spectra against current searched for peaks moving linearly with current.

## Topic 3: Separating heating, switching and depinning

**What the paper does.** Field dependence (Fig. 3A), line cuts (Fig. 3B-C), temperature dependence (Fig. 4).

**What standard practice requires.** A test whose outcome differs between field-driven depinning, Joule heating and switching near a phase boundary; noise alone can peak at a phase transition [C-003].

**Assessment.** Gap. Field dependence is a good control against magnetic domains. Heating and coexistence switching are not tested; the promised discussion of heating is missing.

**Claims affected.** C-04, C-07, C-09, D-03, D-04.

**What would close it.** Electron thermometry against current; threshold maps over (ν, D); geometry or length scaling.

## Topic 4: Bias annealing and magnetic history

**What the paper does.** A 20-30 nA pulse before each point (pp. 18-19); maps at ±50 mT.

**What standard practice requires.** A stated field history, because the C = 2 state switches near 55-70 mT (Fig. 1I), outside ±50 mT.

**Assessment.** Gap in description. The maps show quantized anti-symmetrized values, so the magnetization evidently follows the field in them, but how is not stated. At -50 mT, dVxy/dI near ν = -2.5 is about -0.5 in Fig. 2A and about +0.5 in Fig. S7A, which may reflect different branches.

**Claims affected.** A-06; the sign conventions behind B-01 and B-04.

**What would close it.** State the field sweep and pulse sequence for every dataset.

## Topic 5: Replication and availability

**What the paper does.** Three devices: two aligned, one misaligned (p. 18). Data "included in the main text and in the Supplementary Information files" and on request.

**What standard practice requires.** Deposited numerical data for the headline figures.

**Assessment.** Partial. A second aligned device with hysteresis, Chern states and noise is a strength. Temperature dependence, which carries the parent-state claim, is from one device and one (ν, D). No repository; no code statement.

**Claims affected.** A-01, E-06.

**What would close it.** Repository with traces and maps; temperature data for Device 2.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 5 |
| P-2 | Uncertainty and calibration | departs | B-03; Topic 1 |
| P-3 | Control comparisons | not enough detail to tell | E-06; Topic 2 |
| P-4 | Alternatives tested | departs | A-05, C-07, C-09; Topic 3 |
| P-5 | Processing described | departs | A-06, C-02; Topic 4 |
| P-6 | Strength for tier 3 | departs | D-03, E-01 |
| P-7 | Conclusions match results | departs | E-01, E-05 |
| P-8 | Text agrees with figures | departs | A-03, C-06, C-08, D-02 |
| P-9 | Replication | not enough detail to tell | A-01; Topic 5 |
| P-10 | Středa test | departs | B-03; Topic 1 |
| P-11 | Quantization per Chern number | departs | B-01 |
| P-12 | Washboard or depinning signature | departs | C-09; Topic 2 |
| P-13 | Heating versus depinning | departs | C-04; Topic 3 |
| P-14 | Noise without sliding | departs | C-07, C-09 |

## Effect on verdicts

No verdict changed.
