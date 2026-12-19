# Phase 5: Methods deep-dive

## Topic 1: Pressure generation, medium and calibration

**What the paper does.** Piston-cylinder DAC, 300 µm culet, steel gasket (40 µm, 100 µm hole), 4:1 methanol-ethanol medium, ruby fluorescence for Raman, PL and absorption, Ag powder (equation of state, not referenced) for XRD (pp. 5-6). The abstract says "hydrostatic compression" and the series runs to 31 GPa.

**What standard practice requires.** A stated pressure uncertainty and gradient, and a medium whose hydrostatic range covers the pressure range, or a statement that the upper range is non-hydrostatic (Klotz et al. [C-010], abstract only; Mao et al. [C-015], record only).

**Assessment.** Gap. The ruby scale and Ag equation of state are not referenced and no pressure uncertainty is given. The peak broadening in Fig. 2a above ~8 GPa and in the Raman linewidths above ~12 GPa indicate loss of quasi-hydrostaticity in the range where the isosymmetric transition is claimed. The three optical runs use ruby but no ruby line appears in the PL spectra of Fig. 8a, so the pressure of that run cannot be checked.

**Claims affected.** A-03, B-01, C-04, C-06, E-04, E-10.

**What would close it.** Pressure uncertainties, a ruby linewidth or splitting record against pressure, and a second experiment above 10 GPa in neon or helium.

## Topic 2: Powder XRD refinement and symmetry assignment

**What the paper does.** Synchrotron data (λ ≈ 0.29 Å) integrated with Dioptas; Le Bail and Rietveld in GSAS; fits shown at ambient, 3.2 and 5.2 GPa (Fig. 1); atomic positions listed at ambient and 5.2 GPa (Tables I-II). Starting model from [30].

**What standard practice requires.** The refined parameters stated (which atoms and coordinates are free), goodness-of-fit with χ², and, when a symmetry reduction is claimed, a comparison of the higher- and lower-symmetry models with a statistical criterion. Loss of an inversion centre is normally shown by a probe sensitive to it.

**Assessment.** Sound in data quality: synchrotron patterns with a calibrated detector (CeO2) and a pressure marker in the sample, Rwp about 2-3%. Gap in model discrimination: only the lower-symmetry model is shown at 5.2 GPa; the oxygen positions are indistinguishable from the ambient values (B-03); the C2 lattice parameters and bond lengths are in the supplement only, and distances computed from Table II with any plausible cell give a V-O(1) contact of about 1 Å and no sixth oxygen within 3.1 Å (B-06). The Raman mode count (p. 11, Fig. 6) is the evidence that the symmetry is below C2/m (B-03, B-05).

**Claims affected.** B-02 to B-06, C-07.

**What would close it.** Refinements of the same pattern in C2/m and C2 with parameter counts, and powder SHG.

## Topic 3: Equation-of-state analysis

**What the paper does.** Birch-Murnaghan fits on four windows (Fig. 3), with the splits at 4.4/5.2 and 23.1 GPa chosen "from a careful examination" of the data, B' fixed to 4 in two windows, V0 free and different in each (225.77, 222.75, 222.98 Å3).

**What standard practice requires.** A single normalized-stress/Eulerian-strain analysis over a single-phase pressure range, with volume uncertainties, and a statistical comparison of one against two EOS segments (Angel [C-014], record only).

**Assessment.** Gap. The windows are data-selected, the uncertainties omit covariance and the fixed B', and the key quantity B' = 2.0(9) comes from a nine-point three-parameter fit whose B0 uncertainty (±0.9 GPa) is inconsistent with the B' uncertainty over that window (about ±24 GPa by covariance, calculation in C-04).

**Claims affected.** C-01 to C-06, D-06.

**What would close it.** An F-f plot over 5.2-31 GPa and a model comparison.

## Topic 4: Raman analysis (frequencies, Grüneisen parameters, linewidths)

**What the paper does.** Lorentzian fits at each pressure; mode labels M, N and P; γ from Eq. 4; lifetimes τ = 1/(π c Γ).

**What standard practice requires.** The B0, w0 and pressure window for each γ with an uncertainty; mode tracking through a first-order transition justified by symmetry or intensity; instrument width removed from linewidths; temperature dependence when linewidths are assigned to anharmonicity.

**Assessment.** The mode positions in Fig. 6 are clear and the lifetime arithmetic is correct (recomputed in D-07). Gap: γ values depend on an unstated B0 and window (−0.17 to −0.48 for the same data, D-04); the linewidths are interpreted as anharmonic decay without a temperature dependence; labels are re-assigned (M → N) at the transition so a "mode" that is followed across it is a choice. The Raman signal is nearly gone above ~20 GPa (Fig. 5), so the FWHM there is from weak peaks.

**Claims affected.** D-02 to D-09.

**What would close it.** Windows, B0 and uncertainties; temperature series; signal normalization.

## Topic 5: UV-Vis absorption and Tauc analysis

**What the paper does.** Xe lamp, achromatic lens, 10× collection, Si detector; Tauc plot with n = 1/2 (indirect); gap at each pressure (Figs. 9-10).

**What standard practice requires.** Transmittance formed with a reference spectrum, a known sample thickness, a stated linear fit window, uncertainty on the gap, and a test of direct against indirect (Makuła et al. [C-016], record only; the paper's own [52], C-006).

**Assessment.** Gap. Fig. 8c-d show raw "transmission intensity" with source lines at ~825 and ~885 nm present in every curve; no reference, thickness or window is stated; no uncertainties for CaV2O6 in Fig. 9 (error bars are drawn for some Mg points in Fig. 10). In both compounds the gaps in the dark region are not measurable and the trend across it is not observed.

**Claims affected.** E-01, E-06, E-09, F-01, F-02, F-03.

**What would close it.** Normalised absorbance with thickness, windows and error bars, in more than one loading.

## Topic 6: Photoluminescence

**What the paper does.** 488 nm excitation, 600 grooves/mm; spectra at 12 pressures (Fig. 8a); integrated intensity at four pressures (Fig. 8b).

**What standard practice requires.** Excitation power and geometry stated, intensity normalized, repeated runs, and the separation of absorption and reabsorption effects from changes in radiative efficiency.

**Assessment.** Gap. Four integrated points below 1 GPa, no units, no power, no repeats. The attribution to defect states rests on a reference whose text was not available (E-02), and the quenching begins before the structural change.

**Claims affected.** E-02 to E-05.

**What would close it.** Time-resolved PL, power dependence, absorption at 488 nm in the same cell.

## Topic 7: Agreement between techniques

**What the paper does.** Compares XRD, Raman, PL and absorption anomalies with each other; MgV2O6 Raman and absorption with [25].

**Assessment.** Sound where the techniques agree: onset near 1 GPa (XRD 1.0, Raman 0.9-1.3 GPa), completion near 5 GPa (XRD 4.4-5.2, Raman 5.2). Gap: the phase content in 1-4.4 GPa differs between XRD (18-82% C2/m) and Raman (no C2/m modes); the Raman discontinuities at 5.2 GPa have no counterpart in the XRD volume; the PL and gap changes lie at 0.4-0.7 GPa, before the XRD onset; the pressure scale is different for XRD (Ag) and the other techniques (ruby).

**Claims affected.** B-02, D-03, E-04, E-06, F-03.

**What would close it.** Joint measurements in one loading with the same pressure scale.

## Topic 8: Uncertainty, replication and statistics

**What the paper does.** Parenthesised uncertainties on a few fitted quantities; none on phase fractions, γ values, gaps (CaV2O6) or transition pressures. One sample batch; the number of DAC loadings per technique is not stated; single pressure series.

**Assessment.** Gap, in a measurement type where replication is usual. The transition pressures (1.0, 5.2, 20.8, 23.1) are given without uncertainty and the gap and linewidth anomalies depend on single series.

**Claims affected.** B-02, B-08, C-01, C-02, D-04, E-06, E-09.

**What would close it.** A statement of the number of loadings per technique and uncertainties on every headline quantity.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. Supplementary Figs. S1-S7 and section A are referred to and were not supplied; the arXiv listing has no ancillary files.

**Assessment.** Gap. The C2 lattice parameters, bond lengths, the strain analysis, the ambient Tauc fit and the Mg Raman data are in the supplement only, and no deposit of the diffraction patterns is mentioned.

**Claims affected.** C-09, C-10, E-01, F-06, B-06.

**What would close it.** The supplement and a data deposit.

## Topic 10: Sample preparation

**What the paper does.** Solid-state synthesis from CaCO3 or MgO and V2O5 (99.9%), one calcination and one sintering, phase checked by lab XRD (pattern not shown) (p. 5).

**Assessment.** Sound for CaV2O6 (single-phase synchrotron pattern, Fig. 1a). The calcination and sintering temperatures are printed as "5500 C" and "6500C", probably 550 and 650 °C. MgV2O6 has no pattern.

**Claims affected.** A-01.

**What would close it.** The MgV2O6 pattern and the corrected temperatures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis detail | departs | Topics 2-5 |
| P-3 | Uncertainties stated | departs | Topic 8; C-01, E-06 |
| P-4 | Uncertainty carried through | departs | Topic 3, 4; C-04, D-04 |
| P-5 | Calibrations described | departs | Topic 1 |
| P-6 | Control comparison | departs | Topic 5-6 (no reference spectrum, no power or repeat control) |
| P-7 | Alternatives tested | departs | D-05, E-04, E-05, C-06 |
| P-8 | Processing steps described | departs | Topic 4, 5 |
| P-9 | Unprocessed data alongside | not enough detail to tell | Fig. 8c-d are raw transmission; Tauc plots are in the supplement |
| P-10 | Robustness to windows | departs | Topic 3; C-04, D-04 |
| P-11 | Tier-3 claims | not applicable | no claim was given tier 3 |
| P-12 | Independent lines of evidence | complies in part | Topic 7; the structural claims have two techniques, PL and gap claims one each |
| P-13 | Conclusions match results | departs | E-10, F-03, F-07, D-05 |
| P-14 | Values beyond typical ranges | departs | E-06 (0.2 eV/GPa), B-07 (9-10% volume); both noted |
| P-15 | Same values everywhere | departs | B-02 (1-4.4 vs 1-5.2 GPa), C-06 (20/20.8/21-23/22/23.1 GPa), E-01 (2.52 eV literature) |
| P-16 | Recomputable numbers | complies | A-02, D-07, B-07 recomputed and agree (Stokes shift 1.15 vs 1.17 eV is a rounding-level difference) |
| P-17 | Figures show what text says | departs | D-09 (Fig. 5 against "no drastic change"), B-08 (0.6 GPa point) |
| P-18 | Separate measurements, separate data | complies | no duplicated panels seen in Figs. 5-10 |
| P-19 | Independent loadings stated | departs | Topic 8 |
| P-20 | Effect sizes with uncertainties | departs | Topic 8 |
| P-21 | Analysis choices disclosed | departs | Topic 3 (windows chosen by eye) |
| P-22 | Scatter fits the measurement | not enough detail to tell | Fig. 9 scatter (±0.03 eV) is plausible; no error bars to compare |
| P-23 | Symmetry discrimination | departs | Topic 2; B-03, B-05 |
| P-24 | EOS fits tested | departs | Topic 3 |
| P-25 | Hydrostatic range | departs | Topic 1; A-03 |
| P-26 | Pressure scales | departs | Topic 1, 7 |
| P-27 | Raman γ and lifetimes | departs | Topic 4 |
| P-28 | Tauc and reference spectrum | departs | Topic 5 |
| P-29 | PL alternatives | departs | Topic 6; E-04, E-05 |
| P-30 | Isosymmetric criterion | departs | C-06, D-09 |

## Effect on verdicts

No verdict changed.
