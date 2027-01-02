# Phase 5: methods deep-dive

## Topic 1: thermodynamic characterization

**What the paper does.** Cp at 0 T and high field, chi at 0.5 and 9 T (Fig. 3a).

**What standard practice requires.** Sample mass and molar basis stated; magnetic entropy and effective moment checked against S = 7/2 [C-002], [C-003].

**Assessment.** Gap. The temperature dependence and TN are sound. The magnetic heat capacity and the susceptibility are low by a factor of about 3 to 4 (B-03, B-05); the heat capacity above TN agrees roughly with [C-002]. No field direction is given for either.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Masses, field direction, Curie-Weiss fit, entropy integral, corrected scales.

## Topic 2: transport

**What the paper does.** One in-plane zero-field resistivity curve (Fig. 3b).

**What standard practice requires.** Dimensions, contacts, and which crystal, since residual resistivity varies between samples [C-002].

**Assessment.** Gap. Values are about a tenth of two other reports [C-006], [C-001]; no Hall measurement fixes the carrier density of the ARPES sample.

**Claims affected.** B-09.

**What would close it.** Geometry and a Hall measurement on the ARPES batch.

## Topic 3: ARPES

**What the paper does.** (001) maps and cuts at 60 to 76 eV (Figs. 5, 6); side-face data at 84 and 98 eV with linear and circular polarization (Figs. S3 to S5).

**What standard practice requires.** Fitted dispersions, kz assignment, geometry diagram, selection rules [C-009].

**Assessment.** Sound for the qualitative result: hole bands at Gamma are visible in raw data, and the measured Fermi ring is consistent across figures. Gap: no fits, no inner potential, side-face axis labels swapped (C-10), parity read the wrong way for the stated geometry (C-12), dichroism not quantified.

**Claims affected.** C-05, C-07, C-08, C-10 to C-14.

**What would close it.** MDC fits, a kz map, a geometry sketch, normalized dichroism maps.

## Topic 4: electronic structure and topology

**What the paper does.** PBE+U (U - J = 4.25 eV), Wannier models with and without f states, Wannier charge centres, surface Green's function.

**What standard practice requires.** Invariant matched to the magnetic symmetry [C-008]; functional test for a meV-scale gap [C-001], [C-007].

**Assessment.** Gap. Phonons and bulk band structures are clearly presented and the two Eu treatments agree near E_F. But the model behind Figs. 8 to 10 is unstated, the gap is 13 meV with no convergence or functional test, and Fig. 7 labels are swapped.

**Claims affected.** D-04, D-05, D-06, E-01, E-02, E-05.

**What would close it.** HSE or GW gap and invariant; symmetry-appropriate index; surface calculation for the ordered state.

## Topic 5: anomalous Hall calculation

**What the paper does.** Adds a spin-dependent on-site term and integrates the Berry curvature (Eq. 2, Fig. 10).

**What standard practice requires.** The splitting stated and tied to magnetization; zero-field null; k-mesh convergence.

**Assessment.** Gap. None of the three is given, and the 0 T curve is non-zero away from E_F.

**Claims affected.** F-03, F-04, F-06.

**What would close it.** As listed above.

## Topic 6: consistency, provenance and availability

**What the paper does.** No data or code statement; Ref. 52 is a URL placeholder.

**What standard practice requires.** Data availability and one set of values throughout.

**Assessment.** Gap. Disagreements: 8 T and 9 T; Eu 5s and 5p; Fig. 7 labels; Table I activities; XRD instrument; Eu 4f position. The heat capacity and susceptibility panels look the same as those in the 2019 preprint [C-006]; the paper does not say whether they are the same data.

**Claims affected.** A-01, A-06, B-04, C-01, D-02, D-05.

**What would close it.** Corrections, a data statement, and a note on which data appeared before.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Enough detail to repeat | departs | Topics 4, 5 |
| P-3 | Same values everywhere | departs | B-04, C-01, D-05 |
| P-4 | Numbers recompute | departs | B-05, C-10 |
| P-5 | Figures show what text says | departs | D-02, D-05, C-13 |
| P-6 | Separate data separate | complies | Fig. 3a reuse is across papers, Topic 6 |
| P-7 | Null control | departs | F-03 |
| P-8 | Alternatives tested | departs | D-06, E-02, F-06 |
| P-9 | Evidence proportionate | departs | E-02 |
| P-10 | Values within limits | departs | B-03, B-05, D-03 |
| P-11 | Processing described | not enough detail to tell | Topic 3 |
| P-12 | Samples and choices stated | departs | B-09 |
| P-13 | Scatter fits measurement | not enough detail to tell | symbols too dense to judge, Fig. 3 |
| P-14 | Uncertainties and calibration | departs | A-01, D-07 |
| P-15 | Fitted dispersions and kz | departs | C-05, C-07, C-08 |
| P-16 | Polarization selection rules | departs | C-12, C-14 |
| P-17 | Invariant suits magnetic state | departs | E-01, E-05 |
| P-18 | Beyond-GGA check | departs | D-06, E-02 |
| P-19 | Moment and entropy checks | departs | B-03, B-05 |
| P-20 | AHC input and null | departs | F-03, F-04 |

## Effect on verdicts

No verdict changed.
