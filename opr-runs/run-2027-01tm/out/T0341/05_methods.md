# Phase 5: Methods deep-dive

## Topic 1: Tip spin sensitivity

**What the paper does.** FIB-made Bi4Br4 tips, classed as bulk-state or edge-mode by dI/dV on Au(111); spin sensitivity inferred from Fe1.02Te contrast (Fig. 2g,h) and KV2Se2O QPI (Fig. 5).
**What standard practice requires.** A reference measurement that ties the contrast to the claimed tip property and fixes size, sign and axis; the SmB6 study used a Cr-tip comparison and temperature dependence [C-001].
**Assessment.** Gap. Fine points done well: two spectroscopic tip classes, calibration of every tip on Au, a PtIr comparison on KV2Se2O, three tips. Missing: non-topological-state control, field or temperature test, polarization and axis, mechanism [C-006, C-007].
**Claims affected.** B-01, B-02, B-09, B-11, B-12, B-13, E-07.
**What would close it.** Toggle one tip between states on one field of view; calibrate P(E) and axis on a reference.

## Topic 2: QPI processing and the contrast maps

**What the paper does.** Drift correction, twofold symmetrization, M = I - Rπ/2 I, windowed integrals with windows moved with energy.
**What standard practice requires.** Stated windows, a background treatment and a robustness test.
**Assessment.** Gap. M is antisymmetric under 90° rotation by construction. The sign of Fig. 5l disagrees with the printed definition of P. No window sizes, background or uncertainties. Raw FT line cuts (Fig. 5g,i) are shown, which is good.
**Claims affected.** E-02, E-03, E-06.
**What would close it.** Release code and maps; give P(E) with window variation and for PtIr.

## Topic 3: Field-dependent spectroscopy

**What the paper does.** ±7 T spectra on one Vx and one Vy defect.
**What standard practice requires.** Several fields, several defects, a reference feature, peak fits.
**Assessment.** Gap, though reversing the field and comparing both orientations is a good design. Moment conversion uses an inapplicable comparison.
**Claims affected.** D-03, D-04, D-05, D-06.
**What would close it.** Intermediate fields and many defects in one run.

## Topic 4: Sample and structure

**What the paper does.** Cryo-cleaved, charge-neutral √2×√2 surfaces; defect registry; XRD, EDS, transport.
**What standard practice requires.** Statistics on defect registry and domains.
**Assessment.** Mostly sound as shown: atomic resolution and clear defect shapes. Long-range order rests on unseen data. EDS quoted to three decimals has no stated uncertainty.
**Claims affected.** C-02, C-03, C-04.
**What would close it.** Registry counts with uncertainties.

## Topic 5: Availability

**What the paper does.** Source data "will be provided"; code on request; supplement not attached to v1.
**What standard practice requires.** Data and code in a repository.
**Assessment.** Gap for v1. The Nature version lists a Zenodo record (not opened).
**Claims affected.** B-09, E-09.
**What would close it.** Attach the supplement to the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties stated | departs | D-03, E-06 |
| P-3 | Control where effect vanishes | departs | Topic 1; PtIr in E-01 |
| P-4 | Alternatives excluded | departs | E-05, B-11 |
| P-5 | Processing robustness | not enough detail to tell | Topic 2 |
| P-6 | Values agree across sections | departs | E-06, D-03, B-08 |
| P-7 | Figures match text | departs | B-06, E-06 |
| P-8 | Numbers of tips, defects | departs | Topic 3; E-02 |
| P-9 | Evidence in proportion | departs | F-01, F-02 |
| P-10 | Contrast tied to tip state | departs | B-01 |
| P-11 | Polarization mechanism shown | departs | B-02 |
| P-12 | Tip spin axis determined | departs | B-12 |
| P-13 | Static anisotropy separated | departs | E-02, E-05 |
| P-14 | Shift-to-moment model | departs | D-04 |

## Effect on verdicts

No verdict changed.
