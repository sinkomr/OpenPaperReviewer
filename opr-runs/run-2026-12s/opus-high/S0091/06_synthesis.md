# Review of "Operando Surface Probe Microscopy Reveals Electrochemical Origins of Reliability Variability in Hafnia Ferroelectrics"

| | |
|---|---|
| Paper | arXiv:2609.37516, v1 (29 Sep 2026), including Supporting Information Figs. S1–S7 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows epitaxial Y:HfO2 on LSMO/STO and finds three kinds of film among nominally identical ones: leaky, moderately leaky and ferroelectric. Bare film next to the capacitors is scanned with a biased conductive AFM tip. The leaky film roughens to the nanometre scale, with transient nA currents and blister-like interfacial deformation. The ferroelectric film instead rises by ~2–3 nm with little roughening. Cross-sectional STEM-EELS shows a uniform drop in Mn L3/L2 (oxidation) in the scanned ferroelectric film and a scattered pristine Mn L3/L2 in the leaky film. From this the paper proposes that wake-up is homogeneous LSMO oxidation and that leakage comes from interfacial oxygen evolution driven by inhomogeneous LSMO. It reports that a changed cooling step gave 10 of 10 ferroelectric capacitors on one film.

What holds: the large, reproducible-looking contrast between the two films under biased scanning (B-07), the co-occurrence of a ≈2.8 nm surface rise with a ≈2.8 nm subsurface thickening and an interfacial layer (D-01), the L3/L2 decrease after scanning (D-05) and the larger L3/L2 spread in the leaky film (D-08). What does not hold as written: the device-level framing, the mechanism (direction of oxygen flow, sign of the height change, the oxygen-evolution pathway and the source of the leakage current), and the reproducibility of the process fix. The single most important reason is that the mechanistic chain rests on tip-scanned bare film from one film per class, with no direct test of the proposed reactions. Where quantitative checks are possible they argue against parts of it: the leakage charge exceeds what lattice-oxygen evolution can supply by ≥4×, and LSMO oxidation should shrink the layer, not raise it.

**In plain language.** The authors poke the surface of thin ferroelectric hafnium-oxide films with a charged microscope tip and watch how the surface changes. Films that later fail as devices crack up and blister; films that work rise slightly and stay smooth. That difference is real and could make a useful screening test. The explanation they give, a specific chemical reaction driven by uneven oxygen in the underlying electrode, is plausible, but it is not proven, and some of the numbers in the paper do not fit it. Their claim to have fixed the problem rests on a single improved film.

## 2. What the paper establishes

- **Structure.** The films are (111)-oriented epitaxial Y:HfO2 with four 90° domain variants and a 1:3 {111} d-spacing split (quoted 2.98 vs 2.93 Å; 3.00 and 2.93 Å recomputed from the stated peak positions; A-02). This is consistent with the rhombohedral phase reported for HZO on this platform [C-003], though not distinguished from distorted orthorhombic (A-01).
- **Device yields** as counted: 0/9, 4/9 and 6/8 ferroelectric capacitors on the leaky, moderate and best films (A-06), and 10/10 on one optimized film (F-03). Pr ≈ 8.5–8.9 µC/cm² (A-07), with weak wake-up shown in Fig. S5 (A-08).
- **A clear, film-specific response to biased scanning.** The ferroelectric film stays at RMS ≤3.6 Å through 14 scans up to ±10 V, while the leaky film reaches 15–22 Å at ±9 V (B-07). Nanoampere current in the leaky film appears only in the strip being roughened during a scan (B-04). This is the paper's strongest experimental result and does not depend on the mechanism.
- **Correlative cross-sections.** In the scanned ferroelectric area, the YHO/LSMO stack thickens by 2.80 nm with a ≈2 nm dark interfacial layer, matching the 2.8–2.9 nm AFM height rise (D-01). Mn L3/L2 is lower after scanning in 8 of 9 regions, consistent with oxidation (D-05).
- **LSMO valence scatter.** Pristine leaky LSMO shows about three times the L3/L2 spread of pristine ferroelectric LSMO, well beyond the error bars (variance ratio 9.6, one-sided p ≈ 0.003 on read values; D-08).
- **Methods done well.** The paper combines AFM, c-AFM, PFM, P–E/PUND and STEM-EELS/EDS on the same films. The pole-figure analysis with 2θ scans of all 13 poles is a good test of the 1:3 split. The Supporting Information referred to is all supplied.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Device-level claims rest on tip-scanned bare film from one film per class (B-03, C-01, F-05, F-06)

The abstract speaks of "devices exhibiting wake-up" (C-01) and "leaky devices" (B-03). The topography, current and cross-sections all come from bare film next to W electrodes, scanned with a grounded tip in an unstated ambient (p. 6–7, Methods p. 13). The tip geometry permits processes a W-capped capacitor does not: oxygen and water exchange through the open surface, and field concentration under a ~10–50 nm contact. Tip charge injection is well documented on hafnia, and field-activated ionic and electrochemical effects under a biased tip on other oxides [C-006]. No cycled capacitor is imaged, one scanned area per film is shown, and the number of films per class is not stated (M-1, M-4). The diagnostic claim (F-05) and the claim to "establish" it as a route to reproducibility (F-06) therefore rest on two films. **Resolve:** AFM (W removed) and cross-sections of cycled capacitors; biased-scan topography on several films per class, including the moderate film, compared blind with their yields.

#### I-2: The wake-up mechanism: direction of oxygen flow, sign of the height change, and homogeneity (C-05, D-06, E-03, E-04)

The abstract has LSMO oxidized and then oxygen migrating "into the ferroelectric layer" (E-04). The Discussion has vacancies moving from LSMO into YHO, i.e. oxygen from YHO into LSMO (p. 11). One closed exchange cannot do both, and no outside oxygen source is named. Oxygen vacancies expand LSMO [C-001], so its oxidation should lower the surface. Scaling Ref. 25's expansion gives −0.1 to −0.8 nm for Δδ = 0.02–0.2 (M-3), against an observed +2.8 nm. The rise sits mostly in the new dark interfacial layer (S6), whose composition is not measured (E-03). The "homogeneous oxidation" rests on Fig. 5D, where one scanned region (R2, 3.08) is more reduced than any pristine region. With R2, the scanned spread (SD 0.27) equals that of the leaky set the paper calls inhomogeneous (D-06). That the height rise is the topography of wake-up is inferred from one pristine and one cycled PFM loop, without electrostatic controls [C-006] and without following switching scan by scan (C-05, C-04). **Resolve:** EELS O-K/Hf/Mn profiles across the interfacial layer and an oxygen balance; PFM (with cKPFM) and Δh recorded after each scan in several areas.

#### I-3: The interfacial oxygen-evolution pathway is not demonstrated (D-02, E-06)

Fig. 2E shows the leaky film roughening during scan 5 at −9 V sample bias, the largest jump comes in the +9 V scan 6, and roughening continues through three further −9 V scans (B-01). An oxidation reaction at the LSMO/YHO interface needs LSMO to be the anode, i.e. positive sample bias with the tip grounded (Methods, p. 14). Roughening at both polarities means the bipolar sequence cannot single out that pathway. No O2, no void signature and no oxygen loss is measured. The blister domes in Fig. 5C are mid-grey rather than void-dark, and contain Hf with weak Mn and Sr signals (S7), i.e. material, not an empty cavity (D-02). Dielectric breakdown with heating, to which the paper itself attributes the Mn/Sr signals (D-03), and tip-surface electrochemistry are not excluded (E-06). **Resolve:** unipolar (+9 V only, −9 V only) biased scans on fresh leaky areas, followed by EELS t/λ and O-K maps of the features.

#### I-4: The leakage current is far larger than reaction electrons can supply (E-07)

The paper attributes the 30–50 nA streaks in Fig. 2K to electrons from O_O^x → ½O2 + V_O^•• + 2e′. If all lattice oxygen in 30 nm LSMO plus 10 nm YHO reacted, it would supply ≈4.2 × 10³ e⁻/nm². A tip delivers σ = 2I/(π a v) per pass. Over I = 10–50 nA, contact radius a = 10–50 nm and speed v = 1–45 µm/s (the scan rate is not stated), that is 1.8 × 10⁴–2 × 10⁷ e⁻/nm², 4 to ~5,000 times the budget (M-2). Transient tip-scale leakage coinciding with roughening is shown (B-04, B-05). That the reaction's electrons produce it is not, and it cannot be the main carrier unless the reaction draws on an outside reservoir. If "produces" is read causally (the reaction opens paths that carry ordinary current), the budget does not apply, but that link is not measured either. Device-level leakage persists over repeated loops (S2A). **Resolve:** report scan parameters and the integrated charge through the strip, and compare with the oxygen lost.

#### I-5: Device variability is attributed to LSMO inhomogeneity from a two-sample correlation (D-10, E-05)

The conclusion that leakage is "fundamentally related to inhomogeneous oxygen vacancy distribution in LSMO" compares one ferroelectric and one leaky film, one lamella each (D-10). The two films also differ in mean L3/L2: the leaky LSMO is on average more oxidized (2.42 vs 2.78). Their shared baseline processing is not stated (I-6), and their YHO vacancy content was not measured. No device is linked to the LSMO state beneath it (E-05). The moderate and optimized films have no EELS, so no relation between L3/L2 spread and yield can be checked. **Resolve:** pristine L3/L2 spread and mean on several films per class, including the moderate and optimized films, plotted against yield; EELS beneath individual good and bad capacitors on the moderate film.

#### I-6: The process fix: undefined baseline, an unexamined optimized film, and one film (F-02, F-04)

The variability films are said to be "processed under identical optimized conditions" (p. 5), which is compatible with the later account. Later the cooling was changed "to 10mbar" and "to 6 °C min⁻¹" (p. 12), and the Methods give these values as the growth procedure. The starting conditions are never stated, and the Conclusion calls the change an annealing treatment (A-05, F-01). No measurement of the optimized film is shown beyond its yield: no XRD for "without altering the optimized ferroelectric phase", and no EELS or SPM for "suppress the competing electrochemical pathways" (F-02). "Reproducibly" rests on one film (p. 12). The 10/10 yield (95% CI 69–100%) is not statistically distinguishable from the earlier best film's 6/8 (one-sided Fisher p = 0.18), which Fig. 6F leaves out (F-04, M-4). **Resolve:** a process table for every film; XRD, biased-scan topography and EELS on several optimized films from separate runs, with yield intervals.

## 4. Minor and cosmetic points

- A-01: rhombohedral is not distinguished from the orthorhombic-with-rhombohedral-distortion description used for Y:HfO2 on LSMO/STO [C-004]. The "o-YHO (111)" labels in Fig. 1A and S1 mark the o-phase reference position without explanation.
- A-05: identical processing of the variability films is stated, but "optimized" describes conditions whose cooling step was later re-optimized, and those shared conditions are never given (Phase 7: lowered from Contradicted/Major; see I-6).
- A-03: a weak peak near 2θ ≈ 28.2° in Fig. 1A and in both traces of S1 is not discussed. It sits where the monoclinic phase appears in comparable films [C-003].
- A-09: structural sameness is shown only by θ–2θ, for two of the four films.
- B-01: Fig. 2E shows roughening already during the −9 V scan 5, not first at +9 V as the text says; the 9 V threshold magnitude the conclusions use is unaffected (Phase 7: lowered from Major).
- B-02, B-06: starting RMS values quoted as ~2 Å and ~1.8 Å; the figures give ≈1.2 and ≈1.25 Å.
- B-05, E-08: transience is inferred from one map comparing different areas; "insulating" means below ~1 nA on a 0–55 nA scale.
- B-07 note: Fig. 3I's ferroelectric points at scans 8–9 differ from Fig. 3H.
- C-02: the height rise is ≈2.8–2.9 nm at the end of Fig. 4B (≈30% of it after scan 4), not "~2 nm" with "marginal" further increase. The Fig. 4B protocol is said to be shown in Fig. 4A, which shows none.
- C-03: the sentence on Fig. 4C is incomplete. The pristine amplitude is monotonic, not a butterfly.
- C-04: the off-field PFM loop after ±10 V tip cycling lacks an electrostatic control [C-006].
- C-06: later roughening in the ferroelectric film is attributed to leakage without current data.
- D-04: the quoted Mn L3/L2 values (3.45 ± 0.22 → 2.91 ± 0.07, p. 10) do not match Fig. 5D (pristine mean 2.78, SD 0.09; scanned mean 2.39, SD 0.27); only the direction agrees, which is what D-05 needs. No reference spectra or valence scale are given [C-002] (M-5). A per-region table stating which values are correct would resolve it (Phase 7: lowered from Major).
- D-03: Mn and Sr in the domes are attributed to Joule heating without evidence.
- D-07, D-09: the c-lattice SDs are not shown to reflect oxidation state. The mean c is the same in both films despite different mean L3/L2, the maps' pristine/scanned status is not stated, and the histogram binning differs.
- E-01: the coupled-redox mechanism is established for HZO/LSMO capacitors [C-001] and assumed for Y:HfO2.
- E-02: absolute oxygen deficiency of as-grown LSMO is not measured.
- E-09: the design rule rests on the undemonstrated OER pathway.
- F-01: original cooling conditions are not stated; Discussion and Conclusion name the change differently.
- F-07: "commonly observed yet rarely reported" carries no citation.
- F-08: the attribution to defect distribution rests on D-10.
- Fig. S3: Ec read from the loop is ≈4.1 MV/cm vs the caption's 3.5 MV/cm, and several axis tick labels are garbled. Switching peaks in S5B are at ≈ +8/−6 MV/cm, so coercive fields differ between figures without explanation.
- Fig. S4: bias "described in the Methods" but not given there. p. 9: the STEM preparation "described in the Methods section" is not in the Methods.
- References: Refs. 1/7, 16/32 and 28/29 are duplicates; Ref. 2 has no title; Ref. 25 lacks journal name and DOI; the DOIs of Refs. 10 and 27 are broken across lines. Ref. 14 carries a correction notice (background use only).
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review; intake not asked because the run was automated).

## 6. References

- Ref. 25 (Nukala et al., Science 2021; read as preprint arXiv:2010.10849) [C-001]: supports in part. It establishes reversible oxygen exchange between LSMO and HZO in capacitors and the reservoir role of LSMO. It concerns HZO under a top electrode in vacuum, not Y:HfO2 under a tip in ambient. Its data give the sign of LSMO chemical expansion used in I-2.
- Ref. 37 (Varela et al., PRB 2009) [C-002]: abstract only. It confirms that L2,3 fine structure is calibrated linearly against Mn valence; whether the paper follows its procedure could not be checked.
- Ref. 10 (Wei et al., Nat. Mater. 2018; preprint arXiv:1801.09008) [C-003]: supports the 1:3 multiplicity and wake-up-free switching in HZO. It also reports m-phase peaks at 28.3° above 9 nm, relevant to A-03.
- Ref. 8 (Yun et al., Nat. Mater. 2022; preprint arXiv:2109.05071) [C-004]: supports in part. It is the same Y:HfO2/LSMO/STO platform but describes the phase as Pca21 with a small rhombohedral distortion, and the text read does not state wake-up-free switching.
- Ref. 11 (Nukala et al., Ferroelectrics 2020; preprint arXiv:2005.01809) [C-005]: supports single r-phase, wake-up-free switching below 9 nm. It reports an oxygen-deficient HZO/LSMO interfacial layer.
- Brought in by this review: Balke et al., ACS Nano 2015 [C-006], showing off-field PFM butterfly loops and 180° phase flips in non-ferroelectric HfO2.
- Not read: Ref. 34 (Shao et al., Nano Lett. 2024; HZO, per its title) [C-007], the second citation for the coupled-redox mechanism; it remains unverified. Read at abstract level in Phase 7: Refs. 28/29 (Lee et al., 2023) [C-008], Ref. 30 (Jiang et al., 2021) [C-009] and Ref. 31 (Pešić et al., 2016) [C-010], background on oxygen vacancies and wake-up only. The correction notice on Ref. 14 [C-011] concerns the order and colours of curves in one figure panel. All other references were record-checked only.

## 7. Methods

- **M-1 Biased-tip SPM as device proxy:** the film-to-film contrast is sound. Scan parameters, environment and polarity separation are missing, and the transfer to devices is untested.
- **M-2 Faradaic budget:** the leakage charge exceeds the lattice-oxygen capacity by ≥4×, typically 10²–10³×.
- **M-3 Height budget:** LSMO oxidation predicts a contraction of 0.1–0.8 nm; the observed change is +2.8 nm.
- **M-4 Statistics:** the unit of replication for process claims is the film, and there is one optimized film. The yield intervals overlap with the best earlier film.
- **M-5 EELS processing:** standard white-line method, but text and figure disagree, there is no calibration, and the c-maps are not tied to oxidation state.
- **M-6 XRD:** orientation and 1:3 split are sound; phase purity and sameness across films are only partly shown.
- **M-7 PFM:** no electrostatic control after tip cycling. Device P–E independently confirms ferroelectricity.
- **M-8 Consistency and availability:** several values differ between text and figures, the process baseline is missing, and there is no data statement.

## 8. What would settle the open questions

1. A process table (deposition and cooling conditions, number of films) for every film, and the correct L3/L2 values per region with their uncertainty. These are disclosures that resolve D-04 and part of I-6 at once.
2. Unipolar biased-scan series (+9 V only, −9 V only) on fresh areas of a leaky film, in ambient and dry N2, followed by EELS t/λ and O-K maps of the resulting features (I-3, I-1).
3. Scan rate, pixel count and integrated charge for the Fig. 2I–K strip, compared with the oxygen lost from it (I-4).
4. EELS composition across the ferroelectric film's dark interfacial layer and an oxygen balance for the cycled stack (I-2).
5. AFM (W removed) and cross-sections of cycled ferroelectric and leaky capacitors (I-1).
6. XRD, biased-scan topography and EELS on several optimized films from separate growth runs, with yield intervals; EELS on the moderate film, including beneath good and bad capacitors (I-5, I-6).
7. PFM loops with cKPFM and Δh recorded after each scan in several areas (I-2).

No finding is Critical, so there is no minimal set for Critical findings. Items 1–3 would most change the assessment of the mechanism.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-05: operando surface measurements are a sensitive probe of reliability electrochemistry | established in part |
| C-01: devices exhibiting wake-up show a uniform height increase | established in part |
| E-04: arising from LSMO oxidation followed by oxygen migration into the ferroelectric | established in part |
| B-03: leaky devices show roughening and blisters | established in part |
| E-06: inhomogeneous LSMO promotes interfacial oxygen evolution | established in part |
| E-07: reaction electrons produce transient leakage | established in part |
| F-04: simple process changes, phase unchanged, reproducibly 100% ferroelectric | established in part |
| F-06: establishes a powerful diagnostic and practical route | established in part |

"Established in part" means only the narrower statement in each claim's block stands. For E-04, E-06 and E-07 that statement is a correlation (co-occurring oxidation and height rise; degradation on a film with scattered LSMO valence; transient leakage coinciding with roughening), not the mechanism as written.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rhombohedral Y:HfO2 phase | 2 | Partially Supported | Minor | Medium |
| A-02 | d-spacings and 3:1 multiplicity | 1 | Supported | none | High |
| A-03 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-04 | Surface roughness 2.4 Å | 1 | Supported | none | High |
| A-05 | Identical optimized processing for the variability study | 2 | Partially Supported | Minor | Medium |
| A-06 | Device yield counts | 1 | Supported | none | High |
| A-07 | Pr ≈ 8.5 µC/cm² | 1 | Supported | none | High |
| A-08 | Wake-up-free literature vs weak wake-up here | 1 | Supported | none | Medium |
| A-09 | Same structural features in leaky and ferroelectric films | 1 | Partially Supported | Minor | High |
| B-01 | Onset of roughening at +9 V (scan 6) | 2 | Contradicted | Minor | High |
| B-02 | Roughness from ~2 Å to ~1.5 nm | 1 | Partially Supported | Minor | High |
| B-03 (headline) | Leaky devices roughen and blister | 2 | Partially Supported | Major | Medium |
| B-04 | Current localized to actively deforming regions | 2 | Supported | none | Medium |
| B-05 | Conduction is transient and diminishes once roughening is complete | 2 | Partially Supported | Minor | Medium |
| B-06 | Ferroelectric region: weak roughening, no current | 1 | Partially Supported | Minor | High |
| B-07 | Leaky vs ferroelectric comparison | 2 | Supported | none | Medium |
| C-01 (headline) | Uniform height increase in devices exhibiting wake-up | 2 | Partially Supported | Major | Medium |
| C-02 | ~2 nm elevation; sharp rise then marginal increase | 1 | Partially Supported | Minor | High |
| C-03 | Pristine PFM: no switching | 1 | Partially Supported | Cosmetic | Medium |
| C-04 | Switchable polarization in the bias-cycled region | 2 | Partially Supported | Minor | Medium |
| C-05 | The height increase is the topographic signature of wake-up | 2 | Partially Supported | Major | Medium |
| C-06 | Later roughening is due to leakage onset | 2 | Unsupported | Minor | Medium |
| D-01 | ~2 nm dark interfacial layer correlates with the height rise | 2 | Supported | none | Medium |
| D-02 | Blisters indicate electrochemical reactions and gas evolution | 2 | Partially Supported | Major | Medium |
| D-03 | Mn and Sr in the blister from Joule heating | 2 | Unsupported | Minor | Medium |
| D-04 | L3/L2 from 3.45 ± 0.22 to 2.91 ± 0.07 | 2 | Contradicted | Minor | High |
| D-05 | The decrease means oxidation of LSMO | 2 | Supported | none | Medium |
| D-06 | Uniform L3/L2 means homogeneous oxidation | 2 | Partially Supported | Major | High |
| D-07 | Narrow c distribution as a consequence of homogeneous oxidation | 2 | Unsupported | Minor | Medium |
| D-08 | L3/L2 variability means inhomogeneous Mn oxidation in leaky LSMO | 2 | Supported | none | Medium |
| D-09 | Wider c spread reflects inhomogeneity | 2 | Unsupported | Minor | Medium |
| D-10 | Leakage and roughening are fundamentally related to inhomogeneous vacancies in LSMO | 3 | Unsupported | Major | Medium |
| E-01 | YHO and LSMO form a coupled redox system | 2 | Partially Supported | Minor | Medium |
| E-02 | As-grown LSMO is oxygen deficient | 2 | Partially Supported | Minor | Medium |
| E-03 | Wake-up is uniform LSMO oxidation, manifested as a height increase | 2 | Partially Supported | Major | Medium |
| E-04 (headline) | Height rise arises from LSMO oxidation followed by oxygen migration into the ferroelectric | 2 | Partially Supported | Major | Medium |
| E-05 | Oxygen-rich LSMO regions cannot accept oxygen, explaining device variability | 3 | Unsupported | Major | Medium |
| E-06 (headline) | Inhomogeneous LSMO promotes a competing oxygen-evolution reaction | 3 | Partially Supported | Major | Medium |
| E-07 (headline) | Electron generation from the reaction produces the transient leakage | 3 | Partially Supported | Major | Medium |
| E-08 | Conduction only while oxygen is released; reverts to insulating | 2 | Partially Supported | Minor | Medium |
| E-09 | Robust switching requires complete suppression of OER | 2 | Unsupported | Minor | Medium |
| F-01 | Cooling profile changed to 10 mbar and 6 °C/min | 1 | Partially Supported | Minor | High |
| F-02 | Optimized film has a more homogeneous Mn oxidation state | 2 | Unsupported | Major | High |
| F-03 | 100% yield, 10 tested, on one film | 1 | Supported | none | High |
| F-04 (headline) | Simple modifications, phase unchanged, reproducibly 100% ferroelectric | 2 | Partially Supported | Major | High |
| F-05 (headline) | Operando surface measurements as a sensitive probe of reliability electrochemistry | 2 | Partially Supported | Major | Medium |
| F-06 (headline) | Establishes a powerful diagnostic and a practical route | 2 | Partially Supported | Major | Medium |
| F-07 | Device-to-device variability in identical films is common but rarely reported | 1 | Unsupported | Minor | Medium |
| F-08 | Structurally similar samples respond differently, highlighting defect distribution | 2 | Partially Supported | Minor | Medium |

Totals: 11 Supported, 27 Partially Supported, 9 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nukala et al., Reversible oxygen migration and phase transitions in hafnia-based ferroelectric devices, Science 372, 630 (2021) (read as preprint arXiv:2010.10849v1) | full_text | confirmed |
| C-002 | Varela et al., Atomic-resolution imaging of oxidation states in manganites, Phys. Rev. B 79, 085117 (2009) | abstract | confirmed |
| C-003 | Wei et al., A rhombohedral ferroelectric phase in epitaxially strained Hf0.5Zr0.5O2 thin films, Nat. Mater. 17, 1095 (2018) (preprint arXiv:1801.09008v1) | full_text | confirmed |
| C-004 | Yun et al., Intrinsic ferroelectricity in Y-doped HfO2 thin films, Nat. Mater. 21, 903 (2022) (preprint arXiv:2109.05071v1) | full_text | confirmed |
| C-005 | Nukala et al., Guidelines for the stabilization of a polar rhombohedral phase in epitaxial Hf0.5Zr0.5O2 thin films, Ferroelectrics 569, 148 (2020) (preprint arXiv:2005.01809v2) | full_text | confirmed |
| C-006 | Balke et al., Differentiating ferroelectric and nonferroelectric electromechanical effects with scanning probe microscopy, ACS Nano 9, 6484 (2015) | full_text | corrected (unsupported: it shows charge injection on HfO2, not tip electrochemistry on hafnia; three statements reworded) |
| C-007 | Shao et al., Programmable ferroelectricity in Hf0.5Zr0.5O2 enabled by oxygen defect engineering, Nano Lett. 24, 1231 (2024) (Ref. 34) | metadata | unverified |
| C-008 | Lee et al., Role of oxygen vacancies in ferroelectric or resistive switching hafnium oxide, Nano Convergence 10, 55 (2023) (Refs. 28/29) | abstract | confirmed |
| C-009 | Jiang et al., Wake-up effect in HfO2-based ferroelectric films, Adv. Electron. Mater. 7, 2000728 (2021) (Ref. 30) | abstract | confirmed |
| C-010 | Pešić et al., Physical mechanisms behind the field-cycling behavior of HfO2-based ferroelectric capacitors, Adv. Funct. Mater. 26, 4601 (2016) (Ref. 31) | abstract | confirmed |
| C-011 | Publisher Correction to Schroeder et al., The fundamentals and applications of ferroelectric HfO2, Nat. Rev. Mater. (2022) (Ref. 14) | full_text | confirmed |

## Appendix C: Limits of this review

- The four references read in full were read as authors' preprints, not as published versions. Ref. 37 was read at abstract level only, as were Refs. 28/29, 30 and 31 (in Phase 7). Ref. 34 was not read and is unverified; no verdict rests on it. The remaining references were checked only as bibliographic records, and Refs. 2 and 23 not at all (no identifier; lookup failure).
- Plot values were read from figures embedded at 200 ppi and rendered at 300–600 dpi. Reading uncertainties are given where values are used (typically ±0.02 in L3/L2, ±0.05 nm in Δh, ±0.1–0.2° in 2θ).
- The calculations in M-2 and M-3 depend on parameters the paper does not state (scan rate, contact radius) or takes from a related system (the LSMO expansion coefficient from in-situ data on HZO/LSMO). They are given as parameter sweeps, and their conclusions hold across the swept ranges.
- No raw data were available. EELS spectra, topography files and P–E data could not be re-analysed.
- The review did not consult any other review of this paper.
