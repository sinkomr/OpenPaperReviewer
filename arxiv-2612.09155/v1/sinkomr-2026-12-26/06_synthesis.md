# Review of "Direct utilization of uncontrolled-combustion rice husk ash as a clinker-reducing filler in Portland cement"

| | |
|---|---|
| Paper | arXiv:2612.09155, v1 |
| Notices on the paper | none found (arXiv listing checked) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds as-received boiler rice husk ash to ordinary Portland cement at 5-30 wt% and measures fresh properties, strength, water absorption and electrical behaviour. The main strength results stand: 28-day mortar strength falls from 46.44 to 31.80 MPa at 30 % ash, stays at 35.41 MPa at 25 %, and reaches 37.75 MPa at 30 % with superplasticizer. Three headline statements need narrowing. The largest problem is in the electrical data: DC resistivity and impedance on the pastes disagree by factors of 8 to 12 000. No finding removes the paper's main conclusion that the ash has potential as a cement replacement where lower strength and higher water uptake are acceptable.

**In plain language.** Replacing up to a quarter of cement with this waste ash keeps a usable strength, though the material soaks up much more water. The paper's explanation that the ash mainly helps as a filler has not been tested. Several measured numbers, especially the electrical ones, do not agree with each other and need to be rechecked.

## 2. What the paper establishes

- The ash is rich in silica (69.6 wt% by XRF) and contains crystalline cristobalite and some quartz, with an amorphous part of unmeasured size (A-01, A-02, A-03). It shows some reactivity with lime (A-07).
- Water demand rises and setting times shorten with ash content; superplasticizer holds water demand at 27-30 % and lengthens setting (B-01, B-03, B-04).
- Strength falls and water absorption rises with ash content; superplasticizer raises strength and lowers absorption at high ash content (C-01, C-02, C-06, C-07, C-08). The 25 % blend sits at the linear dilution value, 34.83 MPa, within its error (C-03).
- Heating raises paste resistivity by orders of magnitude, so conduction is moisture-assisted (E-03, E-05).
- After drying, the OPC and OR25 pastes without superplasticizer read the same at 28 days, and OR25 no longer reads higher at either age (E-02).
- The conditional statement of potential is supported (F-02, F-04).

Done well: a full replacement series at three ages with and without superplasticizer, mix proportions tabulated in full, a heat-treatment XRD series for comparison, and two electrical methods.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: DC and impedance results on the pastes do not agree (E-01)

OR25 reads higher than OPC by both methods, but by 48 times in DC (Fig. 7a) and 19 times in impedance (Fig. 8). Using the stated block size (4.064 × 2.54 × 1.52 cm), ρ = R·A/L with A/L between 0.95 and 6.8 cm for electrodes spanning any pair of faces (the embedded meshes are not dimensioned). The impedance values then exceed the DC resistivities by 21-150 times (OPC), 8-60 times (OR25), 340-2400 times (OR25+SP) and 1700-12000 times (OPC+SP). The factor differs between samples, so one geometry or unit slip cannot account for it. For OPC with and without superplasticizer the two methods even give opposite trends (also E-04). The paper mentions moisture and electrode polarization as possible reasons for the OPC contrast but does not test them. The assumption here is that all samples had the same geometry in both methods. For OPC and OR25 without superplasticizer both methods agree that OR25 reads higher; because moisture content is not controlled, which the paper itself suggests as a cause of the OPC reversal, this is not yet secured as a material difference. Saturation state, electrode area and spacing are not given. DC and impedance on the same saturated blocks, with replicates and a reference resistor, would settle it.

#### I-2: The insoluble-residue values cannot all be right (B-02)

A 5 % ash blend can have at most 0.95 × 2.8 + 0.05 × 100 = 7.7 % insoluble residue, even if the ash were wholly insoluble. Table II gives 10.25 % for OR5. The other blends imply ash residues from 48 to 93 %, and the OR30 value equals the sieve residue printed beside it. The rise with ash is credible; the numbers quoted in the abstract and conclusion need remeasurement, including the OPC value.

#### I-3: The filler explanation is not tested (C-05)

Without superplasticizer the strength efficiency is 1.04, 1.07, 1.13, 1.13, 1.02, 0.98 for 5-30 % ash. The same formula applied to the superplasticizer series (Fig. 6d, not done in the paper) gives 0.95, 0.99, 0.96, 0.98, 1.02, 1.08: no excess over dilution from 5 to 20 %. Water/binder and superplasticizer dose both change with ash content, and there is no inert-filler reference. The superplasticizer series has nearly constant water/binder up to 25 % and shows an excess only at 30 % (1.08). So retention above dilution is not consistent between the series, and whether it comes from filling or reaction is open. An inert quartz series of matched fineness would decide it.

## 4. Minor and cosmetic points

- Figs 7(c) and (d) disagree for 28-day OR25+SP at 250 °C: about 6 × 10⁹ against 1.68 × 10⁸ Ω·cm, a factor of about 35 (E-06). Plot the raw values. The abstract's "comparable" after drying refers to OPC and OR25 without superplasticizer and is supported (E-02).

![Fig. 7(c) and (d) of the paper](figures/fig7cd.jpg)

*What to look at: the yellow OR25+SP curve at 250 °C in (c) against the yellow 28-day bar in (d). From Fig. 7 of Ansari et al., arXiv:2612.09155v1; cropped to panels (c, d) and the caption.*

- TGA: OPC loses about 10 % against an XRF LOI of 2.63 % (A-04), and OR25 loses 4.2 % where the 75:25 mix of the two other curves gives 8.4 % (A-05). State specimen state and atmosphere.
- Fig. 4 EDS: the oxygen peak near 0.52 keV is labelled Ca, oxygen is missing from the table, and Si is given as 72.2 wt%, above the 46.7 wt% of pure silica (D-05).

![EDS spectrum from Fig. 4](figures/fig4_eds.png)

*What to look at: the tall peak near 0.5 keV labelled "Ca". From Fig. 4 of Ansari et al., arXiv:2612.09155v1; cropped to the EDS spectrum.*

- Table III: the row for [43] reports a 3.28 % strength gain at 20 % ash, where the source reports a 5.39 % loss at 28 days and quotes 3.28 % for its 10 % mix. The row for [45] appears to give a range's upper value at the wrong replacement level and a relative reduction as an absorption; the [39] mixes also contained 10 % micro-silica; "This work" is listed as burnt at 500 °C, which the text says cannot be known (F-03).
- Lime reactivity: the threshold is not stated, and [34] is titled as a different standard from the test method named (A-06).
- FTIR does not show a band specific to cristobalite (D-02, low confidence).
- SEM images taken under different settings do not show a compactness difference (D-04).
- The equivalent-circuit fit misses the blend spectra and no parameters are given (E-07); the impedance rise with ash is seen only without superplasticizer (E-08).
- Water absorption of 20.36 % implies about 15 % or more air voids in OR30 mortar (assumed densities); report density and air content (C-01).
- OR30 without superplasticizer is below the 33 MPa line in Fig. 6(a). The paper should also say which of the two standards named in the caption applies to these blends; neither could be opened here.
- OR25 XRF differs from the 75:25 average of its parents (Al2O3 7.92 against 6.74 %).
- The number of specimens and meaning of error bars are not stated.
- References: [21] and [40] are one article under different first authors and years; [25] is IS 650 but cited for IS 269:2015; [2] omits the record's first author. Earlier work on uncontrolled-combustion ash, such as Almutlaqah et al. (2025), is not cited.

## 6. References

DOI records of 52 references matched. [2] and [21] mismatched. [24] and [46] carry errata and [9] two corrections. Publisher and repository hosts were mostly blocked in this run, so apart from [43], read in full from PubMed Central, deep dives rest on abstracts or records: [52] supports the general point on conditioning; [45] does not support its Table III entries as read from the abstract; [43] contradicts its Table III entry; [39] could not be checked at the values cited; [40] supports the general statement; [24] and [55] were not readable.

## 7. Methods

- Characterization: the XRD series is informative; TGA and EDS conflict with XRF.
- Fresh and physical tests: water contents and consistency agree; insoluble residue does not pass mass balance.
- Strength: a thorough series with full mix table; water and admixture dose are not matched and there is no inert reference.
- Electrical: two methods, which disagree; conditions not stated.
- Statistics: replicate number and error definition absent; data only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. DC and impedance on the same saturated blocks with stated geometry, replicates and a reference resistor (I-1).
2. Repeat insoluble residue for ash, OPC and blends (I-2).
3. Inert-filler series at matched water/binder, plus portlandite or bound-water measurement (I-3).
4. TGA with stated protocol; re-quantified EDS; raw values behind Fig. 7; corrected Table III.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 69.6 % SiO2, LOI 11.75 % | established |
| A-02: cristobalite and quartz present | established |
| B-01: normal consistency rises | established |
| B-02: insoluble residue 2.8 to 16.43 % | established in part |
| C-01: absorption 2.73 to 20.36 % | established |
| C-02: strength 46.44 to 31.80 MPa | established |
| C-03: 25 % blend near dilution value | established |
| C-05: substantial filler contribution | established in part |
| C-06: 37.75 MPa at 30 % with SP | established |
| C-07: absorption falls to 13.5 % | established |
| E-01: OR25 wet resistivity higher | established in part |
| E-02: comparable after drying | established |
| E-03: moisture-assisted transport | established |
| F-04: potential where trade-offs acceptable | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SiO2 and LOI of the ash | 1 | Supported | none | Medium |
| A-02 | Cristobalite and quartz in the ash | 1 | Supported | none | High |
| A-03 | Thermal history of the ash | 1 | Supported | none | Medium |
| A-04 | OPC loses most mass in TGA | 1 | Partially Supported | Minor | High |
| A-05 | OR25 TGA as a combination of constituents | 1 | Contradicted | Minor | High |
| A-06 | Lime reactivity against the standard | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Ash retains some reactivity | 1 | Supported | none | Medium |
| B-01 | Normal consistency rises | 1 | Supported | none | High |
| B-02 | Insoluble residue rises from 2.8 to 16.43 % | 1 | Partially Supported | Major | High |
| B-03 | Setting times shorten | 1 | Supported | none | High |
| B-04 | Superplasticizer limits water demand and lengthens setting | 1 | Supported | none | High |
| C-01 | Water absorption rises to 20.36 % | 1 | Supported | none | Medium |
| C-02 | 28-day strength falls to 31.80 MPa | 1 | Supported | none | High |
| C-03 | 25 % blend is close to the dilution value | 1 | Supported | none | High |
| C-04 | Possible causes of strength retention | 2 | Partially Supported | Minor | High |
| C-05 | Substantial filler contribution | 2 | Partially Supported | Major | Medium |
| C-06 | 30 % with SP reaches 37.75 MPa | 2 | Supported | none | High |
| C-07 | Absorption falls to 13.5 % with SP | 1 | Supported | none | High |
| C-08 | Recovery attributed to water reduction | 1 | Supported | none | Medium |
| D-01 | Cristobalite reflection grows with ash content | 1 | Supported | none | Medium |
| D-02 | Cristobalite bands in FTIR | 1 | Unsupported | Minor | Low |
| D-03 | EDS composition of the ash | 1 | Supported | none | Medium |
| D-04 | SP specimens are more compact | 2 | Unsupported | Minor | Medium |
| D-05 | EDS quantification of OR25+SP | 1 | Contradicted | Minor | High |
| E-01 | Wet resistivity of OR25 against OPC | 2 | Partially Supported | Major | Medium |
| E-02 | Comparable after drying | 2 | Supported | none | Medium |
| E-03 | Moisture-assisted ionic transport | 1 | Supported | none | Medium |
| E-04 | SP lowers wet resistivity | 2 | Partially Supported | Minor | High |
| E-05 | Dried values are far above wet values | 1 | Supported | none | High |
| E-06 | Temperature dependence in panels (b-d) | 1 | Contradicted | Minor | High |
| E-07 | Two R-CPE equivalent-circuit fit | 1 | Partially Supported | Minor | High |
| E-08 | Impedance rises with ash | 1 | Partially Supported | Minor | High |
| F-01 | Gap in knowledge on uncontrolled ash | 1 | Supported | none | Medium |
| F-02 | Potential for substantial replacement | 2 | Supported | none | Medium |
| F-03 | Literature comparison table | 1 | Contradicted | Minor | High |
| F-04 | Potential as a filler where trade-offs are acceptable | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Spragg et al. 2013 | abstract | confirmed |
| C-002 | Zareei et al. 2017 | abstract | confirmed |
| C-003 | Noaman et al. 2022 | abstract | confirmed |
| C-004 | Almutlaqah et al. 2025 | abstract | corrected |
| C-005 | Endale et al. 2022 | abstract | confirmed |
| C-006 | Xu et al. 2012 | metadata | unverified |
| C-007 | Gastaldini et al. 2009 | metadata | unverified |
| C-008 | Cyr et al. 2006 | metadata | unverified |
| C-009 | Hasan et al. 2022 | full_text | confirmed |

## Appendix C: Limits of this review

- Publisher, repository and standards hosts were blocked, so only one outside source (Hasan et al. 2022) was read in full. IS 269, IS 1489, IS 1727 and IS 3812 were not read.
- [24], [55] and Cyr et al. were reached only as records; no finding rests on them. The FTIR remark on cristobalite bands is from recollection.
- Values read from plots carry about ±1 MPa (strength), ±15 % (impedance), ±0.2 % (TGA mass), and a factor of about 1.3 on logarithmic resistivity axes.
- No raw data were available.
