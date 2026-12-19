# Review of "Direct observation of reversible ionic polarization at a buried solid-state battery interface"

| | |
|---|---|
| Paper | arXiv:2609.12626, v1 (submitted 11 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-18); no ancillary files |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review; the run was automated and the intake question was not asked) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high for phases 0 to 6; Phase 7 by a separate sub-agent, same model, effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial: C-001 to C-004 and C-012 were opened at abstract level (C-004 from its arXiv version); C-005 to C-011 stayed unverified (metadata only). No Critical severity or Contradicted verdict rests on an unverified source. |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ToF-ERDA lithium depth profiles of one thin-film Al2O3/Cu/Fe2O3/LAGP/LCO/Cu stack (about 450 nm) at 0 V, +1 V, 0 V and −1 V, and one neutron-depth-profiling (NDP) total for the pristine stack. From them it concludes that ±1 V reversibly redistributes about 9.3% of the Li at the buried LCO/LAGP interface, with the total conserved, and that this is a direct observation of reversible interfacial ionic polarization. What holds: the +1 V profile differs from the first 0 V profile by about 10% of its Li inventory (Fig. 3), the 0 V profile taken afterwards is closer to the first one than the +1 V profile is, and the Li total over the plotted depth range is the same to about ±4%. What does not hold as written: the NDP total (2.21 x 10^16 cm^-2) is about 23 times smaller than the integral of the paper's own ERDA Li profile (about 5.2 x 10^17 cm^-2), so the absolute amount (2.06 x 10^15 cm^-2) and charge (1.7 x 10^-5 C) are not consistent with Fig. 3; the excess Li under +1 V sits at depths where Fig. 2 puts the Fe2O3, lower Cu collector and substrate, not at the LCO/LAGP interface; the −1 V profile equals the 0 V ones, so no opposite response is seen; and nothing measured separates polarization from beam effects or from ordinary Li transfer between the electrodes. The most important reason is the first: the quantitative scale of the central result is inconsistent within the paper (I-1), and the interface localization and the "polarization" reading each lack the measurement that would support them (I-2, I-4).

**In plain language.** The authors put a thin battery stack under a small voltage and counted lithium atoms at different depths with an ion beam. Under +1 V about a tenth of the lithium appears at different depths, and it moves back when the voltage is removed. The paper says this shows lithium collecting at one interface like a charged layer. The figures show the lithium moving across much of the stack, the paper's two ways of counting lithium disagree by a factor of about 20, and the experiment has no repeat runs or error bars, so the claim of a "direct observation" at the interface is not yet established.

## 2. What the paper establishes

- The stack has the layer sequence Cu, LCO, LAGP, Fe2O3, Cu, Al2O3 (A-01), with strong overlap of the thin LAGP and Fe2O3 layers (B-01), and a Li signal of several at.% at the depths of Fe2O3 and beyond in the as-deposited state (B-03).
- Between the 0 V and +1 V ERDA profiles, Li leaves the LCO depth range (about 8% of the ERDA inventory) and appears at greater depth; the change is about twice the difference between the two nominally identical 0 V profiles (C-01, narrower form). The profile after the bias is removed is close to the first one (C-03), and the −1 V profile is also close to it (C-04).
- About 10% (8 to 12%) of the ERDA-integrated Li differs in depth between the +1 V and first 0 V profiles (D-01, narrower form); over the plotted 0 to 6500 x 10^15 at/cm^2 range the Li total is the same to about ±4% in the four conditions (D-02, narrower form).
- A large permanent Li loss or trapping (more than about 4% of the inventory) between the first and second 0 V profiles is excluded for this sample (E-01, narrower form).
- A reversible bias-dependent Li profile change in one LCO/LAGP/Fe2O3 stack (E-02, E-03, narrower forms).
- The text states two limits itself: the microscopic origin "remains unresolved" and "operando structural and spectroscopic measurements will be required" (E-06, E-07).
- Done well: ERDA gives a Li/Co ratio of about 1.1 in the LCO layer, as expected for LiCoO2 (B-05 note); the profiles of the four conditions differ in noise and detail, so they are separate measurements (P-19); the paper's arithmetic from 9.3% to atoms and charge is correct (D-05).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The ERDA and NDP lithium scales disagree by a factor of about 23, so the absolute amount and charge are not supported (A-04, D-04, D-05; B-05 and E-08 are Minor)

NDP gives 2.21 ± 0.08 x 10^16 Li/cm^2 (p. 4). The Li profile of Fig. 3 integrates to about 5.2 x 10^17 Li/cm^2 (digitized, ± 2%); the layer composition of Fig. 2 (Li and Co at about 20 at.% over ~100 to 200 nm of LCO) matches the ERDA figure: 2.21 x 10^16 would be about 7 nm of stoichiometric LCO, 5.2 x 10^17 about 170 nm. The 9.3% is a fraction of the ERDA inventory, yet it is multiplied by the NDP total to give 2.06 x 10^15 cm^-2 (p. 5), 23 to 27 times smaller than the 4.8 to 5.6 x 10^16 cm^-2 the Fig. 3 profiles move. The charge of 1.7 x 10^-5 C inherits the factor (about 4 x 10^-4 C by the ERDA scale) and no charge was measured. NDP was run once, before bias, so it contributes no test of conservation. The stated stack thickness (about 450 nm) fits the ERDA depth scale (340 to 510 nm in Fig. 2), which favours the ERDA scale; if the NDP figure were a 6Li value, dividing by the natural abundance (about 7.5%, recalled, not checked) would give about 2.9 x 10^17 and leave a factor of about 1.7, but the paper says "total lithium" and states no abundance. Which scale is wrong is not decidable from the paper alone. Resolved by: the NDP spectrum with area and efficiency; NDP and ERDA on the same spot, before and after bias; layer thicknesses.

#### I-2: The Li excess under +1 V is not localized at the LCO/LAGP interface, depth resolution is not shown, and conservation depends on the window (B-04, C-01, D-02, D-03)

By Fig. 2 the LCO/LAGP crossover is at about 2700 to 3100 x 10^15 at/cm^2 and the lower Cu collector peaks at 4080 with the substrate rising beyond ~4000. The +1 V excess is at 3500 to 6500 (about +45 x 10^15 at/cm^2, +30 of it at 4000 to 5000), 90 to 180 nm deeper than the interface, while the loss (−41) is spread over the LCO range. No depth resolution is given; visible edges are 80 to 110 nm wide and the cited ref [13] (C-001) reports about 10 nm only under optimized light-ion conditions. Conservation holds to about ±4% over the plotted 0 to 6500 range but, within the LCO and LAGP layers alone, the paper's stated window, the +1 V profile has about 8% less Li. The statement that no Li goes to the collector or substrate (D-03) cannot be made from these data, and NDP was not repeated after bias. Resolved by: a depth-resolution test at the interface depth, post-bias NDP and Li profiles with the Fe, Cu and Al signals overlaid at better resolution.

#### I-3: Effect size, reproducibility and reversal are not quantified (C-05, D-01)

There are no error bars and one run per condition. The second 0 V profile differs from the first by 4 to 6% of the inventory (gain and loss, 0 V 2nd) and the −1 V profile by 4 to 8%, against 10 to 11% for +1 V. So the 9.3% has an unquantified uncertainty of several percentage points, the "completely reversed" of the abstract becomes "returns close to its original state" in the text (p. 6), and −1 V shows no opposite response. Polarity was not reversed directly after +1 V (a 0 V state lies between). The abstract's "9.3% of lithium in the interface region" and the text's "of the total lithium content" are different denominators. Resolved by: repeated 0, +1, 0, −1, 0 V series with uncertainties on each profile and on their differences.

#### I-4: Nothing measured separates interfacial polarization from beam effects or ordinary Li transfer between the electrodes (E-01, E-02, E-03, F-04)

The measured quantity is a Li depth profile. Not measured: potential, field, interfacial charge, current, or any width at the interface; the response spans about 250 to 400 nm, most of the stack, and ~10% of the film's Li (about 4 x 10^-4 C over 5 mm^2 on the ERDA scale) is the size of a bulk battery charge transfer. The profiles are taken in sequence with no fluence or zero-bias dose series, although ref [13] (C-001, abstract level) reports ToF-ERDA to damage Li batteries more than other ion-beam methods, and the inventory reads 524, 509 and 498 (± 10) from the +1 V profile on (a fall of about 5%, not monotonic over all four profiles). The return of the profile excludes a large permanent loss, not beam effects or reversible faradaic transfer. The claim of a direct observation at the buried interface, the generalization to "buried interfaces in solid-electrolyte systems" from one sample, and the link to resistance and capacitance (F-04) go beyond the data. For comparison, C-003 (abstract level) measured an interfacial Li-ionic space-charge layer by its potential drop (1.3 V within 10 nm). Resolved by: a potential or charge profile with the Li profile, an operando current record, a zero-bias dose series, and repeats on more than one stack.

## 4. Minor and cosmetic points

- A-02: the layers are called amorphous from the deposition temperature; no structural data.
- B-05: the ERDA concentrations come with no uncertainty or calibration description; the scale is plausible (Li/Co about 1; depth axis matches the stated thickness) and its conflict with NDP is under I-1.
- E-08: NDP was measured once, before bias, and cannot test conservation; the conservation argument rests on the ERDA integrals alone.
- B-01: Al in Fig. 2 marks the substrate, not LAGP; the LAGP and Fe2O3 plateaus reach 60 to 70% and 30% of the nominal element fractions.
- B-02: Li is not "concentrated primarily at the cathode/electrolyte interface": in Fig. 2 it tracks Co and peaks inside the LCO, 70 to 100 nm above the crossover.
- C-02, C-04, E-05: the shift is not "localized" or "nanometer-scale"; −1 V restores nothing beyond 0 V 2nd.
- D-06, E-07: the "immobile majority" and the site-energy mechanism are untested; the authors call the origin unresolved.
- E-04, F-03: no space-charge or impedance measurement behind these statements.
- E-09: conservation to about ±4% over the probed range supports "internal redistribution" only for the whole range.
- F-01, F-02: "no direct experimental evidence" has no literature search behind it and the statement that electron and X-ray methods cannot quantify Li is overstated (C-002, C-003, abstract level; neither abstract reports reversal); the results do not depend on them.
- The polarity convention ("+1 V to the anode") is not defined; the observed direction of Li movement is the charging direction for a positive cathode.
- A-03: the ~450 nm thickness has no stated method; Fig. 2 fits within a factor of about 1.3.
- Fig. 2 shows 4 to 5 at.% H across the stack; its behaviour under bias is not reported.
- No data or code availability statement.

## 5. Concerns raised at intake

None: this was a standard review in an automated run.

## 6. References

Reference [13] (C-001, abstract level) supports depth-resolved ion-beam Li profiling of thin-film batteries and ~10 nm resolution only under optimized light-ion conditions; it reports higher beam damage for ToF-ERDA, which the paper does not address (Supports in part). Reference [6] was read at abstract level in its arXiv version (C-004; it supports the sentence it is cited for). References [7] and [9] could not be read (C-005, C-006; publisher pages refused). Ref [23] and refs [19] to [22] were not opened; [14] to [16] (instrument papers) were not read. All 23 records match their DOIs. Two relevant works not cited by the paper were opened at abstract level: C-002 (in-operando ERDA of Li under bias in thin-film batteries) and C-003 (electron-holography observation of a Li-ionic space-charge layer).

## 7. Methods

The profiles resolve the layer sequence and the Li/Co ratio fits LiCoO2, and arithmetic is correct. Gaps: no depth resolution, uncertainty, calibration, processing description or beam-damage control for ToF-ERDA (Topic 1); no bias protocol, current record, polarity convention or dose control (Topic 2); NDP once, before bias, inconsistent with ERDA (Topic 3); one sample and no repeat statistics (Topic 4); undisclosed integration windows (Topic 5); no structural or thickness data (Topic 6); no measure separating polarization from Li transfer (Topic 7); no data or code (Topic 8). Details in `05_methods.md`.

## 8. What would settle the open questions

Smallest set for I-1 and I-2 (marked *):

1. * The NDP spectrum (area, time, efficiency) and an ERDA/NDP comparison on the same spot with layer thicknesses; NDP again after the bias sequence.
2. * A depth-resolution measurement at the LCO/LAGP depth and Li profiles with Fe, Cu and Al overlaid, giving the integration windows.
3. Repeats of the 0, +1, −1, 0 V sequence with uncertainties; −1 V applied directly after +1 V.
4. A zero-bias fluence series and bias runs at differing fluence.
5. The electrical record (current, charge, polarity) during the bias, compared with the Li count.
6. A potential or charge profile across the interface (for instance operando electron holography) and a second stack or thickness series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: +1 V decreases cathode Li and accumulates it at the LCO/LAGP interface | established in part |
| C-05: the redistribution is "completely reversed" on polarity reversal | established in part |
| D-01: about 9.3% of Li redistributed under ±1 V | established in part |
| D-02: total Li content conserved | established in part |
| E-01: recovery excludes trapping, decomposition, delithiation and beam effects | established in part |
| E-02: direct observation of reversible ionic polarization at the buried interface | established in part |
| E-03: buried interfaces can be electrically reconfigurable ionic regions | established in part |
| F-04: direct microscopic evidence, and a way to link to space charge and resistance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stack architecture | 1 | Supported | | High |
| A-02 | Amorphous layers | 1 | Unsupported | Minor | Medium |
| A-03 | Stack thickness | 1 | Supported | | Medium |
| A-04 | NDP total Li areal density | 2 | Unsupported | Major | Medium |
| A-05 | NDP as an absolute reference | 1 | Supported | | Medium |
| A-06 | Choice of LAGP | 1 | Supported | | Low |
| B-01 | Layers resolved in Fig. 2 | 1 | Partially Supported | Minor | Medium |
| B-02 | Li concentrated at the interface | 1 | Contradicted | Minor | Medium |
| B-03 | Li signal in Fe2O3, as deposited | 1 | Supported | | Medium |
| B-04 | ToF-ERDA nanometer-scale resolution | 2 | Partially Supported | Major | Medium |
| B-05 | ERDA concentrations quantitative | 2 | Partially Supported | Minor | Medium |
| C-01 | Li decrease and accumulation under +1 V | 2 | Partially Supported | Major | Medium |
| C-02 | Localized redistribution toward the interface | 2 | Partially Supported | Minor | Medium |
| C-03 | Return after removal of bias | 2 | Supported | | Medium |
| C-04 | −1 V restores cathode Li | 2 | Partially Supported | Minor | Medium |
| C-05 | Redistribution completely reversed | 2 | Partially Supported | Major | Medium |
| D-01 | 9.3% of the Li redistributed | 2 | Partially Supported | Major | Medium |
| D-02 | Total Li content conserved | 2 | Partially Supported | Major | Medium |
| D-03 | No Li lost to collector or substrate | 2 | Unsupported | Major | Medium |
| D-04 | 2.06 x 10^15 Li atoms per cm^2 | 2 | Contradicted | Major | Medium |
| D-05 | Reversible ionic charge 1.7 x 10^-5 C | 2 | Unsupported | Major | Medium |
| D-06 | Limited mobile population, rest immobile | 2 | Unsupported | Minor | Medium |
| E-01 | Recovery excludes trapping and beam effects | 3 | Partially Supported | Major | Medium |
| E-02 | Direct observation of reversible polarization | 3 | Partially Supported | Major | Medium |
| E-03 | Buried interfaces as reconfigurable ionic regions | 3 | Partially Supported | Major | High |
| E-04 | Insight into space-charge physics | 3 | Unsupported | Minor | High |
| E-05 | Consistent with polarization, nanometer-scale region | 2 | Partially Supported | Minor | Medium |
| E-06 | Measurements do not require an interphase | 2 | Supported | | Medium |
| E-07 | Site-energy mechanism | 1 | Unsupported | Minor | Medium |
| E-08 | NDP/ToF-ERDA critical for the origin | 2 | Unsupported | Minor | High |
| E-09 | Conservation and reversibility show internal redistribution | 2 | Partially Supported | Minor | Medium |
| F-01 | No direct experimental evidence exists | 2 | Unsupported | Minor | Medium |
| F-02 | Electrons and X-rays cannot quantify Li | 1 | Partially Supported | Minor | Medium |
| F-03 | Possible contribution to impedance | 1 | Unsupported | Minor | High |
| F-04 | Direct evidence and link to space charge and resistance | 3 | Partially Supported | Major | High |
| F-05 | Fields redistribute mobile ions | 1 | Supported | | High |

Totals: 8 Supported, 16 Partially Supported, 10 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mathayan et al., J. Appl. Phys. 130, 125306 (2021) [ref 13] | abstract | confirmed |
| C-002 | Mathayan et al., Appl. Phys. Lett. 117, 023902 (2020) | abstract | confirmed |
| C-003 | Nomura et al., Angew. Chem. Int. Ed. 58, 5292 (2019) | abstract | confirmed |
| C-004 | Swift and Qi, Phys. Rev. Lett. 122, 167701 (2019) [ref 6] | abstract | confirmed |
| C-005 | Zhukovskii et al., Phys. Rev. Lett. 96, 058302 (2006) [ref 7] | metadata | unverified |
| C-006 | Fuller et al., ACS Energy Lett. 6, 3944 (2021) [ref 9] | metadata | unverified |
| C-007 | Schäfer and Weitzel, Mater. Today Phys. 5, 12 (2018) [ref 23] | metadata | unverified |
| C-008 | Cretu et al., ACS Appl. Mater. Interfaces 15, 39186 (2023) [ref 19] | metadata | unverified |
| C-009 | Jung et al., J. Mater. Chem. A 13, 4624 (2025) [ref 20] | metadata | unverified |
| C-010 | Park et al., ECS Meeting Abstracts 244, 277 (2023) [ref 21] | metadata | unverified |
| C-011 | Li et al., Energy Environ. Sci. 17, 5521 (2024) [ref 22] | metadata | unverified |
| C-012 | Liu et al., Angew. Chem. Int. Ed. 53, 9498 (2014) [ref 8] | abstract | confirmed |

## Appendix C: Limits of this review

- Refs [7], [9] (publisher pages refused), [23], [19] to [22] (not opened) and [14] to [16] (instrument papers, not read) were not read; statements touching them are unverified.
- C-001, C-002, C-003 and C-012 were read at abstract level only, from the Crossref record, and C-004 from the arXiv record; the full texts were not opened.
- The depth and concentration values in sections 2 and 3 were read by digitizing the embedded Fig. 2 and Fig. 3 images (concentration ± 0.3 at.%, depth ± 15 x 10^15 at/cm^2, integrals ± 10 x 10^15 at/cm^2, with the black curve partly hidden behind the others). The ERDA-to-NDP factor of about 23 holds within these uncertainties.
- No raw ERDA or NDP data, no supplementary material and no electrochemical data exist for this paper.
- The atomic densities used to convert depth to nm (0.9 to 1.2 x 10^23 atoms/cm^3) are typical values, not the paper's.
- The review was done in one pass by one model; the Phase 7 check was done by a separate sub-agent (see `07_verification.md`).
