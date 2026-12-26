# Phase 5: Methods deep-dive

## Topic 1: Oxygen content

**What the paper does.** Calls the compound O7−δ; Table 1 lists full O sites; cites iDPC images that are not supplied (p.6); DFT uses O7.

**What standard practice requires.** A bulk oxygen measurement when conclusions depend on valence. This is unverified judgement (P-13).

**Assessment.** Gap. Ni = +3 − δ, so δ sets the hole count the interpretation rests on.

**Claims affected.** A-06, C-02, C-04, D-03, D-04, E-06, F-01, F-02.

**What would close it.** Titration, TGA or neutron diffraction on the as-grown batch and on S1–S5.

## Topic 2: Diffraction and composition

**What the paper does.** SXRD at 193 K on a 2 µm thick plate (175 reflections, 79 restraints, 20 parameters); PXRD Rietveld; EDS (pp.5, 9, 21).

**What standard practice requires.** Report restraints, constraints and agreement factors (unverified judgement, P-14).

**Assessment.** The space-group result is sound: low R1, PXRD peak merging and SAED agree. Gaps: occupancies sum to exactly La2Sr without a stated constraint; EDS gives La:Sr = 1.63; no Rietveld factors; PHOTON-II against PHOTON-III.

**Claims affected.** A-04, A-05, B-01, B-07.

**What would close it.** The CIF with restraints, a free-composition refinement, EDS statistics.

## Topic 3: Electron microscopy

**What the paper does.** HAADF, SAED, atomic EDS (Fig. 2).

**What standard practice requires.** Oxygen-sensitive imaging for statements about octahedra (unverified judgement).

**Assessment.** Cation stacking and site preference are shown well. HAADF cannot show octahedral shape.

**Claims affected.** B-03, B-04, B-06.

**What would close it.** iDPC or ABF of La2SrNi2O7.

## Topic 4: Transport and the null result

**What the paper does.** Pellets and one as-grown crystal series in a DAC with KBr to 51.9 GPa; resistance only (Fig. 3).

**What standard practice requires.** Magnetisation or repeat runs help bound a null; Xu et al. measured both under pressure [C-003].

**Assessment.** The pressure series is broad (nine pressures, down to about 2 K) and the curves are smooth. Gaps: number of crystals and runs not stated, solid pressure medium, no magnetisation under pressure, structure under pressure not measured, oxygen-treated pellets not pressurised.

**Claims affected.** C-01, C-03, D-01, D-05.

**What would close it.** A second crystal in a gas medium, with susceptibility under pressure and XRD at pressure.

## Topic 5: Magnetisation

**What the paper does.** χ(T) at 5 kOe with a Curie-Weiss fit (Fig. 3b).

**What standard practice requires.** Fit parameters with uncertainties and the sample identified.

**Assessment.** The fit follows the data. χ0, θ, range and sample are not given; the caption names a curve that is absent.

**Claims affected.** C-05, C-06, C-07.

**What would close it.** A parameter table and corrected figure.

## Topic 6: DFT

**What the paper does.** PBE+U (3.5 eV), virtual crystal, Wannier90 (p.10).

**What standard practice requires.** A same-setup reference compound and a stated magnetic state and high-pressure structure (unverified judgement, P-16).

**Assessment.** The band filling and large γ sheet are what charge counting predicts and agree with published La3Ni2O7 numbers [C-004, C-005]. Gaps: no undoped reference, no pairing or susceptibility calculation, 25 GPa structure defined only by "4% strain", disorder averaged out.

**Claims affected.** E-01 to E-09, F-01, F-02.

**What would close it.** Same-setup La3Ni2O7, χ0(q), a pairing calculation, a finite-δ case.

## Topic 7: Availability

**What the paper does.** Gives a CSD number; no data statement.

**What standard practice requires.** Data deposited with an identifier (card C-AVAILABILITY).

**Assessment.** Gap: Extended Data and Supplementary Materials are missing from the preprint.

**Claims affected.** A-06, C-04, D-02, E-09.

**What would close it.** Upload the missing items.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 2, 5, 6 |
| P-3 | Uncertainties on headline values | departs | A-04, C-06; Table 1 complies |
| P-4 | Calibration described | complies (ruby); EDS not stated | Topics 2, 4 |
| P-5 | Comparison case | departs | Fig. 1c complies; E-05 |
| P-6 | Alternatives tested | departs | F-01 |
| P-7 | Evidence proportional | departs | F-02, F-03 |
| P-8 | Conclusions traceable | departs | E-05, F-03 |
| P-9 | Consistency of values and names | departs | A-03, A-04, F-05, Topic 2 |
| P-10 | Numbers recompute | departs | A-04, B-02; c and μeff agree |
| P-11 | Figures match text | departs | C-07, B-03, E-04 |
| P-12 | Number of samples and runs | departs | Topic 4 |
| P-13 | Oxygen content measured | departs | Topic 1 |
| P-14 | Independent composition | departs | B-07 |
| P-15 | Null result bounded | not enough detail to tell | D-01 |
| P-16 | DFT reference and state | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
