# Review of "Magnetic phases of Kondo lattice materials Ce5RhGe2 and Ce5IrGe2"

| | |
|---|---|
| Paper | arXiv:2609.08580, version v1 (submitted 8 Sep 2026) |
| Notices on the paper | none found on the arXiv abs page (checked 2026-12-19); no published version found |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified skill |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: of the 20 outside sources in citations.json only one (the FAIR principles, a checklist benchmark) was opened beyond its bibliographic record. The paper's references [14] to [24] and the other benchmark sources were matched by record (authors, title, venue, volume, pages, year) but their full texts could not be opened (publisher access was refused), and ref. [25] was not found in Crossref; statements that depend on them are marked as resting on unopened references. The Major finding below rests on the paper's own data and on calculations shown, not on an unverified outside source.

## 1. Summary

The paper reports resistivity, specific heat and magnetization of single crystals of Ce5MGe2 (M = Co, Rh, Ir). It claims that all three share the Pnma structure and an easy a axis, that Ce5RhGe2 is a ferromagnet (T_C about 11.5 K) closely resembling Ce5CoGe2, and that Ce5IrGe2 shows two transitions (12.7 and 11.8 K), several metamagnetic steps with plateaus near Ms/5 and Ms/3, a low-field step that moves to zero field on cooling, and "a ferrimagnetic ground state". The structural, anisotropy, Rh and two-transition results stand, as do the metamagnetic steps and the phase boundaries at higher field. The ground-state claim does not stand as written: what is shown is a remanent moment of about 0.27 μB/Ce after the field has been swept down, while the paper's own zero-field-cooled curves at 0.05 and 0.1 T and field-cooled curve at 0.05 T leave the same crystal with a moment 7 to 25 times smaller (field cooling in 0.1 T gives 0.23 μB/Ce, close to the remanence), no virgin curve or microscopic probe is presented, and the paper itself says the magnetic structure is undetermined.

**In plain language.** The authors grew crystals of three related cerium compounds and measured how their electrical resistance, heat capacity and magnetism change with temperature and applied field. Rh and Co behave as ordinary magnets with one ordering temperature. The Ir compound is more complicated: it passes through two ordering temperatures, and under a magnetic field its magnetization climbs in distinct steps. The authors conclude that at the lowest temperature its magnetic order is "ferrimagnetic", but their own data show that the magnetization they see at zero field depends on how the sample was prepared, and no measurement that sees the magnetic arrangement directly has been made, so that conclusion is a good hypothesis and not yet a result. Whether the zero-field state of the Ir crystal is the magnetised one or a field-trained one cannot be told from the figures.

## 2. What the paper establishes

- **Structure and samples.** Single-crystal XRD gives Pnma lattice parameters for all three compounds that increase from Co to Rh to Ir, with V consistent with a·b·c (A-02, A-03, A-05, A-07). The Ir crystal shows a clean single-crystal pattern.
- **Anisotropy.** The a axis is the easy axis for all three: χ and the 3 T moment are largest along a (C-03).
- **Rh.** Ce5RhGe2 orders ferromagnetically with a net moment along a; the transition temperature is 10.7 to 11.8 K depending on the probe, so "approximately 11.5 K" is the upper part of that range (C-01). The narrow loops, saturation near 0.15 T and the hard-axis step are as described (C-07, C-09, C-10, C-11). The paper's Co comparison holds for the ordered state and the easy-axis loops; the paper states the main difference itself (C-08).
- **Ir, zero field.** Resistivity, specific heat and susceptibility each show two successive anomalies at 12.7 K and 11.8 to 12.0 K (B-04, B-08, E-10).
- **Ir, field.** Three field-induced steps and plateaus near 0.22 and 0.33 of the high-field moment are shown at 1.8 K (D-05, D-04); the step fields move to lower field with temperature (D-10); the low-field step falls toward zero field below about 8 K and a zero-field loop opens (D-07). The high-field boundary TM3/MM3 agrees between M(H), dR/dT and C(T) (E-08, E-09). The remanence at 1.8 K excludes a simple collinear ferromagnet (D-01, D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Ir "ferrimagnetic ground state" is not shown to be the zero-field state, and no microscopic probe identifies it as ferrimagnetic (D-08, D-02)

*What is wrong.* The abstract says the data "establish" that Ce5IrGe2 "exhibits a ferrimagnetic ground state at the lowest measured temperatures" (p. 1). Two parts of that statement are not established.

*(a) Ground state.* The evidence is the open loop with a remanence of 0.27 ± 0.02 μB/Ce at 1.8 K (Fig. 3f). That state is reached after the field has been swept down from saturation, and Fig. 6 uses only the decreasing-field branch (caption). The paper's own temperature sweeps give other states at the same temperature: at 2 K, H ∥ a, field-cooled χ is about 2.0 emu/(mol Oe) at 0.05 T (Fig. 2d) and about 6.5 to 6.8 at 0.1 T (Fig. 3c), and the zero-field-cooled values are about 0.6 at 0.05 T and 0.5 at 0.1 T. Taking χ per formula unit (the only reading consistent with Fig. 3f), those are about 0.036 (FC, 0.05 T), 0.23 (FC, 0.1 T), 0.018 (ZFC, 0.1 T) and 0.011 μB/Ce (ZFC, 0.05 T). Three of the four are 7 to 25 times below the remanence; field cooling in 0.1 T reaches 0.23, within about 15% of it. Fig. 6 places 0.05 and 0.1 T below about 4 K inside phase III, so the FC state at 0.05 T and the ZFC states are not the phase-diagram state. Two readings fit all of this: a pinned-domain ferrimagnet (ZFC domains cancel, coercive field about 0.15 T, FC moment grows with field), or a low-moment zero-field state from which the 0.27 μB/Ce state is reached only by a field of about 0.1 to 0.15 T or more. ZFC suppression alone does not separate them, because the paper's own ferromagnetic Co crystal shows the same (Fig. 2d). Which state is the zero-field equilibrium state is therefore not determined; a virgin M(H) curve and the remanence after ZFC would decide it, and neither is shown. The text's own caution that a reduced loop persists from 3.8 to 8 K and may reflect coexistence (p. 5) points the same way. The 3.8 K of "below around 3.8 K" (D-11, Minor) is the temperature at which the decreasing-field MM1 reaches zero field; ρ(T) is smooth there (Fig. 2b) and the 0 T C/T (Fig. 5c, arbitrary units) shows only a weak broad hump near 3.5 K, which the paper's own p. 5 coexistence caveat and its "approximately 4 K" (p. 6) already allow for.

*(b) Ferrimagnetic.* A net moment of about one fifth of saturation does not distinguish a ferrimagnet from a canted antiferromagnet, from a non-collinear ferromagnet with a reduced moment (the reference the paper cites for Ce5CoGe2 reports exactly that, [16]), from an antiferromagnet with a field-induced ferromagnetic fraction, or from a glassy or domain-pinned state (the paper's reference [14] reports cluster-glass behaviour in Ce5CoGe2, per its title). The paper concedes that the microscopic structure "remains to be determined" and that neutron diffraction "will be crucial" (p. 7); the body uses "FIM-like" throughout, so the abstract's unqualified "ferrimagnetic" and "establishing" go further than the text.

*What stands.* At 1.8 K, after field exposure (and after field cooling in 0.1 T), Ce5IrGe2 retains a net moment of about one fifth of its high-field moment with an open hysteresis loop, consistent with a partly compensated, ferrimagnet-like order.

*Strongest reply from the authors and the answer.* The authors can say that (1) the loop at 1.8 to 2.8 K switches directly between about +0.27 and -0.27 μB/Ce with no M ≈ 0 segment (Figs. 3f, 4) and that MM1 in Fig. 6 runs to zero field, so phase III is present at zero field at low temperature; (2) ZFC < FC is ordinary for a ferrimagnet with a coercive field of about 0.15 T, as their Co crystal shows, and field cooling in 0.1 T gives 0.23 μB/Ce, close to the remanence; and (3) the body says "FIM-like" throughout and the Discussion says the structure "remains to be determined" (p. 7). The review accepts (1) and (2) as reading (i) above and no longer treats the ZFC and 0.05 T FC values as evidence against a magnetised ground state; they are evidence that the zero-field state cannot be read from the figures. It does not accept them as establishing the claim: a metastable field-trained state gives the same loop, no virgin curve or ZFC remanence is shown, Fig. 6 uses one branch, and the paper's own p. 5 caution about coexistence is left unresolved. On (3), the Summary and Introduction say "FIM-like", but the abstract says "establishing that Ce5IrGe2 exhibits a ferrimagnetic ground state", and no measurement separates a ferrimagnet from the alternatives in (b). The finding therefore stays Major (a headline claim to be narrowed, not removed), with its confidence lowered from High to Medium because the pinned-domain reading is a judgement experts may weigh differently.

*What would resolve it.* The smallest set: zero-field-cooled and remanent M(T) after field cooling at several fields spanning MM1, plus virgin M(H) at 1.8 K (history); and neutron diffraction or μSR on Ce5IrGe2 below 4 K (identification).

## 4. Minor and cosmetic points

- **A-01.** EDS composition is asserted with no spectra, points or accuracy; site deficiencies of a few percent and flux inclusions are not excluded.
- **B-01.** Only Rh shows a maximum near 150 K in ρ(T); Co and Ir show a change of slope.
- **B-05, B-06.** The ρ hysteresis at TM2 is about 0.08 ± 0.03 K with no stated sweep rate; thermal lag is not excluded, so "first-order" is not supported.
- **B-09.** The quoted γ0 values reproduce the drawn fit lines (if C is per formula unit), but the lines miss the data by up to 25% at 13.7 K, the window and uncertainties are absent, and the implied Debye temperatures (212, 230, 330 K) show β and γ trading off; γ0 is not a clean Sommerfeld coefficient.
- **C-02.** The ZFC-FC splitting of Rh is about 12% and only below about 4 K, not "pronounced".
- **C-12.** A non-collinear structure for Rh is inferred from bulk loops; only neutron data for Co exist.
- **D-03.** Ms = 1.23 μB/Ce is not reached in Fig. 3(f) (1.17 at 3 T, still rising) and its origin is not stated; the plateau fractions are 0.22 to 0.24 of Ms depending on the choice.
- **D-04.** The quoted MM2 and MM3 fields are the decreasing-branch values; MM3 has about 0.27 T of hysteresis.
- **D-07 (caveat).** No demagnetization correction is applied; N·4πM for the 0.27 μB/Ce state is 0.014 to 0.057 T, comparable to the MM1 field. The trend stands; the temperature at which MM1 reaches zero is uncertain by this amount.
- **D-11.** The 3.8 K in "transitions into a FIM-like ground state below around 3.8 K" is where the decreasing-field MM1 reaches zero field; no zero-field anomaly in ρ or C resolves a transition there. The paper itself allows coexistence from 3.8 to 8 K (p. 5) and writes "approximately 4 K" (p. 6), so this is a caveat on a crossover.
- **D-12, E-11.** Fig. 4 is in arbitrary units with offsets, so the Ms/3 plateau between MM1 and MM3 above 8 K, and the labelling of phases III and IV there, are not quantified.
- **E-01.** The χ peak at TM1 is about 10.8 emu/(mol Oe), near the ferromagnetic plateau of Co and Rh, and θp(a) = +12.2 K lies 0.5 K below TM1: an "AFM-like" phase I is not established; M(H) at 12.0 to 12.6 K would test it.
- **E-07.** Zeeman splitting of the CEF ground doublet at 0.2 to 0.4 T is about 0.7 to 1.2 K, so a Schottky maximum would lie near 0.3 to 0.5 K, not at 12 to 13 K; a field-smeared ordering anomaly (doublet split by the exchange field) fits.
- **E-09.** MM1 and MM2 boundaries come from M(H) on the decreasing branch only; no second probe or increasing branch.
- **F-02, F-03.** Cited statements about [17], [19] and [20] could not be checked (Cannot Evaluate).
- **F-05.** The antiparallel-sublattice scenario is arithmetically possible (equal moments with Ce3 reversed give Ms/5) but not tested.
- **F-07 (cosmetic).** "Essential foundation" overstates the ambient-pressure characterization given the undetermined Ir structure.
- **Reporting gaps.** No data or code availability statement; number of crystals per compound, sample shape and orientation, sweep rates, fit windows, definitions of T_C, TM1, TM2, and the mole normalisation of C and χ are not stated (Topics 1 to 8 of the methods review).

## 6. References

None of the paper's references could be read in full: [14], [15], [16], [17] and [18] were on the reading list and are recorded as "Could not access" (record matches; publisher access refused). Records of [14] to [24] matched by DOI lookup (re-checked in Phase 7, including volume and pages); ref. [25] was not found by the record query (C-019, unverified, access none). The background references [1] to [13] are not in citations.json because nothing in this review rests on them. No retraction or expression of concern was found on the records of [14] to [24]; the Crossref record of C-006 lists an addendum and that of C-007 a correction, neither a retraction. Notably, the title of [14] reports cluster-glass behaviour in Ce5CoGe2, which the paper does not discuss when interpreting the Ir hysteresis.

## 7. Methods

The structure is well characterised (precise lattice parameters, a clean single-crystal pattern) and the transition temperatures agree between ρ, C and χ where compared. The gaps are in the reporting of measurement protocol: no field-history or sweep-rate statement, no demagnetization correction, no fit windows or uncertainties for γ0, θp and μeff, arbitrary-unit axes in Figs. 4 and 5, composition by EDS without numbers, and no statement of how many crystals were measured. A microscopic probe is absent for a magnetic-structure claim.

## 8. What would settle the open questions

1. (Smallest set for I-1) ZFC, FC and remanent M(T) at several fields, and virgin M(H) at 1.8 K, with sweep protocol stated.
2. (Smallest set for I-1) Neutron diffraction or μSR on Ce5IrGe2 below 4 K, with zero-field-cooled and field-trained states compared.
3. Zero-field C(T) and ac susceptibility between 2 and 8 K, to test for a transition near 3.8 K.
4. M(H) at 12.0 to 12.6 K along a, b and c, to test the AFM-like label of phase I.
5. Both field branches and internal-field (demagnetization-corrected) coordinates for Fig. 6.
6. Fit window, uncertainties and mole unit for γ0, β, θp and μeff; absolute-unit data for Figs. 4 and 5; the number of crystals; sweep rates for ρ(T) and C(T) hysteresis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: a is the easy axis throughout | established |
| C-01: Ce5RhGe2 is a ferromagnet with T_C about 11.5 K | established |
| C-08: Ce5RhGe2 closely resembles Ce5CoGe2 | established |
| B-04: two transitions at TM1 = 12.7 K and TM2 = 11.8 K | established |
| D-05: multiple metamagnetic transitions and Ms/5, Ms/3 plateaus | established |
| D-07: low-field step moves to lower field; zero-field loop develops | established |
| D-08: a ferrimagnetic ground state | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS composition 5:1:2 | 1 | Partially Supported | Minor | Medium |
| A-02 | Pnma for all three compounds | 1 | Supported | none | Medium |
| A-03 | Lattice parameters increase Co to Rh to Ir | 1 | Supported | none | High |
| A-04 | Consistent with negative chemical pressure | 1 | Supported | none | Medium |
| A-05 | Single-crystal XRD pattern confirms single crystals | 1 | Supported | none | Medium |
| A-06 | Systematic investigation by ρ, C and M | 1 | Supported | none | Medium |
| A-07 | Successful growth of single crystals | 1 | Supported | none | Medium |
| B-01 | Broad hump near 150 K in all three | 1 | Partially Supported | Minor | High |
| B-02 | Hump attributed to CEF and Kondo scattering | 1 | Supported | none | Low |
| B-03 | ρ drops at 11 K (Co) and 11.5 K (Rh) | 1 | Supported | none | Medium |
| B-04 | Two successive transitions in Ce5IrGe2 | 2 | Supported | none | High |
| B-05 | Thermal hysteresis around TM2 | 1 | Partially Supported | Minor | Medium |
| B-06 | First-order character of TM2 | 2 | Partially Supported | Minor | Medium |
| B-07 | λ-type anomaly for Co and Rh | 1 | Supported | none | Medium |
| B-08 | TM1 peak is second-order; TM2 a weaker change of state | 1 | Supported | none | Medium |
| B-09 | γ0 increases from Co to Rh to Ir | 1 | Partially Supported | Minor | Medium |
| C-01 | Ce5RhGe2 ferromagnetic with T_C about 11.5 K | 2 | Supported | none | Medium |
| C-02 | Sharp rises and pronounced ZFC-FC splitting for Co and Rh | 1 | Partially Supported | Minor | High |
| C-03 | a is the easy axis throughout the series | 1 | Supported | none | High |
| C-04 | Effective moments close to Ce3+ | 1 | Supported | none | Medium |
| C-05 | Signs and values of θp | 1 | Supported | none | Medium |
| C-06 | Anisotropic θp may reflect CEF and anisotropic exchange | 1 | Supported | none | Medium |
| C-07 | Rh M(H) along a resembles Co | 2 | Supported | none | High |
| C-08 | Rh behaves like Co | 2 | Supported | none | Medium |
| C-09 | Rh H ∥ c step shifts up with temperature | 1 | Supported | none | High |
| C-10 | Realignment of ordered moments | 1 | Supported | none | Medium |
| C-11 | Weaker anisotropy in Rh than Co | 2 | Supported | none | Medium |
| C-12 | Rh likely keeps Co's non-collinear FM state | 2 | Unsupported | Minor | Medium |
| D-01 | Hysteresis loop around zero field at low T | 1 | Supported | none | High |
| D-02 | The 1.8 K ground state has a finite magnetization | 2 | Partially Supported | Major | Medium |
| D-03 | Plateau of about 0.25 μB/Ce against Ms = 1.23 μB/Ce | 2 | Partially Supported | Minor | High |
| D-04 | MM2 and MM3 at 0.36 and 0.7 T; Ms/3 plateau | 2 | Partially Supported | Minor | High |
| D-05 | Multiple metamagnetic transitions and Ms/5 and Ms/3 plateaus | 2 | Supported | none | Medium |
| D-06 | Reduced low-field moment suggests FIM-like | 2 | Supported | none | Medium |
| D-07 | Low-field transition moves to lower field on cooling; zero-field loop develops | 2 | Supported | none | Medium |
| D-08 | "Ferrimagnetic ground state" at the lowest temperatures | 2 | Partially Supported | Major | Medium |
| D-09 | Hysteresis and a metamagnetic transition for H ∥ c | 1 | Supported | none | Medium |
| D-10 | Three transitions between 3.8 and 8 K, MM2 and MM3 shift down | 2 | Supported | none | High |
| D-11 | Zero-field AFM phase below TM2, FIM-like below 3.8 K | 2 | Partially Supported | Minor | Medium |
| D-12 | Only MM1 and MM3 resolved at higher T, Ms/3 plateau between | 2 | Partially Supported | Minor | Medium |
| E-01 | TM1 is the onset of AFM-like order (phase I) | 2 | Partially Supported | Minor | Medium |
| E-02 | Resistance anomaly changes from drop to upturn above 0.15 T | 1 | Supported | none | High |
| E-03 | Upturn may indicate partial gapping of the Fermi surface | 2 | Supported | none | Low |
| E-04 | Thermal hysteresis at the 0.6 T upturn | 1 | Supported | none | Medium |
| E-05 | TM3 appears as a broad minimum in dR/dT above about 0.2 T | 1 | Supported | none | High |
| E-06 | Broad C/T maximum near the original ordering temperature | 1 | Supported | none | High |
| E-07 | Maximum from field-induced splitting of the CEF ground doublet | 2 | Partially Supported | Minor | Medium |
| E-08 | C anomaly changes as thermodynamic evidence of a field-induced change of order | 2 | Supported | none | High |
| E-09 | Phase boundaries from different probes are consistent | 2 | Partially Supported | Minor | High |
| E-10 | TM2 gives an intermediate ordered phase II | 2 | Supported | none | Medium |
| E-11 | MM2 separates III from IV (Ms/3); MM3 bounds IV | 2 | Partially Supported | Minor | Medium |
| F-01 | Neutron result for Ce5CoGe2 [16] | 1 | Supported | none | Low |
| F-02 | Polycrystal Ce5IrGe2 AFM transition near 12.5 K [17] | 1 | Cannot Evaluate | Minor | Low |
| F-03 | FIM and metamagnetism in Ce5PdGe2 and Ce5RuGe2 [19, 20] | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Fractional plateaus in Ca3Co2O6 and RRh6Ge4 [23-25] | 1 | Supported | none | Low |
| F-05 | Antiparallel sublattice scenario for the FIM-like state | 2 | Unsupported | Minor | High |
| F-06 | Ir differs qualitatively from Co and Rh | 1 | Supported | none | Medium |
| F-07 | Essential foundation for pressure studies | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aharoni, Demagnetizing factors for rectangular ferromagnetic prisms, J. Appl. Phys. 83, 3432 (1998) | metadata | unverified |
| C-002 | Lashley et al., Critical examination of heat capacity measurements made on a Quantum Design physical property measurement system, Cryogenics 43, 369 (2003) | metadata | unverified |
| C-003 | Sheldrick, Crystal structure refinement with SHELXL, Acta Cryst. C71, 3 (2015) | metadata | unverified |
| C-004 | Newbury and Ritchie, Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?, Scanning 35, 141 (2013) | metadata | unverified |
| C-005 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | metadata | unverified |
| C-006 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) | abstract | confirmed |
| C-007 | Ioannidis, Why most published research findings are false, PLoS Medicine 2(8), e124 (2005) | metadata | unverified |
| C-008 | Su et al., Coexistence of Ferromagnetism and Cluster Glass Behavior in Ce5CoGe2, Phys. Rev. B 110, 144432 (2024) | metadata | unverified |
| C-009 | Wu et al., Noncollinear Ferromagnetism in the Kondo-Lattice Compound Ce5CoGe2, Phys. Rev. B 113, 134431 (2026) | metadata | unverified |
| C-010 | Sologub, Salamakha and Godart, Formation, Crystal Structure and Magnetism of Ternary Compounds Ce5MGe2 (M = Co, Ni, Ru, Rh, Pd, Ir, Pt), J. Alloys Compd. 307, 31 (2000) | metadata | unverified |
| C-011 | Skornia et al., Magnetic and Electrical Transport Properties of Ce5RhGe2, J. Alloys Compd. 775, 524 (2019) | metadata | unverified |
| C-012 | Skornia et al., Electronic Structure, Magnetic, Electric Transport, and Thermal Properties of Ce5PdGe2, J. Alloys Compd. 724, 222 (2017) | metadata | unverified |
| C-013 | Skornia et al., Electronic Structure and Magnetic Properties of the Magnetically Ordered Intermediate Valent Ce5RuGe2, J. Alloys Compd. 767, 512 (2018) | metadata | unverified |
| C-014 | Chen et al., Multiple Magnetic Phases and Magnetization Plateaus in TbRh6Ge4, Phys. Rev. B 107, 094414 (2023) | metadata | unverified |
| C-015 | Aasland, Fjellvag and Hauback, Magnetic Properties of the One-Dimensional Ca3Co2O6, Solid State Commun. 101, 187 (1997) | metadata | unverified |
| C-016 | Fisk et al., Massive Electron State in YbBiPt, Phys. Rev. Lett. 67, 3310 (1991) | metadata | unverified |
| C-017 | Zhang et al., Structural and Physical Properties of the Heavy Fermion Metal Ce2NiAl6Si5, Chinese Phys. Lett. 41, 127304 (2024) | metadata | unverified |
| C-018 | Pikul et al., Magnetic and Related Properties of Ce5CoGe2, CeCoGe and CeCo2Ge2, Intermetallics 53, 40 (2014) | metadata | unverified |
| C-019 | Zhang et al., Magnetic Properties of RRh6Ge4 (R = Pr, Nd, Sm, Gd-Er) Single Crystals, Phys. Rev. B 112, 134454 (2025) (the paper's ref. [25]; record not found) | none | unverified |
| C-020 | Publisher's Note: Metallic quantum ferromagnets [Rev. Mod. Phys. 88, 025006 (2016)], Rev. Mod. Phys. 88, 039901 (2016) (record notice on the paper's ref. [4]) | metadata | unverified |

## Appendix C: Limits of this review

- The full texts of the paper's references [14] to [18] (and the other cited works) could not be opened because the publishers refused automated access; no open versions were found on arXiv. Statements imported by citation (F-01 to F-04) and the Co comparison in C-08 rely on records only.
- Checklist benchmark sources C-001 to C-005 and C-007 were reached as bibliographic records only; they are labelled unverified judgement and no finding rests on them. C-006 was opened (nature.com page) and its abstract sentence confirmed.
- Values read from plots have reading uncertainties of ±0.02 μB/Ce for M, ±0.2 K for transition temperatures and ±0.01 T for field positions, as stated at each use; χ was assumed per formula unit and C per formula unit, which the paper does not state (the reading is the only one consistent with the figures).
- Fig. 4 and Fig. 5 are plotted in arbitrary units with offsets, so plateau heights at temperatures other than 1.8 K and specific-heat entropy could not be evaluated.
- No supplementary material, data or code exists for the paper, and the number of crystals and their geometry are unstated, so reproducibility across crystals could not be assessed.
- The review judges the paper's claims from the paper and public records; it does not use outside knowledge of earlier reviews.
