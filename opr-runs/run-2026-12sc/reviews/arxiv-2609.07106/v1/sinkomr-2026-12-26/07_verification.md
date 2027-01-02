# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Furubayashi et al. 1997 (ref. [34]) | metadata | could not open | none | stays unverified; statements already say it was not read |
| C-005 | ref. [22] | full_text (main text) | error | other: published version existed and was missed | reference updated to Commun. Chem. 9, 316; B-08 check redone, verdict kept |
| C-007 | Ito et al. 2005 (ref. [40]) | metadata | could not open | none | stays unverified |

Valid: C-001, C-002, C-004, C-006, C-008, C-009, C-010, C-011, C-012, C-013 (10 sources).

The record lookup first gave three mismatches: C-004 (arXiv year against journal year), C-005 (preprint author order) and C-009 (reference without authors). After using the journal DOIs and adding authors, all 13 records match. C-010 and C-012, recorded as not opened, were opened. C-013, the paper's published version, was cited in the synthesis without a table entry and was added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-12, I-1 | widths 4.4, 3.8, 3.6 GPa | same | 6.6-2.2; 12.0-8.2; 13.0-9.4 (curves re-viewed in Fig. 4) | yes |
| C-10, I-2 | 1.5 K/GPa | 1.54 | (4.05-2.05)/(10.6-9.3); 2.05 K re-read in the inset | yes |
| C-10, I-2 | about 0.2 K/GPa below 7.6 GPa | 0.15 | (4.6-3.45)/7.6 | no, corrected |
| C-02 | about five decades, 3.9-4.6 GPa; two or more in 1.3 GPa | same | Fig. 7(a,b) low-temperature values re-viewed | yes |
| B-07 | 2/3 of kagome Rh sites, 1/2 of all | same | bond script rerun on Table VII: 8 bonds, 16 sites; 16/24 and 16/32 | yes |
| B-06, E-07 | 16 of 32 Ir sites; two per tetrahedron | same | bond script on Tables VI, VII | yes |
| C-06 | 50 and 27 K/GPa | 49, 27 | (273-105)/3.4; (92-62)/1.1 | yes |
| A-01 | 0.050 | 0.050 | (2.3/260.8)/(2.3/260.8+97.7/585.2) | yes |

D-07 (Contradicted, Minor): Fig. 6(d) re-viewed; the small closed surface at the zone centre is there.

## 3. Quotations

All 42 claim texts were matched against the paper: 38 exactly by the script; B-01, B-08, C-09 and E-02 failed only on line-break hyphenation or page layout and were matched in a second extraction. Source quotations for C-001, C-004, C-008 and C-009 were matched mechanically against the saved copies; C-002, C-006 and C-011 against the indexed abstracts.

## 4. Consistency

`claims.json` was built from the blocks. No mismatch with the synthesis table remains. The registry said C-08 and C-09 cite ref. [38] at those sentences; they do not, and the entries were corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-12 | Guide curves are only guides; at 200 K CuIr2Se4 completes within 2 GPa | no | answered in part; verdict lowered Contradicted to Unsupported, severity kept Major | Fig. 4(a-c): curve differences (0.6-0.8 GPa) are near the reading uncertainty and XRD points do not rank the widths, so the data neither show nor refute the statement |
| C-02 | The CuIr2Se4 jump at 3.9-4.6 GPa is plainly steeper than anything in the Rh compounds | partly | answered with evidence; verdict and severity kept | — |
| C-09 | The statement describes these specimens, and [38] used another sample and cell | yes | none | — |
| C-10 | "Gradual" describes the points plotted in Fig. 7(d) | yes, the 10.6 GPa data are in Fig. 7(c) | none | — |
| E-01 | The claim is a correlation, shown in all three; no causality is claimed | no | verdict raised to Supported; severity Major removed | Sec. III C 3 (pp. 11-12) and Fig. 4: onsets overlap and causality is explicitly not claimed. The narrower form first given restated the claim; the two-experiment limit is a caveat, and the conflict with [38] is counted under C-09 |
| E-03 | The text itself says Tc first rises and that the manner is material dependent | partly | answered with evidence; kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-12 Contradicted on differences near the reading uncertainty; 200 K points not weighed | Unsupported, XRD point ranges added | group_B, synthesis | B-12 | yes |
| 2 | E-01 finding did not narrow the claim | Supported; old issue I-4 removed, caveat moved to Section 4, I-5 renumbered I-4 | group_E, synthesis, methods, ref_31, ref_38 | E-01 | yes |
| 3 | Ref. [22] treated as an unopened preprint | Published main text read; B-01, B-05, B-08 blocks and record updated | group_B, ref_22, checklist, synthesis, citations | B-01, B-05, B-08 | no |
| 4 | Published version of the paper noted only from a search index | Entry C-013 added; abstract read | synthesis, extraction, citations | none | no |
| 5 | C-09 block read as if ρ(10 K) rose seven orders across 5.0-5.6 GPa | Stated as ambient to 8.0 GPa | group_C | C-09 | no |
| 6 | E-01 block did not say the Raman test in [38] was at 300 K only | Added | group_E | E-01 | no |
| 7 | 0.2 K/GPa | 0.15 K/GPa | group_C, synthesis | C-10 | no |
| 8 | C-02, E-03 blocks lacked the authors' best reply | Added | group_C, group_E, synthesis | C-02, E-03 | no |
| 9 | Registry attributed ref. [38] to two sentences without citations | Corrected | registry | C-08, C-09 | no |
| 10 | C-010, C-012 unverified; C-009 without authors; C-004 without journal DOI | Opened and completed | citations, synthesis, ref_21 | none | no |

Final sweep: after corrections, the phase files were searched; no use remains of ref. [22] as an unopened source, apart from the dated Phase 1 note that says when it was read.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-007 (refs. [34], [40]): the earlier maximum pressures of 5.0 and 6.5 GPa quoted in C-05 are unchecked. No Critical or Major finding and no Contradicted verdict rests on either. Not reached: figures and supplement of ref. [22] (B-08), and the body of the published version of the paper.
