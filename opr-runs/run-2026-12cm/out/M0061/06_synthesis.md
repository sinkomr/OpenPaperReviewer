# Review of "Spatially Resolved Electroluminescence of Localized Excitonic States in a MoSe2/WSe2 Moiré Heterostructure"

| | |
|---|---|
| Paper | arXiv:2612.36637v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM-induced electroluminescence (STM-EL) from a twisted MoSe2/WSe2 bilayer on hBN/Au(111): no emission in a flat area, narrow peaks in distorted "nanobubble" areas, scanning tunnelling spectroscopy, and a tight-binding model that attributes the contrast to the valley momentum mismatch. The narrow STM-EL peaks, their bias dependence, the position-dependent energies and the shift of the valence onset are shown. The general contrast between flat and distorted regions is not: the null rests on one flat area, areas with ordered moiré lattices elsewhere in the paper emit strongly, and one clear protrusion in the photon map is dark. The model's agreement with the contrast is partly built in, because its near-field width was chosen so that the flat area stays below the noise, and the flat-region exciton energy is an input rather than a measurement. No finding is Critical.

**In plain language.** The authors shine no light on the sample; they inject current from a very sharp tip and record the light that comes out. They see light from some bumpy spots and none from one smooth spot. That is a real observation on one device, but it does not yet show that bumps are what switch the light on. The computer model shows one way it could happen, using a setting adjusted to match the data.

## 2. What the paper establishes

- Narrow STM-EL peaks, about 8 meV wide at the Fig. 1 positions, with no visible intralayer emission (B-04, B-05).
- Emission with energy and intensity varying between positions in distorted areas, and a line that moves from about 1.31 to 1.29 eV along one scan (B-07, B-11).
- Onset at −1.5 V and no emission up to +2.5 V, consistent with the proposed hole-injection picture for interlayer excitons (B-13, B-14, E-03).
- A valence onset about 0.4 V deeper in the non-flat area with little change on the conduction side (C-01, C-02, C-04).
- At least one well-ordered moiré area with no detectable emission at 1 nA, so order alone does not guarantee emission (E-01).
- The Γ-state caveat on STS gaps is sound and matches published work (D-07, E-04; C-004, C-006).
- In the one photon map shown, detected photons concentrate on raised structures and flat areas are near the floor (B-08).
- STM-EL resolves changes over a few nanometres (F-03).
- Done well: matched bias and current for the flat and bubble spectra, log-scale dI/dV with line maps, fitted parameters stated in Methods, and several limits stated openly (mechanisms not separable, redshift origin unidentified, two-line assignment tentative).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The flat-versus-bubble contrast is shown more narrowly than stated (B-06, F-02)

The null comes from three points in one area (Fig. 2c, e). Fig. 1e shows strong emission from the area of Fig. 1c, which has a regular modulation of about 8 nm (the paper says this image does not by itself establish the moiré periodicity), and Fig. 4d shows emission from the area of Fig. 4a, an ordered lattice with a smaller height range (94 pm) than the "flat" area of Fig. 3a (121 pm). The paper does not say whether these are on nanobubbles; if they are, that would answer part of this point. In Fig. 2a, b bright regions lie on large raised structures, but the compact protrusion at top centre gives no signal above the colour floor. No plasmon or tip check accompanies the null. What would resolve it: the position of every spectrum on a large-area topograph, several flat and bubble areas with one verified tip, and counts against height.

![STM topograph and photon map of the same area](figures/fig2ab.png)

*Compare the compact protrusion at top centre of a with the same place in b. From Fig. 2a, b of Tran et al., arXiv:2612.36637v1; cropped and enlarged.*

#### I-2: The model does not test the proposed mechanism (D-03, D-04)

The momentum mismatch ΔK = 4π/(3L) is standard. How much it suppresses coupling depends on the near-field width. For an assumed Gaussian field exp(−r²/w²) and L = 4.3 nm, relative intensity exp(−ΔK²w²/2) is 0.62, 0.15, 0.014 and 7×10^-5 for w = 1, 2, 3 and 4.5 nm (calculation of this review). A width of several nanometres is plausible for a tip cavity, but Methods state that w = 4.5 nm was chosen to fit Fig. 2f while keeping flat-area emission below the noise of Fig. 2e, so the sub-noise flat intensity is not a prediction. The distortion field is also imposed, and the calculated spectra are in missing material. What would resolve it: an independent w, sensitivity plots, and an experiment that separates momentum relaxation from reduced quenching by Au.

#### I-3: The flat-region exciton energy is not fixed by any measurement (D-09)

The calculation moves the K-valley states little when the layers are separated, but the absolute gap at K is set from "the emission energy plus" the calculated binding energy. No emission was measured in the flat area, and the value used is not stated. The measured flat-region STS gap (1.31 eV) leaves two cases that the paper does not discuss. If the K gap is below it, the exciton lies below about 1.21 eV, at the edge of the plotted range. If the K gap is the bubble value (about 1.36 eV or more), the Γ state lies above K there, and holes could relax into a momentum-indirect, dark state. State the input and the calculated Γ and K positions, or measure with sensitivity below 1.2 eV.

## 4. Minor and cosmetic points

- A-02, D-01: the Fig. 2c scale bar gives a moiré period of 4.8 ± 0.2 nm, not 4.3 nm. A-05: Fig. 1c shows about 8.3 nm, unexplained.
- C-07 (Contradicted): text VBM −1.54 V and gap 1.7 eV; Fig. 4b draws −1.46 V, gap 1.63 eV. C-08: the binding energy is then about 0.37 eV, not 0.44 eV.
- B-10: the peaks are at 1.335 and 1.362 eV, not spread "between 1.32 and 1.42 eV"; widths about 4 to 8 meV.
- B-02: the two sharp PL spikes are barely above noise. B-03: main STM-EL lines lie at or below the low edge of the PL band.
- C-03: the flat-region gap of 1.31 eV compares with 2.01 to 2.28 eV for R-type and 1.65 to 1.81 eV for H-type MoSe2/WSe2 on graphene/hBN (Nieken et al., C-002, read as arXiv:2201.02166v2). Type-II ordering agrees; screening by Au is not quantified, and how R-type stacking was determined is not shown.
- D-02: the momentum-suppression statement holds for a near field several nanometres wide; the width is a fitted value.
- C-05, C-06: strain argument and carrier density lack numbers. C-10: calculated binding energy 0.1 eV is below the 0.2 eV experimental bound the paper quotes.
- D-06: the spin-flip assignment is not shown; one spectrum has only the upper line.
- B-09, B-12, B-15, D-05, D-08: evidence is in supplementary material that was not supplied; cross-references print as "??".

## 6. References

References 44, 38, 23, 39, 43, 28 and 37 support their use; 42, 2, 29 and 34 support it in part, with 42 bearing on C-03. All were read as arXiv versions. Refs. 40 and 41 were not opened. Records of the other references with identifiers match; refs. 1 and 4 carry published corrections that no claim depends on; refs. 14, 24, 47 and 48 were not checked.

## 7. Methods

Sound: matched conditions for the key spectra, log-scale STS with line maps, disclosure of model fits. Gaps: number of areas and tip verification; scale calibration and a criterion for "flat"; band-edge procedure; spectral processing and dark level; separation of fitted and predicted quantities; data only on request, no code, no supplement.

## 8. What would settle the open questions

1. (Smallest set for I-1) STM-EL yield on many flat and bubble areas with one tip checked on Au before and after, each located on a large topograph.
2. (For I-2) Independent near-field width; calculated intensity against width, distortion and spacing; dependence on hBN thickness.
3. State the flat-region exciton input and extend detection below 1.2 eV.
4. Stacking determination and band-edge procedure; reconcile Fig. 4b with the text.
5. Calibrated moiré periods for Figs. 1c and 2c.
6. Magnetic-field or polarisation test of the two-line assignment; supply the supplement and raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: flat regions exhibit no detectable emission | established in part |
| B-07: nanobubbles show varying excitonic emission features | established |
| D-04: distortions can enhance emission by relaxing momentum constraints | established in part |
| F-02: local distortions are important in governing emission | established in part |
| F-03: STM-EL as a nanoscale probe | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample build | 1 | Supported | none | High |
| A-02 | Moiré period of the flat region | 1 | Partially Supported | Minor | Medium |
| A-03 | Disorder of the non-flat region | 1 | Supported | none | Medium |
| A-04 | Nanobubbles and their origin | 1 | Supported | none | Medium |
| A-05 | Modulation in Fig. 1c | 1 | Supported | none | High |
| B-01 | Far-field interlayer PL | 1 | Supported | none | High |
| B-02 | Sharp PL lines | 1 | Partially Supported | Minor | Medium |
| B-03 | STM-EL peaks near the PL band | 1 | Partially Supported | Minor | Medium |
| B-04 | No intralayer emission | 1 | Supported | none | High |
| B-05 | Linewidth of about 8 meV | 1 | Supported | none | High |
| B-06 | No emission from flat regions | 2 | Partially Supported | Major | Medium |
| B-07 | Emission at nanobubbles | 2 | Supported | none | Medium |
| B-08 | Photon map contrast | 2 | Supported | none | Medium |
| B-09 | No emission at high bias in flat area | 2 | Cannot Evaluate | Minor | High |
| B-10 | Energy range and width in the bubble | 1 | Partially Supported | Minor | High |
| B-11 | Redshifting line along a scan | 2 | Supported | none | High |
| B-12 | Continuous shift rather than fixed emitters | 2 | Cannot Evaluate | Minor | High |
| B-13 | No emission at positive bias | 1 | Supported | none | High |
| B-14 | Negative-bias onset | 1 | Supported | none | High |
| B-15 | Other nanobubbles | 1 | Cannot Evaluate | Minor | High |
| C-01 | Valence onset shift | 2 | Supported | none | Medium |
| C-02 | Apparent gaps | 1 | Supported | none | Medium |
| C-03 | Agreement with R-type band alignment | 2 | Partially Supported | Minor | Medium |
| C-04 | Occupied states affected more | 1 | Supported | none | Medium |
| C-05 | Strain alone cannot explain the redshift | 2 | Partially Supported | Minor | Medium |
| C-06 | n-type, very low carrier density | 1 | Partially Supported | Minor | Medium |
| C-07 | Band edges at the Fig. 4 position | 1 | Contradicted | Minor | High |
| C-08 | Apparent binding energy | 2 | Partially Supported | Minor | High |
| C-09 | Consistency with the experimental lower bound | 1 | Supported | none | High |
| C-10 | Calculated binding energy of 0.1 eV | 2 | Partially Supported | Minor | Medium |
| D-01 | Model twist angle | 1 | Partially Supported | Minor | Medium |
| D-02 | Momentum suppression in the flat region | 2 | Partially Supported | Minor | High |
| D-03 | Calculated flat-region intensity below noise | 2 | Partially Supported | Major | High |
| D-04 | Distortions enhance emission by relaxing momentum constraints | 2 | Partially Supported | Major | Medium |
| D-05 | Relative line intensities | 1 | Cannot Evaluate | Minor | High |
| D-06 | Spin-singlet and spin-flip assignment | 2 | Unsupported | Minor | Medium |
| D-07 | Small K-state weight at the tip | 1 | Supported | none | Medium |
| D-08 | Model reproduces the onset shift | 2 | Cannot Evaluate | Minor | High |
| D-09 | Flat-region exciton energy close to the bubble value | 2 | Partially Supported | Major | Medium |
| E-01 | Order alone is not sufficient | 2 | Supported | none | Medium |
| E-02 | Several mechanisms may act | 1 | Supported | none | High |
| E-03 | Interlayer exciton assignment | 2 | Supported | none | Medium |
| E-04 | STS gap overestimates the K gap | 1 | Supported | none | Medium |
| F-01 | Unexplored application | 1 | Supported | none | Medium |
| F-02 | Importance of local distortions | 2 | Partially Supported | Major | Medium |
| F-03 | STM-EL as a nanoscale probe | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. R. Wilson et al. (doi:10.1126/sciadv.1601832) | full_text | confirmed |
| C-002 | R. Nieken et al. (doi:10.1063/5.0084358) | full_text | confirmed |
| C-003 | H. Yu et al. (doi:10.1088/2053-1583/aac065) | full_text | confirmed |
| C-004 | L. E. P. López et al. (doi:10.1038/s41563-023-01494-4) | full_text | confirmed |
| C-005 | M. M. Ugeda et al. (doi:10.1038/nmat4061) | full_text | confirmed |
| C-006 | C. Zhang et al. (doi:10.1021/acs.nanolett.5b01968) | full_text | confirmed |
| C-007 | K. L. Seyler et al. (doi:10.1038/s41586-019-0957-1) | full_text | confirmed |
| C-008 | P. Rivera et al. (doi:10.1038/ncomms7242) | full_text | confirmed |
| C-009 | J. Binder et al. (doi:10.1038/s41467-019-10323-9) | full_text | corrected |
| C-010 | S. Shabani et al. (doi:10.1021/acs.nanolett.2c02265) | full_text | confirmed |
| C-011 | E. Lorchat et al. (doi:10.1038/s41565-020-0644-2) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material was supplied or found; claims resting on it were not judged, and the model could not be checked.
- Numbers from figures were read from the embedded images; the period estimates do not correct for drift, and scanner calibration is unknown.
- All sources were read as arXiv versions, not the published ones, including C-002, on which the C-03 point rests.
- Refs. 14, 24, 47, 48 were not checked. The novelty statement F-01 was checked by one web search only.
- Raw data and code were not available.
