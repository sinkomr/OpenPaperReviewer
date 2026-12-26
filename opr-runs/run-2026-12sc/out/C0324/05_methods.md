# Phase 5: Methods

## Topic 1: Growth and structural characterization

**What the paper does.** Two sputtered films at 5 and 7 mTorr, θ–2θ XRD, stylus thickness (p. 2).

**What standard practice requires.** Composition and microstructure when one deposition parameter is said to isolate grain-boundary effects; nitrogen content changes NbTiN lattice and Tc [C-013].

**Assessment.** Sound: fixed target, gas flows and geometry; thickness matched by design. Gap: no composition, grain size or boundary characterization; (111) offset of 0.3 ± 0.1° between films not discussed; one film per pressure.

**Claims affected.** A-01, A-02, F-01, F-02.

**What would close it.** EDS/XPS, rocking curves, plan-view TEM or AFM, replicate growths at several pressures.

## Topic 2: Transport and Hc2

**What the paper does.** R(T) at 0–9 T; onset line and WHH (p. 3–4).

**What standard practice requires.** A stated criterion applied as stated, Hc2(T) points and fit range shown; for a granular double transition, excitation-current dependence [C-002].

**Assessment.** Sound: full field range mapped. Gap: the 5 mTorr Hc2 does not follow from the stated criterion (B-06); geometry and current are unstated.

**Claims affected.** B-02, B-06, B-07, B-08, B-09.

**What would close it.** Re-extract both Hc2(T) with the onset criterion; measure at several currents.

## Topic 3: Magnetometry, Bean analysis and pinning fits

**What the paper does.** M–H at 2–13 K, extended Bean Jc, two-component Dew-Hughes fits, Bsb(t) (p. 4–5).

**What standard practice requires.** Exclusion of flux jumps before Bean analysis or SMP assignment in thin nitride films [C-003, C-004]; fit temperatures and uncertainties.

**Assessment.** Sound: many temperatures, loops shown raw; the paper declines to assign an elastic–plastic crossover. Gap: instability not considered; sample dimensions, sweep rate, fp temperature and Bsb extraction missing.

**Claims affected.** C-02, C-03, C-05, C-07, C-09, C-10, C-11, C-12.

**What would close it.** Sweep-rate and sample-size tests, or magneto-optical imaging; publish Bsb determination.

## Topic 4: MFM acquisition and vortex extraction

**What the paper does.** Field-cooled lift-mode phase images at 1.7 K, one per field, about 15 µm wide; positions extracted by a method the main text does not state; it is listed among the contents of the Supporting Information (p. 2, 5, 9).

**What standard practice requires.** Comparable signal-to-noise between samples, stated extraction procedure and error estimate (unverified judgement).

**Assessment.** Sound: wide field coverage with hundreds of vortices; images shown; counts compatible with H/Φ0. Gap: 5 mTorr images at 50–80 Oe are streaked and poorly resolved; no accuracy estimate.

**Claims affected.** D-01, D-02, D-05, D-08, E-05, F-01.

**What would close it.** Repeat scans, overlays, matched pixel size and noise, several areas.

## Topic 5: Point-pattern statistics and London sums

**What the paper does.** dNN, angles, coordination, g(r), ψ6, K0/K1 sums with λ(Tf) = λ(0)/(1−(Tf/Tc)^4)^0.5 (p. 5–8).

**What standard practice requires.** Uncertainties between independent images; treatment of boundaries; Pearl interaction when d < λ.

**Assessment.** Sound: several complementary metrics, limits of the London form and of the parameter choices stated openly, maps on common color scales. The reviewer's recomputation from digitized positions reproduces the 80 Oe energy centres and widths approximately. Gap: all metrics share one position set; 0.10–0.15 µm position errors or 10–20 % misdetections in the 7 mTorr set reproduce the 5 mTorr sixfold fraction and much of its energy spread (D-02). Boundary width unstated.

**Claims affected.** D-04, D-05, D-08, E-04, E-05, E-06.

**What would close it.** Error propagation by position perturbation; area-to-area scatter.

## Topic 6: Availability

**What the paper does.** Data on request; no code; Supporting Information not on arXiv.

**What standard practice requires.** Positions and curves deposited.

**Assessment.** Gap.

**Claims affected.** E-02.

**What would close it.** Deposit images, coordinates and R(T) data; post the supplement.

## How the reviewer's numbers were obtained

- Onset temperatures: pixel tracing of the embedded Fig. 1 image at R/Rn = 0.90.
- Vortex positions: connected saturated dots in the embedded Fig. 5a,b images, merged dots split by area (k-means), axes 0–15 µm. K0, K1 sums with λ(Tf) = 582 nm; interior margin 1.5 µm. Detection-error tests on the 7 mTorr positions: Gaussian displacement (10 trials), and replacement of 5–20 % by random places at least 0.30 µm from any other (30 trials).
- Bsb exponents: points read from Fig. 2f, linear fit in log–log.
- Poisson reference: Delaunay triangulation of 20 000 random points.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Samples and values consistent | complies | claim B-04 |
| P-3 | Derived numbers recomputable | departs | B-06; Topic 2 |
| P-4 | Figures match text | departs | C-07, C-11, E-06 |
| P-5 | Separate measurements differ | complies | Figs. 3, 5 |
| P-6 | Comparison without the effect | not enough detail to tell | Topic 1 |
| P-7 | Protection against expectation | not enough detail to tell | D-01 |
| P-8 | Alternatives measured | departs | B-02, C-02, D-02 |
| P-9 | Independent evidence for headlines | departs | F-01 |
| P-10 | Conclusions match results | departs | C-12, F-02 |
| P-11 | Values within established limits | complies | Hc2 values below 1.86 Tc ≈ 26 T |
| P-12 | Processing described, raw shown | departs | D-01; Topic 3 |
| P-13 | Sample size and replication | departs | Topic 1, Topic 4 |
| P-14 | Effect sizes with uncertainty | departs | B-09, D-04, C-11 |
| P-15 | Uncertainty and calibration | departs | Topic 2, 3 |
| P-16 | Current dependence of double transition | departs | B-02 |
| P-17 | Flux jumps excluded | departs | C-02 |
| P-18 | Vortex count and image quality | departs | D-01, D-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
