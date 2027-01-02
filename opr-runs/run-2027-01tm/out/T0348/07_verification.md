# Verification log

Done in a fresh context: yes
Web access: yes

The checks of outside sources were made against copies downloaded earlier in this run (arXiv versions). No publisher host refused by the network policy was retried.

## 1. Sources

Record lookup (`verify_citations.py`): six DOI entries matched (two titles with markup compared by hand); five arXiv entries were flagged only because the reference text gave no year, now added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Liu et al., PRX 11, 021033 | full_text | error | unsupported | two statements removed or reworded (E-03 moments, F-04 "non-stoichiometric" 50 K); the rest supported |
| C-005 | Kateb et al., arXiv:1903.00105 | full_text | error | unsupported | 3.5 Oe is an anisotropy field; coercivity range changed to about 1-2.7 Oe (F-06) |
| C-006 | Li et al., arXiv:2104.00898 | full_text | error | unsupported | B-02 description of its Raman spectrum rewritten; checklist "5 mT-class" changed to 10 mT |
| C-008 | Sahoo et al., Mater. Today Phys. 38, 101265 | metadata | could not open | — | A-07 stays Cannot Evaluate |

Valid: C-002, C-003, C-004, C-007, C-009, C-011, C-012 (7 sources). The C-012 quotation was replaced by one that supports the E-02 statement. All quotations of opened sources were matched to the source text, allowing for line breaks, subscripts and two-column layout.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09, I-4 | n ≥ 3.5e20 cm-3 | 3.47e20 | 1 T / (1.602e-19 C × 1.8e-8 Ω m); 1.8 µΩ cm re-read from Fig. 7 | yes |
| C-09 | seven times the quoted top | 6.9 | 3.47e20 / 5e19 | yes |
| C-10 | 30 to 3; 20 to 1000 cm2/Vs | 30, 3.0; 21, 1040 | 1/(n e ρ), ρ = 0.6 and 6 mΩ cm | yes |
| C-12 | widths 418, 410, 200 Oe | same | 2 × 209, 205, 100 | yes |
| E-03 | ratio 1.20; 8χT 37 and 31; 6.4 µB; 5.92 µB | 1.20; 36.9, 30.8; 6.42; 5.92 | 78/65; 2400/65, 2400/78; √(8×5.16); √35 | yes |
| F-06 | over 18 and 60 times | over 20 and 75 times the largest film value | 64/2.7 = 24; 209/2.7 = 77 | no, corrected with C-005 |
| C-02 | ratio 9.8 | 9.79 | 6.00/0.613 | yes |
| A-02 | 5.6e4 W/cm2 | 5.57e4 | 7e-3 / (π × (2e-4)^2) | yes |
| A-01 | c = 40.9 Å | 40.86 | 24 × 1.5406 / (2 sin 26.9°) | yes |
| E-04 | 5.46, 5.56 µB | 5.46, 5.57 | √29.84, √31 | yes |

## 3. Quotations

All 51 claim texts were compared with `build_claims.py --paper`: 34 exact, 15 matching as words only (symbols and superscripts), 2 not found. B-04 and D-03 were checked by hand against the PDF and are verbatim; each is split by a page or figure break (the blank symbol before "200 cm-1" in B-04 is blank in the PDF itself). Quotations of outside sources are covered in section 1.

## 4. Consistency

Verdicts, severities and confidences of the synthesis table agreed with the blocks before this phase. `claims.json` was rebuilt from the registry and blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Same setup gives a clean Sb2Te3 spectrum (Fig. 4a); no change was seen | partly: another compound's stability does not transfer | none | — |
| B-02 | Peaks sit near calculated frequencies; another group reports similar bands | now answered with evidence (C-006 neither tests for Te) | none to verdict | — |
| B-05, B-07, B-08 | Disorder is established independently | yes: these rate the Raman inference, not the existence of disorder | none | — |
| C-04 | The defect link is taken from [12]; this is only extra support | yes | none | — |
| C-09 | Slope taken just above Tc; other samples may differ | yes: no passage reconciles Fig. 7 with the range | none | — |
| C-10 | "Several tens" matches 30 cm2/Vs for the low-ρ crystal | yes, but no per-sample data support the range | none | — |
| C-12 | The solenoid's frozen flux makes widths uncertain; the Conclusion quotes no width | no | severity lowered, Major to Minor | Sec. 2.2, p. 5 (frozen-flux caveat) and Conclusion, p. 8: no conclusion uses the 200 Oe figure; softness and permalloy are judged at F-05 and F-06 |
| D-03 | "All samples" means those measured; Fig. 5b shows 19 K breaks | yes: S.4 has no TN | none (headline, narrower form stands) | — |
| D-04 | Direction agrees with Liu et al. | yes | none (feeds headline F-07) | — |
| D-06 | Worded as "may indicate", about one sample | no | severity lowered, Major to Minor | Sec. 2.3, p. 6 ("may indicate") and Conclusion, p. 8, which does not use S.1: every conclusion stands |
| E-03 | The paper says the 5 mT curve is hard to fit; published Weiss temperature is negative (-19 K) | now answered | severity lowered, Major to Minor | Sec. 2.3, p. 7 ("nonlinearity ... makes it difficult"); Conclusion, p. 8: the antiferromagnetic contribution rests on the 19.5 K peak, not on θ. Verdict kept: the weak-field excess has the wrong sign for antiferromagnetism |
| F-01 | The authors cite [12] and combine more probes | no | severity lowered, Major to Minor | Conclusion, p. 8, makes no series-priority claim; deleting "for the first time" leaves every conclusion standing |
| F-03, F-04, F-07 | Narrower statements hold | yes | none (headline rule: Major) | — |
| F-05 | Loops are narrow compared with hard magnets | yes | none | — |
| F-06 | Both are "soft"; the paper's Hc may include solenoid flux | yes: Table 1 values from MPMS are far above permalloy | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Permalloy coercivity range included an anisotropy field | 1-2.7 Oe; ratios updated | group_F, synthesis, citations | F-06 | no |
| 2 | Li et al. Raman result misdescribed | rewritten; added to I-2 | group_B, synthesis, citations | B-02 | no |
| 3 | Moments near 5.3 µB attributed to Liu et al. too | attributed to Yan et al. only, with its -19 K | group_E, citations | E-03 | no |
| 4 | Liu's 50 K crystals called non-stoichiometric | starting ratios off-stoichiometric, composition undetermined | group_F, citations | F-04 | no |
| 5 | Published carrier densities given without temperature | 250 K and room temperature stated | synthesis | C-09 | no |
| 6 | Severity too high on four findings | Major to Minor; I-7 and I-8 moved to minor points | groups C, D, E, F, synthesis, ref_12 | C-12, D-06, E-03, F-01 | no (severity only) |
| 7 | ZFC/FC field of Li et al.; years missing in references | fixed | checklist, citations | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Sahoo et al.), on which only A-07 (Cannot Evaluate) rests.
