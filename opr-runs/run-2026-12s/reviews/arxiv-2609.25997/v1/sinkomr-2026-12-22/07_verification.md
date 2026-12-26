# Verification log

Done in a fresh context: yes
Web access: yes
Model: claude-sonnet-5-6 (effort medium), the same as the rest of the run.

## 1. Sources

Record check (`verify_citations.py`) and a re-read of the sources behind Major and Critical findings: C-001 (full-text XML), C-002, C-003, C-005, C-007 (abstracts), C-004 (PDF, relevant passage), C-006 (abstract).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wessells 2011 | abstract (first pass recorded only the title as quotation) | error | other | abstract read at nature.com; quotation and URL replaced; B-12 unchanged |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). The one record mismatch reported (C-004, year) was because the reference text gave no year; "(2008)" added. C-006's quotation was replaced with a passage closer to the statement it supports. C-007 was removed from B-11's basis: its abstract does not address multiple redox environments.

The DOI statements about the paper's references [7], [14], [31], [49] are record checks, not cited sources. All seven DOIs involved were looked up again and resolve as the synthesis says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | cathodic ratio 1.4 | 1.41 | 0.48/0.34, Fig. 1 crops viewed again | yes |
| B-05 | 2.1 | 2.07 | 1.20/0.58 | yes |
| A-06, I-6 | K/Fe CoHCF 1.74→1.81; K/Co +16 %; K/Ni +37 % | 1.74→1.81; +16 %; +36 % | 1.914/1.650; (8.22/4.27)/(5.30/3.75) = 1.362 | K/Ni no: corrected |
| C-01 | sticks imply a = 10.5, 12.0, 11.7, 10.1, 10.6 Å | same | a = λ√(h²+k²+l²)/(2 sin θ) | yes |
| C-04, C-07 | other component a ≈ 9.9–10.0 Å; (111) 17.93° gives 9.94 Å | 9.91–9.96; 9.94 | Bragg, λ = 1.78896 Å | yes; (111) context corrected (weak 17.65° component gives 10.1 Å) |
| A-09 | Fe/Co 0.95–1.06; Fe/Ni 0.88–1.33 | same | Tables 2, 3 | yes |
| D-group (Fig. 6) | CoHCF 30–60 °C coincide: median 0.5 px, 95th 1–3 px; 20 °C differs 68 px; NiHCF 30/40 coincide | median ≤0.5 px, 95th ≤1.0 px on ~250 px; 20/30: 64 px; NiHCF 30/40: 0.5 px, 1 px on 196 px | independent colour tracing of the embedded Fig. 6 image; panels also viewed enlarged | yes (finding confirmed) |
| D-02 to D-04 | NiHCF lower-band FWHM 28 vs 14 cm⁻¹ (50 vs 30/40); upper-band widening 2–3 cm⁻¹ | 28 vs 14 (20 °C: 24); widening 1.5–2.5 cm⁻¹ | same traces, half height above baseline | widening reworded to 1–3 |

## 3. Quotations

`build_claims.py --paper paper_raw.txt`: 45 of 47 claim texts exact. C-02 and C-07 were not matched because of the typeset Fm3̄m; both were checked by hand in the layout text and are verbatim apart from that symbol. The quotations behind the Critical findings (B-06, D-05, E-01, E-02) matched.

## 4. Consistency

After rebuilding `claims.json` from the registry and blocks, verdict, severity, confidence and tier in Appendix A agree with it for all 47 claims. No differences were present in the fields changed here before the changes were made in both places.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | CoHCF still carries more current than NiHCF | partly | severity Critical→Major; headline flag removed (the abstract claim is B-05; only Sec. 3.1 says "cathodic peak") | Fig. 1a, 1b: cathodic 0.48 vs 0.34, so the comparison survives at about 1.4 |
| D-03 | NiHCF bands at 30/40 °C are narrower than at 20 and 50 °C; both materials narrow above 20 °C | no | Unsupported→Partially Supported, Critical→Major, confidence Medium | Fig. 6d (20, 30/40, 50 °C) and Fig. 6b (20 vs 30–60 °C): the narrower form holds as plotted, conditional on the traces being genuine |
| D-05 | the EDS O/K ratio tracks local structure (p. 8) | no | answered with evidence; stays Critical | — |
| B-06 | the paper says impedance would be needed (p. 3) | yes | none; the abstract and conclusion ignore that caveat | — |
| E-01 | EDS caveat on vacancies is stated (p. 5) | yes | none; Sec. 4 ignores the caveat | — |
| E-02 | the lattice trend is non-monotonic while current is monotonic | yes (D-10, E-02) | none; the claimed optimum requires a peak in performance | — |
| C-01 | lattice values use only (222), so labels do not matter | no | severity Major→Minor | Sec. 3.3 and Table 4: parameters come from (222); Fig. 5 reflections still fit a cubic cell near 10.1 Å |
| D-02 | 20 °C bands are clearly broader | partly | Contradicted→Partially Supported; stays Major | Fig. 6b, 6d, 20 °C traces |
| A-04 (Minor) | currents at 30–40 °C do exceed those at 20 °C | yes, in the block | Contradicted→Partially Supported | Fig. 1: the "enhanced current" part holds relative to 20 °C |
| C-02 | the caption assigns "*" to disorder | no | answered in the block; stays Major | — |
| D-10 | CoHCF lattice maximum is at 40 °C | yes | strengthened with Table 1 ("maximum at 60 °C") | — |
| C-06, C-07 | textbook behaviour; (222) is the strongest reflection | yes | none | — |
| C-03, C-04 | cubic reflections at all temperatures; CoHCF maximum at 40 °C | yes, in the narrowed form | none | — |
| D-04, D-09 | NiHCF does change with temperature | yes | none | — |
| B-02, B-07 | the anodic peak lies just above the window; window chosen to avoid side reactions | yes | none: no peak is shown, and the NiHCF pair in C-001 lies outside | — |
| B-05, B-10, E-04 | current rises with the temperature label | yes | none: measurement temperature unstated, no normalisation | — |
| A-03, A-06, A-09 | morphology consistent across samples (p. 5); K per metal rises | yes | none: the images show no size trend; A-09's caveat is ignored in Sec. 4 | — |
| B-12, B-13, E-03 | literature assignment of Fe activity | yes | none: the named causes are not measured | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated as not standing in any form although a narrower one does | see defence pass | group_D, synthesis, claims.json | D-03 | yes (and severity) |
| 2 | B-04 Critical although a narrower comparison stands; flagged headline though the abstract claim is B-05; registry said it was restated in Sec. 4 with the same wording | Major, not headline, location fixed | registry, group_B, synthesis, claims.json | B-04 | severity only |
| 3 | C-01 rated Major for errors that leave conclusions standing | Minor, moved to Section 4 | group_C, synthesis, claims.json | C-01 | severity only |
| 4 | D-02 and A-04 "Contradicted" although part of each holds | Partially Supported | group_A, group_D, synthesis, claims.json | D-02, A-04 | yes |
| 5 | CoHCF (111) at 50 °C described as a single peak disagreeing with (222); it is split | rewritten | group_C, synthesis | C-07 | no |
| 6 | K/Ni rise given as 37 % | 36 % | group_A, synthesis | A-06 | no |
| 7 | "CoHCF shows no narrowing at intermediate temperature" read as if 20 °C were not broader; summary sentence overstated | reworded | synthesis, group_D | D-group | no |
| 8 | Upper-band widening 2–3 cm⁻¹; pixel figures | 1–3 cm⁻¹; about 250 px and 65 px | group_D, synthesis | D-04 | no |
| 9 | C-005 quoted only by title; C-007 listed as basis for B-11 | see Sources | citations.json, ref_49, group_B | B-11, B-12 | no |
| 10 | Missing replies to O/K, "*" caption, Table 1 note; C-002's own "underexplored" remark omitted | added | group_C, group_D, group_E | C-02, D-05, D-10, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. `05_methods.md` carries a note that verdicts changed in this phase.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. Statements marked in the files as unverified general judgement (CV and XRD practice, checklist items) rest on no outside source. Table 1 sources [24], [35], [44] were not reached; B-14 is Cannot Evaluate for that reason.
