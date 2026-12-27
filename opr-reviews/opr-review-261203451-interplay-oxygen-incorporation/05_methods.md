# Phase 5: Methods deep-dive

## Topic 1: Sample design and replication

**What the paper does.** Four films, one per growth condition (p. 2). Every comparison is between single films: LCO_0 vs LCO_200 for oxygen, LCO_200 vs LCO_400 for coherence. No replicate growths, no repeated measurements and no uncertainties on Ms, Hc, ρ or FWHM are reported.

**What standard practice requires.** Claims that compare samples should rest on independently grown replicates, or at least report run-to-run variation (checklist cards T-REPRODUCIBILITY-ACROSS-SAMPLES 1–3, C-STATISTICS 1).

**Assessment.** Gap. Each causal statement rests on a two-film comparison. Sample-to-sample variation in MBE oxide growth is often comparable to the 30–40 % differences in Ms and the ×7.6 difference in ρ that carry F-02. The design varies plasma power and coherence together: mosaicity was not varied on its own, so it is confounded with everything else the 400 W plasma changes.

**Claims affected.** C-06, F-01, F-02, F-03, F-04, F-06, F-07.

**What would close it.** A second film per condition, and a set of films that varies mosaicity at fixed oxidation conditions.

## Topic 2: Oxygen and cation composition

**What the paper does.** Oxygen content is inferred from cOOP (pp. 4–5) and, qualitatively, from the O 1s lattice component (Fig. S4). The authors explicitly decline to treat the latter as quantitative. Cation ratio comes from the QCM flux calibration and the XPS Co 3p/La 4d areas (Fig. 5). The author contributions mention ICP-MS and the acknowledgements mention RBS and SEM-EDX, but none of these results are shown.

**What standard practice requires.** Composition, including oxygen, measured on the films by a method suited to thin layers (T-THIN-FILM-GROWTH 4; T-COMPOSITION-ANALYSIS 1, 5, 6). Where oxygen cannot be measured, the usual substitute is a reversible anneal test.

**Assessment.** Gap. The paper's central variable, oxygen incorporation, is never measured. Its one quasi-direct indicator (O 1s) ranks LCO_400 below LCO_200, and the SI reads that ranking as the oxygen trend. That is the alternative the main text dismisses for the coherence argument. Bulk-sensitive cation measurements appear to exist but are not reported. The XPS cation check is sound as far as it goes, since the Co 3p curves coincide after La 4d normalisation.

**Claims affected.** A-01, B-05, B-06, C-06, C-07, F-01, F-02, F-09.

**What would close it.** Report the RBS/ICP-MS La/Co ratios. Add an oxidising/reducing anneal series showing reversible c, Ms and ρ.

## Topic 3: X-ray diffraction as the structural basis

**What the paper does.** 2θ/ω scans, (002) rocking curves and (103) RSMs (Figs. 3–4) on a high-resolution diffractometer with a Ge(220) monochromator. cOOP is given with ± 0.002 Å and volume with ± 0.04 Å3.

**What standard practice requires.** Peak positions referenced to the substrate. Rocking-curve widths compared with the substrate and instrument contributions, with an uncertainty (T-XRD 4, 5, 8).

**Assessment.** Sound for cOOP and the strain state. The c contraction is large compared with the error and plain in the raw scans, and the RSMs confirm coherent growth. Gap for the FWHM. A single 0.03° difference carries the coherence argument, yet it has no uncertainty, no substrate reference width and no replicate. Note also that the RSM intensity grows with plasma power (Fig. 4) while the 400 W film has the broader rocking curve. That pattern fits more strongly diffracting films with tilt rather than a lower-quality film, and the paper does not discuss it.

**Claims affected.** B-03, F-02, F-10.

**What would close it.** Substrate rocking curves on each sample, repeated scans at several positions, and a stated FWHM uncertainty.

## Topic 4: Magnetometry

**What the paper does.** MPMS3 SQUID, in-plane field, FC M–T at 0.1 T, M–H at 10 K after ZFC (Fig. 6, Fig. S5). Moments are given in μB/u.c. and in emu/cm3, and the two units are mutually consistent (C-03).

**What standard practice requires.** Stated substrate and holder background subtraction, sample dimensions and volume normalisation, a contamination check and uncertainties (T-MAGNETOMETRY 1, 2, 3, 5).

**Assessment.** Mostly sound in kind, with gaps in reporting. Background subtraction, sample area and uncertainty are not given. The Tc line is a literature value, not a fit. The low-field kinks in the LCO_0 and LCO_400 loops (Fig. 6c) are not discussed. The large moments make a contamination artefact unlikely to change the ordering.

**Claims affected.** C-01, C-03, C-04 (confidence only).

**What would close it.** State the background procedure and film volume. Show unsubtracted M–H for one film.

## Topic 5: Electrical transport

**What the paper does.** A home-built, two-electrode, pressed-contact (11 kg) setup in ambient air, 300–355 K, at 0.02 V (p. 3; Figs. 7, S6). The PPMS limits are explained; Hall data were not obtainable.

**What standard practice requires.** A stated terminal configuration and geometric factor, contact-resistance control, excitation checks and an uncertainty (T-TRANSPORT 1, 2, 6).

**Assessment.** Gap. The geometric factor and electrode layout are not given. ρ × G implies different effective factors for LCO_0 (8.4 × 10^-5 cm) and for LCO_200/LCO_400 (6.0 × 10^-5 cm), so the reported resistivity ratios depend on an unstated per-sample correction. The 25-fold figure would be 18-fold from raw conductances (D-01). Contact resistance is not separated, and measurement in ambient air under mechanical load can change surface states. The ordering of conductances is robust; the precise ratios are not. The Ea analysis has internal inconsistencies for LCO_400 (D-06), and the fits are over six points spanning 50 K.

**Claims affected.** D-01 (confidence), D-04, D-06, D-08, F-05.

**What would close it.** Give the electrode geometry and the formula used. Measure one film four-terminally. Refit LCO_400 consistently.

## Topic 6: Derived carrier density, Seebeck coefficient and power factor

**What the paper does.** hSPH, S and PF are computed from ρ with a literature mobility (ref. 32) and Heikes' formula (SI section V), benchmarked on one bulk data point (ref. 18).

**What standard practice requires.** Thermoelectric properties measured directly. For S, ΔT and V are measured at the same points (T-THERMAL-TRANSPORT 2, 8). Carrier density comes from Hall data.

**Assessment.** Gap. With μ fixed, every quantity in Fig. 8 is a function of ρ alone and carries no independent information. The "thermoelectric" content of the title therefore rests on no thermoelectric measurement. The benchmark is weak, because S depends only logarithmically on μ (E-02). The paper's own suggestion that μ differs between films (E-04) undercuts the fixed-μ assumption. The author contributions refer to Seebeck measurements that are not reported.

**Claims affected.** E-03, E-04, E-05; title.

**What would close it.** Report the measured Seebeck coefficients, or drop the thermoelectric framing.

## Topic 7: Consistency between sections and techniques

**What the paper does.** The same physical picture is described in main text, SI and figures.

**What standard practice requires.** One value per quantity, and figures that match the text (C-CONSISTENCY 1–3).

**Assessment.** Mostly sound in numbers: the cOOP, volumes, Ms, ρ, hSPH, S and PF all recompute. Inconsistencies: Ea for LCO_400 (0.40 eV from Fig. S7 vs ~0.436 eV in Fig. S8); the Fig. S8 caption describes two point series but one is shown; the SI and main text give opposite readings of the LCO_200/LCO_400 difference (oxygen vs coherence, F-09); and Seebeck measurements are listed in the contributions but absent. Minor: AFM scan sizes differ; the setup limit is quoted "for a 35 nm-thick film" while the films are ~30 nm; ref. 1 is cited for a value it does not report (C-05).

**Claims affected.** C-05, D-06, F-02, F-09, E-05.

**What would close it.** Reconcile the Ea values and the Fig. S8 caption. Align the SI and main-text interpretation. Report or remove the Seebeck measurements.

## Topic 8: Data availability

**What the paper does.** "The data are available from the corresponding author upon reasonable request." No code statement.

**What standard practice requires.** Data for the main results in a repository (C-AVAILABILITY 1–2).

**Assessment.** Gap (common in the field). The SI documents the analysis well enough to recompute the derived numbers, which is a strength.

**Claims affected.** none.

**What would close it.** Deposit the XRD, M–H/M–T and I–V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in repository | departs | Topic 8 |
| P-2 | Analysis repeatable | complies | Topic 8; group E preamble |
| P-3 | Uncertainties on key values | departs | Topics 1, 3, 4; B-03, C-03 |
| P-4 | Uncertainty propagated to S, PF | departs | Topic 6 |
| P-5 | Resistivity setup calibration | not enough detail to tell | Topic 5 |
| P-6 | Control comparison for attribution | departs | F-02; Topic 1 |
| P-7 | Alternatives tested by measurement | departs | F-01, F-02, C-06 |
| P-8 | Processing steps described | departs | Topic 4 (background); Fig. S4 fit shown |
| P-9 | Raw data shown | complies | Fig. S6 raw I–V; raw XRD |
| P-10 | Ea robust to model | departs | D-06 |
| P-11 | Independent evidence for oxygen | departs | B-06; Topic 2 |
| P-12 | Conclusions match body | departs | F-06, F-07 |
| P-13 | Values consistent across sections | departs | Topic 7 |
| P-14 | Derived numbers recomputable | complies | B-07, D-01, E group |
| P-15 | Figures match text | departs | Fig. S8 caption; Fig. 6a Tc line |
| P-16 | Separate measurements distinct | complies (with LCO_400 Arrhenius axis anomaly noted) | D-06 |
| P-17 | Number of samples per condition | departs | Topic 1 |
| P-18 | Effects judged against uncertainty | departs | B-03, D-06 |
| P-19 | Scatter fits measurement | not enough detail to tell | D-08 |
| P-20 | Growth repeatable | complies | A-02 |
| P-21 | Thickness measured on films | complies | Fig. S1 |
| P-22 | RHEED confirmed ex situ | complies | A-04 |
| P-23 | Film composition measured | departs | A-01; Topic 2 |
| P-24 | Strain state measured | complies | B-04 |
| P-25 | Substrate contribution excluded | complies | D-01 (substrate > 10^12 Ω·cm) |
| P-26 | 2θ referenced | complies | B-01 |
| P-27 | FWHM vs instrument/substrate | departs | B-03; Topic 3 |
| P-28 | Epitaxy beyond 2θ/ω | complies | A-03 |
| P-29 | Moment-to-μB conversion | not enough detail to tell | C-03 |
| P-30 | Substrate background removal | not enough detail to tell | C-03; Topic 4 |
| P-31 | Contamination excluded | not enough detail to tell | C-03 |
| P-32 | Tc determination | departs | C-01 |
| P-33 | Contacts and configuration | departs | D-04 |
| P-34 | Geometry and conversion to ρ | departs | D-01; Topic 5 |
| P-35 | Carrier density measured | departs | E-03, E-04 |
| P-36 | Excitation independence | not enough detail to tell | D-04 |
| P-37 | XPS charging and referencing | not enough detail to tell | B-08 |
| P-38 | O 1s fit constrained | complies | Fig. S4, Table S1 |
| P-39 | La/Co quantification | departs | A-01 |
| P-40 | Surface contamination addressed | complies | Fig. S3c, S4 (adsorbate components) |
| P-41 | AFM images comparable | departs | A-04 |
| P-42 | Seebeck measured | departs | E-05 |
| P-43 | S and ρ on same sample | not applicable | E-05 (S not measured) |
| P-44 | Model choice justified | departs | D-08 |
| P-45 | Fixed parameters varied | departs | E-02, Topic 6 |
| P-46 | Ea uncertainties | complies (Eq. 3) | D-06 |
| P-47 | Best vs typical specimen | not enough detail to tell | Topic 1 |
| P-48 | Variation tied to measured properties | departs | F-02 |
| P-49 | Storage and atmosphere | not enough detail to tell | Topic 5 |
| P-50 | Field history and remanent field | complies (history stated; remanence not discussed) | C-04 |
| P-51 | Literature comparison with conditions | departs | C-05, E-06 |
| P-52 | Mobility applicability | departs | E-01, E-04; ref_32 |
| P-53 | Heikes estimate checked on films | departs | E-02 |

## Effect on verdicts

No verdict changed.
