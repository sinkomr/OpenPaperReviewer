# Verification log

Done in a fresh context: yes
Web access: yes (www.frontiersin.org did not resolve from this session)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ref. [74], Amberg et al. 1988 | metadata | could not open (not tried: no Critical or Major finding rests on it) | — | unverified; A-02 reworded so it no longer says what [74] describes |
| C-008 | Ref. [95], Dubey et al. 2018 | metadata | could not open (not tried, same reason) | — | unverified; F-02 rests on C-001 only |
| C-009 | Ref. [76], Rodriguez et al. 2000 | metadata | could not open (not tried, same reason) | — | unverified; not judged |
| C-010 | Corrigendum to ref. [75] | metadata | could not open (host not reachable) | — | unverified; only its existence is stated |

Valid: C-001, C-002, C-003, C-004, C-005 (abstract), C-006 (6 sources). Record lookup on citations.json: 10 matches. C-007 to C-010 were added in this phase because the review cited them without an entry.

A record lookup on the paper's own reference list confirmed that all 98 entries with a DOI exist and that only [75] carries a notice. The two "year" mismatches it reports ([16], [67]) are journal issue year against online date, not errors in the paper.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, E-02, I-2 | Ni/NiO pO2 at 873 K ≈ 6×10⁻²⁰ bar | 6.4×10⁻²⁰ bar | ΔμO2 = −470768 + 171.77×873 = −320813 J/mol; exp(−320813/(8.314×873)) = e^−44.2 | yes |
| D-04 | 10¹⁷ times below test gas | 1.6×10¹⁷ | 0.01/6.4×10⁻²⁰ | yes |
| E-02 | O2 consumed ≤ 0.001 bar | 0.001 bar | 2000 ppm SO2 × ½ | yes (wording clarified) |
| A-04 | calculated 2θ, d offsets | same | recomputed from the C-001 cell; Fig. 7b maxima re-read from pixels: 17.0, 20.6, 26.0, 27.3, 33.7, 39.6, 42.6, 45.4, 57.8, 66.3, 70.3, 73.9° | yes, within reading error |
| C-03 | Fig. 10 maxima 233.7/236.9, 232.6/235.8 eV | 233.65/236.87, 232.59/235.78 | 83.3 px/eV from axis ticks | yes; a remark on the 3.2 eV splitting was within reading error and was dropped |
| B-08 | Fig. 1 total 385.9 min; about 50 min per first-sequence cycle | same | 200 + 125 + 60.875; onsets in Fig. 11a at 0, 0.83, 1.67, 2.51, 3.34 h; the 5 min onsets are 25 min apart | yes; scope narrowed to the first sequence |
| B-06, B-07 | pulses 72–97 % of long exposure | 72–96 % | 5.7/7.9, 7.6/7.9 | yes |
| B-04 (arrow) | about 16 min | 16.4 min | 169 px at 10.3 px/min | yes |
| D-03 | Ni/1.8 keV height ratios about 2 and 0.85 | 2.1 and 0.8 | peak heights in Fig. 15 | yes |

Fig. 12b against Fig. 16b was compared again at matched scale. Pitting and the different ridge pattern are confirmed. The upper-right crystallite is not simply absent: Fig. 16b shows a cluster of small crystallites in that place.

## 3. Quotations

All 34 claim texts were matched mechanically: 29 exact, 2 as words only (B-01, C-04), 3 not found (E-02, F-01, F-02). The last three were matched in full after removing page numbers and punctuation. Source quotations in citations.json: C-001 confirmed on PMC; C-002, C-003, C-004 and C-006 in the downloaded copies; C-005 on OSTI.

## 4. Consistency

claims.json was rebuilt from the registry and blocks, and the synthesis table was rewritten from the blocks. No mismatch remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | The mechanisms are called proposed | yes: this sentence says "demonstrates" | none (Critical) | — |
| E-03 | It is offered as an explanation within "proposed mechanisms" | yes: it asserts an "enhanced oxygen-exchange activity" that was never measured | none (Critical) | — |
| B-02 | Peaks rise and fall with concentration in both sequences; pulses depend on duration; the 5/20 min equality is stated | no | verdict Partially Supported → Supported; Major → none | §4: "5 and 20 min exposures produced comparable maximum response magnitudes"; Figs. 11a, 11c. The claim as written holds |
| B-04 | These are stated estimates for representative cycles, and NiWO4's 1 min rise in the same set-up shows gas exchange cannot produce MgMoO4's 12 min | no; the block's gas-delivery argument was inconsistent | verdict Partially Supported → Supported; Major → none | Abstract ("representative 2000 ppm cycles, estimated times"); §2.5; Figs. 8b, 11b |
| C-01 | The claim compares tested layer with powder and credits processing and operation | no | verdict Partially Supported → Supported; Major → none | §3.3.1: "thermally activated grain growth during high-temperature processing and operation" |
| C-03 | A rigid axis offset leaves separation and areas unchanged | no | Major → Minor | §4 states only the Mo fractions; Table 1 and Fig. 10 agree on them |
| B-08 | All 13 exposures were run; only one sequence's intervals differ | partly | Major → Minor | Figs. 8a, 11a (order, widths, later intervals); t90 values are read within single cycles (Figs. 8b, 11b) |
| D-02 | Fig. 12 shows the same facets and steps | yes | Major → Minor | §3.3.2 and Fig. 12a, b: the statement stands without Fig. 16 |
| D-06 | Reduced W is plainly in the measured spectrum | partly; inconsistent with D-04 | Unsupported → Partially Supported (stays Major) | Fig. 14: the reduced doublet is in the data; sputtering still prevents attributing it to sensing |
| E-04 | §4 calls the mechanisms proposed | yes: sulfur pathways are not tested and §4 still states the conductance chain as cause | none | — |
| D-07 | N2 cooling was used | yes: sputtering followed | confidence High → Medium (rests partly on an abstract) | — |
| A-04 | The powder is a 99.9 % commercial NiWO4 and the text gives 31° | yes | none | — |
| B-07 | MgMoO4's small pulses argue against a switching artefact | yes | none | — |
| C-04, D-04 | The fits are of measured spectra | yes | none | — |
| D-03, E-01 | Relative Ni enrichment is visible | yes, narrower form stated | none | — |
| D-05 | 856.17 eV is well above the NiO value | yes | none | — |
| E-02 | "Reduced" need not mean metallic | yes: the paper supports it with the 35.3 % Ni⁰ fraction | none | — |
| E-05 | "Net behavior" of a composite layer | yes | none; source temperature corrected | — |
| F-03 | Only "potential" is claimed | yes: the abstract says "design basis" without selectivity or repeats | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02, B-04, C-01 judged narrower than the paper's own wording requires | re-judged (section 5) | 03, 06, claims.json | B-02, B-04, C-01 | yes, to Supported |
| 2 | Severity of C-03, B-08, D-02 above the rubric's test | Minor | 03, 06, claims.json | C-03, B-08, D-02 | no |
| 3 | D-06 judged differently from D-04 on the same logic | Partially Supported | group_D, 06 | D-06 | yes |
| 4 | F-01 "Contradicted": an off-topic source does not contradict | Unsupported | group_F, ref_68, 06 | F-01 | yes |
| 5 | Paper's years for [16] and [67] called one off the record | statement removed | 01, 06 | — | no |
| 6 | C-001 transport said to be near room temperature; the source states no temperature | corrected | group_E, ref_94, 06 | E-05 | no |
| 7 | Fig. 16b crystallite called absent | "appears as a cluster" | group_D, 06 | D-02 | no |
| 8 | W metal 4f value given from recall as 31.4 eV | replaced by 30.9–31.2 eV (Ti–W alloy) from C-004 | group_D, 06 | D-06 | no |
| 9 | A-03 cited a cell seen only in a search summary | sentence removed | group_A | A-03 | no |
| 10 | Fig. 14 background "called linear" listed as an error with no basis | removed | 05, 06 | — | no |
| 11 | C-003 identifier was a web address; C-005 lacked year and DOI | DOIs added | citations.json | — | no |
| 12 | Sources cited without an entry | C-007 to C-010 added | citations.json, 06 | — | no |
| 13 | Wording errors in D-05 and E-02 | fixed | group_D, group_E | D-05, E-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the paper's citation for the monohydrate, A-02), C-008 (the second source for F-02), C-009 (named as not judged), C-010 (existence of a corrigendum). C-005 was read as an abstract. X-ray line energies (D-03) and the stability of metallic W (D-06, I-2) rest on recall.
