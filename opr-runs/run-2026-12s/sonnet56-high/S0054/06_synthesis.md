# Review of "Direct observation of reversible ionic polarization at a buried solid-state battery interface"

| | |
|---|---|
| Paper | arXiv:2609.12626v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that lithium in an Al2O3/Cu/Fe2O3/LAGP/LiCoO2/Cu thin-film stack moves reversibly between the cathode and the LiCoO2/LAGP interface under ±1 V, about 9.3% of the total, without loss, and calls this reversible ionic polarization seen directly. What the data show is narrower: in one heavy-ion recoil (ToF-ERDA) profile labelled +1 V, lithium is lower in the cathode region and higher at large depth than in the 0 V profiles, and the difference is gone at 0 V again. The single most important reason the interpretation does not stand is that the extra lithium is a broad tail running to the end of the plot, not shown to sit at the interface, and that no reference element, repeat of the biased state or electrical record separates a real Li transfer from a change in the measurement. In addition, the lithium inventory implied by the paper's own depth profiles is 15 to 23 times the neutron-profiling (NDP) value it quotes.

**In plain language.** The authors bombard a tiny layered battery with a heavy-ion beam to see where the lithium sits while a voltage is applied. One measurement with +1 V looks different, and the difference disappears when the voltage is removed. That is interesting, but it has not been shown where the lithium went, why, or how much, and the two ways of counting lithium in the paper disagree badly.

## 2. What the paper establishes

- A multi-element ToF-ERDA profile of the stack in which the layer order can be recognised (A-07, in part), and a lithium signal that follows cobalt in Fig. 2.
- A change at +1 V that no rigid shift of the 0 V curve reproduces (C-02).
- A second 0 V profile that matches the first closely (C-07): after the +1 V step the sample, or the measurement, returned to where it was. The 0 V pair also gives a useful repeat scatter of about 1 at.%.
- No lasting loss larger than a few per cent after that step (D-03).
- Recoil profiling of this kind, with Li and Co measured together, is a sensible route to the question; NDP is an established Li technique (A-05).
- Background statements on theory and interfacial storage are supported (E-02, E-03); a hedged implication for impedance is reasonable (D-05); a weak Li signal does extend to the Fe2O3 depths (B-02); the stated 450 nm is consistent with the depth scale (A-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Polarization at the buried interface is not shown (C-11, C-13, D-02, E-05, E-06, A-06)

- The +1 V excess begins near 3350e15 at/cm2, where the cathode signal is falling, and runs to the end of the plot. About half of it (3.1e16 of 5.8e16 /cm2, digitised) lies deeper than 4500e15, where Fig. 2 has the lower Cu collector and Al2O3. Fig. 3 has no layer markers, and Figs. 2 and 3 differ, so the interface cannot be placed in Fig. 3; nothing shows the excess sits at it (C-11).
- The change spans the whole profile. A one-sided depth tail applied to part of the 0 V curve reproduces it, so localisation is not shown (C-13). It is not a rigid shift, as the paper says (C-02).
- Nanometre resolution is stated but not shown: the top Cu edge in Fig. 2 spans roughly 80 to 100 nm (at an assumed 0.1 nm per 1e15 at/cm2) (A-06).
- Size check (calculated here): the paper's 2.06e15 Li+/cm2 is 3.3 C/m2. Uncompensated, that needs about 37 V across 1 nm at a relative permittivity of 10, against 1 V applied. It would have to be compensated by electrons, either through electrode reactions (charging a cell) or as a very large interfacial double layer (about 330 uF/cm2; that this is very large is recalled, not checked). No current or charge is reported that could tell which.
- So direct observation of ionic polarization (D-02), a general "reconfigurable ionic region" (E-05) and insight into space charge (E-06) do not follow. The narrower statement that recoil profiling of a biased stack is a route to such study stands.

What would resolve it: Li, Co, P and Cu profiles from the same runs over repeated cycles, a stated depth resolution, recorded charge, and NDP in the same states.

#### I-2: The claim that no earlier direct evidence existed (E-01)

Earlier work measured lithium redistribution at buried interfaces in solid-state cells under charge or bias: operando NDP on Si/LiPON/LiCoO2 cells [C-002, cited by the paper as [9]], NDP on a thin-film cell [C-022, cited as [11]], in-operando ERDA and RBS showing reversible Li transport [C-012], ion-beam (ERD) measurements of Li moving to, or depleted at, a LiCoO2/electrolyte interface [C-010, C-011], a review of such studies [C-030], and in situ electron imaging of interfacial Li accumulation [C-013]. What may be new here (an amorphous LiCoO2/LAGP pair) should be stated as such. Several of these were read as abstracts only.

### 3.2 Major

#### I-3: The bias-induced change is not separated from a change in the measurement (C-01, D-01, C-05, C-10)

There is one +1 V run and no element that should stay fixed. In this review, giving 30% of the 0 V curve a one-sided exponential depth tail (two fitted parameters) reproduced the +1 V curve to 0.85 to 0.9 at.% rms, less than the 1.1 to 1.2 at.% between the two 0 V runs; a symmetric Gaussian broadening fits less well (1.2 to 1.5 at.%). This does not show that the change is an artefact; it shows the Li curve alone cannot tell. The stated direction is also odd: a positive anode should push Li+ toward the cathode, but the profile moves toward the anode. The 9.3% has no stated method or uncertainty; the profile difference is of that size (9 to 12%), against about 4 to 5% between repeats. The return at 0 V argues against permanent change, not against reversible instrumental causes; TOF-ERDA (studied with light ions) is also reported to damage batteries more than other ion-beam methods [C-003].

What would resolve it: reference elements in all four states (if Co and Cu stay fixed while Li moves, the instrumental explanation is ruled out), repeats, a fluence series, and the voltage convention and record.

#### I-4: Polarity reversal is not demonstrated (C-08, C-09)

The cathode profile was already restored at 0 V, before -1 V was applied. The -1 V curve differs from the 0 V curves by about as much as they differ from each other (4.5% gain and about 7% loss, against about 4% and 4.5 to 5%). "±1 V" and "completely reversed" suggest a response to both signs; only +1 V shows one. Resolution: +1 V followed directly by -1 V, repeated.

#### I-5: The lithium inventory does not add up (A-04, C-12, C-03, C-04)

- NDP gives 2.21e16 Li/cm2. Integrating the paper's own profiles gives about 3.3e17 (Fig. 2) and 5.1e17 (Fig. 3, 0 V) (A-04). One hypothesis: the NDP number is 6Li only (NDP counts 6Li [C-014]; a natural fraction of about 7.6%, recalled and not checked, would bring it to 2.9e17).
- The 2.06e15 /cm2 and 1.7e-5 C are computed correctly from the NDP value and inherit the discrepancy (C-06, Minor).
- NDP is reported only before bias, so it cannot confirm conservation or the ERDA change (C-12).
- Conservation depends on the integration window: +2.6% over the whole plot, -6% over roughly the LiCoO2 plus LAGP range of Fig. 2 (C-03). The extra deep signal at +1 V would, at face value, be lithium in the collector and substrate (C-04).
- Fig. 2 and Fig. 3 also show different pristine Li profiles (integral and mean depth).

Resolution: NDP spectrum and isotope treatment, per-layer integrals with uncertainties, and one stated relation between Figs. 2 and 3.

#### I-6: Interphase formation is not excluded (D-06)

A Li profile with broad resolution after one low-voltage step cannot see a thin interphase. LAGP is reduced near 2.4 V vs Li/Li+ [C-009], and no chemical or structural probe was used. The text itself says further operando work is needed for longer cycling or higher voltage. What stands is that the Li profiles do not require an interphase.

## 4. Minor and cosmetic points

- A-01 (Minor): no XRD or TEM shows the layers are amorphous.
- A-03 (Minor): LAGP's window is limited on the reducing side, which faces the Fe2O3 anode.
- A-07 (Minor): layers overlap; Al does not separately mark LAGP.
- B-01 (Minor): Fig. 2 puts the lithium with the cobalt in the cathode, not concentrated at the interface.
- C-06 (Minor): the absolute number of atoms and the charge rest on the NDP value, which the depth profiles contradict (see I-5); the 9.3% does not depend on it.
- D-04 (Minor): the site-energy picture is an untested expectation; its reference was not readable.
- D-07 (Minor): a net profile change cannot say which ions are mobile.
- E-04 (Cosmetic): the references for thin-film cells as a model system include work on bulk high-voltage cells.
- Editorial: the "APS/123-QED" template line, a stray bracket after an affiliation ("India["), reference [1] without journal or pages, a few grammatical slips ("serve ideal model system", "minimizing with").

## 6. References

[6] and [7] support what they are cited for. [9] supports the NDP statement, and also contradicts the claim of no earlier evidence. [13] supports ion-beam Li profiling in part; its abstract does not establish nanometre resolution under these conditions and reports higher beam damage. [19] to [22] support air stability and a stated wide window in part; the abstract of [21] reports a LiCoO2 / LAGP / Li coin cell that was charged and discharged, but nothing read tests the stability of the LiCoO2 / LAGP interface itself. [2] and [3] are about bulk high-voltage cells. [1], [4], [5], [10], [12], [14] to [16] and [23] could not be read beyond their records. All 23 records match Crossref (one only differs by accented characters lost in text extraction); no notices were found.

## 7. Methods

- ToF-ERDA: a suitable multi-element method; resolution, beam damage, calibration and spot policy are not reported.
- NDP against ERDA: totals disagree by more than tenfold.
- Controls: the second 0 V run is a real strength; no reference element or repeat of the biased states.
- Electrochemistry: no current, charge, timing or statement of whether bias was held during measurement.
- Integration: arithmetic correct; limits and uncertainties absent.
- Samples: one stack, no structural characterisation, device count not stated.
- Availability: no data statement; neither spectra set is available.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical issue on the interface (I-1).

1. All element profiles (Co, P, Ge, Cu, Fe) alongside Li for the four states.
2. Several bias cycles on a fixed spot, with a 0 V fluence series and a measured depth resolution.
3. Recorded current and charge, compared with the Li moved.
4. NDP spectra with isotope treatment, measured in each state.
5. A voltage series, and a control stack without LAGP or without Fe2O3.
6. Cross-section chemical analysis for an interphase.
7. A statement of what is new relative to the earlier studies (this resolves I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: nanometre-scale ToF-ERDA resolution | established in part |
| C-01: Li decreases in the cathode at +1 V | established in part |
| C-11: Li accumulates at the LCO/LAGP interface | not established |
| C-03: total Li constant | established in part |
| C-05: 9.3% redistributed | established in part |
| C-07: return after removing bias | established |
| C-09: polarity reversal completely reverses | established in part |
| C-10: reversible ±1 V redistribution of 9.3% in the interface region | established in part |
| D-01: recovery excludes other causes | established in part |
| D-02: direct observation of ionic polarization | not established |
| D-03: not irreversible lithium loss | established |
| E-01: no earlier direct evidence | contradicted |
| E-05: interfaces as reconfigurable ionic regions | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layers amorphous | 1 | Unsupported | Minor | High |
| A-02 | Stack about 450 nm | 1 | Supported | none | Medium |
| A-03 | LAGP stable, wide window | 1 | Partially Supported | Minor | Medium |
| A-04 | NDP total Li | 2 | Contradicted | Major | High |
| A-05 | NDP method | 1 | Supported | none | Medium |
| A-06 | Nanometre resolution | 2 | Partially Supported | Major | Medium |
| A-07 | Layers resolved | 1 | Partially Supported | Minor | High |
| B-01 | Li concentrated at interface | 1 | Contradicted | Minor | High |
| B-02 | Signal into Fe2O3 | 1 | Supported | none | Medium |
| C-01 | Cathode Li falls at +1 V | 3 | Partially Supported | Major | Medium |
| C-11 | Accumulation at interface | 3 | Unsupported | Critical | Medium |
| C-02 | Not a uniform shift | 2 | Supported | none | Medium |
| C-13 | Localised redistribution | 2 | Unsupported | Major | Medium |
| C-03 | Total Li constant | 2 | Partially Supported | Major | Medium |
| C-04 | No loss to collector or substrate | 2 | Contradicted | Major | Medium |
| C-05 | 9.3% redistributed | 2 | Partially Supported | Major | Medium |
| C-06 | Atoms and charge | 2 | Contradicted | Minor | High |
| C-07 | Return at 0 V | 2 | Supported | none | High |
| C-08 | -1 V restores cathode | 2 | Unsupported | Major | Medium |
| C-09 | Completely reversed on polarity reversal | 2 | Partially Supported | Major | Medium |
| C-10 | ±1 V, 9.3%, interface region | 2 | Partially Supported | Major | Medium |
| C-12 | NDP links to depth changes | 2 | Unsupported | Major | High |
| D-01 | Recovery excludes other causes | 2 | Partially Supported | Major | Medium |
| D-02 | Ionic polarization observed | 3 | Unsupported | Critical | Medium |
| D-03 | No irreversible loss | 2 | Supported | none | Medium |
| D-04 | Only accessible sites respond | 1 | Unsupported | Minor | Low |
| D-05 | May affect impedance | 1 | Supported | none | Medium |
| D-06 | No permanent interphase | 2 | Unsupported | Major | Medium |
| D-07 | Limited mobile population | 2 | Unsupported | Minor | High |
| E-01 | No earlier evidence | 2 | Contradicted | Critical | Medium |
| E-02 | Theory predicts space charge | 1 | Supported | none | High |
| E-03 | Capacitive to battery-like | 1 | Supported | none | Medium |
| E-04 | Thin films as model system | 1 | Partially Supported | Cosmetic | Medium |
| E-05 | Reconfigurable ionic regions | 3 | Unsupported | Critical | Medium |
| E-06 | Insight into space charge | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swift and Qi 2019 [6] | full text | confirmed |
| C-002 | Fuller et al. 2021 [9] | full text | confirmed |
| C-003 | Mathayan et al. 2021 [13] | abstract | corrected |
| C-004 | Zhukovskii et al. 2006 [7] | abstract | confirmed |
| C-005 | Cretu et al. 2023 [19] | full text | confirmed |
| C-006 | Jung et al. 2025 [20] | abstract | confirmed |
| C-007 | Park et al. 2023 [21] | abstract | corrected |
| C-008 | Li et al. 2024 [22] | abstract | confirmed |
| C-009 | Schwietert et al. 2020 | full text | confirmed |
| C-010 | Tsuchiya et al. 2015 | abstract | confirmed |
| C-011 | Tsuchiya et al. 2019 | abstract | corrected |
| C-012 | Mathayan et al. 2021, Mater. Today Energy | abstract | confirmed |
| C-013 | Wang et al. 2020 | full text | confirmed |
| C-014 | Verhallen et al. 2018 | abstract | confirmed |
| C-015 | Zhang et al. 2021 [2] | abstract | confirmed |
| C-016 | Son et al. 2025 [3] | abstract | confirmed |
| C-017 | [1] | metadata | unverified |
| C-018 | Amiki et al. 2013 [4] | metadata | unverified |
| C-019 | Sun et al. 2017 [5] | metadata | unverified |
| C-020 | Liu et al. 2014 [8] | abstract | confirmed |
| C-021 | Nagpure et al. 2011 [10] | metadata | unverified |
| C-022 | Tomandl et al. 2020 [11] | abstract | confirmed |
| C-023 | Pivarníková et al. 2024 [12] | metadata | unverified |
| C-024 | Hong et al. 1997 [14] | metadata | unverified |
| C-025 | Dobrovodský et al. 2026 [15] | metadata | unverified |
| C-026 | Noga et al. 2017 [16] | metadata | unverified |
| C-027 | Schäfer and Weitzel 2018 [23] | metadata | unverified |
| C-028 | Ceccio et al. 2025 [17] | abstract | confirmed |
| C-029 | Ceccio et al. 2026 [18] | abstract | confirmed |
| C-030 | Morita et al. 2021 | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists and no data are available. All numbers from Figs. 2 and 3 were digitised from low-resolution embedded images (about ±0.5 to 1 at.%; integrals a few per cent).
- Several publisher and repository hosts were blocked in this session, so [13] and most prior work were read as abstracts, and [1], [4], [5], [10], [12], [14] to [16] and [23] not at all.
- The 0 V first-run curve is partly hidden under the later curves in Fig. 3, so window totals that involve it are uncertain by about 2%.
- The search for prior work was brief and not systematic.
- The natural 6Li fraction and the atomic density used for depth-to-nanometre conversion are recalled or assumed, and are marked where used.
- The reviewer did not have the raw ERDA or NDP spectra, so instrumental explanations are tested only for consistency, not confirmed.
