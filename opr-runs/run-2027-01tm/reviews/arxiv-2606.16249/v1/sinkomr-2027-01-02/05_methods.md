# Phase 5: Methods deep-dive

## Topic 1: Samples and phase purity

**What the paper does.** Bi self-flux growth and EDS (Note 1, Table S1, Fig. S1).

**What standard practice requires.** Phase identification of the measured crystals and a stated number of samples (unverified judgement).

**Assessment.** Gap. No XRD; ~49 at% oxygen and a Bi-rich, spatially varying EDS result are not discussed. Other work reports Au2Bi or residual-flux inclusions in Bi-flux crystals [C-002, C-003]. A dilute, very mobile carrier population (order 1e16 cm^-3, about 1e4 cm²/Vs at 300 K) is the kind of signal a small amount of a conducting secondary phase such as elemental Bi, which is a semimetal with a very large Nernst response [C-004], might imitate. This is a hypothesis: it assumes residual flux in electrical contact with the current path. It would be falsified by the same low-field Hall and Nernst features, with the same size, in phase-pure (for example Pb-flux) or freshly cleaved and etched crystals.

**Claims affected.** A-04, A-05, C-02, D-05.

**What would close it.** XRD, back-scattered-electron imaging, and repeat transport on several crystals.

## Topic 2: Hall analysis

**What the paper does.** Converts ρyx to σxy with ρxx and fits Eq. (1) (pp. 2-3, Fig. S2).

**What standard practice requires.** A fit that reproduces σxx as well as σxy, with uncertainties (unverified judgement, P-12).

**Assessment.** Gap. The fitted parameters give ρxx 1.6-1.8 times the measured value, nh about 1.5-2 times B/(eρyx) at high field, and the plotted σxy is 4-7 times smaller than ρyx/ρxx² using the zero-field ρxx. A large magnetoresistance would reconcile the last point but is not shown and is not predicted by the fitted two-carrier model. The fit curves do follow the plotted data, and the qualitative two-population conclusion is sound.

**Claims affected.** B-03, C-02, C-03, E-02.

**What would close it.** Show ρxx(B); state the conversion; fit both tensor components.

## Topic 3: Thermoelectric measurement

**What the paper does.** Reports Sxx and an "adiabatic" Sxy (p. 3). Note 1 describes only a current source and nanovoltmeter.

**What standard practice requires.** Heater, thermometry, sample geometry, ΔT, and separation of field-odd and field-even parts (unverified judgement, P-3, P-13).

**Assessment.** Gap. None is described, so absolute values and signs cannot be checked. The Sxy curves are smooth and antisymmetric, and vanish at B = 0, which suggests antisymmetrization (not stated).

**Claims affected.** B-04, D-02, D-05.

**What would close it.** A description of the setup and of the processing, with field and gradient directions.

## Topic 4: Fitting and data selection

**What the paper does.** One-parameter Nernst fits over ±0.5 T; |Smax| within 0.5 T; five stars in Fig. 3e.

**What standard practice requires.** The full data range or a stated reason, and all points or a selection rule (P-6).

**Assessment.** Gap. The range excludes the fields where the electron-pocket model fails; Fig. 3e omits temperatures; the open stars are misplaced by three to four decades. Showing the fits at every temperature (Fig. S3) is good practice and made these checks possible.

**Claims affected.** D-05 to D-08, E-05 to E-07.

**What would close it.** Full-range multi-carrier fits and a complete Fig. 3e.

## Topic 5: Energy scales and uncertainties

**What the paper does.** EF,tot from a literature γ; EF,e stated; no uncertainty on any quantity.

**What standard practice requires.** Measured or referenced inputs with uncertainties (P-2, P-8).

**Assessment.** Gap (see E-03, E-04).

**Claims affected.** E-02 to E-07.

**What would close it.** Specific heat and quantum oscillations on the measured crystals.

## Topic 6: Consistency of theory and notation

**What the paper does.** Two-band Boltzmann derivation (Note 2).

**What standard practice requires.** Validity conditions stated (degeneracy, low field) (P-14).

**Assessment.** Algebra sound (E-01). Conditions not stated: S4 needs a degenerate pocket; with a few-meV or smaller EF,e this fails at most temperatures. Eq. (1) is for σyx while Figs. 2c,d and S2 label the same expression σxy. The n axis of Fig. 2e is labelled "(10^21 cm^-3)" though the values are in cm^-3. Fig. 2d quotes ne = 4.9e16 at 302.6 K; the Fig. 2e point is at 6.0e16.

**Claims affected.** E-01, E-02.

**What would close it.** State conditions and correct labels.

## Topic 7: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data (core card C-AVAILABILITY).

**Assessment.** Gap, minor.

**Claims affected.** None.

**What would close it.** Deposit ρ, S and fit data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Uncertainties | departs | Topic 5 |
| P-3 | Calibration | not enough detail to tell | Topic 3 |
| P-4 | Alternatives tested | departs | Topic 1; D-05, D-09 |
| P-5 | Processing described | departs | Topics 2, 3 |
| P-6 | Robustness to choices | departs | Topic 4 |
| P-7 | Conclusions match results | departs | E-09 |
| P-8 | Independent evidence | departs | C-02, E-04 |
| P-9 | Values recompute | departs | B-03, D-03, E-07 |
| P-10 | Figures match text | departs | D-03, E-06 |
| P-11 | Number of samples | departs | Topic 1 |
| P-12 | Joint tensor consistency | departs | Topic 2 |
| P-13 | Thermoelectric setup | departs | Topic 3 |
| P-14 | Scaling validity range | departs | E-05, E-08 |
| P-15 | Independent pocket probe | departs | C-02, E-03 |

## Effect on verdicts

No verdict changed.
