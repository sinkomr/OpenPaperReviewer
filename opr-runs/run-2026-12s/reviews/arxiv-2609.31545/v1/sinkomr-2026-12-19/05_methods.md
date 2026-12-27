# Phase 5: Methods deep-dive

## Topic 1: Strain generation and calibration

**What the paper does.** Strain 0–0.25% from bending over molds (p. 2; Fig. 1; SM S2). Two procedures: films deposited flat and bent afterwards (AFM, SEM, MOKE) and films deposited on pre-bent molds and flattened (SQUID) (SM Table S1). ε = t/(2R+T) and σ = Eε/(1−ν²) with E = 234 GPa, ν = 0.33 or 0.3 (SM S2, S8). Full strain transfer to the film is assumed.

**What standard practice requires.** Radius, substrate thickness and strain stated per sample; an independent strain check or a justified transfer assumption; a record of the residual stress of the unstrained film. Gueye et al. fit a residual stress of about 90 MPa for a Co2FeAl film on Kapton and give radii and stress per state [C-001].

**Assessment.** Gap. Strain is nominal, radii are not tabulated, the two procedures are not kept apart in the main text, and the unstrained film already has a uniaxial easy axis (Fig. 3a) whose origin is not discussed.

**Claims affected.** A-03, B-01, B-06, C-01, D-03.

**What would close it.** A table of R, strain and stress per sample, residual-stress measurement on the unstrained film and one independent strain measurement.

## Topic 2: Sample preparation, structure and composition

**What the paper does.** DC sputtering from an Al-rich Co–Fe–Al target (composition not stated), 25 nm film between 15 nm Ta and 5 nm Cu, rates 0.10, 0.11, 0.13 Å/s by quartz microbalance, substrate rotating at 20 rpm (SM S1). SEM and AFM (SM Fig. S4); EDXS giving Al 52.9, Co 28.8, Fe 18.3 at.% (SM Fig. S5). "Amorphous" is stated without data.

**What standard practice requires.** Thickness calibrated independently (X-ray reflectivity or profilometry), structure by diffraction or TEM, and composition by a method suited to thin buried layers (RBS, XPS depth profile or calibrated EDXS) with an uncertainty.

**Assessment.** Gap. EDXS of a 25 nm film under 5 nm Cu on 15 nm Ta has an uncertainty not given; Co:Fe is not the model's. Thickness rests on the microbalance rate. No structural measurement. Roughness (3.4–3.7 nm RMS) is comparable to a tenth of the thickness.

**Claims affected.** A-01, A-02, C-01, F-01.

**What would close it.** XRR thickness, GIXRD or TEM, and a composition with uncertainty and with Co:Fe.

## Topic 3: Magnetometry and the extraction of Ms and Ku

**What the paper does.** SQUID-VSM on films deposited on molds then flattened; "we have first subtracted the substrate contribution"; Ku = ½ µ0 Ms Hs (SM S7–S8); only in-plane (easy) and out-of-plane loops shown (SM Fig. S8, ±20 mT).

**What standard practice requires.** Moment in emu or A m², measured area and thickness, the diamagnetic background of PI and the Ta/Cu layers and how it was removed, several samples, and Hs read from loops that reach saturation.

**Assessment.** Gap, with a consistency failure. Ms values (Fig. 4a) have no error bars; the out-of-plane loops saturate at ≈ 13, 8, 15 on a field axis labelled mT while µ0Ms is 1.0–1.5 T (a factor of 100, so the axis is probably mislabelled); the plotted Ku implies Hs of 1.2–1.7 T; Ku is 1.1–1.3 times µ0Ms²/2 at every strain, so it is a shape-dominated out-of-plane quantity (D-02).

**Claims affected.** C-01, C-02, D-02, D-03, F-02, F-03.

**What would close it.** Raw moments, area and thickness; full-field loops in all three directions; one table of Ms, Hs and Ku with uncertainties.

## Topic 4: MOKE loops and domain imaging

**What the paper does.** Longitudinal MOKE loops and microscopy with the field parallel and perpendicular to the strain axis (Figs. 2, 3; SM Figs. S6, S7); angular Hc at ±0.12% (Fig. 3b); domain images "from the same sample location".

**What standard practice requires.** Loops with the same normalisation, an angular scan with uncertainty, several samples.

**Assessment.** Sound for what it is used for: the easy-axis switching is seen in loops, Mr/Ms and domain images (B-01, B-04, B-05). Gaps: no error bars, the hard-axis loops are not saturated at 30 mT so their normalisation affects Mr/Ms (B-03), the angular plot is noisy, and "squareness increases" does not match Fig. 3a (B-02).

**Claims affected.** B-01 to B-05.

**What would close it.** Loops to saturation, error bars from repeated loops, and wording of B-02 and B-03 relative to zero strain.

## Topic 5: Magnetostriction analysis

**What the paper does.** E_ME = (3/2) λ σ sin²θ; λ from the Ku-against-σ plot (Fig. 4c; SM S8).

**What standard practice requires.** λ from the change of anisotropy against stress, with stated units and E, ν; for comparison, FMR or optical methods with a residual stress term [C-001]; the size of the effect checked against the energy needed to rotate the axis.

**Assessment.** Gap with an arithmetic inconsistency. The stress axis in Fig. 4c is about 83 times the stated formula (D-03); Ku is not an in-plane constant (D-02); the slope has the opposite sign to a positive λ. The sign of λ is nonetheless fixed by the easy-axis behaviour (D-01). The easy-axis reversal at −0.03% needs a coefficient about 9–18 times the quoted one.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Recomputed stress with units, in-plane hard-axis Ku for each strain, and the fit with uncertainty.

## Topic 6: First-principles calculations

**What the paper does.** VASP, PBE with Dudarev U (3.5 eV Co, 4.5 eV Fe), 520 eV cutoff, 11×11×11 mesh for relaxations, "denser" mesh otherwise; ordered Co2FeAl and a nominal Al2CoFe cell (a = 5.69 Å); strains −5% to +5% (Table I); phonons at 0% (SM Fig. S3); PDOS at ±3% (SM Fig. S9); Landau model (Eqs. 1–7).

**What standard practice requires.** The model composition matched to the sample, the strain type matched to the experiment, energy comparison of magnetic states, convergence and sensitivity to U shown, and calculations in the experimental strain range.

**Assessment.** Gap. Strain type is "uniaxial" in the text and "epitaxial" in Table I and SM Fig. S9. No calculation is made below 1%. U-robustness is asserted. The Table I and Fig. 5b totals differ by up to 0.8 µB. Parts that are sound: stoichiometric Co2FeAl reproduces the integer 5 µB (Fig. 5a), the Landau algebra is consistent, and the paper states plainly that the models are not the amorphous structure and that the Landau model is not a fit.

**Claims affected.** E-01 to E-10, F-01.

**What would close it.** Energies of magnetic states at each strain, the film's Co:Fe ratio, uniaxial strain between 0 and 1%, U scan, and the PDOS made numerical.

## Topic 7: Replication, uncertainty and consistency between techniques

**What the paper does.** No uncertainties on Ms, Ku, λ, Mr/Ms or Hc; no number of films stated; MOKE and SQUID are done on different films made by different strain procedures.

**What standard practice requires.** Several films per state, uncertainties carried to λ and Ku, and cross-checks between techniques (the same film with SQUID and MOKE).

**Assessment.** Gap. The key claim (Ms trend) rests on seven points from separate films without replicates. The easy-axis results are the strongest data because three kinds of MOKE data agree.

**Claims affected.** C-01, C-02, F-02, F-03; B-01 (strengthened by agreement).

**What would close it.** Replicates with error bars and one film followed through strain.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code statement. The SM is not in the PDF; it is in the arXiv source files (flagged "ignore" in the build) and contains figures but no raw data.

**What standard practice requires.** Raw loops and moments, strain table, DFT inputs and outputs in a repository.

**Assessment.** Gap. Without raw data, Ms, Hs, Ku and σ cannot be recomputed except from plots.

**Claims affected.** C-01, D-02, D-03, E-10.

**What would close it.** Deposit the loops, the moment and geometry, and the VASP inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 5, 6; D-02, E-10 |
| P-3 | Uncertainty on quantities | departs | Topics 3, 7; C-01, D-02 |
| P-4 | Uncertainty carried through | departs | Topic 5; D-03 |
| P-5 | Calibration described | departs | Topics 1, 2, 3; A-03, C-01 |
| P-6 | Control comparison | departs | C-02, F-02 |
| P-7 | Randomisation, blinding | not enough detail to tell | Topic 7; B-01 |
| P-8 | Alternatives tested | departs | C-01, C-02 |
| P-9 | Processing steps described | departs | Topic 3; D-02 |
| P-10 | Raw data available | departs | Topics 3, 8; D-02 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 3 |
| P-12 | Evidence matches claim size | departs | C-02, E-06, F-02, F-03 |
| P-13 | Independent lines of evidence | departs | C-02, E-07, F-01 |
| P-14 | Conclusions match results | departs | E-09, F-03 |
| P-15 | Values beyond limits | departs | C-01 (2.7 µB per TM atom), E-04 |
| P-16 | Same values everywhere | departs | E-02, F-01 (Co:Fe, strain type, totals) |
| P-17 | Numbers recomputable | departs | D-02, D-03 |
| P-18 | Figures show what text says | departs | B-02, B-03, E-08 |
| P-19 | Separate data in separate panels | complies | B-01, B-05 (the 0% loops are shared by design and stated as the same state) |
| P-20 | Number of independent samples | departs | C-01, A-04 |
| P-21 | Effect sizes with uncertainty | departs | C-01 |
| P-22 | Analysis choices disclosed | not enough detail to tell | B-04 |
| P-23 | Scatter fits measurement | not enough detail to tell | B-01, B-04 (few points, noisy polar plot) |
| P-24 | Strain determined; same film or separate | departs | Topic 1; A-03, B-06, C-01 |
| P-25 | Ms from measured volume and subtraction | departs | Topic 3; C-01 |
| P-26 | Hs reproduces Ku | departs | D-02, D-03 |
| P-27 | λ from slope with stated stress; sign and order | departs | D-01, D-03 |
| P-28 | DFT strain type, range, energies | departs | E-02 to E-06 |
| P-29 | Model matches film; robust to U | departs | E-04, E-06, E-10, F-01 |

## Effect on verdicts

No verdict changed.
