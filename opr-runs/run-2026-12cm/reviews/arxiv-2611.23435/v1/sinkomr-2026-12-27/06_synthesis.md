# Review of "Efficient interlayer interactions in non-planar molecule/transition-metal dichalcogenide two-dimensional heterostructure"

| | |
|---|---|
| Paper | arXiv:2611.23435v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper stacks exfoliated flakes of the spin-crossover molecule [Fe(tBu2qsal)2] (FTBQS) on monolayer transition-metal dichalcogenides, with and without hBN spacers, and reports long-range energy transfer (PL quenching) and short-range charge transfer (gate-dependent doping). The two basic effects are visible: PL is strongly quenched through hBN, and the gate voltage of charge neutrality shifts where the molecule touches WSe2 and not where hBN intervenes. No headline claim fails outright. The main reservations are that the type-II band alignment drawn to explain the doping is not established, that the transfer is inferred from intensity ratios and its distance scale differs between the paper's own devices, and that the spin state is not monitored in the temperature series. The plotted 4 K quenching value also disagrees with the spectra beside it.

**In plain language.** The authors put a thin layer of iron-containing molecules next to an atom-thick semiconductor and see that the semiconductor glows less and gains a little electric charge. Those observations look real for the samples shown. The explanation of why the charge moves is not yet shown, and several numbers rest on one sample each or do not match the figures.

## 2. What the paper establishes

- FTBQS flakes can be exfoliated and stacked with 2D materials (A-01).
- MoS2 emission is strongly quenched through a thin hBN spacer, with no change of peak position without spacer (B-01, B-02, B-04).
- In one stepped-spacer device the quenching fades with hBN height and is well described by a z^-4 form (C-02; a refit here gives an exponent near 3.7), which is what cited theory and experiment give for a thin two-dimensional acceptor (C-03).
- In the gated WSe2 device the neutrality line moves about 0.8 V where FTBQS touches WSe2, while both hBN regions match bare WSe2 (F-01, F-06). This paired-region design is the strongest piece of evidence in the paper.
- In the MoS2 device the contact region turns neutral at a lower gate voltage than all three other regions (F-03), and the two spacer regions agree with each other (F-05).
- Smooth temperature dependence of the heterostructure linewidth and a few-meV blueshift (E-04, E-06); reflection contrast is larger at the sulfide than the selenide emission energies (D-01).
- A floor of about 70 fs on the transfer time follows from the linewidth, although it is very loose (C-06).
- Overall, the molecular layer couples effectively to the TMD (G-01).

## 3. Main problems

No finding is Critical.

### 3.2 Major

#### I-1: The type-II band alignment offered for the charge transfer is not established (F-09, F-10)

Fig. 6e shows electrons passing from the FTBQS LUMO side into MoS2 and holes from the HOMO into WSe2. In a neutral molecule the LUMO is empty and the HOMO full, so neither step happens in the drawing as given: ground-state transfer needs occupied donor states above, or empty acceptor states below, the Fermi level of the partner. The figure has no energy scale. Reference 50 computes TMD and metal band edges and says nothing about FTBQS; reference 49 could be read only as an abstract, which reports hardly any charge transfer to hBN and does not mention TMDs. Opposite doping signs on one device each do not exclude interface states, trapped charge or fabrication differences. What stands is narrower: contact with FTBQS dopes the two TMDs in opposite directions (F-01, F-03), which points to different alignment if the doping is intrinsic. Photoemission or an interface calculation giving level positions on each TMD would resolve it.

#### I-2: The FRET assignment and its long range rest on intensity ratios and one stepped device (B-03, B-07)

No lifetime or excitation spectrum is measured. The stepped device keeps about 0.015 of the reference PL at 5.5 nm (Fig. 3b), while the device of Fig. 2b keeps about 0.16 at about 3 nm, more than ten times as much at a shorter distance. A z^-4 law scaled to the Fig. 2b value would give under 1 % quenching at 20 nm, against about 70 % in the stepped device. The two devices may differ in MoS2 lifetime or FTBQS thickness, but then "efficient above 20 nm" is a statement about one flake. Quenching through more than 10 nm of hBN stands for that device. Time-resolved PL on two stepped devices, with stated FTBQS thickness, would settle it.

#### I-3: The temperature series does not show what the SCO transition does (E-03)

No step appears between 80 and 300 K, but nothing shows the state of this FTBQS flake. The group's own earlier study (ref. 35) reports that thin flakes switch back on warming about 170 K above bulk and convert gradually on cooling, so thickness and thermal history decide the state at each temperature; neither is given. An in-situ reflectance check of the molecule would resolve it.

## 4. Minor and cosmetic points

- **The 4 K quenching value contradicts Fig. 4a (E-02, Contradicted).** Fig. 4d has the quenching efficiency doubling from 22 % at 80 K to 48-50 % at 30 and 4 K, described as a slight increase. The 4 K neutral peak of Fig. 4a gives about 0 to 35 %, depending on integration and background, and the shaded fit components drawn there give about 0 to 20 %; the plotted 50±11 % is close to what the peak-height ratio gives. The SCO conclusion rests on the 80-300 K points, so it does not depend on this value, but the value and its fit areas should be corrected or shown.

![Fig. 4 of the paper](figures/fig4_qe.png)

*Compare the area of the neutral exciton near 1.73 eV in panel a (4 K): the red line is half as high and about twice as wide as the black one, while panel d gives 50 % quenching. From Fig. 4 of Alvarez et al., arXiv:2611.23435v1; CC BY 4.0; extracted from the PDF, unaltered apart from a white background.*

- The TMD comparison does not yet test spectral overlap (D-02): overlap read from Fig. 3c varies about twofold (0.22 to 0.46) while QE/(1-QE) varies about sixteenfold (0.33 to 5.3), on four single devices without spacers, where charge transfer also acts. The rank order does agree.
- The size of the MoS2 shift depends on the reference (F-04): +2.0 V (MoS2), +0.2 V (MoS2/FTBQS), +0.7 V (MoS2/hBN) and +0.8 V (MoS2/hBN/FTBQS), so 1.8 V against bare MoS2 and 0.5 V against covered MoS2.
- The fit formula on p. 6 divides by the radiative rate alone; the total decay rate belongs there (C-01).
- Stronger quenching with the spacer than without is explained by lifetimes that are not measured (B-06); the spacer cannot remove every extrinsic factor (B-05).
- Ref. 45 calculates radiative lifetimes and does not give the "<10 ps on SiO2/Si" it is cited for (C-08). The 37 ps upper bound rests on Fig. S1, not supplied (C-05).
- The ~10 meV broadening is absent at 300 K (46±6 against 40.5±5 meV), so it is not simply a decay rate (C-07). Defect emission is not reduced (E-01).
- Separation of exciton lines does not explain the low-temperature step (E-08).
- Exciton size as a cause of long range is not quantified (C-04). Fermi-level pinning by defects is a hypothesis (F-08). Sensing through the SCO transition is a proposal (E-07). Wave-function overlap is not measured by equilibrium doping (F-11).
- Doping densities cannot be recomputed without the dielectric thickness (F-02, F-04); if both use the plotted shifts they imply capacitances about three times apart.
- Cleanliness of the interfaces is asserted only (A-02).
- Claims resting on supplementary figures or an unreachable source cannot be judged (E-05, F-07, F-12, F-13).
- Citation numbers: on p. 3, ref. 31 (another molecule) stands where ref. 35 is evidently meant, and ref. 34 is cited for dry transfer (A-03). Ref. 23 is listed under molecular magnetism. Ref. 15 lacks a year.
- Text: the Fig. 1 caption keeps an editing note ("Reduce hBN to monolayer"); p. 8 says "Fig. 3b" where 3c is meant and "Fig. S2d" for temperature data; typos "non-plana", "FTQBS", "hNB".

## 6. References

Supports its use: refs 42 and 47. In part: 34, 35, 36, 37, 38 (z^-4 for a two-dimensional acceptor, not a finite-thickness one), 48, 50. Does not support: 31 (different molecule), 45 (calculated radiative lifetime; abstract only). Could not be read well enough: 46 (preprint only), 49 (abstract only).

## 7. Methods

Sound: adjacent regions with and without spacer on the same flake; spacer-matched PL references; a control pair for gating. Gaps: flake thicknesses and excitation conditions not stated; no time-resolved data; fit parameters and areas not reported; one device per measurement; gate capacitance and neutrality criterion not stated; no spin-state check; no data statement and no supplementary figures.

## 8. What would settle the open questions

1. Level positions of FTBQS on MoS2 and WSe2 (photoemission or interface calculation). Resolves I-1.
2. Time-resolved PL on stepped-spacer devices with stated FTBQS thickness (I-2).
3. In-situ FTBQS reflectance during the temperature series, and the 4 K and 30 K fit areas (I-3, E-02).
4. Neutrality-voltage maps with stated capacitance on a second MoS2 device (F-04, F-10).
5. The four-TMD comparison with spacers and matched molecular thickness (D-02).
6. Supplementary Figs S1-S6 and the data behind the main figures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: exfoliation and stacking | established |
| B-02: quenching persists through hBN | established |
| B-03: long-range quenching attributed to FRET | established in part |
| B-07: long decay distance, efficient above 20 nm | established in part |
| C-02: data fit z^-4 | established |
| C-03: z^-4 is the expected 2D FRET law | established |
| F-01: hole doping of WSe2 | established |
| F-03: MoS2 more n-doped under FTBQS | established |
| F-09: type-II alignment | established in part |
| G-01: efficient interlayer interactions | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | FTBQS features bulk molecular crystal layers and can be mechanically… | 1 | Supported | none | High |
| A-02 | we can further manipulate these molecular layers and fabricate… | 2 | Unsupported | Minor | Medium |
| A-03 | Their single-crystalline structure also enables cooperative SCO… | 2 | Partially Supported | Minor | High |
| B-01 | The emission peak energy remains the same for MoS2 with the addition… | 1 | Supported | none | High |
| B-02 | MoS2/hBN/FTBQS (region D of Fig. 1d) regions at room temperature,… | 1 | Supported | none | High |
| B-03 | strong PL quenching persists with hBN spacers thicker than 10 nm,… | 2 | Partially Supported | Major | Medium |
| B-04 | The results from the sample with the hBN spacer show that the… | 2 | Supported | none | Medium |
| B-05 | This spacer layer also serves to eliminate extrinsic factors for PL… | 1 | Partially Supported | Minor | Medium |
| B-06 | This result can also be understood by considering the differences in… | 2 | Unsupported | Minor | Medium |
| B-07 | the FRET has a long decay distance and remains efficient even above… | 2 | Partially Supported | Major | Medium |
| C-01 | assuming other nonradiative rates remain the same | 1 | Partially Supported | Minor | High |
| C-02 | PL quenching efficiencies of different spacer thicknesses can be… | 2 | Supported | none | Medium |
| C-03 | which is the expected scaling relationship for FRET36-38 between 2D… | 2 | Supported | none | Medium |
| C-04 | The larger spatial extent of the donor TMD dipoles can also… | 2 | Unsupported | Minor | Medium |
| C-05 | Considering the additional nonradiative rates to be the FRET rate, we… | 2 | Cannot Evaluate | Minor | Low |
| C-06 | We can therefore infer a lower bound estimate of FRET time to be ~70… | 2 | Supported | none | Medium |
| C-07 | heterostructure region shows a full-width half-maximum (FWHM)… | 2 | Partially Supported | Minor | Medium |
| C-08 | Given the short room-temperature exciton lifetime (<10 ps) of… | 1 | Partially Supported | Minor | Medium |
| D-01 | WS2 and MoS2 exhibit a higher overlap with the FTBQS absorption… | 1 | Supported | none | High |
| D-02 | The changes in QE in different TMD monolayers show good correlation… | 2 | Partially Supported | Minor | Medium |
| E-01 | the neutral exciton shows PL quenching and linewidth broadening due… | 2 | Partially Supported | Minor | Medium |
| E-02 | The slight increase in QE below 80 K | 2 | Contradicted | Minor | Medium |
| E-08 | is likely to arise from the spectral separation of neutral exciton… | 2 | Unsupported | Minor | Medium |
| E-03 | Figure 4d shows that the QE does not exhibit abrupt changes near the… | 2 | Partially Supported | Major | Medium |
| E-04 | The linewidth broadening in the heterostructure also does not show… | 1 | Supported | none | High |
| E-05 | neutral excitons exhibit a continuous blueshift as temperature… | 1 | Cannot Evaluate | Minor | Low |
| E-06 | The exciton peak at the molecular heterostructure shows a consistent… | 1 | Supported | none | Medium |
| E-07 | we expect that such energy transfer can be used to sense the SCO… | 2 | Unsupported | Minor | Medium |
| F-01 | This indicates that the molecular layer provides additional hole… | 2 | Supported | none | Medium |
| F-02 | we can estimate the amount of p-doping from the WSe2 is around 3 | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | the MoS2/FTBQS region appears more heavily n-doped | 2 | Supported | none | Medium |
| F-04 | The additional n-type doping from the molecular interface is… | 2 | Unsupported | Minor | Medium |
| F-05 | Measurements of the comparison set with the thin hBN spacer again… | 1 | Supported | none | High |
| F-06 | the thin hBN layer effectively blocks any charge transfer process,… | 1 | Supported | none | High |
| F-07 | such slight hole doping from the FTBQS layer was consistently… | 2 | Cannot Evaluate | Minor | Low |
| F-08 | We infer that Fermi-level pinning likely arises from surface… | 2 | Unsupported | Minor | Medium |
| F-09 | we infer that FTBQS forms a staggered type-II band alignment with… | 2 | Partially Supported | Major | Medium |
| F-10 | This contrast in different charge transfer types also supports that… | 2 | Unsupported | Major | Medium |
| F-11 | indicates significant electronic wave function overlap between the… | 2 | Partially Supported | Minor | Medium |
| F-12 | the bands formed by the highest occupied and lowest unoccupied… | 2 | Cannot Evaluate | Minor | Low |
| F-13 | We did not observe significant changes in charge transfer rates… | 2 | Cannot Evaluate | Minor | Low |
| G-01 | Our results establish efficient interlayer interactions between… | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Gavara-Edo et al., Electrical Sensing of the Thermal and Light-Induced Spin Transition in Robust Contactless Spin-Crossover/Graphene Hybrid Devices, Advanced Materials 34, 2202551 (2022) | full_text | confirmed |
| C-002 | J. Koptur-Palenchar et al., Thickness-dependent spin bistable transitions in single-crystalline molecular 2D material, npj 2D Materials and Applications 6, 59 (2022) | full_text | confirmed |
| C-003 | M. Gakiya-Teruya et al., Asymmetric Design of Spin-Crossover Complexes to Increase the Volatility for Surface Deposition, JACS 143, 14563 (2021) | abstract | confirmed |
| C-004 | L. Gaudreau et al., Universal Distance-Scaling of Nonradiative Energy Transfer to Graphene, Nano Letters 13, 2030 (2013) | full_text | confirmed |
| C-005 | D. Tebbe et al., Distance Dependence of the Energy Transfer Mechanism in WS2-Graphene Heterostructures, Physical Review Letters 132, 196902 (2024) | full_text | corrected |
| C-006 | M. Selig et al., Theory of optically induced Förster coupling in van der Waals coupled heterostructures, Physical Review B 99, 035420 (2019) | full_text | corrected |
| C-007 | J. Zipfel et al., Spatial extent of the excited exciton states in WS2 monolayers from diamagnetic shifts, Physical Review B 98, 075438 (2018) | full_text | confirmed |
| C-008 | M. Palummo, M. Bernardi, J. C. Grossman, Exciton Radiative Lifetimes in Two-Dimensional Transition Metal Dichalcogenides, Nano Letters 15, 2794 (2015) | abstract | confirmed |
| C-009 | G. Wang et al., Colloquium: Excitons in atomically thin transition metal dichalcogenides, Reviews of Modern Physics 90, 021001 (2018) | full_text | unverified |
| C-010 | A. F. Rigosi et al., Probing Interlayer Interactions in Transition Metal Dichalcogenide Heterostructures by Optical Spectroscopy, Nano Letters 15, 5033 (2015) | abstract | confirmed |
| C-011 | Z. Ye et al., Efficient generation of neutral and charged biexcitons in encapsulated WSe2 monolayers, Nature Communications 9, 3718 (2018) | full_text | confirmed |
| C-012 | D. Le et al., On stabilizing spin crossover molecule [Fe(tBu2qsal)2] on suitable supports: insights from ab initio studies, Journal of Physics: Condensed Matter 33, 385201 (2021) | abstract | confirmed |
| C-013 | Y. Liu, P. Stradins, S.-H. Wei, Van der Waals metal-semiconductor junction: Weak Fermi level pinning enables effective tuning of Schottky barrier, Science Advances 2, e1600069 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs S1-S6 were not available (no ancillary files; no published version found on the listing).
- Refs 34, 45, 47 and 49 were read as abstracts only; 31, 35-38, 42, 46 and 50 as arXiv preprints. Ref. 46 was searched by keyword and its statement not found, so it is unverified.
- Values were read from figures; the Fig. 4a areas come from tracing the curves in the embedded image and depend on the background choice.
- No raw data or code were available.
- No person has checked this review.
