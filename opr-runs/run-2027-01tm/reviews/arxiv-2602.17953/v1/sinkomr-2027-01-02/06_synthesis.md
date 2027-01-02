# Review of "Efficient photocatalytic CO2 Reduction to C2+ Products with Pt1-xPdxSn4 Dirac Nodal Arc Semimetal"

| | |
|---|---|
| Paper | arXiv:2602.17953v1 (listing gives a journal version, doi:10.1002/adma.202518317, not read) |
| Notices on the paper | none found on the arXiv listing or in the Crossref record; publisher page not reachable |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that crystals of the alloy Pd0.4Pt0.6Sn4 turn CO2 into ethylene under light at 328 µmol g⁻¹ h⁻¹ with high selectivity, and attributes this to Pd-Sn-Pt sites, higher carrier mobility and Dirac-semimetal behaviour. Ethylene is reported consistently near that rate, with a sacrificial electron donor (TEOA) present that the abstract does not mention, and 13C-labelled product ions are shown. Only the alloys give ethylene. The explanations are not established: the alloy's Hall data in Fig. 1e do not give the tabulated carrier concentrations, the abstract's 40 % mobility gain disagrees with the paper's own factor of 8.9, no test links activity to a topological state, and the proposed C-C coupling route is not tested against the unalloyed compounds. The most important single reason is that many numbers that should agree with one another, across figures, tables, equations and text, do not, including the co-product rates that set the quoted selectivities.

**In plain language.** The authors say a metal alloy crystal is very good at using light to turn carbon dioxide into ethylene, a useful chemical. The paper does show ethylene being measured, but the reaction also uses up a helper chemical, and several numbers about the other products and about the material do not agree with each other. The reasons offered for why the material works are not demonstrated.

## 2. What the paper establishes

- Powders of PdSn4, PtSn4 and Pd0.4Pt0.6Sn4 refine to the layered PtSn4-type structure (A-01), and lattice images show a crystalline material containing the three metals (A-02).
- Ethylene is reported, and agrees between several panels, at about 300-330 µmol g⁻¹ h⁻¹ over Pd0.4Pt0.6Sn4 in MeCN/water with TEOA under Xe-lamp light (C-01), as the main detected product (C-02).
- Controls without light, water or catalyst give no carbon products (C-05). The same figure shows only H2 under Ar instead of CO2, and small amounts of carbon gases without TEOA (Fig. S7a). These are sound parts of the design.
- A 13CO2 run shows labelled CO, CH4 and C2H4 ions, which with the Ar control supports CO2 as the carbon source (C-04, not quantified).
- Activity is retained to roughly 90 % over seven cycles and bulk XRD and XAS are unchanged (C-06).
- Both alloys are more active than the two end members and only the alloys give detected C2H4 (Fig. 4a,b), so alloying favours C-C coupling, by a route not established (D-05).
- In pure water the Pd0.4 alloy makes about 4-5 times more CH4 than either end member (C-09, as plotted).
- Pd 3d and Pt 4f shift reversibly under light (B-08).
- PtSn4 has published Dirac node arcs (E-03); this concerns the end member.

## 3. Main problems

### 3.1 Critical

#### I-1: Transport values, mobility gain and the carrier-concentration trend (B-06, B-05, E-01)

*Calculation.* The Hall resistance is Rxy = RH B / t. With Table S2's RH and thickness t, the change from -5 to +5 T should be 0.060, 0.025, 0.027 and 0.010 (10⁻⁴ Ω) for PdSn4, PtSn4, Pd0.6Pt0.4Sn4 and Pd0.4Pt0.6Sn4. Digitised from Fig. 1e it is about 0.048, 0.025, 0.065 and 0.062 (±0.02). The end members agree and the alloys do not. End to end, the Pd0.4 trace gives n ≈ 1.7×10²⁸ m⁻³, not 1.01×10²⁹. That trace is bent, flat from -5 to 0 T (near the tabulated slope) and steeper above 0 T, which the paper does not discuss; the Pd0.6 trace is straight and 2.4 times too steep. Fig. 1f also plots that sample near 1.2×10²⁹.

![Fig. 1e with the slopes implied by Table S2 drawn over it](figures/fig1e_hall_slopes.png)

*Dashed black lines have the slope that the tabulated RH and thickness predict, placed through each trace; compare them with the coloured traces for the two alloys; the lowest trace departs mainly at positive field. From Fig. 1e of Wang et al., arXiv:2602.17953v1; cropped, enlarged, dashed lines added.*

*Calculation.* The tabulated values also imply a 300 K resistivity ρ = RH/μ of 0.74 µΩ·cm for the Pd0.4 alloy, against 38 and 29 µΩ·cm for the end members. *Established:* published PtSn4 crystals have ρ of about 30-52 µΩ·cm at 300 K [C-006], and disorder from alloying adds scattering.

The abstract says mobility rises by 40 % over PdSn4; Table S2 gives 8.36/0.941 = 8.9 times. The statement that activity "scales proportionally" with carrier concentration rests on the alloy values. Neither the size of a mobility gain nor the trend is established. *Would resolve it:* raw ρxx(T) and antisymmetrised ρxy(B) with dimensions, and remeasurement of the alloys. *Would falsify this finding:* raw traces whose slope gives the tabulated RH.

#### I-2: No test of a Dirac or topological origin (E-02, C-07)

The alloy's topology is neither measured nor analysed, and no free energy involves a surface state. The crystal-versus-powder difference (448 against 336 µmol g⁻¹ h⁻¹) is attributed to a node arc on a "(010)" face; grinding and milling would also change defects and oxide. The cited PtSn4 studies show node arcs and hydrogen evolution, not CO2 adsorption [C-001, C-002]. The precedent cited for topological CO2 catalysis controlled the surface state in Bi2Se3 by thickness and field, in electrolysis [C-003]; a cited PdSn4 study concluded topology plays a minor role, if any, in hydrogen evolution and that the surface oxidises [C-004]. Here most surface Sn is fitted as Sn4+ (Fig. S5c). *Speculation:* a thin tin oxide, with or without metal sites, may be the light absorber or catalyst; this assumes the XPS assignment is right and would be weakened if an etched, air-free surface kept its activity. *Would resolve it:* rates per area after controlled oxidation and etching, and a measurement of the alloy's surface states.

### 3.2 Major

#### I-3: The proposed mechanism is not established by theory or spectroscopy (D-05, D-04, D-06, D-03)

- Only the alloys give ethylene (Fig. 4a,b), which supports that alloying favours C-C coupling. The route is not shown: C2 free energies are computed only for the Pd0.4 slab (Fig. 6c,d), with no end-member values or comparative barriers. Fig. S14 gives *CO-CO binding for all four slabs, which is not a coupling energy (D-05).
- Fig. S14 has no end-member values for *OC-COH or *OC-CHOH, so no enhanced adsorption is shown (D-04).
- The text gives CO desorption as 0.42 eV; Fig. 6c puts CO(g) 0.42 - (-2.99) = 3.41 eV above *CO. The *CO to *CHO step of 4.53 eV exceeds a 420 nm photon (2.95 eV), yet CH4 is measured on all samples. The model does not explain the products (D-06).
- DRIFTS bands are assigned differently in Fig. 5c and in the text, with no isotope test (D-03).

*Would resolve it:* the same pathways with barriers on all compositions and on the exposed face, and 13CO2 DRIFTS.

#### I-4: Co-product rates disagree and set the selectivities (C-01, C-02)

For Pd0.4Pt0.6Sn4, (CH4, CO) in µmol g⁻¹ h⁻¹ is (41, 79) in Fig. S6a, (79, 41) in Fig. S8d and (115, 79) in Fig. 4a and the AQE example. With C2H4 = 328 the electron selectivity is 89.0, 84.6 or 78.5 % and the product selectivity 73.2, 73.2 or 62.8 %. Only the first set gives both quoted numbers. Fig. 4c and Fig. S7e also exchange CH4 and CO. H2 is not reported for the alloys. The stacked normal-reaction bar of Fig. S7a totals 328, which would put C2H4 near 249 (CO 41, CH4 38). The rate also depends on TEOA (carbon gases fall to about 55 in total without it, Fig. S7a), which belongs in the headline statement. *Would resolve it:* one raw table of all products per replicate.

#### I-5: Conversion and quantum efficiency are not established (C-03, C-10)

*Calculation.* The 93 % conversion is not proportional to product carbon: 850, 43 and 30 µmol g⁻¹ h⁻¹ for Pd0.4, PtSn4 and PdSn4 against 93, 25 and 23 %. A 5 h run consumes about 0.43 mmol CO2, while about 80 mL of MeCN under CO2 holds of order 20 mmol [C-008]. In the AQE example the photon number corresponds to 1 h without the area ratio of Eq. S3, the ethylene amount to 0.05 g and not 100 mg of catalyst, and IQE divides by an absorbance. *Would resolve it:* the conversion definition and CO2 inventory, and measured photon flux with mass and time.

#### I-6: The surface areas do not fit bulk single crystals (C-08)

*Calculation.* At about 9.0 g/cm³ a 0.59 mm plate has about 4×10⁻⁴ m²/g. The reported 71 m²/g would need particles near 9 nm. The CO2 uptake of about 1.8 mmol/g would need about 180 m²/g as a monolayer. What the "single crystal" catalyst physically was is therefore unclear. *Would resolve it:* images and particle sizes of the 100 mg charge and a krypton BET repeat.

#### I-7: X-ray evidence and the direction of charge transfer (A-05, D-08)

The Sn K-edge of the alloy lies below the Sn foil in Fig. S4c although the text says it shifts up. The text says charge gathers around Pd and Pt in one place and that Pd and Pt lose electrons to Sn in another. *Would resolve it:* calibrated edge positions and atom-resolved charges.

## 4. Minor and cosmetic points

- B-01: three UV-vis spectra have nearly the same shape at offsets of about 0.1.
- B-02: the EIS sentence names Pd0.6 where the quoted values favour Pd0.4; two values do not match Fig. 1b.
- B-03: lifetimes do not fall monotonically with Pt (PtSn4 18.36 ns).
- B-04: PL from a metal-like solid is not shown to report carrier recombination in the bulk.
- B-07: diffusion lengths are about 4 times below the Einstein-relation estimate; formula not given.
- B-09: Sn 3d moves up by 1.14 eV, not down.
- B-10: reference [13] is an SnP2Se6 paper [C-005].
- C-06: the 89.3 % retention and the cycle-5 selectivity point do not follow from Fig. 4d.
- C-07 and D-09: the text mixes "(001)-type" XRD indexing with "(010)" surfaces from the literature setting [C-002].
- C-09: in pure water the alloy is 4.85 times higher, not lower; Fig. S6a and S7d disagree on the water products.
- C-11: no matched comparison with Sn-based catalysts.
- C-12: CH4 and CO exchanged between Fig. 4c and Fig. S7e.
- C-04: the 13C test is drawn as stick diagrams with no 13C fraction or 12CO2 comparison; the 16O peak in the CO panel looks far too strong for carbon monoxide (unverified judgement). The Ar control carries the conclusion that products need CO2.
- D-01: the EPR lines assigned, as a possibility ("might be"), to the DMPO-CO2 radical adduct span 6.2 mT; published constants give 5.1 mT [C-010]. No conclusion rests on it.
- D-02: no quantification of the hydrogen adduct against PdSn4.
- D-07: 0.96 eV is said to be lower than 0.56 eV and is attributed to the wrong intermediate.
- A-04: EXAFS alone cannot identify a Pd-Sn-Pt unit, no fit parameters are given and fit panels have 1.8-3 times the amplitude of data panels; the single-phase solid solution (Fig. S1, Fig. 2, Fig. S3) still makes such neighbourhoods expected.
- A-03: strong GPA strain also appears in unalloyed PdSn4.
- Cosmetic: the formula is written three ways; "I41/Aea2"; "SEAD"; a cited Fig. 5i does not exist; light speed printed as 3×10⁻³⁴ m/s in the SI; Table S3 steps are not atom balanced.

## 6. References

Li et al. [7b] supports the PtSn4 TOF but not CO2 adsorption. Wu et al. [25a] and Luo et al. [6] support node arcs in PtSn4 only. Boukhvalov et al. [8] supports the hydrogen-evolution numbers, and also reports surface oxidation and a minor role for topology, which the paper does not mention. Kong et al. [9] concerns Bi2Se3 electroreduction. Reference [13] does not support the PdSn4 values it is cited for. Other references were not opened.

## 7. Methods

Sound: controls without light, water or catalyst; a 13CO2 test was attempted; bulk structure by PXRD, STEM and XAS; replicate error bars on rates. Gaps: product bookkeeping (H2, CH4, CO, CO2 inventory, efficiency calculation); composition, physical form and surface state of the catalyst; alloy Hall data; EXAFS fit reporting; isotope and blank tests for spectroscopy; DFT comparison across compositions; data available only on request.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that addresses the Critical findings.

1. Raw resistivity and Hall data for all four crystals.
2. Area-normalised activity after controlled oxidation and etching, with XPS before and after.
3. A measurement or calculation of the alloy's surface states tied to an activity change.
4. The same C2 pathway with barriers on PdSn4, PtSn4 and the alloy, on the exposed face.
5. One table of all products with headspace, mass and replicates, including H2 and donor oxidation products.
6. Quantitative 13C fractions with raw spectra.
7. Description and particle size of the catalyst charge, measured composition, krypton BET.
8. EXAFS fit table, referenced XPS, simulated EPR, 13CO2 DRIFTS.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: 40 % mobility enhancement | contradicted |
| C-01: C2H4 rate 328 µmol g⁻¹ h⁻¹ | established in part |
| C-02: selectivity 73.1 % and 89 % | established in part |
| D-05: alloy facilitates C-C coupling | established in part |
| D-08: charge redistributes around Pd and Pt | established in part |
| E-01: activity scales with carrier concentration | not established |
| E-02: Dirac semimetals as a new paradigm | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase identity of the crystals | 1 | Partially Supported | Minor | High |
| A-02 | Uniform distribution, purity and crystallinity | 1 | Partially Supported | Minor | Medium |
| A-03 | Severe lattice distortion from Pd/Pt radii | 2 | Unsupported | Minor | Medium |
| A-04 | Pd-Sn-Pt local units from XAS | 2 | Partially Supported | Minor | Medium |
| A-05 | Sn K-edge shift and charge transfer from Sn | 2 | Contradicted | Major | High |
| B-01 | Broadened light absorption | 1 | Unsupported | Minor | High |
| B-02 | EIS and charge transfer | 1 | Contradicted | Minor | High |
| B-03 | Lifetime falls with Pt fraction | 1 | Contradicted | Minor | High |
| B-04 | PL and suppressed recombination | 2 | Unsupported | Minor | Medium |
| B-05 | Hall carrier concentration and mobility of the alloy | 2 | Contradicted | Major | Medium |
| B-06 | Mobility enhanced by 40 % | 2 | Contradicted | Critical | High |
| B-07 | Carrier diffusion lengths | 1 | Unsupported | Minor | Medium |
| B-08 | Pd and Pt gain electrons under light | 2 | Partially Supported | Minor | Medium |
| B-09 | Sn 3d binding energy under light | 1 | Contradicted | Minor | High |
| B-10 | PdSn4 transport values attributed to reference 13 | 1 | Contradicted | Minor | High |
| C-01 | Ethylene formation rate | 3 | Partially Supported | Major | Medium |
| C-02 | Ethylene selectivity 73.1 % and 89 % | 3 | Partially Supported | Major | High |
| C-03 | 93 % CO2 conversion | 3 | Contradicted | Major | High |
| C-04 | Products come from CO2 (13C) | 2 | Partially Supported | Minor | Medium |
| C-05 | Controls give no carbon products | 1 | Supported | none | Medium |
| C-06 | Stability over seven cycles | 2 | Partially Supported | Minor | Medium |
| C-07 | Single crystal beats powder because of the (010) node arc | 3 | Unsupported | Major | High |
| C-08 | Surface area of the crystals | 2 | Contradicted | Major | Medium |
| C-09 | Pure-water methane comparison | 1 | Contradicted | Minor | High |
| C-10 | AQE and IQE values | 2 | Unsupported | Major | High |
| C-11 | Outperforms the state of the art | 3 | Unsupported | Minor | Medium |
| C-12 | Time course of the three products | 1 | Partially Supported | Minor | High |
| D-01 | CO2 radical anion seen by spin trapping | 2 | Unsupported | Minor | Medium |
| D-02 | Active hydrogen formation and consumption | 2 | Partially Supported | Minor | Medium |
| D-03 | Reaction intermediates from DRIFTS | 2 | Unsupported | Major | Medium |
| D-04 | Enhanced adsorption of C2 intermediates on the alloy | 2 | Unsupported | Major | High |
| D-05 | Alloy facilitates C-C coupling | 3 | Partially Supported | Major | Medium |
| D-06 | CO desorbs easily so methane is minor | 2 | Contradicted | Major | High |
| D-07 | Which coupling is most favourable | 1 | Contradicted | Minor | High |
| D-08 | Charge redistributes around Pd and Pt | 2 | Partially Supported | Major | Medium |
| D-09 | DFT surfaces follow experiment | 1 | Unsupported | Minor | Medium |
| E-01 | Activity scales with carrier concentration | 3 | Unsupported | Critical | High |
| E-02 | New paradigm of tunable Dirac semimetals | 3 | Unsupported | Critical | Medium |
| E-03 | PtSn4 hosts topological surface states and Dirac node arcs | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu, Wang, Mun et al., Dirac node arcs in PtSn4, Nature Physics 12, 667 (2016) | full_text | confirmed |
| C-002 | Li, Fu, Shi et al., Dirac Nodal Arc Semimetal PtSn4: An Ideal Platform for Understanding Surface Properties and Catalysis for Hydrogen Evolution, Angewandte Chemie International Edition 58, 13107 (2019) | full_text | confirmed |
| C-003 | Kong, Liu, Geng et al., Experimental Demonstration of Topological Catalysis for CO2 Electroreduction, Journal of the American Chemical Society 146, 6536 (2024) | abstract | confirmed |
| C-004 | Boukhvalov, Kuo, Nappini et al., Efficient Electrochemical Water Splitting with PdSn4 Dirac Nodal Arc Semimetal, ACS Catalysis 11, 7311 (2021) | abstract | confirmed |
| C-005 | Zhu, Zhang, Qin et al., Two-dimensional semiconducting SnP2Se6 with giant second-harmonic-generation for monolithic on-chip electronic-photonic integration, Nature Communications 14, 2521 (2023) | full_text | confirmed |
| C-006 | Mun, Ko, Miller et al., Magnetic field effects on transport properties of PtSn4, Physical Review B 85, 035135 (2012) | full_text | confirmed |
| C-007 | Yang, Yu, van der Linden et al., Artificial Photosynthesis over Crystalline TiO2-Based Catalysts: Fact or Fiction?, Journal of the American Chemical Society 132, 8398 (2010) | abstract | confirmed |
| C-008 | Mukhopadhyay, Naeem, Shiva Shanker et al., Local CO2 reservoir layer promotes rapid and selective electrochemical CO2 reduction, Nature Communications 15, 3397 (2024) | full_text | confirmed |
| C-009 | Qureshi, Takanabe, Insights on Measuring and Reporting Heterogeneous Photocatalysis: Efficiency Definitions and Setup Examples, Chemistry of Materials 29, 158 (2017) | abstract | confirmed |
| C-010 | Morales, Gonçalves, Sournia-Saquet et al., Single electron reduction of NHC-CO2-borane compounds, Chemical Science 15, 3165 (2024) | full_text | confirmed |
| C-011 | Luo, Xiao, Chen et al., Origin of the extremely large magnetoresistance in topological semimetal PtSn4, Physical Review B 97, 205132 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- The published journal version was not read (HTTP 403); it may have corrected errors found here.
- Full text not opened for C-003, C-004, C-007, C-009 and C-011 (abstracts only). Repository copies of C-004 and C-007 were blocked by the session's network policy. No finding of Critical severity rests on an abstract alone.
- NIST mass spectra could not be reached, so the fragmentation remark in I-6 is unverified judgement. Metallic radii of Pd and Pt (A-03) are recalled and not checked.
- The Pd0.4 Hall trace of Fig. 1e is bent; its slope depends on the field range used.
- Values read from plots carry the reading uncertainty of embedded 200 dpi images.
- No raw data are available; how any discrepancy arose cannot be told from the paper, and this review does not say.
- References not on the reading list were not opened or record-checked.
