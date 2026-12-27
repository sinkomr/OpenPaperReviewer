# Review of "Experimental Bias-tunable Thermal Rectification in an Al/Mo/n-Si Schottky Heterostructure"

| | |
|---|---|
| Paper | arXiv:2612.16164v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a commercial Al/Mo/n-Si Schottky die conducts heat about 15% less well from Al to Si than the reverse, that forward current changes this, and that it has a Seebeck coefficient near -12 µV/K. The layered structure (Al over Si, with Mo) and a polarity-dependent meter resistance are shown. The thermal conclusions are not. The die sits dry between copper plates, held by tweezers, and is flipped and remounted between directions; heat flow is never measured; and the time constants read as diffusivity are tens of seconds for a part whose diffusion time is milliseconds. Under bias the data do not show a faster response: the rear side warms more slowly, and is colder than without bias at every common time after the start.

**In plain language.** The study tries to show that a tiny electronic chip lets heat through more easily one way than the other. The measurements mostly reflect how the chip was clamped between two copper plates. The claimed speed-up under electric current is not in the plotted data, which show slower heating.

## 2. What the paper establishes

- Al and Mo reflections on the metal side, Si(111) on the other, no unassigned peaks (A-02, A-04).
- Meter resistance is higher in one polarity, in the sense expected for a contact on n-type Si (B-01).
- The plate temperatures follow different curves in the two mountings, with small scatter within a series (C-02, C-04), and a second, hotter series shows a difference of the same sign (C-09).
- The voltage across the stack falls from about 280 to 150 mV during heating at constant current, and the paper rightly does not assign this to the junction alone (D-04).
- The quoted literature rectification values are in their sources (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The transient fit does not give a diffusivity (C-03, D-02)

The half-point τ of a sigmoid fitted to the rear plate temperature is 77 to 90 s. With κ ≈ 101 W/(m K) for doped Si (C-002), and density and heat capacity from memory, the diffusion time L²/α of a 0.46 mm die is about 3.5 ms; a flash half-rise would be about 0.5 ms (method of C-001; coefficient recalled). τ therefore describes heater, plates and contacts, and D ∝ 1/τ does not follow. Calling the value "apparent" does not help: what differs is a time constant of the mounted assembly, and p. 19 itself says the interfaces were disturbed on reversal. τ is also measured between fitted asymptotes, one near 12 °C, below the 24 °C start. The "20% lower" figure (71.7 against 90.1 s) additionally changes direction, mounting and bias at once. Resolution: flash or thermoreflectance, or the same apparatus with a symmetric reference die.

#### I-2: Rectification is not separated from contacts and heating (C-05, C-12, E-04)

The 15% conductivity figure takes equal heat flow for granted; it is not measured. The fits to Fig. 4 put the final cold-plate rise at 46 K in one mounting and 36 K in the other (extrapolated values). If plate losses are linear and the same in both, which is an assumption of this review, the conductance ratio would be 0.67 rather than 0.85. The die's own resistance is about 0.2 K/W, so 40 K across it would need about 200 W; otherwise the drop is across contacts. Figure S2 gives 19.5 and 15.5 K in a hotter run, less than half of Figure 5, which the paper does not discuss; there the Al-to-Si run also settles sooner, the reverse of the Figure 5 time constants. The paper says on p. 19 that contacts may contribute, but concludes on p. 25 that "clear thermal rectification" was demonstrated. With no symmetric control, the data do not show any part of the asymmetry to belong to the specimen, and the claimed coupling of three effects falls with it. Resolution: measured heat flux, a symmetric die, and reversal of heat flow without remounting.

#### I-3: The bias data do not show a faster response or bias tuning (D-01, D-03)

At 90, 180 and 210 s the rear temperature is 39.5, 51.8 and 54.6 °C with current, against 45.0, 62.6 and 65.6 °C without (Figs. 4 and 6, same 24 °C start). It takes 93 s instead of 71 s to reach 40 °C. τ is a midpoint between each fit's own asymptotes. Measured from the real start, half of each run's fitted rise is reached at about 104 s with current and 100 s without, so the biased run is not faster relative to its own final value either. Only one heat direction and one current, not stated, were run, so no rectification under bias exists to be tuned. Joule heating would raise the temperature, so the lower curve points to some other difference between the runs. Resolution: switch the current on and off in one mounting with heater and electrical power logged.

### 3.2 Major

#### I-4: Resistivity ratio of a diode from a multimeter (B-02)

A two-probe meter reading at an unstated test current is not a resistivity; the factor of 4 holds only for that meter setting. A four-wire I-V curve would settle it.

#### I-5: Supporting statements about the thermal runs (C-06, C-08, C-11, E-05)

Heating conditions were not the same in effect: the reconstructed hot-plate temperature is 101 against 89 °C at 210 s. Repeatability is shown within a series, not between Figures 5 and S2. The agreement of the two 15% figures is not a check, since both come from the same runs. The stated platform potential is not supported by these data.

#### I-6: The Seebeck value and its attribution (D-05, D-06)

The -12.4 µV/K slope averages a curve that goes from about -17 to about -2.5 µV/K, sits on a 590 µV offset, and uses a plate ΔT that is mostly across contacts. It is not a specimen coefficient. The sign fits n-type Si; the magnitude is about 55 times below bulk values at up to 7e18 cm⁻³ (C-002), the doping here is unknown, and the cited source [25] concerns lightly doped nanowires (C-004).

## 4. Minor and cosmetic points

- A-01: the Mo layer is not resolved; a dark band about 1 µm wide, like a gap, sits where "Mo" is marked.
- A-03: the Si peak in Fig. 2a is barely visible.
- A-05: 0.44 wt% Mo is not shown to agree with 300 nm of Mo.
- C-01: the run starts near 24 °C, not 12.3 °C.
- C-07: the ΔT time constants are not independent evidence, and their order reverses in Figure S2.
- C-10: contacts may account for all of the asymmetry, not just part.
- D-07: the 590 µV offset is as large as the signal; no blank is shown.
- D-08: slow approach to steady state does not explain curvature of ΔV against ΔT.
- E-02: the values in review [4] were not checked.
- Reference [25] is listed with 12 authors; its record has two (E. Krali, Z. A. K. Durrani) and an erratum. Reference [22] has a wrong author list and article number (record: Sci. Rep. 8, 11352). The title of [21] differs from its record, which reads "Schottky barrier formation in silicon", not "in molybdenum/silicon diodes".
- The text calls cross-section EDS maps Figure S1a and S1b; those are surface maps.

## 6. References

[7], [8], [10], [14], [22] and [24] support the use made of them. [25] supports only the sign of S in n-Si. The specific content used from [4] and [17] could not be judged from abstracts.

## 7. Methods

Sound: XRD and EDS identification, repeated remounting with error bars, stated exclusion of faulty runs. Gaps: no heat-flux measurement, no symmetric control, dry contacts, no physical transient model, unreported heater and bias power, plate-referenced Seebeck data, and an unstated number of specimens in the thermal tests.

## 8. What would settle the open questions

The smallest set for the Critical findings is the first three.

1. Run a symmetric reference die (same size and metallization on both faces) in both orientations.
2. Measure heat flux in both directions and reverse it without remounting.
3. Switch bias on and off at steady state in one mounting, reporting current, voltage and heater power, for both heat directions.
4. Measure diffusivity by flash or thermoreflectance.
5. Take I-V curves and a calibrated Seebeck measurement with thermometry on the die, and measure doping.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: polarity asymmetry | established |
| B-02: resistivity 4x higher in reverse | established in part |
| C-03: diffusivity 15% lower Al to Si | not established |
| C-05: conductivity 15% lower Al to Si | not established |
| C-12: partial thermal rectification | not established |
| D-01: faster response under bias | contradicted |
| D-02: 20% lower than biased case | not established |
| D-03: bias modulates the behaviour | not established |
| D-05: Seebeck about -12 µV/K | established in part |
| D-06: consistent with heavily doped n-Si | established in part |
| E-04: coupling demonstrated | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Specimen identity and layers | 1 | Partially Supported | Minor | Medium |
| A-02 | XRD: Al and Mo on the metal side | 1 | Supported | none | High |
| A-03 | XRD: weak Si peak through the coating | 1 | Partially Supported | Cosmetic | Medium |
| A-04 | No secondary phases; no large-scale intermixing | 1 | Supported | none | Medium |
| A-05 | XRF composition and its reading | 1 | Unsupported | Minor | Low |
| B-01 | Polarity asymmetry of the resistance | 1 | Supported | none | Medium |
| B-02 | Resistivity ratio of about four | 1 | Partially Supported | Major | High |
| C-01 | Initial Al-side temperature | 1 | Contradicted | Minor | High |
| C-02 | Rear-side response differs between the two mountings | 1 | Supported | none | High |
| C-03 | Apparent diffusivity 15% lower Al to Si | 2 | Unsupported | Critical | High |
| C-04 | Larger temperature drop Al to Si | 1 | Supported | none | High |
| C-05 | Apparent conductivity 15% lower Al to Si | 2 | Unsupported | Critical | High |
| C-06 | Heating conditions unchanged on flipping | 1 | Partially Supported | Major | Medium |
| C-07 | Slower approach to steady state | 2 | Unsupported | Minor | Medium |
| C-08 | Reproducible steady-state response | 1 | Partially Supported | Major | High |
| C-09 | Higher-temperature runs show a similar reduction | 1 | Supported | none | Medium |
| C-10 | Contacts may contribute | 2 | Partially Supported | Minor | High |
| C-11 | Agreement of D and κ reductions | 2 | Unsupported | Major | Medium |
| C-12 | Partial thermal rectification of the heterostructure | 2 | Unsupported | Critical | High |
| D-01 | Faster response under forward bias | 2 | Contradicted | Critical | Medium |
| D-02 | Unbiased Al to Si 20% below biased Si to Al | 2 | Unsupported | Critical | High |
| D-03 | Bias modulates the directional transport (bias-tunable rectification) | 3 | Unsupported | Critical | High |
| D-04 | Bias voltage falls with heating | 1 | Supported | none | High |
| D-05 | Negative effective Seebeck coefficient of about -12 µV/K | 1 | Partially Supported | Major | High |
| D-06 | Response consistent with heavily doped n-Si | 1 | Partially Supported | Major | Medium |
| D-07 | Offset attributed to the measurement system | 1 | Unsupported | Minor | High |
| D-08 | Flattening as approach to steady state | 1 | Unsupported | Minor | Medium |
| E-01 | Cited examples of rectification | 1 | Supported | none | High |
| E-02 | Comparable values in reviews | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Prior work centres on boundary resistance | 1 | Supported | none | Medium |
| E-04 | Demonstrated coupling of rectification, thermoelectricity and heat transport | 2 | Unsupported | Critical | High |
| E-05 | Platform potential | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Parker, Jenkins, Butler, Abbott, Flash Method of Determining Thermal Diffusivity, Heat Capacity, and Thermal Conductivity, J. Appl. Phys. 32, 1679-1684 (1961) | abstract | confirmed |
| C-002 | Hase et al., Determination of Seebeck coefficient originating from phonon-drag effect using Si single crystals at different carrier densities, Sci. Rep. 13, 13463 (2023) | full_text | confirmed |
| C-003 | Chiu, Wu, Huang, Chien, Chang, Detecting thermal rectification, AIP Advances 6, 121901 (2016) | abstract | confirmed |
| C-004 | Krali, Durrani, Seebeck coefficient in silicon nanowire arrays, Appl. Phys. Lett. 102, 143102 (2013) | abstract | confirmed |
| C-005 | Hamaoui et al., Electronic contribution in heat transfer at metal-semiconductor and metal silicide-semiconductor interfaces, Sci. Rep. 8, 11352 (2018) | full_text | confirmed |
| C-006 | Pompidou et al., Influence of electrical properties on thermal boundary conductance at metal/semiconductor interface, J. Appl. Phys. 139, 025302 (2026) | abstract | confirmed |
| C-007 | Kano, Inoue, Matsuno, Takayanagi, Molybdenum-Silicon Schottky Barrier, J. Appl. Phys. 37, 2985-2987 (1966) | abstract | confirmed |
| C-008 | Malik, Fobelets, A review of thermal rectification in solid-state devices, J. Semicond. 43, 103101 (2022) | abstract | confirmed |
| C-009 | Kobayashi, Teraoka, Terasaki, An oxide thermal rectifier, Appl. Phys. Lett. 95, 171905 (2009) | full_text | confirmed |
| C-010 | Tian et al., A Novel Solid-State Thermal Rectifier Based On Reduced Graphene Oxide, Sci. Rep. 2, 523 (2012) | full_text | confirmed |
| C-011 | Shrestha et al., Dual-mode solid-state thermal rectification, Nat. Commun. 11, 4346 (2020) | full_text | confirmed |
| C-012 | Roberts, Walker, A review of thermal rectification observations and models in solid materials, Int. J. Therm. Sci. 50, 648-662 (2011) | metadata | unverified |
| C-013 | Li et al., Colloquium: Phononics: Manipulating heat flow with electronic analogs and beyond, Rev. Mod. Phys. 84, 1045-1066 (2012) | metadata | unverified |
| C-014 | Martin, Tritt, Uher, High temperature Seebeck coefficient metrology, J. Appl. Phys. 108, 121101 (2010) | abstract | confirmed |
| C-015 | Dames, Solid-State Thermal Rectification With Existing Bulk Materials, J. Heat Transfer 131, 061301 (2009) | metadata | unverified |
| C-016 | Starr, The Copper Oxide Rectifier, Physics 7, 15-19 (1936) | metadata | unverified |
| C-017 | Chang et al., Solid-State Thermal Rectifier, Science 314, 1121-1124 (2006) | metadata | unverified |
| C-018 | Wehmeyer et al., Thermal diodes, regulators, and switches: Physical mechanisms and potential applications, Appl. Phys. Rev. 4, 041304 (2017) | metadata | unverified |
| C-019 | Swartz, Pohl, Thermal boundary resistance, Rev. Mod. Phys. 61, 605-668 (1989) | metadata | unverified |
| C-020 | Cahill et al., Nanoscale thermal transport. II. 2003-2012, Appl. Phys. Rev. 1, 011305 (2014) | metadata | unverified |
| C-021 | Monachon, Weber, Dames, Thermal Boundary Conductance: A Materials Science Perspective, Annu. Rev. Mater. Res. 46, 433-463 (2016) | metadata | unverified |
| C-022 | Wu et al., A comparative study of interfacial thermal conductance between metal and semiconductor, Sci. Rep. 12, 19907 (2022) | metadata | unverified |
| C-023 | Yang et al., Thermal Interface Conductance Between Aluminum and Silicon by Molecular Dynamics Simulations, J. Comput. Theor. Nanosci. 12, 168-174 (2015) | metadata | unverified |
| C-024 | Sze, Ng, Physics of Semiconductor Devices, 3rd ed., Wiley (2006) | none | unverified |
| C-025 | Simeonov, Kafedjiiska, Guerassimov, Preparation of Mo/Si Schottky barriers by chemical vapour deposition of molybdenum onto epitaxial silicon substrates, Thin Solid Films 115, 291-298 (1984) | metadata | unverified |
| C-026 | Mullins, Brunnschweiler, The effects of sputtering damage on the characteristics of molybdenum-silicon Schottky barrier diodes, Solid-State Electron. 19, 47-50 (1976) | metadata | unverified |
| C-027 | Timpa et al., Role of metal contacts on the electric and thermoelectric response of hBN/WSe2 based transistors, J. Appl. Phys. 130, 185102 (2021) | metadata | unverified |
| C-028 | Timpa et al., Publisher's Note: Role of metal contacts on the electric and thermoelectric response of hBN/WSe2 based transistors, J. Appl. Phys. 130, 249902 (2021) | metadata | unverified |
| C-029 | Karaca, Yildiz, Tataroglu, Investigation of Electrical Behavior of Au/Ti/AlN/Si Schottky Diode via Gaussian Distribution Barrier Modeling, ACS Omega 10, 54520-54534 (2025) | metadata | unverified |
| C-030 | Fonash, Ashok, Singh, Effect of ion-beam sputter damage on Schottky barrier formation in silicon, Appl. Phys. Lett. 39, 423-425 (1981) | metadata | unverified |
| C-031 | Karaca, Yildiz, Tataroglu, Correction to "Investigation of Electrical Behavior of Au/Ti/AlN/Si Schottky Diode via Gaussian Distribution Barrier Modeling", ACS Omega 11, 62294 (2026) | metadata | unverified |
| C-032 | Krali, Durrani, Erratum: Seebeck coefficient in silicon nanowire arrays, Appl. Phys. Lett. 103, 039903 (2013) | metadata | unverified |

## Appendix C: Limits of this review

- Vishay's site, ASTM's store and some other hosts were not reachable; the device datasheet was not read.
- [4], [14], [17], [24], [25] were read as abstracts only; [18] and most background references were not read; their records, apart from the book [18], were looked up, which is why the sources table lists them as unverified. The contents of the notices on [23], [25] and [26] were not read.
- Raw data are not public; plotted values were read by eye (about ±0.5 K, ±10 µV).
- The flash half-rise coefficient, the expected Seebeck range of degenerately doped Si, Si density and heat capacity, the Al conductivity, areal densities and a typical metal-Si boundary conductance are recalled values used for order-of-magnitude estimates only.
