# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py`: 13 of 13 records match. The publisher update of type "correction" (2026-10-15) on the paper's DOI was confirmed again through Crossref; its content remains unread.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Jing et al., Nat. Commun. 17, 817 (arXiv:2410.06661v1) | full_text | error | unsupported | The review said "trilayer-equivalent" was not the source's wording. The source says it "effectively realizes a strained 3-AL SnTe system". Source kept as corrected; F-02 re-judged Supported |

Valid: C-001 to C-010, C-012, C-013 (12 sources). Passages were matched in the text copies read in Phase 4 for C-001, C-002, C-004, C-005, C-006, C-007, C-010, C-011 and C-013. C-003, C-008, C-009 and C-012 are abstract-level sources whose recorded quotations support only the statements attached to them; none carries a Critical finding or a Contradicted verdict, and they were not fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, synthesis I-3 | width about 0.80 eV if maximum at −0.15 eV | 0.80 eV | 0.95 − 0.15 | yes |
| C-04, I-3 | slope 2.7 eV/Å; ±0.1 eV is ±0.04 Å | 2.67 eV/Å; 0.037 Å | (0.98 − 0.90)/0.03; 0.1/2.67 (Fig. S1 points read again) | yes |
| C-08 | 0.63 eV at Δz = 0 | 0.63 eV | 0.90 − 2.67 × 0.10; linear extrapolation, an estimate only | yes |
| C-08, I-3 (added here) | flat layer fits if maximum about 0.35 eV below E_F | 0.35 eV | 0.95 − 0.60 | yes |
| C-09 | Δz roughly halved | 0.45 | 0.13/0.29 | yes |
| A-01 | time ratios 10 and 3 | 10, 3 | 120 s/12 s; 3 min/1 min | yes |
| A-04 | bulk Te–Te 4.47 Å; 0.05 ± 0.028 Å, 1.8 s.d. | 4.469; 0.028; 1.77 | 6.32/√2; √2 × 0.02; 0.05/0.028 | yes |
| E-06 | change of about 3×10¹² cm⁻²; 0.003 e per formula unit | 3.3×10¹²; 0.0033 | n = E_D²/(π(ħv)²), ħv = 6.6 eV Å, 0.47 and 0.42 eV; 2 formula units per 4.49² Å² | yes |

Figure readings that a Critical or Major finding rests on were looked at again: Fig. 4(b) (monolayer baseline stays raised toward 23.5 eV), Fig. 3(e),(f),(h) (no thin-film band visible near E_F; V bottom in s polarization), Fig. 1(e) against Fig. 3(d) (flat band, avoided crossing and V shape present in the flat model), Fig. S1. All hold as visual readings. The azimuthal sampling of Fig. 3(a),(b) and the momentum-curve fits of Fig. 4(c),(d) support only Supported findings (C-01, E-05) and were not repeated.

## 3. Quotations

All 31 claim texts were matched mechanically: 27 exact, 1 as words only (C-07), 3 not found (D-02, E-02, F-02). The four were checked by hand against the text layout and are verbatim; line breaks, hyphenation and symbols account for the misses.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. F-02 and C-05 were changed in the blocks and in Appendix A together. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 (Critical) | p.4 words screening as a suggestion; a conducting substrate should screen; monolayer Te 4d is 0.15 eV lower | yes: abstract and conclusion drop the hedge; Sn 4d difference is an unfitted baseline | none; "does not move" reworded to "barely moves" | — |
| A-01 | One flat band in Fig. 3(e) against the ladder in Fig. 3(f) fixes the thickness without the Δz fit | yes, in the block; it supports "mostly 1UC", not a confirmation by the model. A headline claim that stands only in a narrower form is Major | none | — |
| C-02 | Fig. 3(b) shows SnTe pockets near E_F, so the maximum is there | partly | answered with evidence (other growth system, window and resolution unstated); removed the wrong statement that the width is at most 0.95 eV | — |
| C-05 | The paper states the energy alignment; SM calls Δz semi-quantitative; V bottom is not fitted | yes; the abstract carries neither caveat and includes the polarization claim | confidence High to Medium (a judgement experts might weigh differently) | — |
| C-06 | Rotated domains and spin–orbit mixing allow the s-polarized band | no: the block presented this as open | answered in the block and I-4; the finding now rests on no simulation and no structural test. Verdict and severity kept, since the abstract and conclusion use polarization as support for the structure | — |
| C-08 | Fig. S1 implies compression cannot raise the flat-layer width much; earlier STM finds a distorted layer | partly | corrected the reading of p.3 and moved the weight to the unseen band maximum; kept, as that is the only ARPES discriminator | — |
| C-09 | p.4 says "likely"; SM calls the value semi-quantitative | yes: abstract and conclusion state the renormalization by graphene as shown | none | — |
| D-03 | The claim is only an "onset"; subbands and rings show thickness evolution | yes: movement toward bulk is not shown by these | none | — |
| E-03 | Valence spectra, not only core levels, show more holes in the thick film | yes, the block grants this; different bands are compared and nothing is quantified | none | — |
| E-08 | Orientational locking is a form of stabilization | yes: locking is orientation, and no energy comparison exists | none | — |

No severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [20] said not to support "trilayer-equivalent" | Source describes an effective 3-AL system | group_F, ref_20, citations, synthesis, claims | F-02 | yes: Partially Supported (Cosmetic) to Supported |
| 2 | C-08 said the paper states compression widens the puckered band; p.3 says compression enhances the buckling, which widens it | Sentence removed; Fig. S1 reply added | group_C, synthesis, claims | C-08 | no |
| 3 | C-02 "width at most about 0.95 eV" does not follow if the maximum is above E_F | Reworded; Fig. 3(b) reply added | group_C | C-02 | no |
| 4 | C-06 and I-4 gave too little weight to domain mixing and spin–orbit mixing | Rewritten around what remains | group_C, synthesis, 05_methods, claims | C-06 | no |
| 5 | C-05 confidence High for a judgement | Medium | group_C, synthesis, claims | C-05 | no (confidence only) |
| 6 | "Sn 4d does not move with Te" (readings differ by about 0.03 eV) | "barely moves" | group_E, synthesis | E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the erroneous reading of the corrected source.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the entries in `citations.json`. References of the paper checked for record only or not at all support no verdict. The content of the journal correction notice is unknown.
