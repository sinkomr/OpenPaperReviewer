# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wang et al., Appl. Phys. Lett. 102, 142604 (2013) | abstract | error | unsupported | the review attributed epitaxy "on MgO" to it; the abstract names no substrate. MgO statement moved to C-015; C-001 kept for epitaxy, gap and leakage |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018 (16 sources).

Records: `verify_citations.py` matched all 16 records then in the table (C-001 to C-017). C-018 was added in this phase (step 1: the correction notice to ref 8 was cited without an entry); its record was read from Crossref and its text from Europe PMC. Quotations: C-002, C-003, C-004, C-006, C-007, C-010, C-011, C-012, C-013 and C-017 matched the saved copies mechanically; C-005 was confirmed by search of its line-numbered preprint; C-001, C-008, C-014, C-015 and C-016 matched abstracts fetched again from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-3 | diameter about 10 µm | 10.03 µm | 2·sqrt(79/π) | yes |
| D-04, I-3 | area change 1.6 % and about 15 % | 1.6 %, 14.8 % | 2·0.08/10.03; 2·0.08/1.08 | yes |
| C-03, I-2 | factor 3.0 at 1.27 nm | 3.06 | 3.7e3/1.21e3 | yes |
| C-04 | about three of four and a half decades | 3.0 of 4.6 | log10(1210/1.13); log10(1.1e4/0.29) | yes |
| C-01 | slope 9.84 ± 0.22 nm⁻¹, ratios 0.68 to 1.39 | 9.846 ± 0.225; 0.68 to 1.39 | least squares on ln Jc, ten read points | yes |
| C-02 | 0.92 eV; 2.3 to 3.1 eV | 0.92; 2.31, 3.08 eV | (ħ·4.92e9)²/(2 m* m_e) | yes |
| Methods, B-02 | Jc 1.21k, 232, 21.7, 1.13 A/cm² | 1213, 231, 21.7, 1.13 | π·Vg/(4·RN·A) | yes |
| B-04 | about 49.5 µA | 49.5 µA | 3.18 mV / 64.3 Ω | yes |
| Synthesis §4 | about 60 % (Fig. 4) | 0.60 | 9.7 µA / (π·5.6 mV/(4·267 Ω)) | yes |

Fig. 3 was rendered again at 300 dpi: the points at 1.27 and 1.41 nm sit as described. Fig. 2c shows the supercurrent near 49 µA.

## 3. Quotations

All 22 claim texts matched the paper's text exactly (`build_claims.py`). Short quoted words elsewhere in the review were not separately matched. No mislocation found in the Critical or Major claims.

## 4. Consistency

Rebuilding `claims.json` from the registry and blocks changed nothing before the corrections. No verdict, severity or confidence differed between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Sec. 2 chose MgO and ion-beam etched it for epitaxy; the 5.6 mV gap matches earlier epitaxial junctions | yes (A-01 Alternatives, I-1) | none; Major stands, as the title claim is narrowed | — |
| C-03 | Fig. 3 spans the range and follows an exponential; the 1.27 nm points may be different junctions | yes (I-2): the paper does not say what each point is, and the threefold gap exceeds the scatter about the fit | none | — |
| C-04 | Each Fig. 3 point implies a measured junction, so junctions exist across the range | yes: a Jc value is not a quality figure, and none is shown outside 1.13 to 1.21k A/cm² | none | — |
| D-04 | Same junction before and after (Fig. 4); refs 29 and 30 show NbN/AlN/NbN survives BHF | yes (I-3 credits both) | none; the claim rests on one large junction and unstated conditions | — |
| E-01 | The steps are standard wafer processes without planarization | yes (E-01 strongest reading) | none | — |
| E-02 | "promising platform" is a prospect, not a coherence result | in part: the narrower reading is close to the hedged wording, so experts might weigh it differently. Major kept because no microwave data exist and the paper (Sec. 1) names MgO loss as limiting | confidence lowered High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Epitaxy on MgO attributed to ref 22's abstract, which names no substrate | MgO statement now cites ref 25 (C-015); C-001 marked corrected | group_A.md, 06_synthesis.md, citations.json, claims.json | A-01, A-02 | no |
| 2 | E-02 confidence High for a judgement about hedged wording | Medium | group_E.md, 06_synthesis.md, claims.json | E-02 | confidence only |
| 3 | Ref 26's "probably" dropped | restored | group_E.md | E-02 | no |
| 4 | Ref 29's 0.9 µm given without saying it is the design diameter | stated | 06_synthesis.md | D-04 | no |
| 5 | Ref 42 junction area given as "a few µm²" | roughly 1.4 µm² | ref_41.md | C-06 | no |
| 6 | Correction notice to ref 8 cited without an entry and unread | read (Fig. 3a labels only), entered as C-018 | citations.json, 01, 06 | none | no |
| 7 | Ambiguous sentence on refs 37 and 29 in E-01 | reworded | group_E.md | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (C-001 is now cited only for what its abstract states; where the MgO substrate appears beside it, it is attributed to the paper under review.)

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref 22 (C-001), ref 27 (C-008) and refs 23, 25 and 31 were read as abstracts only.
