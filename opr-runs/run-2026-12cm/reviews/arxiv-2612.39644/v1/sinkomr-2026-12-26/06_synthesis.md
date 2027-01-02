# Review of "A Stable Aqueous Silver/Silver Chloride Reference Electrode with an Operational Temperature Window from 233K to 353K for Extreme Environments and Space Applications"

| | |
|---|---|
| Paper | arXiv:2612.39644v1 (accepted manuscript; published as doi:10.1021/acs.analchem.5c06004, published version not opened) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents an Ag/AgCl reference electrode filled with 5.49 M LiCl for use from −40 to 80 °C. It shows that voltammetry of ferri/ferrocyanide with such an electrode works and repeats cycle to cycle at eight temperatures, and that at 25 °C the electrode sits roughly 0.15-0.17 V above the hydrogen scale with a near-Nernstian pH response against an RHE. It does not show what the electrode's potential is at any other temperature. The headline agreement between theory (0.155 V) and experiment (0.152 V) does not validate the electrode: Eq. 6 uses the saturated-KCl electrode potential as the standard potential and then subtracts the LiCl chloride term as well, and the measured value rests on one point. The single most important gap is the missing potential-versus-temperature calibration.

**In plain language.** A reference electrode is the fixed "ruler" against which other voltages are measured. The authors built one that does not freeze in the cold. They show it keeps working there, but they only checked what the ruler reads at room temperature, and the calculation offered to confirm that reading is not set up correctly.

## 2. What the paper establishes

- The LiCl electrolyte is liquid at −40 °C (A-04), and its freezing point falls steeply with concentration (A-03).
- Voltammograms were obtained over −40 to 80 °C, with peak currents rising about 6.6-fold (B-02, B-03) and peak positions unchanged within 0.1 mV over 500 cycles at each temperature (B-05). This is a clear, complete data set for short-term repeatability.
- The ideal Henderson junction potentials at 25 °C reproduce from the stated inputs (D-05, D-06, D-07), and the sign of the correction applied at pH 0 is right.
- At 25 °C the electrode's potential against an RHE rises by about 59 mV per pH unit overall and is steady over 24 h in three of four solutions (parts of E-01, E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The theory-experiment agreement does not validate the electrode (D-01, D-03)

Eq. 6 (p10) defines E0 as the potential of Ag/AgCl in saturated KCl, +0.199 V, which already includes that solution's chloride activity, and then subtracts (RT/F) times the logarithm of the LiCl chloride activity. The quoted 0.155 V follows from 0.199 − 25.69 mV × ln 5.49 (the equation prints log, which would give 0.180 V). Using the paper's own premises, ideal behaviour gives 0.199 − 25.69 mV × ln(5.49/4) = 0.191 V. A calculation from the AgCl/Ag standard potential with a large LiCl activity coefficient may well land near 0.15 V (recalled values, not verified [C-012, C-013]), so the measured number need not be wrong. But the paper does not show that calculation, and its agreement statement is not evidence. A correct derivation with stated activity data, against replicated measurements with uncertainties, would resolve it.

### 3.2 Major

#### I-2: No calibration away from 25 °C (A-05, B-01, F-01, F-02)

The reference potential was measured only at 25 °C. At other temperatures the evidence is that CV peak positions repeat within one run of about 3 h. The ferri/ferrocyanide E1/2 moves from 427.5 mV at 80 °C to 497.2 mV at −40 °C, and the electrode's share of that shift is unknown. The methods also describe two different electrode bodies for calibration and for temperature CV (p4-5). The claims of operation and stability hold in the sense of usable, repeatable voltammetry. Needed: E(T) against an independent standard, replicate electrodes, thermal cycling.

#### I-3: The 0.152 V value is a single, uncorroborated point (D-02)

0.175 − 0.02362 V is 0.151 V. The same correction applied to the pH 1 data gives about 0.169 V with the nominal pH. No uncertainty or replicate is given, and the junction model is ideal at 5.49 M. The supportable statement is about 0.15-0.17 V at 25 °C (the range is the spread of the two points, not an error bar).

#### I-4: The pH response is near-Nernstian overall, not ideal point by point (E-01)

Steps 1→4→7 give 59 and 58 mV/pH; step 0→1 gives 80 mV where about 63 mV is expected with the paper's junction values. The slope against an RHE mostly reflects the RHE; it shows that the LiCl electrode is roughly pH-independent.

#### I-5: Long-term stability and comparison with conventional electrodes are not measured (B-06, B-07, E-03)

The six-month drifts (9-113 mV in Table S3; "9 mV to 112 mV" in the text) extrapolate about 1500-fold from one run per temperature; the large values are consistent with linear scaling of differences of 0.03-0.08 mV, and at −10 °C a zero difference yields 9.18 mV. The method is not stated. The text then calls the electrode as stable as conventional Ag/AgCl, and identical or superior to saturated-KCl electrodes, with no data from one. The comparison announced on p5 is absent.

#### I-6: The claim of a new standard and space suitability go beyond the tests (F-03, F-04)

A candidate low-temperature electrode is supported. A standard would need a calibrated E(T) and reproducibility between builds; space use would need freeze-thaw, low-pressure and storage tests. A low-temperature LiCl electrolyte with an Ag/AgCl reference at −50 °C has been reported (abstract only read [C-004]) and is not cited.

## 4. Minor and cosmetic points

- The text puts freezing below −60 °C above 5 M; Fig. 1a gives about −50 °C at 5 M (A-02).
- KCl solutions do not freeze at every temperature below 0 °C (A-06).
- Reversibility at −40 °C is not shown: peak separation is 149 mV; a reversible couple would give about 45 mV (recalled theory, not verified [C-013]) (B-04).
- The six-month recalibration interval is not derived from data (B-08).
- The non-immersed top of the wire, offered as showing only Ag, lists 6.3 at% Cl (7.5-8.9 at% on immersed sections), so it does not show that AgCl formed by contact with the fill (C-03).
- The temperature dependence of the junction potential is modelled against 1 M HCl, frozen at the lower temperatures, with an extrapolated λ0(H+); no conclusion uses it (D-08).
- EDS spectra have unassigned peaks, and absent Li is not informative (C-02); a uniform AgCl layer and classical Ag/AgCl behaviour are not shown by EDS (C-01, C-04).
- The cited source calls Henderson less accurate, not advantageous (D-04).
- Conductivity cell uncalibrated (D-09). pH 4 trace has 40 mV excursions (E-02).
- That LiCl has the lowest freezing point of all common inorganic salts, IUPAC couple and the +361 mV value could not be checked (A-01, F-05, F-06).
- Topic 3: Eq. S1 denominator, 5.29 M in Table S1, "Figure S4". Topic 4: units of conductivity. The abstract quotes potentials vs SHE, the conclusion vs RHE at pH 0. Reference 34 (1935) is printed as 2002.

## 6. References

Reference [40] does not support the use made of it. [28] supports the LiCl choice in part (abstract). [23], [27], [30], [32], [33] could not be read beyond record or abstract. Records checked match apart from small year and name differences.

## 7. Methods

Sound: complete temperature series with overlaid cycles; raw OCP traces shown; junction tables reproducible; stated that the pH series is uncorrected. Gaps: no temperature calibration, no replicates, unstated drift extrapolation and peak-location method, ideal junction model, uncalibrated conductivity cell, incomplete surface control, no data statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. A theoretical potential from the AgCl/Ag standard potential and a stated LiCl activity.
2. Several electrodes measured in several known solutions at 25 °C, with uncertainties.
3. E(T) from −40 to 80 °C against a thermostatted standard, with thermal cycling.
4. Weeks-long drift records beside a saturated-KCl Ag/AgCl electrode.
5. Surface analysis of the same wire before and after immersion.
6. Junction potentials for solutions liquid at temperature; freeze-thaw and low-pressure tests.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: operates from 233 to 353 K | established in part |
| B-01: stable, reproducible CV | established in part |
| D-01: theoretical 0.155 V | contradicted |
| D-02: corrected 0.152 V | established in part |
| D-03: agreement validates the electrode | not established |
| E-01: ideal Nernstian response | established in part |
| F-01: thermal stability and reliability | established in part |
| F-02: consistent potential at low temperature | established in part |
| F-03: new reference standard | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LiCl freezing point lowest of all salts | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Freezing below −60 °C above 5 M | 1 | Contradicted | Minor | High |
| A-03 | Freezing point falls sharply with molarity | 1 | Supported | none | High |
| A-04 | 5.49 M LiCl liquid at −40 °C | 1 | Supported | none | Medium |
| A-05 | Electrode operable from 233 to 353 K | 2 | Partially Supported | Major | High |
| A-06 | Conventional fill solutions freeze below 0 °C | 1 | Contradicted | Minor | Medium |
| B-01 | Stable and reproducible CV over the range | 2 | Partially Supported | Major | High |
| B-02 | Peak currents rise with temperature | 1 | Supported | none | High |
| B-03 | Current rise from faster diffusion | 1 | Supported | none | Medium |
| B-04 | Reaction remains reversible at −40 °C | 1 | Unsupported | Minor | Medium |
| B-05 | Peak separation constant over cycles | 1 | Supported | none | High |
| B-06 | Six-month drift of 9 to 112 mV | 2 | Unsupported | Major | High |
| B-07 | As stable as conventional Ag/AgCl | 2 | Unsupported | Major | High |
| B-08 | Recalibrate or rebuild every six months | 1 | Unsupported | Minor | Medium |
| C-01 | Uniform AgCl layer along the immersed wire | 1 | Partially Supported | Minor | High |
| C-02 | Only Ag and Cl in the spectra; no Li | 1 | Contradicted | Minor | High |
| C-03 | Non-immersed top shows only Ag | 1 | Contradicted | Minor | High |
| C-04 | Electrode behaves as classical Ag/AgCl | 1 | Partially Supported | Minor | Medium |
| D-01 | Theoretical potential 0.155 V | 1 | Contradicted | Critical | High |
| D-02 | Corrected experimental potential 0.152 V | 2 | Partially Supported | Major | High |
| D-03 | Agreement validates behaviour and calibration | 2 | Unsupported | Critical | High |
| D-04 | Henderson especially advantageous at high ionic strength | 1 | Contradicted | Minor | High |
| D-05 | Henderson junction potential −23.62 mV | 1 | Supported | none | High |
| D-06 | Junction potentials stay bounded | 1 | Supported | none | High |
| D-07 | Difference from a KCl-filled electrode | 1 | Supported | none | High |
| D-08 | Temperature dependence of the junction potential | 2 | Unsupported | Minor | High |
| D-09 | Conductivity values of 5.49 M LiCl | 1 | Partially Supported | Minor | Medium |
| E-01 | Ideal Nernstian ~60 mV/pH | 1 | Partially Supported | Major | High |
| E-02 | Excellent temporal stability over 24 h | 1 | Partially Supported | Minor | High |
| E-03 | Identical to saturated-KCl Ag/AgCl, superior stability | 2 | Unsupported | Major | High |
| F-01 | Excellent thermal stability and reliability | 2 | Partially Supported | Major | High |
| F-02 | Consistent reference potential at low temperature | 2 | Partially Supported | Major | High |
| F-03 | New reference electrode standard | 2 | Partially Supported | Major | High |
| F-04 | Suitable for space missions and ocean worlds | 2 | Unsupported | Major | Medium |
| F-05 | IUPAC standard redox couple | 1 | Cannot Evaluate | Minor | Low |
| F-06 | +361 mV from junction-free cells | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Marino, Misuri, Brogioli, A new open source software for the calculation of the liquid junction potential betw | full_text | confirmed |
| C-002 | Eutectic potassium chloride (KCl) solution as phase change material (PCM) for fish cold storage, IOP Conf. Ser | abstract | confirmed |
| C-003 | An Aqueous Eutectic Electrolyte for Low-Cost, Safe Energy Storage with an Operational Temperature Range of 150 | abstract | confirmed |
| C-004 | Nonaggregated Anions Enable the Undercooled Aqueous Electrolyte for Low-Temperature Applications, J. Am. Chem. | abstract | confirmed |
| C-005 | Hovington et al., Can we detect Li K X-ray in lithium compounds using energy dispersive spectroscopy?, Scannin | abstract | confirmed |
| C-006 | Pingarrón et al., Terminology of electrochemical methods of analysis (IUPAC Recommendations 2019), Pure Appl.  | abstract | confirmed |
| C-007 | Rock, The standard oxidation potential of the ferrocyanide-ferricyanide electrode at 25° and the entropy of fe | metadata | unverified |
| C-008 | Murray, Rock, The determination of the ferrocyanide-ferricyanide standard electrode potential at 25°C in cells | metadata | unverified |
| C-009 | Yin, Qi, Wang, Antifreezing Ag/AgCl reference electrodes: fabrication and applications, J. Electroanal. Chem.  | metadata | unverified |
| C-010 | Inzelt, Lewenstam, Scholz, Handbook of reference electrodes, Springer (2013) | none | unverified |
| C-011 | Monnin et al., Thermodynamics of the LiCl + H2O system, J. Chem. Eng. Data 47, 1331 (2002) | abstract | confirmed |
| C-012 | Hamer, Wu, Osmotic coefficients and mean activity coefficients of uni-univalent electrolytes in water at 25°C, | metadata | unverified |
| C-013 | Bard, Faulkner, Electrochemical Methods, 2nd ed., Wiley (2001) | none | unverified |

## Appendix C: Limits of this review

- The published Anal. Chem. version and its publisher SI were not opened.
- Several hosts (NIST, HAL, NSF PAR, university repositories, publisher pages) could not be reached; [23], [27], [30], [32], [33] were not read in full, and prior-work and benchmark sources were read as abstracts only.
- The standard AgCl/Ag potential, the LiCl activity coefficient and the reversible peak separation are recalled textbook values, not verified here.
- No open source for the reversible peak separation could be reached, so B-04 is judged Unsupported rather than Contradicted.
- Raw data are not available.
