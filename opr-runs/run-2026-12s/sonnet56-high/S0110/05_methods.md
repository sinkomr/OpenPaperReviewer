# Phase 5: Methods

Numbers marked "traced" were read by this review from the bitmaps embedded in the PDF (drawing width about ±0.3 mA; current step 1 mA). They are not the authors' raw data.

## Topic 1: how η is defined and computed

**What the paper does.** §3.2.4 takes from one negative-to-positive sweep a superconducting-to-normal current I_C+ and a normal-to-superconducting current I_C−, and forms η = (I_C+ − |I_C−|)/(I_C+ + |I_C−|) (Eq. 1). The abstract meanwhile speaks of direction-dependent critical currents.

**What standard practice requires.** The diode efficiency compares the superconducting-to-resistive critical currents of the two opposite current directions; retrapping currents are a separate pair, set largely by heating [C-001].

**Assessment.** Gap, and it decides the paper's main result. Eq. 1 compares switching with retrapping, so it is non-zero for any hysteretic curve. Using the switching currents of both sweeps already plotted (traced, calculation):

| Curve | Switching +, mA | Switching −, mA | Retrap (up / down sweep), mA | η from switching pair | (I_s − I_r)/(I_s + I_r) | Paper's η |
|---|---|---|---|---|---|---|
| Mo, CCR, 4.5 K | 12.3 | 12.2 | −2.0 / +2.0 | 0.00 ± 0.04 | 0.71 to 0.72 | 0.71 |
| Mo, 14 T, 4.5 K | 4.0 | 4.1 | −3.0 / +3.0 | −0.01 ± 0.13 | 0.14 to 0.16 | 0.16 |
| NbN, CCR, 10 K | 11.6 | 12.2 | −1.0 / +1.2 | −0.02 ± 0.04 | 0.82 to 0.84 | 0.84 |

The quoted ± is one 1 mA step in one switching current. The paper's values follow from the last-but-one column (points read on the 1 mA grid give 0.71, 0.14 and 0.85; 4.0 and 2.9 mA would give the paper's 0.16).

**Claims affected.** B-02, B-03, C-04, C-05, C-06, C-08, D-05, F-02.

**What would close it.** Recompute η from the switching currents of the two polarities, each from a zero-current start, with repeats and both field signs.

## Topic 2: the two cryostat runs as a controlled comparison

**What the paper does.** Measures the Mo film in a closed-cycle refrigerator (CCR) and in a 14 T system and reads the difference as better thermalization (§2, §3.2.4, Fig. 5).

**What standard practice requires.** A comparison isolates one variable: the same mounted sample and contacts, verified temperature, and the same protocol; temperature at the sample is measured when the argument is thermal [C-002].

**Assessment.** Gap. Differences visible in the data that the paper does not discuss (traced):

- Resistive slope of the Mo film: 7.3 Ω in the CCR (matching R(T), about 7.5 Ω) and 2.7 Ω in the 14 T run.
- Switching current: 12.2 mA against 4.0 mA at the same nominal 4.5 K.
- Return current 2.0 mA against 3.0 mA; power at retrapping (2.0 mA)² × 7.3 Ω = 29 µW and (3.0 mA)² × 2.7 Ω = 24 µW (ranges about 16–46 and 17–33 µW for ±0.5 mA). This compares heat sinking only if T_c minus bath temperature is equal in both runs, which is doubtful, so it neither shows nor excludes better cooling.

Better heat removal would leave the zero-voltage switching current equal or raise it. A threefold fall points to something else: a warmer sample, other contacts or voltage taps, another piece, or damage. Which of these applies cannot be told (speculation; R(T) from the 14 T run and a thermometer on the chip would decide). For scale, extrapolating the CCR switching currents (17 mA at 4 K, 12 mA at 4.5 K) linearly gives 4 mA near 5.3 K; this assumes identical contacts and piece and a linear I_s(T), and fails if either is wrong.

The NbN comparison changes temperature (10 and 12 K), current range (±20 and ±4 mA) and the number of sweeps together. Peak power in the 14 T NbN run is about 0.24 mW against about 10 mW at switching in the CCR, so the film was never driven into the regime where the CCR data show switching. The 12 K trace itself is point-symmetric, so it shows no asymmetry or hysteresis within ±4 mA.

**Claims affected.** C-01, C-02, C-03, C-07, C-08, C-10, D-01.

**What would close it.** One mounting, moved between cryostats or with exchange gas switched on and off; R(T) in both; on-chip thermometry; identical T, range, step and dwell.

## Topic 3: self-heating as the explanation

**What the paper does.** Argues qualitatively from P = I²R (§3.2.4).

**What standard practice requires.** A hotspot or heat-balance analysis, or thermometry [C-003][C-002]: retrapping current against bath temperature, and rate dependence if a time constant is invoked.

**Assessment.** The general mechanism is sound and well established for the hysteresis itself, and the paper is right that I²R cannot by itself distinguish polarity. No quantitative test is made. Self-heating acts after resistance appears; it does not by itself explain a change in the current at which a film first leaves zero voltage.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** I_r(T) compared with a heat balance; sweeps at two or more rates; pulsed I-V.

## Topic 4: sweep protocol and reporting

**What the paper does.** Methods give +20 to −20 mA in 1 mA steps (§2). Fig. 1c reaches about ±25 mA; Fig. 4d covers ±4 mA with a smooth curve; Figs. 2b and 4d each show one trace although Fig. 2b's caption announces two. No dwell time, start state, sweep order, number of repeats, number of films or uncertainty is given. No data or code statement.

**What standard practice requires.** Protocol and uncertainty per figure; for a hysteretic system, the history of each point.

**Assessment.** Gap. It does not change the reading of Figs. 4a–c, where both sweeps are plotted.

**Claims affected.** B-05, B-06, C-07, C-08, C-10.

**What would close it.** A per-figure table of parameters and the raw files.

## Topic 5: structural characterisation

**What the paper does.** GI-XRD, Raman and SEM on the Mo film (§3.2, Fig. 3). None on NbN.

**What standard practice requires.** Wavelength and reference patterns for XRD; more than one expected Raman mode for a phase named; a control characterised before it is used as one.

**Assessment.** Partly sound: Mo oxides are plausibly present, and the thickness is read from a cross-section. Gaps: Fig. 3a marks the strongest peaks MoO₂ while the text calls them Mo; only one broad MoO₃ feature is seen, where α-MoO₃ also has modes near 996 and 666 cm⁻¹ [C-008]; the plan-view SEM resolves no grains. MoO₂ is a metal [C-007], which weakens the insulating-barrier picture.

**Claims affected.** A-03, A-04, A-05, A-06, A-08, C-09.

**What would close it.** Indexed XRD with wavelength, XPS depth profiles of both films, cross-sectional TEM.

## Topic 6: the thermal simulation

**What the paper does.** Energy2D finite-difference model with room-temperature material values, temperatures of 0–50 °C, an imposed gradient and no Joule source, conduction with and without convection, over 0.5–4 min (§3.2.5, Fig. 6).

**What standard practice requires.** Properties and interface resistances at the experimental temperature, the measured dissipation as source, and a predicted quantity that the data can test.

**Assessment.** Gap. The model cannot bear on 4.5 K switching, and it has no measured thermalization time to be compared with. The paper states most of these limits itself, which is to its credit, but the abstract and conclusion still use the result as support.

**Claims affected.** E-02, E-03, E-04, D-01.

**What would close it.** A cryogenic heat balance with measured power, or removing the simulation from the argument.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available or redoable | departs | Topic 4 |
| P-2 | Uncertainties on T_c, currents, η, R | departs | A-01; C-04; Topic 4 |
| P-3 | Thermometry, steps, contacts described | not enough detail to tell | C-02, C-03; Topic 2 |
| P-4 | Runs differ only in thermalization | departs | C-01, C-10; Topic 2 |
| P-5 | Alternatives tested by measurement | departs | D-01; Topic 3 |
| P-6 | Processing described | departs | C-05; Topics 1, 4 |
| P-7 | Independent support for headline claims | departs | C-02, D-01, E-04 |
| P-8 | Conclusions match results in scope | departs | D-05, F-02 |
| P-9 | Text, captions, figures agree | departs | A-03, B-05, B-06, C-10 |
| P-10 | η and reductions recomputable | complies | C-04; Topic 1 (as hysteresis ratios) |
| P-11 | Number of films, cooldowns, repeats | not enough detail to tell | Topic 4 |
| P-12 | Standard diode efficiency | departs | C-05, B-02; Topic 1 |
| P-13 | Self-heating analysed quantitatively | departs | D-03; Topic 3 |
| P-14 | XRD and Raman checkable | departs | A-03, A-04, A-05; Topic 5 |
| P-15 | Thermal model matches experiment | departs | E-04; Topic 6 |

## Effect on verdicts

No verdict changed in this phase. Verdict and severity changes made later are logged in `07_verification.md`.
