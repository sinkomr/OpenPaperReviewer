# Phase 5: Methods deep-dive

## Topic 1: Raman measurement and peak analysis

**What the paper does.** 532 nm, < 0.05 mW, parallel linear and circular polarizations, linear-baseline least-squares fits (SVI).

**What standard practice requires.** Fit function, uncertainty definition, linewidths.

**Assessment.** Sound in outline: low power, many temperatures, mode survives three anneal states, DFT phonon comparison. Gaps: line shape and uncertainty definition not given; M1 linewidth not reported; no error bars on Figs. 2d, 2e.

**Claims affected.** B-08, B-09, C-01.

**What would close it.** Fit parameters with uncertainties and linewidths against temperature.

## Topic 2: Samples and replication

**What the paper does.** One Raman flake in three anneal states, one transport device, one tunneling device (from the companion [C-001]).

**What standard practice requires.** Onset temperatures compared on one sample or with a measured spread.

**Assessment.** Gap. The 80 K versus 100 K comparison is across devices.

**Claims affected.** B-03, B-10, E-01.

**What would close it.** Correlated Raman and transport on one device; several devices.

## Topic 3: Tunneling processing

**What the paper does.** Differences from the 140 K spectrum, offset (Fig. SIII, SV(c)).

**What standard practice requires.** Raw spectra and a stated gap criterion.

**Assessment.** Gap: no raw spectra, no criterion for 38 meV, dip position varies with temperature without comment.

**Claims affected.** B-02, D-01.

**What would close it.** Raw spectra, normalization, extraction procedure.

## Topic 4: Theory inputs and reproducibility

**What the paper does.** Parabolic bands, mean-field gap, self-consistent harmonic phase fluctuations (SI).

**What standard practice requires.** All parameters, cutoffs and code; known limits of the approximation [C-006, C-007].

**Assessment.** Gap: D, f, cutoff, g not given; plotted rho_Q departs from Eqs. (4), (8); five-fold anisotropy physics not discussed. Sound: the derivation of the gap equation and phason dispersion is written out, and Q recomputes.

**Claims affected.** C-03, C-04, D-01 to D-04.

**What would close it.** Parameter table, code, sensitivity analysis.

## Topic 5: Consistency between text, figures and SI

**What the paper does.** Cross-references main text and SI.

**What standard practice requires.** Matching labels and values.

**Assessment.** Gaps, mostly cosmetic: Fig. SVII cites a "Fig. 1(f)" that does not exist; SIII refers to the inset of Fig. 2(b) for the pockets (they are in Fig. 1a); Fig. 1 caption points to Sec. SIV for the folded mode (discussed in SIII); Eqs. (S69), (S70) use g and h for the coupling called gamma; M2 is plotted at 80 K although the modes are said to emerge below 80 K.

**Claims affected.** none changes verdict.

**What would close it.** Editorial correction.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data and code, or a reason.

**Assessment.** Gap.

**Claims affected.** D-02, D-04.

**What would close it.** Repository with spectra, R(T) and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis reproducible | departs | Topic 4 |
| P-3 | Samples consistent everywhere | departs | B-10, Topic 2 |
| P-4 | Derived numbers recompute | departs | D-02, D-06 |
| P-5 | Figures match text | departs | Topic 5, D-02 |
| P-6 | Control where effect absent | not enough detail to tell | companion shows bilayer control [C-001] |
| P-7 | Alternatives tested by measurement | departs | A-03, C-01, E-01 |
| P-8 | Evidence proportionate to tier 3 | departs | A-03, E-01 |
| P-9 | Independent lines of evidence | departs | B-03, E-01 |
| P-10 | Abstract matches results | departs | E-02, E-03 |
| P-11 | Processing described | departs | Topic 3 |
| P-12 | Raw data shown | departs | Topic 3 |
| P-13 | Sample number stated | departs | Topic 2 |
| P-14 | Uncertainties given | departs | B-03, B-09 |
| P-15 | Gap extraction criterion | departs | D-01 |
| P-16 | Mode assignment discriminated | departs | C-01, C-02 |
| P-17 | Known 2D anisotropic-phase physics respected | departs | D-03 |

## Effect on verdicts

No verdict changed.
