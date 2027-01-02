# Phase 5: Methods deep-dive

## Topic 1: Film growth and structure

**What the paper does.** Co-sputtering on MgO(001), XRD, phi scan, RSM (supplement), XRR (Sec. II, Fig. 1).
**What standard practice requires.** Structure, thickness and measured composition per film.
**Assessment.** Sound for structure and thickness: sharp phi-scan peaks, (001) order peaks, XRR fits. Gap: no composition measurement; order parameter only in the supplement.
**Claims affected.** A-02, E-01, E-03.
**What would close it.** EDS/XPS/RBS per film; S with uncertainties.

## Topic 2: Magnetometry

**What the paper does.** M(T) at 0.1 T, M(H) to 3 T, substrate subtraction (Figs. 2, 3).
**What standard practice requires.** A stated TC criterion; moment uncertainties including film volume.
**Assessment.** Loops are clear and saturate. Gap: TC criterion does not match the derivative extremum; saturation-field numbers conflict with Fig. 3.
**Claims affected.** B-01, B-02, B-05, B-07.
**What would close it.** Arrott analysis; Ms(T) for all films.

## Topic 3: Hall processing

**What the paper does.** Subtracts a linear term; converts with sigma = rho_A/(rho_A^2 + rho_xx^2).
**What standard practice requires.** Fit window stated, antisymmetrization stated, rho_A consistent with raw data [C-002].
**Assessment.** Conversion is correct and Table I closes with the quoted conductivities to under 1 S/cm. Gap: 50 nm raw and processed panels are inconsistent; window and antisymmetrization unstated; no geometry uncertainty; Pt cap not discussed.
**Claims affected.** C-02, C-04, C-08, D-09.
**What would close it.** Release raw rho_yx(H) and the script.

## Topic 4: Scaling analysis

**What the paper does.** Two-term TYJ fit, 10-60 K, per film (Fig. 5, Table I).
**What standard practice requires.** Independent variation of rho_xx0, constant or normalized magnetization, phonon term examined, side jump acknowledged [C-002, C-003].
**Assessment.** Fits describe the data. Gap: rho^2 spans only 23-30 %; no test of the phonon term; side jump estimate rests on an unjustified ratio; b1 and d1 are one fit written twice.
**Claims affected.** D-03, D-07, D-09, D-10, D-12.
**What would close it.** Disorder series, rho_A/M fits, side-jump calculation.

## Topic 5: Attribution to strain

**What the paper does.** Thickness series; correlation of b1 with tetragonality (Fig. S17).
**What standard practice requires.** The proposed cause varied on its own.
**Assessment.** Gap: thickness, strain, order, TC and carrier density move together.
**Claims affected.** E-01, E-06.
**What would close it.** Strain series at fixed thickness.

## Topic 6: Availability and statistics

**What the paper does.** No data statement; supplement at a placeholder URL in v1; one film per thickness implied.
**What standard practice requires.** Data availability, number of samples, uncertainties.
**Assessment.** Gap: only fit errors are quoted; replication not stated.
**Claims affected.** A-06, B-02, B-04, C-03, D-05, D-13, E-03.
**What would close it.** Supplement, repository, repeat films.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs | Topic 6 |
| P-2 | Uncertainties and propagation | departs | C-08, D-08; Topic 3 |
| P-3 | Alternatives tested by measurement | departs | E-01; Topic 5 |
| P-4 | Processing described, robust | departs | C-04; Topic 3 |
| P-5 | Conclusions match results | departs | E-06 |
| P-6 | Internal consistency | departs | B-03, B-05, C-04, D-04 |
| P-7 | Samples and scatter | not enough detail to tell | Topic 6 |
| P-8 | TYJ conditions hold | not enough detail to tell | D-09; Topic 4 |
| P-9 | rho_A consistent with rho_yx | departs | C-04 |
| P-10 | Side jump bounded | departs | D-03 |
| P-11 | Composition; strain separated | departs | A-02, E-01 |

## Effect on verdicts

No verdict changed. In Phase 7, D-03 was lowered to Minor (see 07_verification.md).
