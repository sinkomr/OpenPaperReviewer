# Review of "Quantum Oscillations and Superconductivity in YPtBi Under Pressure"

| | |
|---|---|
| Paper | arXiv:2603.11464v2 |
| Notices on the paper | none found (arXiv page; Crossref record of the published version, doi:10.1007/s10909-026-03404-9) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, Shubnikov-de Haas (SdH) oscillations and superconductivity of one YPtBi crystal under pressure up to 2.08 GPa, and concludes that pressure weakens the band inversion. The main observations hold: resistivity rises, oscillations are damped more strongly (a higher Dingle slope), the oscillation frequency and effective mass barely change, Tc stays near 0.96 K, the transition broadens and Hc2 falls. The band-inversion conclusion is not supported: nothing measured is sensitive to inversion, and strain or disorder from loading is not excluded. The plotted data also do not give the quoted effective mass (0.075 me); they give about 0.21 me, which lowers the quoted Dingle temperatures by a factor of about three. The two coherence lengths are interchanged, and the mass estimate built on them points the wrong way.

**In plain language.** The authors squeezed a crystal and saw that electrons scatter more and that superconductivity survives a weaker magnetic field. They suggest this shows that squeezing changes the material's "topological" electronic structure. The measurements do not show that; damage or added disorder could do the same. Several derived numbers also need correcting.

## 2. What the paper establishes

- Resistivity of this crystal rises at all temperatures with pressure (the rise in A-01; A-03 for the magnetoresistance and oscillations at all pressures).
- Oscillation amplitude falls, modestly to 1.80 GPa and sharply at 2.08 GPa (A-04, A-05).
- The oscillation frequency, carrier density and effective mass change little (B-01, B-03, B-05).
- The Dingle slope rises from about 27 to 44 T, so at constant mass the damping rate rises about 1.7 times (B-08). The Dingle plot reproduces from the plotted oscillations.
- Midpoint Tc is unchanged to about 0.015 K, the transition width doubles, and Hc2 falls by about a third (C-01, C-02, C-03). These are visible in the raw transitions.
- The contrast with the earlier pressure study on metallic crystals is as stated (C-08, E-04).
- Background statements on pairing states and carrier density match their sources (E-01, E-02, E-03).

Keeping the crystal mounted in one cell for all pressures is a sound way to compare them.

## 3. Main problems

### 3.1 Critical

#### I-1: The band-inversion and topology interpretation is not supported (D-04, D-06)

No Berry phase, spin-orbit splitting, gap or calculation for YPtBi under pressure is given. The quantities that reflect the band structure at the Fermi level, F and m*, do not change within resolution. The observed changes (scattering, resistivity, Hc2) also follow from disorder, strain or a crack introduced by loading, or a change in surface conduction. The cited calculation [C-005] shows that hydrostatic strain can change band order, but its inversion strength for YPtBi is large (about −0.8 eV), and 2 GPa is a lattice-constant change of order 0.5-1 % (assumed bulk modulus 70-130 GPa). The body calls the idea "enticing"; the abstract says the changes "point to" it and the conclusion that they imply it. D-06, the proposal of pressure as a tool for topology, depends on it; what stands is that pressure is a usable control for transport and superconductivity. Resolution: a calculation with a predicted observable, that measurement, and a pressure-release cycle.

### 3.2 Major

#### I-2: Effective mass and Dingle temperatures (B-04, B-06, B-07)

The Fig. 3(a) curves correspond to a field of 3.47 T in the thermal factor, the average inverse field of a 2-14 T window, although no oscillation is visible below about 5 T. An untapered transform of the measured 2 K oscillations over that window reproduces Fig. 2(b), and applying the thermal factor field by field reproduces Fig. 3(a) with m* = 0.21 me (0 GPa) and 0.22 me (2.08 GPa). With 0.075 me the same construction predicts A(10 K)/A(2 K) = 0.80 against 0.29 measured. Cutting the transform to low fields lowers the mass (to about 0.1 me without everything above 6 T) but loses more than nine tenths of the plotted amplitude. Earlier work gives 0.15 me [C-002] and about 0.11 me [C-003]. Because the Dingle slope fixes m*·TD, TD becomes about 8 K at ambient and 13 K at 2.08 GPa, not 25 and 42 K. The relative changes survive (B-05, B-08). The comparison with other materials rests on the same numbers (B-09, Minor).

![Reproduction of Fig. 2(b) and forward models of Fig. 3(a)](figures/mass_forward_model.png)

*Left: the untapered transform of Fig. 2(a) matches Fig. 2(b). Middle and right: the quoted mass (dashed) predicts a much weaker temperature dependence than the data. Data from Figs. 2 and 3(a) of Dans et al., arXiv:2603.11464v2, redrawn; curves computed for this review; Fig. 3(a) points normalised to 2 K.*

#### I-3: The damping is not shown to be an intrinsic effect of pressure (D-01)

There is one crystal, one loading sequence and no release point. The zero-field transition doubles in width at 2.08 GPa, the amplitude drops by a factor of about 2 between 1.80 and 2.08 GPa, and the resistivity scales up by a near-common factor. Keeping the sample mounted does not exclude strain or damage. The Pb manometer data offered against pressure gradients are not shown (D-02), and the two references for the pressure medium appear as unresolved keys.

#### I-4: The resistivity becomes larger more than it becomes "more insulating" (A-01)

ρ(2 K)/ρ(300 K) is 3.74, 3.57, 3.63, 3.66, 3.72 and 3.93 from 0 to 2.08 GPa. Only the last point is above ambient. A near-temperature-independent scale factor can be geometric. The fitted exponent (A-02, Minor) depends on the fit window.

## 4. Minor and cosmetic points

- A-02: exponent 2.2 to 1.5 holds for a 2-100 K window only; 2-150 K gives 1.9 to 1.8 with no trend.
- B-02: the density ratio to Bay et al. is about 30, not "nearly two orders of magnitude".
- B-09: comparison of TD with other materials depends on the corrected mass.
- B-10: "ωcτ < 1" should be the opposite, and Eq. (3) lacks a minus sign.
- B-11: ref. [5] indicates that 15-35° of rotation, not about 45°, could change the amplitude as much [C-003].
- C-04: ξ is 12.1 nm at 0 GPa and 15.4 nm at 2.08 GPa, not the reverse.
- C-05: since Hc2 ∝ m* at fixed Ginzburg-Landau α, a lower Hc2 needs a mass smaller by the factor 0.62, not 0.12 me, which follows from the interchanged coherence lengths. The paper's conclusion that the measured mass does not explain the drop stands.
- C-06: that the Hc2 drop fits more orbital pair breaking is not backed by a model. For nodeless pairing, nonmagnetic scattering raises the Hc2 slope; for line nodes it can lower it, in the calculated d-wave case together with Tc suppression [C-006], not seen here.
- C-07: the surface-superconductivity reading is a hedged, untested hypothesis.
- D-02: Pb manometer widths not shown (Cannot Evaluate).
- D-03: an unchanged band structure does not imply unchanged defect scattering.
- D-05: the proposed scattering mechanism has no calculation or source.
- E-05: crystal quality is asserted without RRR or Hall data.
- Not tied to one verdict: TD is ± 3 K in the text and ± 4 K in Fig. 3(b) (B-07); the field is described as "with the current" and drawn perpendicular to it (C-03); ξ in the Discussion is printed with ħ where ħ² is needed (C-05); the oscillation frequency of about 24 T is half that of earlier YPtBi reports, which is not discussed (B-01).

## 6. References

Refs. [3], [4], [6], [8], [18], [19], [21], [22] and [23] support their use. Ref. [9] supports the direction of the strain effect, not its size for YPtBi at 2 GPa. Ref. [5] supports the angular dependence but states no TD value in its main text and does not support the "close to 45°" estimate. Refs. [16] and [24] could not be read.

## 7. Methods

LK analysis: field window not stated and inconsistent with the data. Frequency: few periods, unexplained error bars. Pressure: one crystal, no release, manometer data not shown. Resistivity fit: window-dependent. Tc and Hc2: clear criterion and raw data, no uncertainties, one extrapolated point. No data or code statement.

## 8. What would settle the open questions

1. Release the pressure and remeasure ρ, F, TD and Hc2 on the same crystal; repeat on a second crystal. (Needed for I-1 and I-3.)
2. A band-structure calculation for YPtBi at 2 GPa with a predicted change in F, spin splitting or mass, and the measurement. (Needed for I-1.)
3. Refit m* with a stated window that holds the oscillations; requote TD and quantum mobility. (I-2.)
4. Correct the ξ values and redo the mass estimate; model disorder effects on Hc2; measure Hc2 with field normal to the surface. (C-04 to C-06.)
5. Show Pb transitions and sample dimensions; plot ρ(P,T)/ρ(0,T).

Items 1 and 2 are the smallest set that would resolve the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: resistivity rises and turns more insulating | established in part |
| A-04: oscillation amplitude suppressed | established |
| B-01: frequency unchanged | established |
| B-05: mass barely changes | established |
| B-08: Dingle temperature rises significantly | established |
| C-01: Tc unchanged | established |
| C-02: transition broadens | established |
| C-03: Hc2 suppressed | established |
| D-04: changes point to weakened band inversion | not established |
| D-06: pressure as a tool for half-Heusler topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resistivity rises and turns more insulating | 2 | Partially Supported | Major | High |
| A-02 | Power-law exponent falls from 2.2 to 1.5 | 2 | Partially Supported | Minor | High |
| A-03 | Larger MR and oscillations at all pressures | 1 | Supported | none | High |
| A-04 | Oscillation amplitude is suppressed | 2 | Supported | none | High |
| A-05 | Damping mainly at low field up to 1.80 GPa | 1 | Supported | none | High |
| B-01 | Frequency near 24 T is unchanged | 2 | Supported | none | Medium |
| B-02 | Density far below the value of Bay et al. | 1 | Partially Supported | Minor | High |
| B-03 | Carrier density changes little | 1 | Supported | none | Medium |
| B-04 | Effective mass of 0.075 and 0.070 me | 2 | Contradicted | Major | High |
| B-05 | Effective mass barely changes | 2 | Supported | none | Medium |
| B-06 | Ambient Dingle temperature of 25 K | 2 | Contradicted | Major | High |
| B-07 | Dingle temperature of 42 K at 2.08 GPa | 2 | Contradicted | Major | High |
| B-08 | Dingle temperature rises significantly | 2 | Supported | none | Medium |
| B-09 | TD compared with other materials | 1 | Unsupported | Minor | Medium |
| B-10 | Condition for seeing oscillations | 1 | Contradicted | Cosmetic | High |
| B-11 | Orientation change would need about 45° | 1 | Contradicted | Minor | Medium |
| C-01 | Tc does not change | 2 | Supported | none | High |
| C-02 | The transition broadens | 1 | Supported | none | High |
| C-03 | Hc2(0) falls from 2.24 to 1.39 T | 2 | Supported | none | Medium |
| C-04 | Coherence lengths | 1 | Contradicted | Minor | High |
| C-05 | Hc2 drop would need a heavier mass of 0.12 me | 2 | Contradicted | Minor | High |
| C-06 | Hc2 drop fits more orbital pair breaking | 2 | Unsupported | Minor | Medium |
| C-07 | Surface superconductivity suppressed by pressure | 2 | Unsupported | Minor | Medium |
| C-08 | Contrast with earlier pressure study | 2 | Supported | none | High |
| D-01 | Damping is intrinsic to pressure | 2 | Unsupported | Major | Medium |
| D-02 | No broadening of the Pb manometer | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | Impurity scattering cannot have changed | 2 | Unsupported | Minor | Medium |
| D-04 | Changes point to weakened band inversion | 3 | Unsupported | Critical | High |
| D-05 | Less inversion would scatter more | 3 | Unsupported | Minor | Medium |
| D-06 | Pressure as a tool for half-Heusler topology | 2 | Partially Supported | Major | Medium |
| E-01 | Framing of YPtBi | 1 | Supported | none | High |
| E-02 | j = 3/2 quasiparticles and high-spin pairing | 1 | Supported | none | Medium |
| E-03 | Density too low for phonon pairing | 1 | Supported | none | High |
| E-04 | The earlier pressure study | 1 | Supported | none | High |
| E-05 | Measurements on high-quality crystals to 2.08 GPa | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. V. Bay, T. Naka, Y. K. Huang, A. de Visser, Superconductivity in noncentrosymmetric YPtBi under pressure, Phys. Rev. B 86, 064515 (2012) | full_text | confirmed |
| C-002 | N. P. Butch, P. Syers, K. Kirshenbaum, A. P. Hope, J. Paglione, Superconductivity in the topological semimetal YPtBi, Phys. Rev. B 84, 220504 (2011) | full_text | confirmed |
| C-003 | H. Kim, J. Lee, H. Hodovanets, K. Wang, J. D. Sau, J. Paglione, Quantum oscillations of the j=3/2 Fermi surface in the topological semimetal YPtBi, Phys. Rev. Research 4, 033169 (2022) | full_text | confirmed |
| C-004 | H. Kim et al., Symmetry-breaking normal state response and surface superconductivity in topological semimetal YPtBi (2024) | full_text | confirmed |
| C-005 | W. Feng, D. Xiao, Y. Zhang, Y. Yao, Half-Heusler topological insulators: a first-principles study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010) | full_text | confirmed |
| C-006 | V. G. Kogan, R. Prozorov, Disorder-dependent slopes of the upper critical field in nodal and nodeless superconductors, arXiv:2306.00259 (2023) | full_text | confirmed |
| C-007 | Z. Xiang et al., Bulk rotational symmetry breaking in Kondo insulator SmB6, Phys. Rev. X 7, 031054 (2017) | full_text | confirmed |
| C-008 | B. Fauqué et al., Magnetothermoelectric properties of Bi2Se3, Phys. Rev. B 87, 035133 (2013) | full_text | confirmed |
| C-009 | J. S. Higgins et al., Quantum oscillations from the reconstructed Fermi surface in electron-doped cuprate superconductors, New J. Phys. 20, 043019 (2018) | full_text | confirmed |
| C-010 | H. Kim et al., Beyond triplet: unconventional superconductivity in a spin-3/2 topological semimetal, Sci. Adv. 4, eaao4513 (2018) | full_text | confirmed |
| C-011 | M. Meinert, Unconventional superconductivity in YPtBi and related topological semimetals, Phys. Rev. Lett. 116, 137001 (2016) | full_text | confirmed |
| C-012 | L. Wang, R. Hu, Y. Anand, S. R. Saha, J. R. Jeffries, J. Paglione, Pressure-induced exciton formation and superconductivity in platinum-based mineral sperrylite, Materials 17, 3476 (2024) | full_text | confirmed |
| C-013 | A. M. Nikitin, Y. Pan, Y. K. Huang, T. Naka, A. de Visser, High-pressure study of the basal-plane anisotropy of the upper critical field of SrxBi2Se3, Phys. Rev. B 94, 144516 (2016) | full_text | confirmed |
| C-014 | E. R. Pfeiffer, J. F. Schooley, Effect of stress on the superconducting transition temperature of SrTiO3, J. Low Temp. Phys. 2, 333 (1970) | metadata | unverified |
| C-015 | L. S. Xie, L. M. Schoop, S. A. Medvedev, C. Felser, R. Cava, Pressure-induced structural phase transition in the half-Heusler compound CaAuBi, Solid State Sci. 30, 6 (2014) | metadata | unverified |
| C-016 | M. S. Torikachvili, S. K. Kim, E. Colombier, S. L. Bud’ko, P. C. Canfield, Solidification and loss of hydrostaticity in liquid media used for pressure measurements, arXiv:1512.00087 (2015) | abstract | confirmed |

## Appendix C: Limits of this review

- The published version (J. Low Temp. Phys.) was not reachable and was not compared.
- Journal versions of the cited works were not opened; arXiv versions were read (see the citations table).
- [C-014] (ref. [16]) and [C-015] (ref. [24]) were not read; the statements resting on them (pressure suppression in SrTiO3; structural transitions only at higher pressure) are unverified. Refs. [2], [7], [10]-[15], [17] beyond the abstract-level passages and [20] were not used for any verdict.
- Raw data and temperature-dependent oscillation traces are not available. The re-analysis uses curves extracted from the figures, assumes that the published 2 K ΔR is what entered the FFT, and infers the window and absence of taper from the match to Fig. 2(b); temperature-dependent background or Dingle effects cannot be checked.
- The lattice-constant change at 2 GPa uses an assumed bulk modulus.
