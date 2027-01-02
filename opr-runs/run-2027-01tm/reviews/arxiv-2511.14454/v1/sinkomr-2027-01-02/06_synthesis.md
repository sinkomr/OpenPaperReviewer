# Review of "Observation of the surface hybridization gap in the electrical transport properties of the ultrathin topological insulator (Bi1−xSbx)2Te3"

| | |
|---|---|
| Paper | arXiv:2511.14454v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Hall bars made from nominal 6 nm (Bi0.28Sb0.72)2Te3 films become insulating at low bias around a gate-tunable point at 100 mK, while one 9 nm device does not, and reads this as the surface hybridization gap. The insulating state is well shown, and the Au-contact devices make a good case that it lives in the gated film and not at the contacts. That it is the hybridization gap is not shown. No gap energy is measured; the one temperature-based estimate (0.26 meV) is about 300 times below the model value (about 85 meV); the film is perforated; and localization or charging in a disordered network, which would also give a length-dependent threshold, is not tested.

**In plain language.** A very thin film stops conducting when it is very cold and only a small voltage is applied. The authors say this is because the top and bottom surfaces of the film talk to each other and open an energy gap. The measurements show the film stops conducting, but an uneven, patchy film could do the same thing for other reasons.

## 2. What the paper establishes

- A gate- and bias-tunable low-bias insulating state at 100 mK in several nominal 6 nm devices (C-01).
- The state is controlled by the gated film region. The Au-contact generation, with the gate only on the central channel, is a well designed control against titanium superconductivity and contact barriers (C-04).
- One 9 nm Hall bar stays conducting, at about 0.55 e^2/h at zero bias (C-05).
- The gap-like threshold grows with perpendicular field in the devices of Figs. 7b, 7c and 8 (D-02); the low-field feature in Ti/Pd devices is plausibly superconducting (D-01).
- Hall data show carrier-type inversion with neutrality near 2 V and densities that reproduce from the plot (B-01 to B-04).
- The paper states its own key limits: the threshold voltage is not the gap (E-05), the four-band model is crude, and the field response is unresolved (F-04).
- The predicted phase windows follow from the plotted model (A-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The insulating state is not shown to be a hybridization gap (F-01, F-02)

What is shown is an insulating state; the title and abstract name its cause.

- **No gap is measured.** The paper says the bias threshold is not the gap. The only energy figure, k_B × 3 K = 0.26 meV, is about 1/330 of the Fig. 1 value at 6 nm (see D-05 in Section 4).
- **The film offers other routes to insulation.** Fig. 2a shows holes down to the substrate and terraces from about 5 to 8.5 nm (see I-4).
- **Ordinary alternatives are untested.** Ultrathin (Bi,Sb)2Te3 is known to cross into variable-range hopping [C-002], shown there at 3 QL and below, so at 6 nm it is a possibility to test. A disordered network of weakly linked islands has a threshold proportional to its length [C-005], as Fig. S3 shows for two devices. Disorder can also remove an expected hybridization insulator [C-008].
- **The thickness control is weak** (see I-2).

Calculation: ratio 85 meV / 0.26 meV ≈ 330. It assumes the model value at exactly 6 nm and k_B T = gap with no prefactor; a prefactor of a few would not close two orders of magnitude.

Speculation: the state is disorder localization or charging, possibly assisted by a hybridization gap. It assumes the perforation seen in Fig. 2a is typical of the gap devices. It would be falsified by a spectroscopic gap of tens of meV on these films together with activated transport whose energy follows thickness as Fig. 1 predicts.

What would resolve it: matched Hall bars on a thickness series (about 5 to 9 nm), zero-bias conductance versus temperature with activation and hopping fits, coverage of each film, and STS or photoemission on the same growths.

![AFM image of the 6 nm film with holes and a height histogram](figures/fig2a_afm.png)

*The dark regions are holes to the substrate; the height peaks include one at zero. From Fig. 2a of van Veen et al., arXiv:2511.14454v1; cropped and downsampled.*

### 3.2 Major

#### I-2: Thickness dependence and reproducibility are narrower than stated (C-06, C-07)

"Only in 6 nm samples" rests on one 9 nm device that differs in length (6.1 µm against 37.5–148 µm), biasing (current) and range (±0.12 mV). "Measured consistently in various devices" has a visible exception: the Fig. 7a device is insulating only below about 0.2 T, which the caption attributes to superconductivity. Numbers of devices made, measured and excluded are not given. Narrower statements that stand: several 6 nm devices are insulating, one 9 nm device is not. Matched geometries and a device table would settle it.

![Differential conductance map versus bias and field for the Fig. 7a device](figures/fig7a.png)

*Above about 0.2 T only a partial zero-bias dip remains. From Fig. 7a of van Veen et al., arXiv:2511.14454v1; cropped.*

#### I-3: The cross-device scaling does not support a common hybridization gap (E-03, E-04)

The supplement says the threshold field and the temperature at which the threshold falls to 90 % are both proportional to the gap. In Fig. S4c the field spans a factor of about 100 and the temperature about 12 (log–log slope about 1.9, not 1). The lowest point sits near 0.076 K, below the 100 mK minimum the paper states and on a quantity defined relative to the 100 mK value. Film-to-film changes in disorder could plausibly move both scales together (the reviewer's inference; disorder and charging effects on each scale are described in [C-004, C-005]), so a correlation does not identify the gap. The authors could explain the sub-100 mK point and relate each film's scales to its coverage and thickness.

![Threshold field versus 90 percent temperature for five devices](figures/figS4c.png)

*Log–log axes: two decades vertically against one horizontally, with one point left of 0.1 K. From Fig. S4c of van Veen et al., arXiv:2511.14454v1; cropped.*

#### I-4: The film is not a closed layer (A-04)

§III calls 6 nm the thinnest closed layer, while §III and the Fig. 2a caption report holes to the substrate. This matters for I-1. Quantify coverage for each film.

#### I-5: The outlook for QSH devices (F-05)

The "significant step" rests on the unestablished mechanism and on agreement with a model the paper calls crude.

## 4. Minor and cosmetic points

- A-01: [19] is described as spectroscopy only; its abstract also reports transport evidence of a BST gap [C-003]. Earlier transport work [C-001, C-002] is not cited.
- A-02: interpolation rule and parameters are missing; [23] is a method precedent for Bi1−xSbx, not for the telluride alloy [C-007].
- C-02: the millivolt gap-edge peaks are unlikely to be a single superconducting gap edge; untested.
- C-03: V_xx = V_bias holds only near zero bias; on the 80 µm device the two-terminal gap (about 0.18 V) exceeds the four-terminal one (about 0.11 V). State the voltmeter impedance.
- C-08: largest gap is near, not at, zero gate; only one composition studied.
- D-05: the temperature where a threshold voltage fades is not a band gap or an activation energy (in disordered films even the activation energy tracks the gap only at high temperature [C-004]). In Fig. S4b the threshold is still finite at 3 K. The paper makes the 0.26 meV estimate conditional and uses it only for the Zeeman comparison in §VI; the sentence that a Zeeman gap "does not directly add" should be withdrawn or backed by an activation analysis.
- D-03, D-04: [39] concerns another compound and observable [C-006]; a threshold voltage cannot test a gµB·B law.
- E-01, E-02: length scaling and common temperature dependence rest on two devices, and the curves separate above 3 K.
- E-06: "measured gap" smaller or larger than expected has no extracted energy behind it.
- F-03: one 6 µm current-biased bar does not test QSH edge transport.
- Wording and citation form: Fig. 1 caption says magnitude for a signed quantity; Fig. 7a caption says 100 mT where the map reads about 0.2 T; SM §3 says the series "voltage rating ... is reduced" where an increase is meant; α_HLN "≈ 0.75" lacks its minus sign and ranges about −0.57 to −0.87 (Fig. S1c); ref. [6] page is 766, not 799; Eq. in note [24] has v_F k² under the root.

## 6. References

[35] and [41] support their use. [39] and [40] support in part. [23] supports the interpolation method only, for a different alloy. [19] supports in part (abstract only). [52] (g-factor) was not opened. Details are in `04_references/`.

## 7. Methods

Sound: the contact control with Au and local gating; gate and bias tuning that shows the suppression is not an instrument floor. Gaps: high-resistance instrumentation not described; film coverage and thickness not quantified per film; thickness control not matched; no activation analysis; device selection not disclosed; no data availability statement.

## 8. What would settle the open questions

1. **(smallest set for the Critical issue)** Matched Hall bars on a thickness series with zero-bias conductance versus temperature and AFM coverage.
2. **(smallest set)** STS or photoemission gap on the same growths.
3. Several lengths on one film, to separate series threshold from a fixed gap.
4. Device table of all measured devices, including non-insulating ones.
5. Explanation of the 0.076 K point and the V_gap criterion.
6. Input impedance and a dummy-resistor test.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Insulating state in 6 nm films | established |
| C-04: Gap is intrinsic to the film, not contacts | established |
| C-06: Insulating phase only in 6 nm films | established in part |
| C-07: Reproduced in various devices | established in part |
| F-01: Title claim: hybridization gap observed | not established |
| F-02: Insulating phase indicates a hybridization gap | not established |
| F-04: Field effect partly unresolved | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior low-temperature transport work | 1 | Partially Supported | Minor | Medium |
| A-02 | Composition interpolation | 1 | Partially Supported | Minor | Medium |
| A-03 | Predicted phase versus thickness | 2 | Supported | none | Medium |
| A-04 | Film is a closed 6 nm layer | 1 | Contradicted | Major | Medium |
| B-01 | Carrier inversion | 1 | Supported | none | High |
| B-02 | Carrier densities | 1 | Supported | none | Medium |
| B-03 | Charge neutrality at 2 V | 1 | Supported | none | Medium |
| B-04 | Energy window | 1 | Supported | none | Medium |
| C-01 | Insulating state in 6 nm films | 2 | Supported | none | High |
| C-02 | Superconducting origin of edge peaks | 2 | Unsupported | Minor | Medium |
| C-03 | Bias drops entirely between the probes | 2 | Partially Supported | Minor | Medium |
| C-04 | Gap is intrinsic to the film, not contacts | 2 | Supported | none | Medium |
| C-05 | 9 nm film lacks strong insulation | 1 | Supported | none | High |
| C-06 | Insulating phase only in 6 nm films | 2 | Partially Supported | Major | High |
| C-07 | Reproduced in various devices | 2 | Partially Supported | Major | Medium |
| C-08 | Largest gap near intrinsic chemical potential | 1 | Partially Supported | Minor | Medium |
| D-01 | Low-field suppression is superconducting | 2 | Supported | none | Medium |
| D-02 | Gap grows with field | 2 | Supported | none | High |
| D-03 | Field opening agrees with earlier work | 2 | Partially Supported | Minor | Medium |
| D-04 | Data suggest nonlinear B dependence | 2 | Unsupported | Minor | Medium |
| D-05 | Gap energy from closing temperature | 2 | Unsupported | Minor | High |
| D-06 | Conflicting predictions | 1 | Supported | none | Medium |
| E-01 | Threshold scales with length | 2 | Partially Supported | Minor | Medium |
| E-02 | Temperature dependence independent of geometry | 2 | Partially Supported | Minor | Medium |
| E-03 | Field gradient and closing temperature are both proportional to the gap | 2 | Contradicted | Major | Medium |
| E-04 | Common mechanism from cross-film scaling | 3 | Unsupported | Major | High |
| E-05 | Gap cannot be read from bias voltage | 1 | Supported | none | High |
| E-06 | Measured gap smaller or larger than expected | 2 | Unsupported | Minor | High |
| F-01 | Title claim: hybridization gap observed | 3 | Unsupported | Critical | Medium |
| F-02 | Insulating phase indicates a hybridization gap | 3 | Unsupported | Critical | Medium |
| F-03 | 9 nm result contradicts the model | 2 | Unsupported | Minor | Medium |
| F-04 | Field effect partly unresolved | 1 | Supported | none | High |
| F-05 | Step towards QSH devices | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Taskin, Sasaki, Segawa, Ando, Manifestation of Topological Protection in Transport Properties of Epitaxial Bi2Se3 Thin Films, Phys. Rev. Lett. 109, 066803 (2012) | full_text | confirmed |
| C-002 | Liao et al., Observation of Anderson localization in ultrathin films of three-dimensional topological insulators, Phys. Rev. Lett. 114, 216601 (2015) | full_text | corrected |
| C-003 | Lang et al., Competing Weak Localization and Weak Antilocalization in Ultrathin Topological Insulators, Nano Lett. 13, 48 (2013) | abstract | confirmed |
| C-004 | Huang, Skinner, Shklovskii, Conductivity of Two-Dimensional Small Gap Semiconductors and Topological Insulators in Strong Coulomb Disorder, J. Exp. Theor. Phys. 135, 409 (2022) | full_text | corrected |
| C-005 | Middleton, Wingreen, Collective transport in arrays of small metallic dots, Phys. Rev. Lett. 71, 3198 (1993) | full_text | corrected |
| C-006 | Fatemi et al., Electrostatic Coupling between Two Surfaces of a Topological Insulator Nanodevice, Phys. Rev. Lett. 113, 206801 (2014) | full_text | confirmed |
| C-007 | Teo, Fu, Kane, Surface states and topological invariants in three-dimensional topological insulators: Application to Bi1-xSbx, Phys. Rev. B 78, 045426 (2008) | full_text | corrected |
| C-008 | Nandi et al., Signatures of long-range-correlated disorder in the magnetotransport of ultrathin topological insulators, Phys. Rev. B 98, 214203 (2018) | full_text | confirmed |
| C-009 | Wang, Lian, Zhang, Quantum anomalous Hall effect in magnetic topological insulators, Phys. Scr. T164, 014003 (2015) | full_text | confirmed |

## Appendix C: Limits of this review

- [19] read only as an abstract (a repository copy was refused by the network settings).
- [52], [14], [16], [38] and the background references were not opened; their records only were checked where listed. No finding rests on them. "Citation verification: all" refers to the outside sources this review relies on, not to every reference of the paper.
- The other sources were read as arXiv versions, not as published.
- Values read from plots carry the stated reading uncertainties; no raw data are available.
- The statement on titanium's superconducting gap scale is from recollection.
- The Phase 1 checklist file was written after the Phase 3 blocks.
- No person has checked this review.
