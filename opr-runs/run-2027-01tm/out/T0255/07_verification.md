# Verification log

Done in a fresh context: yes
Web access: yes

Quoted sources were checked against the copies already downloaded for this review (text search of each supporting quotation, and reading of the passages behind Critical, Major and Contradicted findings). Records were looked up with `verify_citations.py` (15 of 15 match).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Eisenstein et al., PRL 88, 076801 | full_text | error: title given as the preprint's ("N=1 Landau Level") with the published identifier; the record reads "First Excited Landau Level" | misattributed | title patched; status corrected; C-11 unaffected |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014, C-015 (14 sources). C-015 was read as an abstract only and supports only the statement that a journal version exists.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-05 | 0.0041 per tesla | 0.00413 | (e/h)/n_M = 2.418e14 / 5.85e16 | yes |
| I-1, D-05 | -0.6777, -0.6832, 0.0055 apart | same | -2/3 - C x 4 x 0.00413 | yes |
| D-05 | feature at -0.681, nearer C = 1 | -0.680, midway (midpoint -0.6804) | Fig. 4h pixels, 1497 px per unit nu; -1 plateau centre falls where C = 1 predicts | no, corrected |
| D-05 | feature about 0.03 wide | 0.03 at about 70% of height; wider at half height | Fig. 4h | yes, level now stated |
| D-05 (defence) | Rxx minimum in ED Fig. 7d | -0.674 (3.4 T), -0.677 (3.6 T), -0.680 (3.95 T) | colour-map values along rows; reading precision about 0.001 | added |
| I-1 | Rxy 0.84, Rxx 0.24 h/e2 | same | Fig. 4h | yes |
| I-4, B-04 | Rxx labels follow exp(-gap/2T), Rxy exp(-gap/T) | same | ED Fig. 5f,g slopes: 1.10 and 1.2 decades K (Rxx f, Rxy f), 2.4 and 1.7 (g); gap = 2.303 x slope (x 2) | yes |
| A-02 | bandwidth 32.9 / 33.1 meV; vHS -0.80 / -0.75 | same | rerun of the review's plane-wave script | yes |
| B-08 | Fig. 1b needs twice the U_z of Eq. (1) | same | U = 15 meV gives vHS at -1.46; figure has it at U_z = 30 meV | yes |
| A-01, Section 7 | 4.54 deg; a_M 44.4 A; 32 meV | same | theta = a sqrt(sqrt3 n/2); 1.44 eV nm / (10 x 4.44 nm) | yes |
| C-03 | about 4 kOhm at zero field | 4.2 kOhm at 10 mK; 1.8 kOhm at 50-130 mK | Fig. 3d, ED Fig. 6a; 0.16 and 0.07 h/e2 | partly, corrected |

## 3. Quotations

`build_claims.py` matched 32 of 33 claim texts exactly. D-04 was checked by hand and is verbatim (a symbol and a line-break hyphen defeat the match). In the synthesis, "not revealed previously in semiconductor moiré superlattices" was not verbatim (the paper has "has not, to our knowledge, been revealed previously ...") and "Robust states" was a paraphrase in quotation marks; both fixed. Citation quotations C-001 to C-014 were found in the downloaded texts. C-015's was found in the saved record of the journal version.

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` was found after rebuilding. The Group C verdict count was updated after the change to C-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | ED Fig. 7d shows the Rxx minimum following the C = 2/3 line, not C = 1 | no | answered with evidence: the minimum is nearer that line only at lower field, is midway at 4 T and moves faster than either; verdict and severity kept | — |
| D-06 | The main text already calls the state putative and asks for verification | yes | none: the abstract states it without the qualification | — |
| D-07 | Both effects are at nu = -2/3 under a field | yes | none: different D and field range | — |
| A-03 | The contacts form a Hall bar and other pairs may have been used (Methods) | yes | none; Major and Medium kept, since gap values and the 4 T Rxx depend on which pairs were used | — |
| B-04 | The quoted values are the Rxx ones, which follow the common exp(-gap/2T) form; the text says magnitudes differ but the trend agrees (p. 5) | in part | answered in block and synthesis; Partially Supported and Major kept (headline claim; 1.8 K rests on a fit not shown); confidence High to Medium | — |
| B-08 | Raw Rxy(T) (Fig. 2b) shows the ferromagnetism enhanced at intermediate D; an independent series reports the same coincidence | in part | review now credits Fig. 2b; verdict and severity kept, since D is not converted to U_z | — |
| E-03 | An independent twist series supports integer states near this angle | yes | none: "robust" and "platform" still rest on one device | — |
| A-02 (Contradicted) | The 11.3 is a typing slip with no effect | yes | none (Minor) | — |
| C-03 (Contradicted) | Fig. 3d shows about 2 kOhm at zero field between 50 and 130 mK | no | verdict lowered to Partially Supported; severity stays Minor | Fig. 3d (p. 15): the quoted value holds at those temperatures, though not at 10 mK, and no conclusion uses it |
| C-07 (Contradicted) | The device of Ref [44] has a remote layer and the sentence is hedged "to our knowledge" | in part | none: it is a semiconductor moiré system and the paper's closing Note reports it (Minor) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4h feature placed at -0.681 and "nearer C = 1" | -0.680, midway; ED Fig. 7d reply answered | group_D, synthesis | D-05, D-06 | no |
| 2 | C-03 omitted the Fig. 3d points near 2 kOhm | Partially Supported | group_C, synthesis, claims.json | C-03 | yes |
| 3 | "No Curie temperature versus D" without noting Fig. 2b | Fig. 2b credited | group_B, synthesis | B-08 | no |
| 4 | B-04 reply not addressed | added; confidence Medium | group_B, synthesis | B-04 | no |
| 5 | C-010 title | published title | citations.json, synthesis table | C-11 | no |
| 6 | Ref [39] has one passage on re-entrant insulator-QHE-insulator transitions, not described | described; "Does not support" stands | ref_39 | C-11 | no |
| 7 | Two quotation marks around non-verbatim wording; "Fig. 6d" for Extended Data Fig. 6d | fixed | synthesis | C-07, E-03 | no |
| 8 | Figure crop included part of the neighbouring panel | recropped | figures/fig4h_crop.png | D-06 | no |

Final sweep: after corrections, no source is marked as an error that is still in use in its uncorrected form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
