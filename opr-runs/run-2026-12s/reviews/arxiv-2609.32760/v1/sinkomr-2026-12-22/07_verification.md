# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Only sources with an error or that could not be opened are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Nian et al., Sr4Al2O7 sacrificial layer (preprint) | full_text | error | other | described as PLD growth and cited for a PLD layer of about 10 nm; the films are MBE-grown. Text corrected, status corrected |
| C-010 | Pryds et al., roadmap | metadata | could not open | - | stays unverified |
| C-013 | Booth et al., R2NiMnO6 | metadata | could not open | - | stays unverified; no verdict rests on it |
| C-008, C-011, C-012 | Spring et al.; Wu et al.; Puebla et al. | abstract | the passage relied on is not in the abstract | - | stay unverified |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-009 (7 sources). The C-005 quotation was replaced (see section 6).

Record lookup: 12 records match. The lookup for C-011 failed (HTTP 429); its title and year were then matched through OpenAlex, which flags no retraction.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | 15.724 Å puts 004 at 22.60° | 22.60° | 2 asin(4 × 1.5406 / (2 × 15.724)) | yes |
| A-05 | 004, 22.44°: c = 15.83 Å | 15.83 | 4 × 1.5406 / (2 sin 11.22°) | yes |
| A-05 | 008, 45.50°: c = 15.93 Å | 15.94 | 8 × 1.5406 / (2 sin 22.75°) | yes |
| A-05 | map: c = 15.98 Å | 15.98 | 12 / 0.751 | yes |
| A-05 | strained estimate 15.99 Å | 15.99 | 15.844 × (1 + 0.667 × 0.0141) | yes |
| A-13 | a = 4/0.2561 = 15.62 Å | 15.62 = 4 × 3.905 | map re-inspected: sharp spot under the substrate; weak diffuse intensity towards lower Qx | yes for the main spot |
| D-03 | Mn pre-peak 2.3 eV below the main peak; 2.2 eV in C-002 | 2.3; 2.2 | 642.7 − 640.4; 643.2 − 641.0 | yes |
| E-04, E-03 | remanence 1.5 and 0.75 μB/f.u. | about 1.2 and 0.5 | pixel positions of both loop branches at zero field in the Fig. 5b image (38.3 px per μB) | no, corrected |
| E-04 | field-cooled value at 15 K 30% lower | 30% | 1 − 1.97/2.82 | yes |
| D-04, synthesis | 4.45 of 5 μB/f.u. | 89% | 4.45 / 5 | yes |
| A-14 | −1.4%; −0.7% needs 3.89 Å | −1.41%; 3.890 | (3.905 − 3.961)/3.961; 3.863/0.993 | yes |
| C-04 | 0.10% | 0.10% | (3.84 − 3.836)/3.836 | yes |

## 3. Quotations

All 35 claim texts were compared with the paper's text mechanically: 34 matched exactly. A-14 did not match because of line breaks and symbols; checked by hand, it is verbatim. Citation quotations from the preprint and manuscript texts were matched mechanically; C-001 to C-004 and C-006 matched. C-005 did not match because of the two-column layout and was checked by hand. The quotations for C-007 and C-009 were compared with the abstracts.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table rows for A-03, A-13 and D-04 and the Appendix B status of C-004 were updated to match. The build script reports no other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (was Partially Supported, Major) | The fuller growth study is in Supplementary Section A, and the main map already shows single against mixed phase across conditions | no; the review noted the supplement might hold the data but judged the claim anyway | verdict changed to Cannot Evaluate, severity lowered to Minor | p. 4 ("A more detailed presentation of the growth conditions study can be found in Supplementary Section A") and Fig. 1e. The map establishes the phase dependence; the rest cannot be judged without the supplement, so no failure of the claim has been shown |
| D-03 | Reference [26] shows a similar sharp pre-peak in La2NiMnO6 and reads it as Mn4+; the feature is the same before and after release | yes, D-03 block and I-2 | none. Major kept: "pure" is a stated conclusion that the ordering inference builds on, no fit or reference is shown, and it must be narrowed to "predominantly" | - |
| D-04 | The membrane's 7 T moment is 89% of the spin-only value and equals that of the epitaxial film (Fig. 5b, p. 8), as expected for largely ordered Ni/Mn | partly | answered in I-3; verdict and severity kept (a moment does not measure the range of order); confidence High to Medium, since experts might weigh this differently | - |
| E-04 | The paper itself reports the lower low-field magnetization (p. 8) and valence spectra, 7 T moment and coercivity do agree | yes, E-03 and I-1 | none. Major kept: the abstract and conclusions state comparability without the caveat, and the corrected remanence ratio is larger than first read | - |

Contradicted verdicts:

- A-05: the reply that the 004 shoulder is distorted by the substrate peak does not rescue 15.724 Å, since the 008 reflection and the map give 15.94 and 15.98 Å. Kept.
- A-13: Fig. 2c carries weak diffuse intensity towards the bulk position, which can be read as the "slight" relaxation the text states. The data are therefore not inconsistent with a small relaxed part. Changed to Partially Supported (Minor, Medium): the main peak is strained.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Remanence read as 1.5 and 0.75 μB/f.u. | about 1.2 and 0.5 μB/f.u.; "half" became "under half" | 00, group_E, 06, claims.json | E-03, E-04 | no |
| 2 | C-004 described as PLD | MBE; the 10 nm release statement now rests on C-003 (PLD) and C-004 Fig. 4c (MBE) | group_B, ref_17, citations.json, 06 | B-02, B-03 | no |
| 3 | A-03 judged on material the reviewer did not have | Cannot Evaluate, Minor; issue I-4 moved to the minor points; summary and headline table reworded | group_A, 06, claims.json | A-03 | yes |
| 4 | A-13 Contradicted despite diffuse intensity | Partially Supported; summary, methods and synthesis reworded | group_A, 05, 06, claims.json | A-13 | yes |
| 5 | C-005 quotation cut before "except for Gd2NiMnO6" | replaced by the Table I row for Sm2NiMnO6 | citations.json | E-01, E-02 | no |
| 6 | D-04 confidence | High to Medium | group_D, 06, claims.json | D-04 | no |
| 7 | A-14 did not say where 3.87 and 4.32 Å come from | noted as the strained-film values in C-003 | group_A | A-14 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the way that was wrong, and no remaining use of the old remanence values outside this log.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-008 (the Spring et al. reference spectra and sputtering system; D-02 rests on C-001 and the paper's figure instead); C-010 (the roadmap's account of earlier sputtering work; F-01, confidence Low); C-011 (the growth conditions attributed to [21]; A-08); C-012 (whether [11] used an etched La0.7Sr0.3MnO3 layer); C-013 (the bulk values attributed to [29]; E-01 and E-02 use C-005).
