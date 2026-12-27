# Methods deep-dive

## Topic 1: ZF/LF-µSR

**What the paper does.** ZF with 5 µT compensation on FLAME and DOLLY; KT × exponential; LF decoupling (III.B, SM).

**What standard practice requires.** Onset tied to Tc and field size compared with precedent [C-001] [C-002] [C-003].

**Assessment.** Sound: two spectrometers, LF test, Λ free and fixed. Gap: the main rise (below ≈ 0.95 K on FLAME, ≈ 1.25 K on DOLLY; weak elevation to ≈ 1.3 K with fixed Λ) is not reconciled with Tc ≈ 1.5 K; instruments disagree; no χ² or history.

**Claims affected.** C-02, C-03, C-05, C-06, C-09–C-11

**What would close it.** Same-sample Tc, onset fit, global fit of both data sets.

## Topic 2: TF-µSR and type-I behaviour

**What the paper does.** One field, 60 G; s, s+s, d fits of σsc(T) (III.A, SM).

**What standard practice requires.** A vortex state before σsc is read as λ⁻²; an intermediate-state analysis for type-I [C-005].

**Assessment.** Sound: the authors report the missing features and state caveats. Gap: single field; type-I indicators (positive shift, lost asymmetry) not tested; Tc used in the ratio not stated; two gap values.

**Claims affected.** B-03, B-04, B-08, B-09, B-11

**What would close it.** Field scan, zero-field-cooled/field-cooled comparison, demagnetisation from pellet dimensions.

## Topic 3: Sample characterisation

**What the paper does.** XRD, ρ(T), C(T) in 0 and 150 Oe (Fig. S1).

**What standard practice requires.** Phase purity with a stated limit; magnetic impurity check; type-I/II check on the measured piece.

**Assessment.** Sound: resistive and thermodynamic transitions shown. Gap: no refinement parameters or magnetisation; the heat-capacity jump (≈ 0.5–0.7 by eye, against ≈ 1.1 in [C-007]) is not discussed.

**Claims affected.** A-01, A-02, C-10

**What would close it.** Magnetisation and susceptibility on the µSR pellet.

## Topic 4: DFT and topology

**What the paper does.** QE, GGA, Wannier interpolation, WCC index, surface spectra (IV).

**What standard practice requires.** Show WCC flow or parities; consistent sheet labelling; minimum direct gap.

**Assessment.** Sound: cutoff, mesh and lattice constants given. Gap: no WCC flow, pseudopotentials or gap minimum; sheet count and pocket positions inconsistent.

**Claims affected.** D-03–D-08

**What would close it.** Add the WCC or parity table and correct the Fermi-surface text.

## Topic 5: Symmetry analysis

**What the paper does.** Qualitative argument and an INT ansatz (V).

**What standard practice requires.** A written free energy or gap classification and computed spectrum.

**Assessment.** Gap: the GL analysis named in the abstract is not presented; SOC assumption for INT not stated; no spectrum.

**Claims affected.** E-04–E-07

**What would close it.** GL functional and BdG spectrum.

## Topic 6: Consistency and availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data deposit; consistent values.

**Assessment.** Gap: Tc 1.5 vs 1.6 K; Δ0 0.15(3) vs 0.16 ± 0.003 meV; SM cites 0.7 K where Fig. 1a shows 0.01 K; 'Fig. ??(c)'; Fig. 2a legend swaps colours against the caption; [30]=[42], [39]=[68]; Fig. 2c is not discussed and its PCA is undescribed, right axis unlabelled.

**Claims affected.** B-08, C-04, C-08

**What would close it.** Deposit raw µSR histograms and input files; correct the listed items.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | B-08, C-05 |
| P-3 | alternatives tested | departs | C-10, B-04 |
| P-4 | processing robustness | departs | B-02; Topic 6 |
| P-5 | evidence in proportion | departs | C-03, B-05 |
| P-6 | internal consistency | departs | C-04, D-04; Topic 6 |
| P-7 | statistics and disclosure | not enough detail to tell | C-01 |
| P-8 | onset at Tc | departs | C-02 |
| P-9 | LF test and impurities | departs | C-08, C-10 |
| P-10 | field size against precedent | departs | C-06 |
| P-11 | vortex state established | departs | B-09 |
| P-12 | intermediate-state analysis | departs | B-04 |
| P-13 | band and topology reporting | departs | D-03, D-06 |
| P-14 | pairing spectrum shown | departs | E-06, E-07 |

## Effect on verdicts

No verdict changed.
