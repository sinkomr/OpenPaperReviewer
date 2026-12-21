# Phase 5: Methods deep-dive

## Topic 1: Film temperature under continuous illumination

**What the paper does.** Resistance is measured in a PPMS while a laser illuminates the sample (p. 3). Tc is read against the instrument temperature. A ramp-rate control (Fig. S5, not supplied) is said to remove thermocouple inaccuracy (p. 6). A discussion paragraph (p. 10) argues from fast electronic relaxation that thermal effects are negligible, and the next page (p. 11) says heating cannot be quantitatively excluded.

**What standard practice requires.** The temperature of the film must be established under the exact illumination used, for example from a second sensor on the film or from the film's own normal-state R(T) used as a thermometer, and the expected rise from the absorbed power must be estimated (ad hoc items P-27, P-28). C-006 (abstract) shows that continuous optical and thermal stimulation of a YBCO film can give the same response; C-007 (abstract) reports a bolometric component for 15-50 nm films.

**Assessment.** Gap. Rn(90 K) rises with power in both films (Figs. 2f, 3d), I-V loops indicate self-heating at mA currents (Fig. 2h), and no film-temperature measurement or estimate is offered. Sweep-rate independence tests lag, not a constant offset.

**Claims affected.** F-04, F-01, F-03, C-03, C-12, B-03, E-01.

**What would close it.** Place a calibrated sensor on the film, or measure the film's normal-state R(T) under light and in the dark and read the temperature offset from it; and replace light by a resistive heater of the same power.

## Topic 2: Illumination: calibration, absorbed power and geometry

**What the paper does.** A laser of 5.9 mm spot radius, calibrated in Fig. S2 (not supplied), is coupled into the cryostat (p. 3). Power is quoted per area (mW/cm2). The wavelength series is at an unstated 'constant power'.

**What standard practice requires.** Calibrated power meter, window and optics transmission, film reflectance, absorbed fraction, sample area against spot area, stability and beam profile, with the power order stated (C-UNCERTAINTY 3, P-4, P-26).

**Assessment.** Gap. A spot of 1.09 cm2 carries up to 0.9 W at 833 mW/cm2 (Phase 7 check 1). None of the other quantities is stated. The 15 nm and 300 nm films absorb different fractions, so powers are not comparable between them.

**Claims affected.** B-01, B-04, B-06, C-11, E-01, E-04.

**What would close it.** Fig. S2 with its method, plus absorbed-power estimates for each film and wavelength.

## Topic 3: Reproducibility, statistics and baselines

**What the paper does.** One 300 nm and one 15 nm film; each power series appears to be a single run; no error bars; the sample count is not stated. Dark Tc differs between figures (A-08).

**What standard practice requires.** Repeats, independent samples, error bars, power order randomised or reversed, and a stated baseline repeatability (C-STATISTICS 1-4, T-REPRODUCIBILITY 1-3, P-18, P-19). For features of 0.3-1 K the baseline spread of about 1 K matters.

**Assessment.** Gap. The first dome (1 K, 0.4 K in 15 nm), the wavelength trend (0.1-0.3 K) and the 15 nm second maximum (one point) are within or near the stated scatter. The dip in the 300 nm film (about 13 K deep) is large against any baseline variation and is sampled by several points; its reproducibility is not shown.

**Claims affected.** C-01, C-03, C-10, B-04, B-07, E-01, A-08.

**What would close it.** Repeated series on at least two films with reversed and randomised order, and all runs shown.

## Topic 4: Sample growth and characterization

**What the paper does.** PLD on MgO at about 750 C in 10-50 Pa O2; XRD (symmetric scan of the 300 nm film only), TEM cross sections and one atomic-resolution image; c-axis parameters and a 99.95% orientation fraction from supplementary items.

**What standard practice requires.** Growth parameters and cooling or oxygen anneal; oxygen content; in-plane epitaxy; rocking curves; quantification of secondary phases; both thicknesses characterised (T-THIN-FILM-GROWTH 1, 2, 4, 5; T-XRD 1, 2, 4, 8; P-31 to P-37).

**Assessment.** Sound in part: thicknesses by TEM, c-axis orientation, a recognisable Tc and zero resistance. Gap: no oxygen content, in-plane epitaxy, or XRD of the 15 nm film; a-axis grains and Y2O3 are present; 'optimally doped' is asserted from linearity of R(T) alone, against Tc and c-axis values.

**Claims affected.** A-01 to A-09, F-02.

**What would close it.** Oxygen content, phi scans, XRD of the 15 nm film and a bare-substrate control through the same growth steps.

## Topic 5: Transport measurement details and Tc criteria

**What the paper does.** Four-point R(T) with silver-paint and Al-wire contacts; Tc onset, zero and 0.5Rn defined; Rn read at 90 K; I-V up to 10 mA; resistance quoted in ohm.

**What standard practice requires.** Excitation current and its independence, contact geometry and sample size, sweep protocol, and a normal-state reference sufficiently above the transition (T-TRANSPORT 1, 2, 6; CL-SUPERCONDUCTIVITY 1, 4; P-24, P-25).

**Assessment.** Mixed. Tc criteria are defined and zero resistance is shown (Fig. 1g, 2e). Gap: no R(T) current, no sample dimensions, and Rn at 90 K lies only about 3 K above the onset, so it follows Tc shifts (B-05). Tc0.5Rn defined as R = Rn/2 uses that same Rn.

**Claims affected.** B-05, F-05, C-04, C-05.

**What would close it.** R(T) at several currents with and without light; Rn from 100-120 K; sample geometry.

## Topic 6: Magnetic-field experiment

**What the paper does.** R(T) and dR/dT at 0 and 9 T under 172.9 mW/cm2 for both films (Fig. 4).

**What standard practice requires.** Field direction, a dark 9 T control, several fields and powers (T-SAMPLE-ENVIRONMENT 1; CL-SUPERCONDUCTIVITY 5; P-23, P-39).

**Assessment.** Gap. The field response confirms the transition is superconducting (D-01). The two-feature derivative at 9 T has no dark comparison, and the field direction is not stated; a shoulder rather than two bumps is plotted.

**Claims affected.** D-02, D-05, D-06, F-06, F-07.

**What would close it.** The same 9 T measurement in the dark and at several powers, with field along and across c.

## Topic 7: Consistency between figures and text

**What the paper does.** Same-labelled films appear in Figs. 1, 2, 3, 4 and 5.

**What standard practice requires.** Same quantity, same value; plotted data and text agree (C-CONSISTENCY 1-4).

**Assessment.** Gap. Dark Tc and Rn differ between figures (A-08, Q-4, Q-5); the text's 71.2 K onset minimum matches the Tc zero point (C-02); Fig. 5 is a drawn curve whose extrema differ from the data and omits the 833 mW/cm2 point (E-02); Fig. 4 text cites Fig. S6 where S7 was probably meant; the abstract of the paper says 'thickness-dependent (15-300 nm)' while only two thicknesses are shown.

**Claims affected.** A-08, C-02, E-02, D-01.

**What would close it.** A table of all plotted values and a statement of which cooldown each figure belongs to.

## Topic 8: Availability of data and supplementary material

**What the paper does.** Data on request; seven supplementary figures and one note are listed but not available in this run.

**What standard practice requires.** Data for the main figures deposited; supplement supplied (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Four claims depend on the missing items (A-03, A-04, B-01, B-03), and the laser calibration and thermometry control are central.

**Claims affected.** A-03, A-04, B-01, B-03.

**What would close it.** The supplement, and the raw R(T) curves behind every point of Figs. 2g and 3c.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | A-03, A-04, B-01, B-03; Topic 8 |
| P-2 | Analysis detail repeatable | departs | Topic 5 |
| P-3 | Uncertainties stated | departs | A-04, B-04, C-01; Topic 3 |
| P-4 | Calibrated and absorbed power | not enough detail to tell | B-01; Topic 2 |
| P-5 | Control where effect absent | departs | C-03, D-06, F-04; Topic 1 |
| P-6 | Order and sweep protocol stated | departs | C-03, E-01; Topic 3 |
| P-7 | Alternatives tested by measurement | departs | F-01, F-04; Topic 1 |
| P-8 | Raw data behind processed points | departs | Topic 8 |
| P-9 | Robust to Rn and Tc choices | not enough detail to tell | B-05; Topic 5 |
| P-10 | Evidence proportionate to tier 3 | departs | E-02, F-01 |
| P-11 | Independent evidence for mechanism | departs | F-01, F-02 |
| P-12 | Conclusions match results | departs | E-02, G-01, G-07 |
| P-13 | Values beyond limits | complies | A-06, G-02 |
| P-14 | Same value everywhere | departs | A-08, C-02; Topic 7 |
| P-15 | Derived numbers recomputed | complies | B-08, D-05; 07_verification |
| P-16 | Figures show what text says | departs | C-02, D-02, E-02 |
| P-17 | Separate data for separate panels | not enough detail to tell | A-08, C-11 |
| P-18 | Number of samples | departs | E-01, E-04; Topic 3 |
| P-19 | Effect size against scatter | departs | B-04, C-01; Topic 3 |
| P-20 | Analysis choices disclosed | departs | C-03, E-02 |
| P-21 | Zero resistance and Tc criterion | complies | A-08, C-04 |
| P-22 | Bulk or second probe | departs | Topic 5 |
| P-23 | Field and current response | complies | D-01 |
| P-24 | Contacts and excitation current | departs | C-05, C-06; Topic 5 |
| P-25 | Geometry and Rn conversion | departs | Topic 5 |
| P-26 | Current uniformity under partial illumination | not enough detail to tell | B-01 |
| P-27 | Film temperature under light | departs | F-04, B-03; Topic 1 |
| P-28 | Absorbed power and thermal path | departs | F-04; Topic 1 |
| P-29 | Bolometric response excluded | departs | F-04, B-06 |
| P-30 | Persistence and reversibility | departs | C-01, F-02, G-05 |
| P-31 | Growth conditions stated | departs | A-01; Topic 4 |
| P-32 | Oxygen content measured | departs | A-06, F-02 |
| P-33 | Strain state measured | departs | A-05 |
| P-34 | Bare-substrate control | departs | C-12 |
| P-35 | XRD phase and epitaxy | departs | A-01, A-02, A-03 |
| P-36 | Angle calibration for lattice parameters | not enough detail to tell | A-04 |
| P-37 | TEM representative | departs | A-09 |
| P-38 | Thermal history and sweep rate | departs | B-03, C-03 |
| P-39 | Field direction | departs | D-01 |
| P-40 | Best versus typical sample | not enough detail to tell | A-08, E-01 |

## Effect on verdicts

No verdict changed.
