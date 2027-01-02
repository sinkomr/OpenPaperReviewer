# Phase 5: Methods

## Topic 1: Atom counting and scale calibration

**What the paper does.** Absorption imaging with repumping and saturation correction; atom scale multiplied by f = 1.74(5) from a cavity-shift comparison (Sec. II A).

**What standard practice requires.** An independent atom-number calibration, since Var/N scales with it; twin-atom studies also verify shot noise on uncorrelated modes [C-006, C-007].

**Assessment.** Sound. The horizontal difference at 1.02(11) is an in-situ check of the shot-noise reference. The factor is calibrated on the condensate and applied to dilute recoil clouds; the horizontal channel argues against a large resulting error.

**Claims affected.** C-01, C-05, C-07.

**What would close it.** State the shots and fit behind f.

## Topic 2: Background regression and noise subtraction

**What the paper does.** Multivariate regression trained on condensate-only images removes 80–85 % of background variance; the residual σ² (515 atoms² vertical) is subtracted.

**What standard practice requires.** Raw values beside corrected ones, and a noise estimate not fitted on the same images [C-007].

**Assessment.** Sound with gaps. Raw values are shown (Fig. M1) and are below shot noise, a strength. Missing: held-out validation of the regression, uncertainty of σ² in the error bars, and a check that recoil clouds do not change the noise. At the headline bin ζ² = 0.15 is obtained from a raw 0.47.

**Claims affected.** C-02, C-04, C-07, C-08.

**What would close it.** Train and test splits of the calibration images; propagate σ² uncertainty.

## Topic 3: Binning, selection and statistics

**What the paper does.** 400-atom bins, bootstrap errors, N ≲ 4,300 (~96 % of > 2,600 shots); different pulse times per seed (Table M1).

**What standard practice requires.** Shots per bin and point; disclosed selection.

**Assessment.** Gap. Shots per bin and per seed are not given. The headline is the best of 16 bins (disclosed as a maximum in the body, not in the abstract); neighbouring bins agree within errors. The window used in Fig. 4g (1,100–1,500) differs from that of Fig. 3d (1,200–1,600), which is stated.

**Claims affected.** C-07, E-06, E-07.

**What would close it.** A table of shots per bin and per seed.

## Topic 4: Cavity-field characterisation

**What the paper does.** Photon counting with ε_eff calibrated using a seeded field; background from 1 ms before the pulse.

**What standard practice requires.** Intensity counting fixes n̄; a coherent amplitude needs a phase-sensitive measurement or an indirect bound (unverified judgement).

**Assessment.** Sound for n̄, within large counting errors. No phase-sensitive measurement; the bound from population statistics is indirect. Five bins do not fix a growth law.

**Claims affected.** D-01, D-02, D-05.

**What would close it.** Heterodyne detection of the output over many shots.

## Topic 5: Model and regime

**What the paper does.** Undepleted three-mode model, cavity elimination, analytic seeded solution (Sec. I).

**What standard practice requires.** Stated regime parameters consistent with the solution [C-005 for the single-particle Raman–Nath analogue].

**Assessment.** The algebra checked (M8, M9, M15, M18) is consistent. The main text's regime description is not: growth depends on ω (B-05) and the coupling is far above the instability threshold (B-02). Calibrated |η| = 35.6 kHz underpredicts N at 8 µs by about a factor of 2 (680 against 1,060–1,410); the fitted 38.3 kHz agrees better, showing strong sensitivity of exponential gain.

**Claims affected.** B-02, B-05.

**What would close it.** A statement of λt and of |χ|/(ω/2).

## Topic 6: Data availability

**What the paper does.** Data "will be available" in the ETH Research Collection; no code statement.

**What standard practice requires.** A deposited dataset with identifier.

**Assessment.** Gap: nothing to check yet.

**Claims affected.** none.

**What would close it.** Deposit shot-level populations and calibration images with code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty terms on headline numbers | departs | C-07; Topic 2 |
| P-3 | Control without correlation | complies | A-03, C-05 |
| P-4 | Processing described and robust | not enough detail to tell | Topic 2 |
| P-5 | Evidence matches claim size | departs | C-10, E-06 |
| P-6 | Numbers consistent, recomputable | complies | C-06, D-03, E-08; exception E-03 |
| P-7 | Shots and selection disclosed | departs | Topic 3 |
| P-8 | Raw squeezing and independent scale | complies | C-08; Topic 1 |
| P-9 | Shot-noise reference checked | complies | C-05 |
| P-10 | Per-mode seeded statistics | departs | C-03 |
| P-11 | Regime consistent with parameters | departs | B-02, B-05 |
| P-12 | Coherent field measurement | departs | D-05; Topic 4 |

## Effect on verdicts

No verdict changed.
