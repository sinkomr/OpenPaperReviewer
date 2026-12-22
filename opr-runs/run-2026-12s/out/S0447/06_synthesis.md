# Review of "Interplay of Composition, Crystallinity, and Chemical Structure in CoHCF and NiHCF Thin Films Prepared at Different Temperatures"

| | |
|---|---|
| Paper | arXiv:2609.25997, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper electrodeposits Co and Ni hexacyanoferrate films at 20–60 °C and concludes that temperature-controlled defect redistribution governs structure and electrochemistry. The morphology observations (faceted CoHCF, cracked NiHCF at 20 °C) and the rise of CV current with the temperature label are visible in the figures. The main conclusions are not established by the data shown. The single most important problem: in Fig. 6 the CoHCF Raman traces for 30, 40, 50 and 60 °C, and the NiHCF traces for 30 and 40 °C, coincide including their noise, so most of the linewidth comparison cannot be relied on. Separately, the "2.2 times" current ratio is formed from values at the voltage limit, not cathodic peaks, and the XRD patterns show split peaks that the text says are absent.

**In plain language.** The authors grew thin films at different temperatures and say temperature controls their internal defects and how well they work. Some of the plotted measurements that should differ between films look identical, and some numbers are read from the wrong part of the curves. Defects were never measured directly. The raw data would need to be checked before these conclusions could be relied on.

## 2. What the paper establishes

- CoHCF films are faceted at all temperatures (A-01); NiHCF at 20 °C is cracked (A-02).
- CV current rises monotonically with the temperature label for both materials (B-08); the label's meaning (growth or measurement) needs stating.
- Cyanide-bridged framework modes are present in all Raman traces (D-08).
- As plotted, NiHCF traces change at 50–60 °C while CoHCF traces do not (D-06).
- As plotted, CN bands are broader at 20 °C than above it in both materials, and NiHCF bands are narrowest at 30/40 °C (D-02, D-03, narrowed).
- Cubic-like hexacyanoferrate reflections appear at all temperatures (C-03, narrowed).
- Methods stated clearly: substrate, electrolyte, deposition potential and charge, XRD wavelength, laser power.

## 3. Main problems

### 3.1 Critical

#### I-1: Raman traces coincide, and the linewidth conclusions rest on them (D-03, D-05, D-02, D-04, D-09)

Fig. 6b: CoHCF 30–60 °C coincide after a vertical shift (pixel comparison: median difference 0.5 px, 95th percentile 1–3 px on a peak of about 250 px; 20 °C differs by about 65 px). Fig. 6d: NiHCF 30 and 40 °C coincide. Hence CoHCF shows no change from 30 to 60 °C (no intermediate minimum, no re-broadening); the 30 °C traces are not broader than 40 °C; and CV currents change severalfold where the CoHCF spectra do not. Only NiHCF 50 °C (and less, 60 °C) show a broader lower band. NiHCF 20, 30/40 and 50 °C do give an intermediate narrowing as plotted, so D-03 survives in that narrow form (Major) if the 30/40 °C trace is genuine. No defect density is measured, so the defect reading (D-05, Critical) does not stand. **Resolution:** release the raw spectra, confirm which file each trace plots, and report fitted widths over several spots.

#### I-2: The 2.2× current ratio and the kinetics conclusion (B-04, B-06, B-05, B-02, B-07, B-03)

1.2 and 0.55 mA/cm² are not cathodic peak currents: in Fig. 1 the CoHCF 1.2 is the positive current at the 0.6 V turning point. Cathodic peaks give 0.48/0.34 ≈ 1.4; turning-point currents give 1.20/0.58 ≈ 2.1. CoHCF still carries more current, so the "cathodic peak" statement (B-04) is Major; the kinetics inference does not follow (B-06, Critical). CoHCF shows no anodic peak in the window, and the cited earlier work [C-001] places the NiHCF redox pair near 0.64 V, above the 0.6 V limit (measured in deposition electrolyte at 25 °C, so the shift to the present conditions is uncertain). That work also reports films about 1 µm (Co) and 300 nm (Ni) thick at equal charge, so current per geometric area does not measure kinetics. B-03: reversibility is not demonstrated (Minor, grouped here). **Resolution:** CVs to 0.8 V or above, normalised to electroactive charge, with a scan-rate series.

#### I-3: No optimum and no measured defect or transport mechanism (E-02, E-01, D-10, A-04)

Fig. 1 current is highest at 60 °C for both materials, so there is no non-monotonic performance relation or 40 °C optimum. Vacancies, defect distribution and ion transport are not measured. **Resolution:** state a performance metric that does peak, or withdraw the optimum; measure vacancies and diffusivity.

### 3.2 Major

#### I-4: XRD splitting and lattice trend (C-02, C-03, C-04, C-06, C-07)

Resolved doublets near 36° appear at several temperatures, although p. 7 says no splitting. Table 4 uses the lower-angle component even when weaker; the other gives a ≈ 9.9–10.0 Å with no 40 °C maximum. NiHCF's Table 4 maximum is at 30 °C. The stronger part of CoHCF's split (111) peak at 50 °C (a ≈ 9.94 Å) matches the other (222) component, not the Table 4 value (10.13 Å). **Resolution:** two-phase profile fit over a wider range with uncertainties.

#### I-5: Temperature effects on electrochemistry are confounded (E-04, B-10)

The CV measurement temperature is not stated, and Sec. 3.1 says CVs were recorded "at temperatures" of 20–60 °C. No replicate films. **Resolution:** all CVs at one temperature, on replicates.

#### I-6: Composition, hydration and growth inferences (A-06, A-09, A-03)

K at.% rises, but K/Fe is flat (CoHCF 1.74→1.81; NiHCF no trend); K/Co and K/Ni rise 16 % and 36 %. EDS cannot give water or vacancy content. Fig. 2b shows no visible grain growth from 30 to 60 °C. **Resolution:** ICP-OES, TGA, grain-size statistics.

#### I-7: Attribution of the Co/Ni difference (B-12, B-13, E-03)

Rigidity, defect chemistry and diffusivity are not measured. The support cited for inactive Co2+ ([49]) leads to a copper hexacyanoferrate study [C-005], and [C-001] sees two CoHCF reduction peaks. **Resolution:** loading-normalised comparison and potential-resolved spectroscopy.

## 4. Minor and cosmetic points

- A-05: intermediate-temperature EDS maps are not supplied (Cannot Evaluate).
- A-07: NiHCF O range is 4.27–5.72 at.%, not 4.27–5.05, and O rises overall.
- A-08: XPS on other films does not validate EDS trends.
- B-01: reproducibility asserted without data. B-09: NiHCF peaks fade, not sharpen. B-11: multiple environments not shown. B-14: Table 1 is not like-for-like and its sources were not reached.
- C-01: the reference sticks do not correspond to one cubic cell, the 20.6° peak is (200), not (220), and no 24° peak exists; the (222)-based lattice values are unaffected.
- C-05: disorder trend not quantified. C-08: NiHCF lattice is larger than CoHCF at 30 °C. C-09: oxide peak not identified.
- D-01: a CN Raman doublet is expected from symmetry modes of one unit [C-003, C-004]. D-07: bonding explanation untested.
- E-05: temperature effects in electrodeposited NiHCF were studied before [C-002].
- Reference DOIs printed for [7], [14], [31], [49] resolve to unrelated works; [49]'s title also differs from the nearest record. The correct DOIs for the first three are 10.1021/ic50177a008, 10.1021/ja00382a006 and 10.1149/1.2131575.
- A textbook ([46]) is cited for observations on electrodeposited PBA films.

## 6. References

[12] does not support the potential-window argument and only partly the XPS validation. [23] could not be assessed beyond the abstract. [49] appears to be mis-cited. [41] is relevant prior work. Table 1 sources [24], [35], [44] were not reached; no statement of this review depends on them.

## 7. Methods

CV: single scan rate, unnormalised, unstated temperature. XRD: inconsistent indexing, unfitted doublets; step size and conversion fine. Raman: coinciding traces, no fitted widths; low laser power stated. EDS: limitations acknowledged, then over-read. No replicates or uncertainties; data on request only.

## 8. What would settle the open questions

Smallest set resolving the Critical findings: (1) raw Raman files for all ten films; (2) raw CVs with stated temperature, extended window and charge normalisation; (3) a performance or defect metric measured per film. Then: two-phase XRD fits; ICP-OES and TGA; replicate films; corrected references.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: maximum current density ratio 2.2 | established in part |
| B-06: faster kinetics | not established |
| C-03: no phase transitions | established in part |
| C-04: lattice maximum near 40 °C | established in part |
| D-03: narrowing means better order | established in part |
| D-04: re-broadening at 50–60 °C | established in part |
| D-05: broadening means more defects | not established |
| E-01: defect redistribution governs structure and transport | not established |
| E-02: non-monotonic structure–performance relation | contradicted |
| E-04: temperature as tuning parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CoHCF faceted crystallites | 1 | Supported | none | High |
| A-02 | NiHCF cracked at 20 °C | 1 | Supported | none | High |
| A-03 | Grain growth at 50–60 °C | 2 | Unsupported | Major | Medium |
| A-04 | Homogeneity and CV response | 1 | Partially Supported | Minor | High |
| A-05 | Homogeneous elemental maps | 1 | Cannot Evaluate | Minor | High |
| A-06 | Potassium incorporation | 2 | Partially Supported | Major | Medium |
| A-07 | NiHCF oxygen | 1 | Contradicted | Minor | High |
| A-08 | XPS validates EDS | 2 | Unsupported | Minor | High |
| A-09 | Defects and water from EDS | 2 | Unsupported | Major | High |
| B-01 | Reproducibility | 1 | Unsupported | Minor | High |
| B-02 | CoHCF anodic peak | 1 | Contradicted | Major | High |
| B-03 | Reversibility | 1 | Partially Supported | Minor | Medium |
| B-04 | Cathodic peak current ratio 2.2 | 1 | Contradicted | Major | High |
| B-05 | Maximum current density ratio | 1 | Partially Supported | Major | High |
| B-06 | Faster kinetics | 2 | Unsupported | Critical | High |
| B-07 | Choice of potential window | 1 | Contradicted | Major | Medium |
| B-08 | Current rises with temperature | 1 | Supported | none | High |
| B-09 | Peak sharpening in both | 1 | Contradicted | Minor | High |
| B-10 | Thermally activated behaviour | 2 | Unsupported | Major | High |
| B-11 | Multiple redox environments | 2 | Partially Supported | Minor | Medium |
| B-12 | Co and Ni not redox active | 2 | Unsupported | Major | Medium |
| B-13 | Origin of Co/Ni difference | 2 | Unsupported | Major | High |
| B-14 | Within literature range | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Indexing | 1 | Contradicted | Minor | High |
| C-02 | No splitting, no extra reflections | 2 | Contradicted | Major | High |
| C-03 | No phase transitions | 2 | Partially Supported | Major | Medium |
| C-04 | Lattice maximum near 40 °C | 2 | Partially Supported | Major | High |
| C-05 | Reduced coherence | 2 | Partially Supported | Minor | Medium |
| C-06 | Disorder rather than secondary phases | 2 | Unsupported | Major | High |
| C-07 | Lattice parameters from (222) | 2 | Partially Supported | Major | High |
| C-08 | NiHCF lattice smaller | 1 | Partially Supported | Minor | High |
| C-09 | Surface oxide | 2 | Unsupported | Minor | Medium |
| D-01 | Origin of the doublet | 2 | Unsupported | Minor | Medium |
| D-02 | Broadening at 20–30 °C | 1 | Partially Supported | Major | High |
| D-03 | Narrowing at intermediate temperature | 2 | Partially Supported | Major | Medium |
| D-04 | Re-broadening at 50–60 °C | 2 | Partially Supported | Major | High |
| D-05 | Broadening means more defects | 2 | Unsupported | Critical | High |
| D-06 | NiHCF broadens more | 1 | Supported | none | Medium |
| D-07 | Bonding explanation | 2 | Unsupported | Minor | Medium |
| D-08 | Framework preserved | 1 | Supported | none | High |
| D-09 | Raman correlates with CV | 2 | Contradicted | Major | High |
| D-10 | 40 °C optimum | 1 | Contradicted | Major | High |
| E-01 | Defect redistribution governs order and transport | 2 | Unsupported | Critical | High |
| E-02 | Non-monotonic structure–performance relation | 2 | Contradicted | Critical | High |
| E-03 | Rigidity explains CoHCF | 2 | Unsupported | Major | High |
| E-04 | Temperature as a tuning parameter | 1 | Partially Supported | Major | Medium |
| E-05 | Unexplored topic | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Garcia 2025, Materials | full text | confirmed |
| C-002 | Steeger 2025, ChemElectroChem | abstract | confirmed |
| C-003 | Kettle 2011, J. Raman Spectrosc. | abstract | confirmed |
| C-004 | Lummen, arXiv:0810.0175 | full text | confirmed |
| C-005 | Wessells 2011, Nat. Commun. | abstract | confirmed |
| C-006 | Newbury & Ritchie 2013, Scanning | abstract | confirmed |
| C-007 | Steen 2002, Langmuir | abstract | confirmed |

## Appendix C: Limits of this review

Supplementary material was not available. Raw data were not available; the trace comparison was made on the figure image embedded in the PDF, which cannot show whether the cause lies in the data or in figure assembly. Full texts of most cited works were not read; reference record checks rest on Crossref lookups. Checklist items on CV and XRD practice rest on unverified general judgement.
