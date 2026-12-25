# 05 Methods

## Topic 1: Single-crystal diffraction
**What the paper does.** Synchrotron data at 293 K, 741 unique reflections, 47 parameters (Tables I, II).
**What standard practice requires.** Complete site list, occupancies or a statement, physical ADPs, explained residuals; validation as in [C-006].
**Assessment.** Gap: Bi4 row missing; Yb1 tensor unphysical as printed; GoF 5.09 unexplained; absorption correction not named. Cell, symmetry and R values are sound.
**Claims affected.** A-03, A-04, A-05, A-06.
**What would close it.** Deposit the CIF with a validation report.

## Topic 2: Composition and sample accounting
**What the paper does.** EDS "confirmed" the composition; crystal numbers and masses not given.
**What standard practice requires.** Measured fractions and the number of crystals per measurement.
**Assessment.** Gap.
**Claims affected.** A-02, C-07.
**What would close it.** An EDS table and a sample list.

## Topic 3: Magnetometry
**What the paper does.** M(T) at 7 T and M(H) at 300 K, two orientations (Fig. 2).
**What standard practice requires.** Background and impurity treatment, core and conduction terms, as done for the analogue [C-001].
**Assessment.** Sound for sign, linearity and the Yb3+ bound; gap in the quantitative decomposition.
**Claims affected.** B-01 to B-06.
**What would close it.** State holder subtraction; fit the impurity term; sum ionic core values.

## Topic 4: Transport, calorimetry and the low-temperature state
**What the paper does.** ρ to about 0.85 K, C/T to about 0.3 K, one dataset each.
**What standard practice requires.** To call a transition extrinsic: zero-resistance check, susceptibility, expanded C/T, repeat crystals (unverified judgement).
**Assessment.** Gap. The resistive drop and the 0.78 K step are not connected or tested. The Bloch-Grüneisen fit above 6 K is sound.
**Claims affected.** C-04 to C-09.
**What would close it.** ρ and χ below 1 K on polished crystals; expanded C/T in field.

## Topic 5: Heat-capacity analysis
**What the paper does.** "Debye model" curve with θD=107.5 K; no γ, atom count or fit range.
**What standard practice requires.** C = γT + phonon term with the atom number fixed (unverified judgement).
**Assessment.** Gap. My fit of the red curve: θD=107.5 K, 9.59 atoms per f.u., γ=0.031 J mol−1K−2, rms 0.0015. With 15 atoms the same θD is 53–55% above the plot at 10–20 K.
**Claims affected.** C-10, C-06.
**What would close it.** Check molar normalisation; refit; report γ (the curve implies about 31 mJ mol−1K−2 against γband 13.8, if the scale is right).

## Topic 6: DFT
**What the paper does.** PBE/PAW, 4f in core, SOC, converged cutoffs, PBEsol check, perpendicular cuts.
**What standard practice requires.** Comparisons at one level of theory; a valence-sensitive test before drawing conclusions on 4f (unverified judgement).
**Assessment.** Sound for bands and symmetry analysis, including the explicit transverse cut. Gap: the 1% comparison is scalar-only and the 4f shell is fixed by construction.
**Claims affected.** D-04, D-05, D-08, D-10.
**What would close it.** SOC run for Ca; DFT+U or trivalent comparison.

## Topic 7: Availability
**What the paper does.** No data, code or CIF statement.
**What standard practice requires.** Deposited structure and data.
**Assessment.** Gap.
**Claims affected.** A-05, C-08.
**What would close it.** Deposit CIF, raw curves and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on values | departs | Topics 3, 5 |
| P-3 | Fit ranges and backgrounds | departs | Topics 3, 5 |
| P-4 | Controls and comparisons | departs | Topic 4 |
| P-5 | Alternatives tested | departs | C-07, D-08 |
| P-6 | Numbers consistent | departs | A-05, C-10, D-04 |
| P-7 | Figures match text | departs | C-05, C-06, C-10 |
| P-8 | Sample numbers stated | departs | Topic 2 |
| P-9 | Conclusions match results | departs | D-04, D-05, E-04 |
| P-10 | Independent evidence | complies | B-02, A-03 |
| P-11 | Structure report complete | departs | Topic 1 |
| P-12 | Impurity and core terms | departs | Topic 3 |
| P-13 | Bulk superconductivity test | departs | Topic 4 |
| P-14 | Heat-capacity normalisation | departs | Topic 5 |
| P-15 | Same level of theory | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
