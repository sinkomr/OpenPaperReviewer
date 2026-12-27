# Phase 5: Methods deep-dive

## Topic 1: Magnetometry and the definition of TC

**What the paper does.** FC susceptibility vs T for five samples (Fig. 5a, p.6). The field, cooling and heating protocol, instrument and definition of TC are not stated. The drawn error bars on TC (about ±5–7 K) have no stated origin. The MnCrFe curve is reproduced from [16].

**What standard practice requires.** A stated field, ZFC and FC curves, M(H) loops, and a defined TC (the same group defines TC from the dχ/dT dip in [16], C-001; Johnstone et al. use a slope extrapolation, C-003). With broad transitions such as those of the Al and Ti samples the definition moves TC by tens of kelvin.

**Assessment.** Gap. The headline comparison is a comparison of TC values whose definition and errors are not given; the five-sample FC data cannot by themselves separate long-range ferrimagnetism from glassy freezing.

**Claims affected.** B-01, B-02, B-03, B-04.

**What would close it.** TC definition and error stated, ZFC/FC and M(H) at stated fields for every sample, ideally AC susceptibility.

## Topic 2: The TC comparison as a statistical test

**What the paper does.** A slope-1 line (not fitted) of measured TC against the equal-weight mean of end-member TCs, five points (Fig. 5c). The end-member values (Cr 35 K, a Néel temperature; Mn 88; Fe 650; Ga, Al 0) are taken from earlier papers, one end member (Ti) is absent and assumed zero.

**What standard practice requires.** Uncertainties on inputs and outputs carried through; a null or baseline comparison; enough compositions to span the range of the rule; no mixing of TN and TC without comment.

**Assessment.** Mixed. Credit: the rule has no free parameter, so agreement to about 22 K RMS (recomputed in B-02) over a 60–300 K range is a genuine, if modest, success. Gaps: four of five points lie beyond the drawn error bars (+20, +38, −10, −20 K from the line), no dilution baseline is tested by the authors (a crude Fe-fraction line with two fitted parameters leaves 32 K RMS against 22 K for the rule, so it does not beat the rule, and the comparison remains open), Fe supplies 84% of each Fe-containing average, and the Mn end member is tetragonal.

**Claims affected.** B-02, B-03, B-04, E-01, F-01, F-02.

**What would close it.** Regression with errors, more compositions (including Fe-free and unequal-weight ones), and the Ti end member.

## Topic 3: Sample preparation and structural characterization

**What the paper does.** XRD with Rietveld (Fig. 2a, lattice constants in Fig. 2b), FESEM-EDS (SI), XPS maps, HAADF-STEM with EDS (Figs. 2c, 3), Raman (Fig. 4). Synthesis is not described in the main text.

**What standard practice requires.** A synthesis description, phase purity with a stated detection limit, homogeneity at the grain scale, and the same characterization on every sample that carries TC data.

**Assessment.** Sound for the most complex sample, where several techniques agree on a single cubic spinel. Gaps: the Al sample has no XRD pattern in the main text although it carries TC data; XPS at 50 µm cannot show microscale segregation; the Raman trend uses four scattered points; captions disagree with panels (Figs. 2, 4).

**Claims affected.** A-01, A-04, A-06, A-07, A-08.

**What would close it.** The SI items, log-scale XRD for every sample, and grain-scale EDS.

## Topic 4: Neutron diffraction and refinement

**What the paper does.** NPD at RT and 3 K (Fig. 7, Table II); wavelength not stated (the peak positions imply about 1.48 Å, as in [16], C-001); the refinement was constrained ("To constrain the refinement, X-ray absorption spectroscopy (XAS) and X-ray magnetic circular dichroism (XMCD) results were incorporated") with XAS and XMCD results; many occupancies have no uncertainty.

**What standard practice requires.** Correct scattering lengths (C-005, C-006), refined and fixed parameters stated, a magnetic model with moments compared with bulk M(H), and tests of alternative (canted) models.

**Assessment.** Sound on the main observation: the added (111) intensity at 3 K on nuclear positions with the sublattice moments is direct evidence of k = 0 order in the Ti sample. Gaps: four of five quoted scattering lengths are wrong by a factor of 10 and the oxygen sign is wrong; the cation distribution is not independent of XAS, and Mn disagrees by about 12 points; the A-site moment is about 44% of the spin-only sum with no discussion; the RT refinement is not shown.

**Claims affected.** D-01 to D-08.

**What would close it.** A table of refined and fixed parameters, the scattering lengths used, M(H) at 3 K for comparison with 3.0 µB per formula unit, and a canted-model test.

## Topic 5: XAS and XMCD sum rules

**What the paper does.** XAS and XMCD at ±2 T, 300 and 100 K, sum rules with σ = 0.77 and listed hole counts (Table I, Eqs. 2–3).

**What standard practice requires.** Hole counts consistent with the valences, a spin-correction term where the L3 and L2 edges overlap, saturating fields or stated unsaturation, saturation-effect and detection-mode statements, and errors derived from the integration.

**Assessment.** Gap in the quantitative part. The qualitative site-resolved opposite polarization (C-03, C-04) is sound and agrees with NPD. The hole counts for Co (4 against 3 for Co2+) and Mn (5 against 5.45) are inconsistent with the paper's own assignments; ±10% is not derived; no spin correction; moments are far from ionic values and from the NPD moments.

**Claims affected.** C-01, C-02, C-05, D-07.

**What would close it.** Areas p, q and r, the hole counts used, and spin-correction factors.

## Topic 6: Consistency between techniques

**What the paper does.** Compares XAS, XMCD and NPD site occupancies and moments (pp.7–9); TC from magnetization against the averaging rule.

**Assessment.** Gap. Agreement is partly built in (NPD constrained by XAS), the Mn site fractions are nearly reversed, and the XMCD and NPD moments are not comparable in magnitude (Tables I and II). The magnetization TC and the NPD order agree in temperature only loosely (NPD at 3 K, one temperature below TC).

**Claims affected.** D-04, D-07, D-08.

**What would close it.** A temperature series of one magnetic Bragg peak against the susceptibility TC.

## Topic 7: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; the SI is described (XRD, EDS, magnetization, XPS, multiplet parameters, methods) but was not available on arXiv.

**Assessment.** Gap. Several claims (A-01, A-04, C-02) depend on SI items, and the experimental methods are missing from the main text.

**Claims affected.** A-01, A-04, C-02, B-01.

**What would close it.** Depositing the SI and the raw data (susceptibility, NPD, XAS).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis detail | departs | Topics 1, 4, 5 |
| P-3 | Uncertainty stated | departs | B-02, C-05, D-02 |
| P-4 | Uncertainty carried through | departs | B-02; Topic 2 |
| P-5 | Calibration, conditions | departs | B-01; Topics 1, 4 |
| P-6 | Control comparison | departs | E-02, F-01 |
| P-7 | Randomization or blinding | not applicable | dropped in Phase 1 |
| P-8 | Alternatives tested | departs | E-01, E-02, D-06 |
| P-9 | Processing steps described | departs | C-05; Topic 5 |
| P-10 | Unprocessed data | departs | Topic 7 |
| P-11 | Robustness to processing | departs | C-05; Topic 1 |
| P-12 | Evidence proportional to claim | departs | E-01, E-02, F-01, F-03 |
| P-13 | Independent lines of evidence | complies | D-05 (NPD, XMCD, susceptibility agree for one sample); departs for B-01 |
| P-14 | Conclusions match results | departs | A-08, F-01, F-02, F-03 |
| P-15 | Values beyond limits | departs | D-03, C-05 |
| P-16 | Same samples and values | departs | A-03, A-07, D-04 |
| P-17 | Recomputable numbers | departs | B-02, B-06, D-07 |
| P-18 | Figures show what the text says | departs | A-07, B-06 |
| P-19 | Separate measurements, separate data | complies | Figs. 3, 5, 6, 7 compared; the MnCrFe curve is stated to be reproduced from [16] |
| P-20 | Sample size, replication | not enough detail to tell | B-03 (one sample per composition apparently) |
| P-21 | Effect sizes with uncertainty | departs | B-02, B-03, F-02 |
| P-22 | Analysis choices disclosed | departs | B-05, B-04 |
| P-23 | Scatter fits the measurement | departs | B-02 (four of five points off by more than the bars) |
| P-24 | TC definition and uncertainty | departs | B-02; Topic 1 |
| P-25 | Evidence of long-range ferrimagnetic order | departs | B-01 |
| P-26 | Dilution baseline | departs | B-02, E-01, F-01 |
| P-27 | Scattering lengths, refinement details | departs | D-02, D-03, D-04 |
| P-28 | Moments against expected values | departs | D-06, D-07 |
| P-29 | Sum-rule inputs | departs | C-05 |
| P-30 | Site and valence evidence shown | not enough detail to tell | C-01, C-02 |

## Effect on verdicts

No verdict changed.
