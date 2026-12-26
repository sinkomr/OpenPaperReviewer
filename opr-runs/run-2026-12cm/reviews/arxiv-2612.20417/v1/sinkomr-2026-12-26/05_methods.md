# Phase 5: Methods

## Topic 1: Samples, geometry and current path

**What the paper does.** One sample per thickness (6.5-580 µm), silver-paste six-terminal contacts, ρ from measured geometry (p. 5). Two further samples (10 and 370 µm).

**What standard practice requires.** Dimensions, contact geometry and thickness uncertainty for every sample; in layered crystals, a check that current fills the thickness (judgement).

**Assessment.** Gap. No dimensions, raw resistances or uncertainties. σ·t is nearly constant for σxx, so the measured resistance hardly depends on thickness. Fig. 1a is about 100 times below Fig. S2a and below Ref. [17] [C-001]. Its inset photograph appears to be the one shown in Ref. [17], with no source given.

**Claims affected.** A-04, B-02, C-01, C-03, C-04

**What would close it.** Publish R(T, H) and dimensions; FIB-defined bars with full-thickness contacts; thin one crystal in steps.

## Topic 2: Hall processing and ordinary Hall effect

**What the paper does.** Antisymmetrization, symmetrization and tensor inversion (Eqs. 4-8).

**What standard practice requires.** Separation of R0 B from the anomalous part, with multiband fits where needed [C-002, C-001].

**Assessment.** Sound for the antisymmetrization and inversion, which are stated clearly. Gap: no ordinary Hall separation at all; the total σxy is called anomalous.

**Claims affected.** B-01, B-05, B-06, D-06, D-07

**What would close it.** Fit each sample's ρxx(B) and ρyx(B) with ordinary multiband terms plus an M-linked term, preferably to higher field.

## Topic 3: Thickness-scaling analysis

**What the paper does.** Fits σ(t) − σ(580) against 1/t − 1/580 on linear axes; reports slopes with standard errors (Fig. 2).

**What standard practice requires.** Free intercept, physical constraints, relative residuals, sensitivity to leaving out points (judgement).

**Assessment.** Gap. The fit passes through the thickest point by construction and is set by the two thinnest. The implied bulk σxx is negative (−0.0058 µΩ⁻¹cm⁻¹ at 1.8 K) and σxy·t varies 13-fold. The logarithmic inset shown with Fig. 2b is a useful disclosure, and it shows the departure.

**Claims affected.** C-01 to C-05

**What would close it.** Free-intercept fits on logarithmic residuals with non-negative σxx.

## Topic 4: Magnetometry of exfoliated pieces

**What the paper does.** MPMS on five pieces and a 370-µm reference; H_f fields; Curie-Weiss fits with a free χ0.

**What standard practice requires.** Masses, background subtraction, orientation check, several pieces per thickness (judgement).

**Assessment.** Partly sound: the transition temperature is consistent across pieces and H_f is defined explicitly. Gap: χ0 down to −0.030 emu/mol, unexplained; two groups of curves with one piece per thickness; permuted legend in Fig. S11e.

**Claims affected.** D-02, D-08, D-09

**What would close it.** State masses and holder subtraction; repeat with several pieces; confirm orientation by Laue on the measured pieces.

## Topic 5: First-principles calculations

**What the paper does.** PBE+U (6 eV), SOC, Wannier interpolation, four k-meshes for σxy(µ) (Fig. 4c); a slab calculation.

**What standard practice requires.** Convergence shown, magnetic reference stated, comparison with the anomalous (not total) signal [C-002].

**Assessment.** Sound as a calculation: the meshes are overlaid and the FM reference is stated, and the slab result is explicitly not claimed to explain the data. Gap: it is compared with the total Hall conductivity, and the step from 'bulk too small' to 'surface' has no surface calculation.

**Claims affected.** E-02, E-03

**What would close it.** Calculate the surface Hall response, or drop the inference.

## Topic 6: Availability and uncertainties

**What the paper does.** Data on reasonable request; regression errors on slopes only.

**What standard practice requires.** Deposited data and propagated uncertainties (C-AVAILABILITY, C-UNCERTAINTY).

**Assessment.** Gap: no deposited data or code; no geometry uncertainty.

**Claims affected.** C-05

**What would close it.** Deposit raw data and dimensions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | scatter against noise | not enough detail to tell | Fig. 2 has one point per thickness; Topic 3 |
| P-2 | uncertainty on headline values | departs | B-03; Topic 6 |
| P-3 | data and code availability | departs | Topic 6 |
| P-4 | uncertainty propagation and calibration | departs | C-05; Topic 6 |
| P-5 | conclusions match results | departs | B-05, C-03, D-06, E-03, F-01 |
| P-6 | consistent samples and values | departs | A-04, D-08; Topic 1 |
| P-7 | processing described and raw shown | departs | Eqs. 4-8 given; raw R not shown; Topic 1 |
| P-8 | figures show what text says | departs | A-04, B-08; Fig. S9d label |
| P-9 | ordinary Hall separated | departs | Topic 2 |
| P-10 | multiband Hall fitted | departs | B-06 |
| P-11 | σxy against σxx regimes | departs | B-05 |
| P-12 | 1/t tested on log residuals | departs | C-02 |
| P-13 | surface conductance physically possible | departs | C-03 |
| P-14 | geometry and current path | departs | Topic 1 |
| P-15 | fitted bulk terms physical | departs | C-03, C-04 |
| P-16 | sample quality as cause | departs | C-03 |
| P-17 | one sample per thickness | departs | D-02 |
| P-18 | magnetometry backgrounds | not enough detail to tell | D-02; Topic 4 |
| P-19 | size of χ0 | departs | D-09 |
| P-20 | same-specimen Hall and M | departs | D-05, D-06 |
| P-21 | DFT convergence and reference | complies | E-01 |
| P-22 | calculation against right quantity | departs | E-02, E-03 |

## Effect on verdicts

No verdict changed.
