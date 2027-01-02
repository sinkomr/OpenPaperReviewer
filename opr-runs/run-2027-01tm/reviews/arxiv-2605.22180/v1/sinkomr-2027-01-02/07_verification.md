# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Mosendz et al., arXiv:1009.5089 | full_text | error | unsupported | patch in place; E-03 argument survives because the paper has none of the source's controls |
| C-013 | Nakayama et al. 2012 (ref. 41) | metadata | could not open | none | keep as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). Records of all 13 matched on lookup. C-007 carries a publisher correction (2022), now noted; content not read. C-003 is valid, but the synthesis misstated its scaling (correction 2).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 slope value | 115 nm⁻² | 115 | 0.205 nm × 5.60×10²³ cm⁻³ (4πM_S/γħ, M_S 869, g 2.1) | yes |
| C-01, I-2 subtraction | 70–105 | 71–105 | (α−α_ref)×5603×t/10 nm, five films, α_ref 6.5 or 8.7 ×10⁻³ | yes |
| C-02 own ratio | 3.3; 3.6 | 3.34; 3.62 | 107.12/32.06; 116/32.06 | yes |
| C-02 literature ratio | about 4.6 | 4.5–5.5 | 116/25.5; 116/21 | no: 21 nm⁻² [C-004] was missing |
| C-05 | 82–95; about 102; ±6 | 82–95; 102; 6.2 | 5603×(0.0234−α_ref); 5603×0.0011 | yes |
| E-01 ratio | 8.8 | 8.8 | 34.3/3.9; (40+27)/2 = 33.5 from Fig. 5 | yes |
| E-04 | g/α² ratio 0.7–1.0 | 0.74–1.03 | (107/23.4²)/(32/11² to 13²) | yes |
| E-04 Pt/Py α | 11–13 ×10⁻³ | 10.9–14.4 | α_Py 5.2–8.7 plus 5.7 ×10⁻³ | about |
| B-02 | about 5.0 kOe, some fifty times H_K | 5.05 kOe, 57 | 4π×(869−467); /89 | yes |
| B-05 | 5.1–7.1 ×10⁻³ | 5.1–7.1 | 1.75–2.4 Oe/GHz × 2.94×10⁻³ | yes |
| D-01 | 1.8 standard deviations | 1.76 | 0.25/√(0.11²+0.09²) | yes |
| A-02 | 1.6 standard deviations | 1.6 | 1.8/√(1²+0.5²) | yes |
| A-03 | about five periods | 5.0 | 2.24/0.445 | yes |

Figure values re-read: Figs. 3b, 4b, 5 and S1(b, f).

## 3. Quotations

All 37 claim texts were matched against the paper's text: 34 exact (ellipses included), 1 as words only (B-04), 2 not found (C-01, C-03). B-04 numbers agree with pp. 5–6. C-01 and C-03 checked by hand: p. 7; the mismatches come from symbol order and a line-break hyphen. Source quotations in the citations table were matched against the fetched copies (C-001 against the XML table, C-004 by reading its two-column text, C-010 against the OSTI record); C-001 and C-004 quotations were replaced with ones that carry the statement.

## 4. Consistency

claims.json was built from the registry and blocks after the corrections. No verdict, severity or confidence differs between block, synthesis Appendix A and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 | p. 7 only says the origin 'could be' topological, and the spacer shows direct contact matters | partly | answered with evidence: title, abstract and conclusion drop the hedge; contact is the separate claim D-06 | — |
| F-05 | The FeSn/Py interface clearly matters | yes | none: nothing tests topology | — |
| B-06 | α is linear in 1/t and the spacer and reference films exclude other causes | not for linearity | answered with evidence in B-06 and I-2 | — |
| C-01 | Two methods give giant values; exchange bias vanishes by 300 K | partly | answered with evidence | — |
| C-02 | 'Standard Pt/Py' means the literature value 14.2 | yes, in I-3 | none; ratios updated | — |
| C-05 | Different α_ref, M_S or γ may have been used, and errors are fit-only | yes | none: inputs are not given and ±0.03 cannot follow | — |
| E-01 | Nine times is about an order of magnitude | yes | none: what is unshown is that it is an ISHE voltage | — |
| E-03 | Symmetric/antisymmetric decomposition is the accepted method | no (source misdescribed) | answered with evidence: the source adds controls | — |
| E-04 | Drive fields or cone angles may differ between samples | partly | answered with evidence: efficiency does not depend on g; a threefold rf-field difference would be needed | — |
| E-05 | Same setup, per Rw, ninefold larger than Pt | yes | none: no spin current or efficiency derived | — |
| E-06 | Ref. 16 supplies the Berry curvature | yes | none: not in the version read and not tested here | — |
| F-06 | 'Promising' is a modest word | yes | none: efficiency and energy use are not measured | — |

Severities were re-rated on the rubric's tests; none changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 said to show that line shape alone does not separate ISHE, and that angle or power dependence is needed | Rewritten to what the source does | group_E.md, 06_synthesis.md, 05_methods.md, 01_checklist_and_references.md, citations.json | E-01, E-03 | no |
| 2 | Synthesis said two-magnon scattering scales with 1/t [C-003]; the source gives 1/t² | Restated, with the linearity of Fig. 3b addressed | 06_synthesis.md, group_B.md | B-06 | no |
| 3 | Pt/Py literature values omitted 21 nm⁻² in a source already read | Range 21–26 nm⁻², ratio 4.5–5.5 | group_C.md, 06_synthesis.md, citations.json | C-01, C-02 | no |
| 4 | Correction notice on ref. 24 reported as none | Noted | ref_24.md, 01_checklist_and_references.md, 06_synthesis.md, citations.json | F-02 | no |
| 5 | 'One device each' stated, though the paper gives no device count | 'One spectrum shown for each' | group_E.md, 06_synthesis.md | E-01 | no |
| 6 | Defence-pass points not answered | Added p. 7 hedge, 300 K exchange bias, cone-angle argument, Mn3Ge caveat, work-in-preparation citation | group_B.md, group_C.md, group_D.md, group_E.md, group_F.md, 06_synthesis.md | B-06, C-03, D-07, E-04, F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous sense. C-004 remains cited, as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref. 41), which may or may not be the source of the 14.2 nm⁻² Pt/Py bar (C-04, I-3). No verdict or severity rests on it.
