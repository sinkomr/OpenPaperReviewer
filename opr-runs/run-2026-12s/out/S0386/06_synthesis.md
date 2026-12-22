# Review of "Synergistic Graphene and PEDOT:PSS Layers on Silicon for Enhanced Efficiency and Stability in Schottky Junction Solar Cells"

| | |
|---|---|
| Paper | arXiv:2610.21563v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that putting PEDOT:PSS on graphene/n-Si gives an 8.52 % cell (graphene alone 4.56 %, PEDOT:PSS alone 7.46 %) that keeps about 90 % of its efficiency after 75 days, and credits this to the two layers' complementary roles. The measured contrasts are real in the plotted curves: a large fill-factor gain over graphene/n-Si, and far better retention than PEDOT:PSS/n-Si. The advantage over PEDOT:PSS/n-Si is not established. It comes entirely from a short-circuit current that the paper's own quantum-efficiency spectra do not reproduce: those give about 21 mA/cm2 for both cells, against 33.0 and 28.9 from the J-V curves. That is the most important finding. The graphene impermeability mechanism and the p-doping are offered without a measurement that tests them, and the tabulated ideality and barrier of the trilayer do not follow from the plotted fits. Each device type is shown once.

**In plain language.** Adding a thin conducting-polymer coating clearly improved the graphene solar cell, and the version with graphene aged much better than the one without. But two of the paper's own measurements disagree about how much current the cells make, so the claim that the combined cell beats the polymer-only cell is not shown. Why graphene protects the cell was not tested.

## 2. What the paper establishes

- Three device types were built and imaged (A-01, A-02); graphene was of low disorder before annealing (A-04, in part).
- The trilayer cell has a much higher fill factor and efficiency than the graphene cell (B-03), and PEDOT:PSS lowers series resistance (D-04).
- PEDOT:PSS acts as an antireflection layer, seen in both reflectance and EQE (C-02, C-04).
- Over 75 days at 20-30 % humidity the PEDOT:PSS/n-Si cell kept about 29 % and the trilayer about 90 % (E-01, E-02).
- The trilayer has a higher shunt resistance and lower dark leakage than PEDOT:PSS/n-Si (D-06; D-05 in part).
- Done well: two matched reference structures, day-1 and day-75 curves shown with a full parameter table, stated storage conditions, and series resistances that reproduce from the plot.

## 3. Main problems

### 3.1 Critical

#### I-1: The current from J-V is not reproduced by EQE, and with it the advantage over PEDOT:PSS/n-Si (B-02, B-04, B-05)

Integrating Fig. 4a over the AM1.5G spectrum [C-016] gives 20.3, 20.7 and 21.0 mA/cm2 for the graphene, PEDOT:PSS and trilayer cells (400-1100 nm; at most 1.4 more below 400 nm). The J-V values are 28.2, 28.9 and 33.0. The trilayer and PEDOT:PSS cells have the same product FF x Voc (0.258 V), so their efficiency difference is entirely the 14 % current difference, while the EQE integrals differ by only about 1-3 %. With EQE currents the efficiencies would be about 3.3, 5.3 and 5.4 %. The gain over graphene/n-Si survives, through fill factor; the 8.52 % value and the 17 % current gain are not corroborated. Possible causes, none tested: collection from outside the 2.5 mm window (no aperture mask stated, and the films extend over the oxide), lamp intensity or spectrum, or EQE calibration. In the authors' favour, J-V is the direct 1-sun measurement, EQE taken without bias light can read low, and the trilayer current is still higher at day 75. But the shortfall would have to differ between the two coated cells by about 11 %, which nothing shows, and day 75 is the same cell and area. A masked J-V with calibrated lamp, EQE agreement and several devices would settle it.

### 3.2 Major

#### I-2: Impermeability of graphene is asserted, not tested (E-03)

Retention is much better with graphene, but no water, permeation or humidity-variation measurement was made, and storage was at low humidity. The trilayer's series resistance still tripled, about as much in absolute terms as in PP/n-Si, while only PP/n-Si's ideality degraded, which favours some protection of the junction. A graphene/oxide/Si junction that simply does not depend on the polymer/Si interface would give the same result. CVD graphene has been reported to fail as a long-term oxidation barrier on copper [C-004].

#### I-3: p-type doping inferred from a 2D shift alone (C-01)

The two traces are from bare-Si and oxide regions of a sample, the G peak (covered by polymer bands) is not analysed, and strain [C-005] and annealing [C-006] also shift the 2D peak.

#### I-4: Diode ideality and barrier do not follow from the plots (B-09, B-10, D-08)

The trilayer guide line in Fig. 2b gives n about 1.9 and barrier about 0.79 V, not 1.51 and 0.84 V; the best window of the plotted points gives about 1.7 and 0.82 V. The lines are labelled guides to the eye and no fit window is stated. As a check, the Cheung intercepts in Fig. 2c [C-008], which the paper does not use for n, give about 3.1, 1.8 and 3.7 for graphene, PEDOT:PSS and trilayer, the reverse of the table's ranking. The inference that the graphene/Si junction governs the trilayer, and the "high-quality" contact, rest on these values. The series resistances do reproduce.

#### I-5: Recombination is inferred from open-circuit transients that may be RC discharge (D-01, C-05, D-05)

The TPV times follow the order of the zero-bias resistances, as capacitive discharge would [C-007]. The explanation of the PEDOT:PSS cell's lower current by recombination is also not reflected in EQE. Lower dark leakage in the trilayer is shown.

#### I-6: Leakage resistance is offered as proof of impermeability (D-07)

Impedance at zero bias on fresh cells measures electrical resistance, not water transport.

#### I-7: Scope of the concluding statements (F-03, F-04)

"High-efficiency" and the isolation of graphene's separate functions rest on three single devices that differ in several respects at once.

## 4. Minor and cosmetic points

- A monolayer and its conformality cannot be seen in the SEM images (A-03).
- I2D/IG of 1.3 is below the "close to 2" the text itself names; devices use the annealed film with ID/IG about 0.5 (A-04).
- Raman band presence does not show "high structural quality" (A-06).
- n for the reference cells depends on method (B-01, B-07, B-08).
- The compensation explanation for an unchanged barrier is untested (B-11).
- Reflectance axis has no numbers (C-03).
- Fig. 3 caption swaps TPV and TPC; TPV times are unfitted (D-02); "three orders of magnitude" is not true for the PEDOT:PSS cell (D-03).
- Introduction: ref [31] reports 60 % retained after 300 h, not more than 60 % lost (F-01). The source of "about 17 %" is unclear within a nine-reference block, one of which is a computational study of stacking (F-02).
- Moisture as the cause of the PEDOT:PSS cell's loss is not tested (E-04).
- The paper's 93 % retention for graphene/n-Si is above the 80 % in ref [9] (E-05).
- Table S1 trilayer Voc 0.48 V disagrees with its own efficiency; 0.47 V fits (Topic 6, E-02).

## 6. References

Ref [31] contradicts the degradation figure it is cited for. Ref [9] supports the ideality statement and only partly the stability comparison. Ref [12] supports the MΩ shunt resistance. Ref [25] does not support the efficiency statement it is grouped under. Refs [22], [32], [39] and [42] could not be read far enough to judge. Schriver et al. [C-004] is relevant and not cited.

## 7. Methods

J-V calibration (Topic 1), replication (Topic 2), diode extraction (Topic 3, series resistance sound), Raman doping analysis (Topic 4), transients (Topic 5), ageing (Topic 6, conditions and data well reported, mechanism untested), and availability (Topic 7).

## 8. What would settle the open questions

1. Aperture-masked J-V under a calibrated simulator, with calibrated EQE integrating to the same Jsc, on several devices of each type. (Settles the Critical finding.)
2. Humidity-controlled ageing with replicates, plus a water-uptake or permeation test on the transferred graphene.
3. C-V barrier heights and diode fits with stated windows.
4. G and 2D Raman maps before and after coating.
5. TPV against bias-light intensity with measured capacitance.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: trilayer efficiency | established in part |
| B-03: better than Gr/n-Si | established |
| B-04: better than PP/n-Si too | not established |
| B-05: origin of gain | established in part |
| C-01: p-type doping | established in part |
| C-02: antireflection | established |
| D-04: conductivity enhancer | established |
| D-05: graphene suppresses losses | established in part |
| E-01: PP/n-Si loses efficiency | established |
| E-02: trilayer retains 90 % | established |
| E-03: impermeable barrier | established in part |
| F-03: effective strategy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three device types | 1 | Supported | none | High |
| A-02 | polymer thickness | 1 | Supported | none | Medium |
| A-03 | graphene seen in SEM | 1 | Unsupported | Minor | Medium |
| A-04 | crystalline monolayer | 1 | Partially Supported | Minor | Medium |
| A-05 | residue carbonisation | 1 | Supported | none | Medium |
| A-06 | polymer quality | 1 | Unsupported | Minor | Medium |
| B-01 | Gr/n-Si reference performance | 1 | Partially Supported | Minor | Medium |
| B-02 | trilayer efficiency | 2 | Partially Supported | Major | Medium |
| B-03 | better than Gr/n-Si | 1 | Supported | none | Medium |
| B-04 | better than PP/n-Si too | 2 | Unsupported | Critical | Medium |
| B-05 | origin of gain | 2 | Partially Supported | Major | Medium |
| B-06 | lower Voc | 1 | Supported | none | High |
| B-07 | Gr/n-Si diode parameters | 1 | Partially Supported | Minor | Medium |
| B-08 | PP/n-Si diode parameters | 1 | Partially Supported | Minor | Medium |
| B-09 | trilayer diode parameters | 2 | Unsupported | Major | Medium |
| B-10 | barrier set by Gr/n-Si | 2 | Unsupported | Major | Medium |
| B-11 | compensation | 2 | Unsupported | Minor | High |
| C-01 | p-type doping | 2 | Partially Supported | Major | Medium |
| C-02 | antireflection | 1 | Supported | none | High |
| C-03 | 5 % reflectance | 1 | Cannot Evaluate | Minor | High |
| C-04 | EQE enhanced | 1 | Supported | none | Medium |
| C-05 | Jsc difference from recombination | 2 | Unsupported | Major | Medium |
| D-01 | decay times as lifetimes | 2 | Unsupported | Major | Medium |
| D-02 | TPV times | 1 | Partially Supported | Minor | Medium |
| D-03 | three orders of magnitude | 1 | Contradicted | Minor | High |
| D-04 | conductivity enhancer | 1 | Supported | none | Medium |
| D-05 | graphene suppresses losses | 2 | Partially Supported | Major | Medium |
| D-06 | shunt resistances | 1 | Supported | none | High |
| D-07 | leakage as evidence of impermeability | 2 | Unsupported | Major | High |
| D-08 | conformal vdW contact | 2 | Partially Supported | Major | Medium |
| E-01 | PP/n-Si loses efficiency | 1 | Supported | none | High |
| E-02 | trilayer retains 90 % | 2 | Supported | none | Medium |
| E-03 | impermeable barrier | 2 | Partially Supported | Major | Medium |
| E-04 | moisture cause in PP/n-Si | 1 | Unsupported | Minor | Medium |
| E-05 | Gr/n-Si stable, as reported | 1 | Partially Supported | Minor | Medium |
| F-01 | PP/n-Si loses >60 % in 300 h | 1 | Contradicted | Minor | Medium |
| F-02 | prior PP/n-Si efficiencies | 1 | Cannot Evaluate | Minor | Low |
| F-03 | effective strategy | 2 | Partially Supported | Major | Medium |
| F-04 | functions isolated | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Geng et al., Air-stable silicon hybrid solar cells constructed via hydrophobic polymer film, Journal of Materiomics 11, 100935 (2025) | abstract | confirmed |
| C-002 | Teraoka and Im, Stability and degradation mechanisms in pristine single- and double-layer graphene/n-Si Schottky junction solar cells, Jpn. J. Appl. Phys. 65, 125001 (2026) | abstract | confirmed |
| C-003 | Teraoka, Ono and Im, Capacitance characterization of graphene/n-Si Schottky junction solar cell with MOS capacitor, Mater. Res. Express 10, 085602 (2023) | full_text | confirmed |
| C-004 | Schriver et al., Graphene as a long-term metal oxidation barrier: worse than nothing, ACS Nano 7, 5763 (2013) | abstract | confirmed |
| C-005 | Lee et al., Optical separation of mechanical strain from charge doping in graphene, Nat. Commun. 3, 1024 (2012) | full_text | confirmed |
| C-006 | Lin et al., Graphene annealing: how clean can it be?, Nano Lett. 12, 414 (2012) | abstract | confirmed |
| C-007 | Kiermasch et al., Revisiting lifetimes from transient electrical characterization of thin film solar cells, Energy Environ. Sci. 11, 629 (2018) | abstract | confirmed |
| C-008 | Cheung and Cheung, Extraction of Schottky diode parameters from forward current-voltage characteristics, Appl. Phys. Lett. 49, 85 (1986) | abstract | confirmed |
| C-009 | Suhail et al., Reduction of polymer residue on wet-transferred CVD graphene surface by deep UV exposure, Appl. Phys. Lett. 110, 183103 (2017) | abstract | confirmed |
| C-010 | Cabaleiro-Lago and Rodríguez-Otero, On the nature of σ–σ, σ–π, and π–π stacking in extended systems, ACS Omega 3, 9348 (2018) | abstract | confirmed |
| C-011 | Guo, Baumgarten and Müllen, Designing π-conjugated polymers for organic electronics, Prog. Polym. Sci. 38, 1832 (2013) | metadata | unverified |
| C-012 | Liu et al., Effects of different interface on the stability of hybrid heterojunction solar cells, Sol. Energy Mater. Sol. Cells 264, 112624 (2024) | metadata | unverified |
| C-013 | Xiao et al., Enhancing the efficiency and stability of organic/silicon solar cells using graphene electrode and double-layer anti-reflection coating, Solar Energy 234, 111 (2022) | metadata | unverified |
| C-014 | Punia et al., Fabrication of low-cost and efficient PEDOT:PSS-silicon hybrid heterojunction solar cell via tailoring the organic layer thickness, J. Mater. Sci.: Mater. Electron. 35, 42 (2024) | metadata | unverified |
| C-015 | Zimmermann et al., Erroneous efficiency reports harm organic solar cell research, Nat. Photonics 8, 669 (2014) | metadata | unverified |
| C-016 | ASTM G173-03 AM1.5 reference spectrum, as distributed in pvlib 0.16.2 (pvlib.spectrum.get_reference_spectra) | full_text | confirmed |
| C-017 | Jing, Fukasawa and Okuzaki, Origin of different electrical conductivities in PEDOT:PSS, Jpn. J. Appl. Phys. 62, 121003 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Unverified sources: C-011, C-012, C-013, C-014, C-015. The ad hoc J-V checklist items are unverified judgement. Several publisher and repository hosts were not reachable.
- Most references were checked only as records; ref [5] could not be checked (rate limit).
- EQE, Raman, diode-plot and transient values were read from the embedded figure images; uncertainties are given where used.
- No raw data are available. Aperture use, device count, simulator and EQE calibration are unknown.
