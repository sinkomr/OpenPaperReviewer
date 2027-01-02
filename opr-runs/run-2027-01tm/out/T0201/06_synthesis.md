# Review of "Record magnetoresistance, enhanced superconductivity, and fermiology in WTe2"

| | |
|---|---|
| Paper | arXiv:2604.23378v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows WTe2 by horizontal flux transport and reports very high residual resistivity ratios and magnetoresistance, a low defect density, quantum oscillations and a field-induced valley splitting in a gated monolayer, and superconductivity up to about 1.65-1.7 K. The central experimental advances hold: cleaner bulk crystals, clear monolayer Landau fans with 2- and 4-fold degeneracy, and a Tc well above earlier monolayer values. The wording goes further than the evidence in several places. WP2 has a larger reported magnetoresistance at 63 T, oscillations in doped metallic monolayer WTe2 were reported in 2021, the order-of-magnitude disorder reduction depends on the comparison chosen, the splitting value is not pinned down, and the stated zero-resistance threshold of 1.0e12 cm-2 conflicts with the paper's own 20 mK trace. The most important limit is that the monolayer results come from one selected device.

**In plain language.** The team made noticeably purer crystals of a layered metal and found that a single atomic sheet of it superconducts at a higher temperature than before. That looks sound. Some "first" and "record" statements are too broad, and a few numbers disagree with the paper's own graphs.

## 2. What the paper establishes

- Horizontal flux transport gives WTe2 crystals with RRR above 12000, several times the best earlier values read (A-01, A-02, B-01, B-09).
- Near-quadratic, non-saturating MR reaching roughly 1e6 at 13 T (B-04, B-02 in approximate form), and a quantum mobility that does not track transport mobility (B-07, B-08).
- Clear SdH oscillations from about 3 T in a monolayer, with degeneracies of 2 (holes) and 4 (electrons) (D-02, D-05, D-07, D-11), and a field-dependent beating that a valley or spin splitting explains (D-08).
- Gate-induced superconductivity with Tc near 1.65 K, reaching helium-4 temperatures, with critical field and current maps (E-03, E-05, E-08, E-10).
- Done well: all bulk traces are shown, the Landau fan and R(T,ne) maps are direct data, and several observables independently show superconductivity.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnetoresistance record holds only at comparable fields (B-03)
WP2 shows 2e8 % at 63 T (ratio 2e6, against about 8e5 here), also listed in the review the paper cites [C-001] [C-002]. Scaled to 13 T, WP2 is about nine times smaller than this work. The Introduction and p.2 give 13 T with the record statement, but the Abstract does not, and a larger ratio exists at higher field. Saying "at comparable fields" would resolve it.

#### I-2: Earlier quantum oscillations in doped metallic monolayer WTe2 (D-01)
Wang et al. report oscillations in the metallic regime of an improved device (#3), and it is not cited [C-003]. The p.3 wording ("periodic in ne") is narrower than the Abstract and would largely survive. The present data are much clearer and add fans against density, so the novelty is in quality and analysis.

#### I-3: The order-of-magnitude disorder claim (C-03)
Against the best earlier transport values read [C-005] the gain is about 3-4 in RRR and mobility; about 10 holds against 2015 flux crystals [C-004]. STM has no reference sample.

#### I-4: The valley splitting value is not fixed (D-09)
Main text 1.4 meV at 1.25 V/nm; SI4 1.4 meV per V/nm; this review's reading of the drawn fit lines gives about 0.75 and of the node position about 1.7 meV per V/nm. D is also twice the conventional definition. Order of 1 meV stands.

#### I-5: Zero-resistance threshold conflicts with Fig. 3b (E-02)
The 20 mK trace is about 30 Ohm near 2.0e12, about 1e3 Ohm near 1.5e12 cm-2 and several kOhm at 1.0e12 (read values); warmer traces bottom out near 1 Ohm. 1.0e12 matches the extrapolation of the half-resistance Tc guide line. The abstract-level results do not depend on it, but the low-density claim and the retardation argument (E-16) use it.

#### I-6: Disorder as the controlling factor in the monolayer (E-07)
One selected device is compared with other groups' devices, disorder is not measured in any of them, and the paper says other devices from this work were of poor quality for fabrication reasons. Side-by-side devices would settle it.

## 4. Minor and cosmetic points

- A-03, B-10: batch temperatures, colours and crystal count (30 or 32) disagree; JC3075 S1 and S3 carry identical RRR and mobility.
- B-02, B-05: rho(13 T), rho0, fit line and mu values do not close; S7.1 gives mu = 107.59 for RRR 12418.
- B-06: ref. 1 gives no quantum mobility. B-11: two-band agreement shown for one crystal.
- C-01: 1.5e11 cm-2 corresponds to 3.3e-4 per cell, not 2.9e-4. C-02 not checked.
- D-03: mean free path is about 0.4 um ("order of 1 um" holds only loosely); the SI value of 2 um and its formula are 2 pi too large.
- D-04: no temperature-dependence test of Fermi-liquid behaviour. D-06: calibration route incomplete. D-10: 72 meV not found in the preprint of ref. 32.
- E-01, E-04, E-06, E-09, E-11 to E-16: threshold comparison, Tc quoted as 1.75 K against 1.64-1.70 K plotted, unmeasured disorder correlation, xi formula dimensionally wrong in the main text, untested interpretations, and "low superfluid density hence high stiffness" is reversed.
- F-01: extension to other chalcogenides is an expectation.

## 6. References

Refs. 14, 15, 18, 23, 31, 33 and 35 support their use. Ref. 30 lists a larger MR than the record claimed. Ref. 1 gives no quantum mobility. Ref. 32 supports where the field effect acts; the 72 meV value was not found in its preprint. Wang 2021, Fatemi 2018 and WP2 2017 bear on priority and record claims. Okazaki & Sasagawa (2026, after this preprint) was seen only as a search summary and no finding rests on it.

## 7. Methods

Sound: many bulk crystals with all traces shown, direct fan and R(T,ne) maps, several superconducting observables. Gaps: sample accounting, numbers per crystal, no STM reference, D convention, splitting read without a fit, unstated threshold criterion, one monolayer device, no data statement.

## 8. What would settle the open questions

1. R(ne) at 20 mK with noise floor and n_c criterion (smallest item for I-5).
2. A fit of beating node field against D and B with uncertainty and D convention (I-4).
3. Monolayers from HFT and self-flux crystals made side by side, several each (I-6).
4. STM and transport on the same HFT and reference crystals (I-3).
5. A matched-field MR table and a discussion of Wang et al. (I-1, I-2).
6. A sample table with rho0, rho(13 T), mu for every crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: largest MR reported in a metal | established in part |
| C-03: order of magnitude less disorder | established in part |
| D-01: first quantum oscillations in doped metallic states | established in part |
| D-05: band degeneracies | established |
| D-09: electric-field valley splitting value | established in part |
| E-03: dome with greatly enhanced Tc | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HFT introduced to overcome self-flux limits | 1 | Supported | none | High |
| A-02 | Yield limited by starting metal | 1 | Supported | none | High |
| A-03 | Batch description | 1 | Partially Supported | Minor | High |
| B-01 | RRR up to three times the previous record | 2 | Supported | none | High |
| B-02 | rho/rho0 = 7.8e5 at 13 T | 2 | Partially Supported | Minor | Medium |
| B-03 | Largest magnetoresistance reported in a metal | 3 | Partially Supported | Major | Medium |
| B-04 | Approximately quadratic MR | 1 | Supported | none | High |
| B-05 | Mobility parameter 70 m2/Vs | 2 | Partially Supported | Minor | Medium |
| B-06 | Quantum mobility about 3000 cm2/Vs, similar to flux-grown | 1 | Partially Supported | Minor | High |
| B-07 | Large mobility ratio is precedented | 1 | Supported | none | High |
| B-08 | Quantum mobility independent of transport mobility | 2 | Supported | none | Medium |
| B-09 | Most crystals exceed previous record | 1 | Supported | none | High |
| B-10 | Number of crystals | 1 | Partially Supported | Minor | High |
| B-11 | MR alone probes bulk mobility | 1 | Partially Supported | Minor | Medium |
| C-01 | STM defect density | 2 | Partially Supported | Minor | High |
| C-02 | Defect A resembles Te vacancies | 1 | Cannot Evaluate | Minor | Low |
| C-03 | Order of magnitude less disorder | 2 | Partially Supported | Major | High |
| D-01 | First quantum oscillations in the doped metallic state | 2 | Partially Supported | Major | High |
| D-02 | Onset near 3 T | 1 | Supported | none | High |
| D-03 | Mean free path about 1 um | 1 | Partially Supported | Minor | High |
| D-04 | Fermi liquids | 2 | Partially Supported | Minor | Medium |
| D-05 | Degeneracies 2 (holes) and 4 (electrons) | 2 | Supported | none | Medium |
| D-06 | Density calibration from the fan | 1 | Partially Supported | Minor | High |
| D-07 | Spin lifting at high field | 1 | Supported | none | Medium |
| D-08 | Field-induced splitting interpretation | 2 | Supported | none | Medium |
| D-09 | Splitting value 1.4 meV | 2 | Partially Supported | Major | Medium |
| D-10 | Comparison with 72 meV | 2 | Cannot Evaluate | Minor | Medium |
| D-11 | No D dependence on hole side | 1 | Supported | none | Medium |
| E-01 | Thresholds smaller than in any prior report | 2 | Partially Supported | Minor | Medium |
| E-02 | Zero resistance above 1.0e12 at 20 mK | 2 | Contradicted | Major | High |
| E-03 | Dome with greatly enhanced Tc | 2 | Supported | none | High |
| E-04 | Maximum about 1.75 K | 1 | Partially Supported | Minor | High |
| E-05 | Accessible at helium-4 temperatures | 1 | Supported | none | High |
| E-06 | Lower nc goes with higher Tc; disorder | 2 | Partially Supported | Minor | Medium |
| E-07 | Disorder plays a controlling role | 2 | Partially Supported | Major | Medium |
| E-08 | Critical field | 1 | Supported | none | High |
| E-09 | BCS comparison and clean limit | 2 | Partially Supported | Minor | Medium |
| E-10 | Critical current behaviour | 1 | Supported | none | Medium |
| E-11 | Localized electrons join the condensate | 2 | Unsupported | Minor | Medium |
| E-12 | Edge conductance | 2 | Unsupported | Minor | Medium |
| E-13 | Higher fields and currents | 2 | Partially Supported | Minor | Medium |
| E-14 | Possible non-s-wave pairing | 3 | Unsupported | Minor | Medium |
| E-15 | Low superfluid density, high stiffness | 1 | Contradicted | Minor | High |
| E-16 | Phonon pairing and retardation | 3 | Partially Supported | Minor | Medium |
| F-01 | New avenues and other chalcogenides | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kumar et al., Nat. Commun. 2017 | full text (preprint) | confirmed |
| C-002 | Niu & Zhu review (ref. 30) | full text (preprint) | confirmed |
| C-003 | Wang et al., Nature 2021 | full text (preprint) | confirmed |
| C-004 | Ali et al., EPL 2015 | full text (preprint) | confirmed |
| C-005 | Aharon-Steinberg et al. | full text (preprint) | confirmed |
| C-006 | Okazaki & Sasagawa 2026 | unverified summary | unverified |
| C-007 | Sajadi et al. (ref. 14) | full text (preprint) | confirmed |
| C-008 | Fatemi et al. 2018 | full text (preprint) | confirmed |
| C-009 | Song et al., PRR (ref. 33) | full text (preprint) | confirmed |
| C-010 | Xu et al. (ref. 32) | full text (preprint) | confirmed |
| C-011 | Song et al., Nat. Phys. (ref. 15) | full text (preprint) | confirmed |
| C-012 | Sun et al. (ref. 18) | full text (preprint) | corrected |
| C-013 | Ali et al., Nature 2014 (ref. 1) | full text (preprint) | confirmed |
| C-014 | Liang et al. (ref. 31) | full text (preprint) | confirmed |
| C-015 | Yan et al. (ref. 23) | full text (preprint) | confirmed |
| C-016 | Das et al. review | full text (preprint) | corrected |
| C-017 | Crépel & Fu (ref. 35) | full text (preprint) | confirmed |

## Appendix C: Limits of this review

- Ref. 29, cited with ref. 30 for the record statement, was checked only as a record.
- Journal versions were not opened; sources were read as arXiv preprints, in the relevant parts rather than line by line.
- Okazaki 2026 not opened. Ref. 38 (Te vacancy images) not opened (C-02). Other background references were checked only as records.
- Values read from figures carry reading errors of about a few percent on linear axes and more on colour maps and log traces.
- No raw data; one reviewer model; no human check.
