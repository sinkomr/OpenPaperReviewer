# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All eight records match the DOI or arXiv lookup. C-001, C-003 (re-fetched), C-002, C-004, C-005 and C-006 were checked against their text for the recorded quotation. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Mandal et al. 2023 | metadata | could not open (not attempted beyond the record) | none | keep, unverified; only its title is used |
| C-008 | Mondal and Mahadevan 2021 | metadata | could not open (not attempted beyond the record) | none | keep, unverified; only its title is used |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-3 | 5.1× peak, 5.0× peak-to-peak | 5.1, 5.0 | 485/95; 770/155 | yes |
| B-03, I-3 | 1.3× at 230 N (peak 2.1×) | 1.28, 2.05 | 980/765; 400/195 | yes |
| B-03, I-3 (added) | 1.3× at about 100 N | 1.26 | S10a/e, 50–60 s step: 760/605 | added |
| B-03, I-3 | PU differs about fivefold between rigs | about 3.9 at matched force | 605/155 (765/155 had mixed 230 N with 100 N) | corrected |
| C-05 | φ 0.16; bounds 1.38, 1.45 | 0.161; 1.380, 1.451 | (0.2/1.56)/(0.2/1.56+0.8/1.2); 1.23+φ×0.93; 1.23+φ×1.37 | yes |
| C-05 (added) | crystal ε needed about 4.4 | 4.36 | 1.23+0.50/0.16 | added |
| B-07 | 1.27 W m⁻² | 1.268 | 185²/30e6/9e-4 | yes |
| B-05 | about 24 µC m⁻² | 23.9 | 21.5 nC / 9 cm² | yes |
| D-05 | 0.15 mJ, about 8 µW | 0.152 mJ, 8 µW | ½·1 µF·(17.5²−1.5²); /19 s | yes |
| D-07 | −8.6% and about 0% | −8.6, −0.1 | printed polynomial at 55 and 70 | yes |

Figures re-read from renders at 300 dpi or more: 2b–f, 4, 5, 6, S6, S7, S10, S14 and Table S2.

## 3. Quotations

The 48 claim texts were matched mechanically: 39 exact, 5 as words only (E-01, E-04, E-05, F-07, F-08), 4 not found (B-02, C-02, C-06, F-01). B-02 and F-01 were compared by hand and are verbatim; the misses come from a page break, hyphenation or symbols. C-02 and C-06 are Minor and were likewise seen in the extracted text across a line or page break or symbol.

## 4. Consistency

No difference between blocks and the synthesis table was found before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 | p. 14–15 already limit the DFT and porosity statements | yes (I-1) | none; the abstract still asserts the causes | — |
| F-03 | "Reduced screening" means weak frequency-dependent screening of the dense lattice, not the composite's static ε′ | no | verdict lowered, Contradicted → Unsupported; confidence Medium; severity stays Critical | p. 4 ("weakens dynamic electrostatic screening"), p. 13–14 ("weak frequency-dependent dielectric screening"): Table S2 does not test that property, and the film values are themselves doubted in C-05 |
| F-06 | the discussion says "may benefit from descriptors" | yes | none; abstract and conclusions say "identify" | — |
| B-02 | the load sweep may use another connection | yes | none | — |
| B-03 | the ratio is stated for the 100 N, 2.5 mm test | partly | answered with evidence: S10 at matched ~100 N gives 1.3× | — |
| C-04 | the sentence is offered only as reasoning; no conclusion uses stiffness | no | severity lowered, Major → Minor | p. 9 ("We reasoned that"); the abstract and conclusions make no stiffness claim, and the measured adhesion fall stands without it |
| C-05 | the trend is reproducible whatever the absolute values | yes | none; added the ε needed to reach 1.73 | — |
| C-12 | only the Fig. 4 caption says silicon; text and Fig. S7c say composite | yes | none; importance of the distribution is still not shown | — |
| D-02 | the text says the voltage behaviour is what matters | yes | none; matched-force ratio added | — |
| E-01 | pellet voids could make 2.55 compatible with 2.16 | partly | none: the quoted 2.09 still differs from the paper's figure | — |
| E-03 | Fig. 6 caption says metal–ligand states; some orbitals are not plotted | partly | removed an inference that pz means π*; confidence High → Medium | — |
| E-04 | p. 15 says porous comparison is required | yes | none; p. 15 still concludes from "large" charges | — |
| F-04 | p. 9 and p. 15 speak of association and correlation | yes | none; the abstract says "hence" | — |
| F-05 | p. 15–16 call for dense–porous comparisons | yes | none; the abstract says "establish" | — |

E-05 (Contradicted verdict, Minor): the sentence belongs to a discussion of THz modes (p. 13–14), where the ranking holds in Fig. 6a. Verdict lowered, Contradicted → Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 judged Contradicted on film permittivities the review itself doubts, without answering p. 4 and p. 13–14 | Unsupported, Critical, Medium | group_F, 06 | F-03 | yes |
| 2 | C-04 rated Major for a hedged side explanation | Minor; moved to minor points | group_C, 06 | C-04 | severity |
| 3 | E-05 ranking judged outside its THz context | Partially Supported | group_E, 05, 06 | E-05 | yes |
| 4 | E-03 read crystal-axis pz as π* character | inference removed; Medium confidence | group_E, 06 | E-03 | confidence |
| 5 | Rig comparison of PU mixed two force levels | matched ~100 N values used | group_B, group_D, 05, 06 | B-03, D-02 | no |
| 6 | F-04 block misdescribed the 25 wt% adhesion change | reworded | group_F | F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 and C-008, only for the remark that refs 26 and 27 are titled on halide perovskites (E-03, synthesis section 4). No verdict or severity rests on them.
