# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Zhang et al. 2021 | abstract | error for one of its two uses | unsupported | removed from A-03 (the abstract does not say how L21 order is identified); kept for A-06 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-012 (10 sources).

How they were checked. C-001 to C-004 and C-008: downloaded full texts searched for the quoted statement. C-005, C-006, C-009, C-011, C-012: Crossref abstract re-read in this phase. C-007: the quotation and URL recorded in Phase 4 were compared with the statement; the publisher page was not reopened. Records: the lookups for C-006 and C-008 that had returned HTTP 429 were completed by direct queries to Crossref and arXiv. C-003's script "mismatch" is the arXiv year (2013) against the journal year (2014), confirmed at Crossref. The A-09 text no longer names the earlier study that C-008 reports, which was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, F-03 | θSH 1.22 / 1.01 / 0.22 | 1.22 / 1.01 / 0.22 | (2e/ħ)·Ms·t·χ, χ = 2.965×10⁻¹³ T m²/A; Ms·t = 1.35, 1.125, 0.2475 ×10⁻³ A | yes |
| E-02 | about 29×10⁻⁶ Oe cm²/A | 29–31×10⁻⁶ | 585/20×10⁶; 408/13.3×10⁶ | yes |
| E-02 | curvature 7 µV/kOe², 0.4 % | 6.8, 0.43 % | 2×2.0/0.59; 0.5×6.8×4 µV / 3.2 mV | yes |
| E-03 | 2ξ = 0.18; FL/DL at most about 0.3 | 0.18; 0.27 and −0.09 | (0.096 ± 0.18)/(1 ± 0.017) | yes |
| F-07 | 25–30 times | 31 and 25 | 1.1×10⁹/3.5×10⁷; 6×10⁸/2.4×10⁷ (Fig. 4f re-read: ±11, ±6) | yes |
| F-08 | 7.2×10¹¹ A/m² | 7.2×10¹¹ | (5000 − 2828)/30×10⁻⁶ A/cm² (formula recalled) | yes |
| F-08 | thresholds 0.6–0.7 and 1.0–1.2 ×10¹² | same | scripts compared term by term with Eqs. (3)–(5) and Table 1, then rerun | yes |
| F-04 | 80–100° "just above threshold" | 16–19° at 1.2–1.3, 79° at 1.5, 110° at 2.0 ×10¹² | maximum angle from antiparallel over 2 ns | no; corrected |
| D-04 | 2.4 and 3.6 ×10⁷ A/cm² | same | 24 mA/(10 µm × 10 nm); 16 mA/(10 µm × 4.5 nm) | yes |
| D-09 | 4.0×10⁷ A/cm² | 4.0×10⁷ | 14 mA/(10 µm × 3.5 nm) | yes |
| A-01 | 5.842, 5.905 Å | same | 2λ/(2 sin 15.29°); 4λ/(2 sin 31.455°) | yes |
| A-07 | σxx 1.2×10⁴; 23 % over 6 % | same | 1/83.4 µΩ cm; 749/607; 12750/12000 (Fig. S1b re-read) | yes |
| A-10 | at most 46 Oe | 46 | 26.7/2 + 130.6/4 | yes |

## 3. Quotations

All 53 claim texts were matched against the paper's text: 48 exact, 2 as words only (A-03, F-06), 3 not found (D-02, D-08, G-02). The five were compared by hand and are verbatim; the failures come from line-break hyphenation and symbols. A-07's text ends before "cm-1", which the source carries over a page break. The paper quotations in the Major blocks checked by hand are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for D-09, F-03, F-04, F-07 and F-08.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 | MnGa sits between two Al layers, so CMG is the only plausible source | no | answered with evidence; rating kept, since no torque efficiency supports "efficient" | — |
| D-07 | Only Al and GaAs besides CMG and MnGa | partly | answered; MnGa's neighbours differ in the bilayer | — |
| D-09 | The control passed the bilayer's current density and was driven to breakdown | partly | verdict lowered (Unsupported to Partially Supported), confidence High to Medium | S6 and Fig. S6(b): 14 mA in 3.5 nm, no switching; it does not cover fields above 200 Oe, so Major kept |
| D-11 | Lower critical current than Pt stacks shows higher efficiency | yes (D-12) | none | — |
| E-02 | S7 argues the Nernst term is field independent | yes | none | — |
| E-04 | The net moment gives about 0.24 | yes | none | — |
| F-01 | Torque on MnGa is taken from experiment; the model shows it suffices | yes | none | — |
| F-02 | S6 symmetry argument justifies no torque on CMG | yes (D-10) | named in Topic I-3 | — |
| F-03 | The input is the measured value | yes | severity lowered (Major to Minor) | pp. 10–11: only qualitative results are drawn from the model; θSH is rated under E-04 |
| F-04 | Layers end antiparallel and reverse together | yes | severity lowered (Major to Minor) | pp. 10–11 and Fig. 4: the sequence and end states stand without the sentence |
| F-07 | The agreement meant is that coupling raises the threshold | partly | severity lowered (Major to Minor) | p. 11: "a larger required switching current density"; measured 2.4 to 3.5×10⁷ A/cm² (p. 7) |
| F-08 | The ratio, which is what the text uses, is right | partly | severity lowered (Major to Minor) | pp. 10–11: the one conclusion from Fig. 4(f), a higher coupled threshold, is reproduced |
| F-09 | The text on p. 7 says "we propose" | yes | none: the abstract and conclusion assert it | — |
| G-01 | CMG is the only strong spin-orbit layer | yes (D-07) | none | — |
| G-02 | Fig. 4 addresses the dynamics | yes | none: the narrower form stands, so Major | — |
| G-03 | "Paving the way" is an outlook | yes | none: energy efficiency is asserted as a finding's consequence without data | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The control was described as falling short of the bilayer's current (mA compared across different thicknesses) | Current density reached; gap is the field | group_D, 06, 05 | D-09 | Unsupported to Partially Supported |
| 2 | Departures from antiparallel misstated | Recomputed values | group_F | F-04 | no |
| 3 | C-009 cited for a statement its abstract does not contain | Removed from A-03 | group_A, citations, ref_30, 06 | A-03 | no |
| 4 | Unopened study named in A-09 | Name removed | group_A | A-09 | no |
| 5 | Severity ratings above the rubric's test | F-03, F-04, F-07, F-08 to Minor; Topic I-3 rewritten, former I-4 (F-04) moved to Section 4, I-5 renumbered I-4 | group_F, 06 | F-03, F-04, F-07, F-08 | no |
| 6 | Al neighbours of MnGa not weighed | Added | group_B, group_D, 06 | B-09, D-07 | no |
| 7 | Citation verification line | partial to all | 06, run.json | none | no |

The Phase 5 note "No verdict changed" refers to Phase 5 only.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-005, C-006, C-007, C-009, C-011 and C-012 were read as abstracts only. Recalled, unsourced statements remain and are marked as such or are textbook points: the macrospin threshold formula (F-08), that macrospin thresholds usually exceed measured ones (F-07), and that a {111} reflection indicates L21 order (A-03). No verdict of Contradicted rests on them.
