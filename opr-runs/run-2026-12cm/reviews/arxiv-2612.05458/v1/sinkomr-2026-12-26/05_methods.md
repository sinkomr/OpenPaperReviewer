# Phase 5: Methods deep-dive

## Topic 1: Capacitive dilatometry on one specimen

**What the paper does.** Three normal strains under three field directions on one cube, ZFC, sweep rates 0.05–0.25 T/min, stated resolution 10⁻⁸ (§2; Figs. 3, A1, A2).

**What standard practice requires.** Cell calibration and background description, as in published miniature-cell work [C-014].

**Assessment.** Sound in coverage: a nine-component set with up and down sweeps on one specimen, and a ≈ a* for H∥c (Fig. 6c) is a useful internal check. Gap: no cell-effect correction, sample dimensions, remount reproducibility or alignment figure.

**Claims affected.** A-03, D-01, D-02.

**What would close it.** Empty-cell or reference runs, one repeated mounting, stated misalignment.

## Topic 2: Volume strain and its uncertainty

**What the paper does.** Sums three strains measured separately, interpolated to the a-axis field points (Eq. 2, Fig. 5).

**What standard practice requires.** An uncertainty on the sum that includes run-to-run differences.

**Assessment.** The sum is reproducible from Fig. 6c, and it closes to about zero at 5 T. Gap: no uncertainty; the 25 K down-sweep steps (about ±0.5×10⁻⁵) are unexplained.

**Claims affected.** D-01, D-05, D-08.

**What would close it.** Repeat runs and an error band on Fig. 5a.

## Topic 3: Transition lines and phase assignment

**What the paper does.** Extrema of derivatives give points in Fig. 4; phase names are taken from earlier work.

**What standard practice requires.** A stated criterion, demagnetization treatment, and a topology- or structure-sensitive probe to name a skyrmion phase [C-001].

**Assessment.** Lines are consistent across strain directions in most places. Gap: c and in-plane give 0.9 and 1.2 T for the same boundary; no demagnetization statement; dilatometry cannot separate TC from SkL.

**Claims affected.** C-01, C-06, B-09, F-05.

**What would close it.** A reconciled boundary and REXS or Hall data on this specimen.

## Topic 4: Exchange-striction simulation

**What the paper does.** McPhase mean field, RKKY plus dipole, six shells, empirical elastic constants (§4, S1–S3).

**What standard practice requires.** Magnetic cell, starting states, energies, anisotropy terms, and symmetry checks on output [C-002, C-006].

**Assessment.** Parameters and elastic constants are listed, which is good practice. Gap: saturated in-plane strains break hexagonal symmetry (Fig. 6b,d); no magnetic cell, energies or textures; no single-ion term; zero volume response is built in.

**Claims affected.** E-01, E-03, E-04, E-05, E-08, E-11, F-03.

**What would close it.** Corrected strains, input files, q and energy tables, a run with K1.

## Topic 5: Data availability and referencing

**What the paper does.** Data on request and at a TU Dresden share link (p. 9).

**What standard practice requires.** A persistent repository identifier.

**Assessment.** A link is given (not opened here: host blocked). No simulation inputs. Reference numbering has errors (G-01 to G-04).

**Claims affected.** G-01, G-02, G-03, G-04.

**What would close it.** A DOI archive with raw capacitance data and McPhase files; renumbered references.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and location | complies | Topic 5 (link not opened) |
| P-2 | Analysis and simulation repeatable | departs | Topic 4 |
| P-3 | Uncertainties on headline quantities | departs | C-06, D-01 |
| P-4 | Uncertainty carried to ΔV | departs | Topic 2 |
| P-5 | Calibration and background described | departs | Topic 1 |
| P-6 | Comparison where effect absent | complies | D-01 (25 K, in-plane fields) |
| P-7 | Alternatives tested for SkL reading | departs | B-09, D-05 |
| P-8 | Processing steps described | not enough detail to tell | Topic 2 |
| P-9 | Features survive sweeps | complies | B-06, D-01 |
| P-10 | Conclusions matched to results | departs | F-01, F-08 |
| P-11 | Independent lines of evidence | departs | F-05 |
| P-12 | Values agree across paper | departs | A-08, B-01 |
| P-13 | Derived numbers recomputable | departs | B-02, E-08 |
| P-14 | Figures match text | departs | B-05, B-07 |
| P-15 | Specimens and repeats stated | complies | §2: one specimen; repeats not stated |
| P-16 | Cell effect handled | not enough detail to tell | Topic 1 |
| P-17 | Demagnetization | departs | Topic 3 |
| P-18 | Hexagonal symmetry obeyed | departs | F-03 (experiment complies) |
| P-19 | Skyrmion phase discriminated | departs | Topic 3 |
| P-20 | Simulation details and anisotropy | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
