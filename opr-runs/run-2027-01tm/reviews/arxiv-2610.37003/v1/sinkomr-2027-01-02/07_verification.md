# Verification log

Done in a fresh context: yes
Web access: yes (Crossref record lookups; source texts were read from the copies Phase 4 saved)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Avci et al., ref. [26] | full_text (arXiv v2) | error | unsupported | draft said it reports no zero-field signal; Fig. 3a shows one for Ta\|Co. A-03 redone |
| C-012 | erratum to [25] | metadata | could not open | — | record only; not read |
| C-013 | correction to [24] | metadata | could not open | — | record only; not read |
| C-014 | ref. [5] record | metadata | could not open | — | only the record is relied on (first page) |
| C-015 | ref. [41] record | metadata | could not open | — | only the record is relied on (year) |
| C-016 | ref. [42] record | metadata | could not open | — | only the record is relied on (page) |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

How they were checked: record lookup matched all 11 original entries. C-003 (text and Fig. 1), C-004, C-005 (text and Fig. 3) and C-006 were reopened in the saved copies. The quotations of C-001, C-002, C-008, C-009, C-010 and C-011 were checked by searching the text copy. The C-007 abstract quotation was not reopened; it supports only a Minor Cannot Evaluate.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, γ/ρ0 from [25] | 4e-11 m²/A, 13× | 4.1e-11, 13 | j = 1 µA/(10 µm × 2 nm) = 5e7 A/m²; 0.0041/(2 × 5e7); /3.1e-12 | yes; depends on the assumed 2 nm |
| C-03, [37] | 4e-12 m²/A | 3.9e-12 | 3e-19 / 7.6e-8 | yes |
| C-03, σ(2) here and [37] | ≈2; far larger | 2.3; 7e2 | γ/ρ³ with γ = 3.6e-18, ρ = 1.17e-6; 3e-19/(7.6e-8)³ | yes. The source's Table 1 prints 6e3; the conclusion holds with either |
| C-01 | 3.25e-12 to 3.5e-12 | same | 2 × 1.90e-11 (or 2.05e-11)/(1.17e-6 × 1e7), j0 assumed 1e7 | yes |
| E-03 | 1.7e-5; 2 nV; ≈1000× | 1.7e-5; 2.0 nV; 1200 | 2.0/117000; 2e-4 V/m × 10 µm; 0.02/1.7e-5 | yes |
| B-02 | 2e-8 W; 0.2–20 mK; 0.1–10 µV/K | 2.4e-8; 0.24–24; 0.08–8 | 1.2e-6 × (1e7)² × 2e-16; P/G; 2 nV/ΔT | yes, order of magnitude |
| C-04 | M up about twentyfold | 19 | 0.095/0.005 (Fig. 2B) | yes |
| B-06 | 3.0 → 2.3 at 8 K | same | read from Fig. 3B | yes |

## 3. Quotations

All 29 claim texts were matched against the paper's text. Those the script could not match exactly (A-05, C-02, C-05, D-04 not found; B-02, B-03 words only) fail on line breaks, symbols and superscripts and were checked by eye. E-01 carried a line-break hyphen ("anti-ferromagnet"), now removed. Eight locations were wrong (A-02, A-03, A-07, B-04, C-04, D-03, E-02, E-03): page numbers off by one, or a sentence placed in Results that stands in the Abstract and Introduction. The B-02 claim text was the processing step alone, while the verdict judged the sentence saying what it eliminates; the text is now that sentence.

## 4. Consistency

Verdict, severity and confidence agreed between blocks and synthesis before the corrections; `claims.json` was built here from the blocks. The synthesis source table printed "et al. et al.", now fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Major) | Spin-space-group symmetry allows the response without SOC; Fig. 4 shows asymmetry that survives SOC; p.8 says "predominantly" non-relativistic | yes, I-1: allowed and present in the bands is not dominant in the measured coefficient | none to verdict or severity; confidence High → Medium, since experts may weigh the symmetry argument more | — |
| C-03 (Major) | Heterostructures and an antiferromagnet are not "typical ferromagnets"; the claim says "can host" | yes in part, I-2 | kept; the per-tesla benchmarks marked indicative | — |
| E-01 (Major) | The diode effect is observed and symmetry predicts it without SOC | yes, I-1 and E-01 block | none | — |
| E-03 (Major) | The domain sign is read electrically; p.9 says only "another promising method" | yes, I-3: the Abstract says "efficient". Severity follows from the rubric's headline rule | confidence High → Medium, as what counts as "efficient" is a judgement | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [26] described as reporting no zero-field signal | Fig. 3a read; claim partly supported | group_A, ref_25, ref_26, citations, synthesis | A-03 | yes: Unsupported → Partially Supported; confidence High → Medium |
| 2 | An order-odd thermopower along z was said to be allowed by 32' | It is forbidden for an ideal crystal (the twofold rotation relating the domains leaves S_zz unchanged). The remaining route is a transverse Nernst voltage on offset contacts | group_B, 05_methods, synthesis | B-02, B-04 | no |
| 3 | Per-tesla maximum coefficients used as if comparable benchmarks | Marked indicative | group_C, synthesis | C-02, C-03 | no |
| 4 | Conversion from [25] did not state its thickness assumption | Stated | group_C | C-03 | no |
| 5 | Claim locations, one claim text, one hyphen, page numbers in the triage notes | Fixed | registry, groups A–E, reference notes, 00, 01 | see §3 | no |
| 6 | Errata and record-based corrections had no citation entries | C-012 to C-016 added as unverified | citations, synthesis | none | no |
| 7 | Confidence of D-03 and E-03 | High → Medium | group_D, group_E, synthesis | D-03, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the way that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 and C-013 (existence of an erratum to [25] and a correction to [24]); C-014 to C-016 (three reference-list corrections, from bibliographic records). No verdict or severity rests on them. The benchmark numbers of C-02 remain uncheckable.
