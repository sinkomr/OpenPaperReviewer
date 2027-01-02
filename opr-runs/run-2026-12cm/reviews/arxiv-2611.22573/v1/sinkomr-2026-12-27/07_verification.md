# Verification log

Done in a fresh context: yes
Web access: yes (partial: several hosts refused by the network proxy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Dufft et al. 2009 | abstract | error | other: recorded quotation not verbatim; explanation applied to all ripples, not only HSF | quotation and wording fixed in B-07, B-05, ref_50, synthesis; status corrected |
| C-005 | Lopez-Santos et al. 2021 | metadata | could not open | — | stays unverified (Phase 4 search logged) |
| C-006 | Ramos-Justicia et al. 2026 | metadata | could not open | — | stays unverified |
| C-007 | Feng et al. 2016 | metadata | could not open | — | stays unverified |
| C-009 | Schou 2009 | metadata | could not open | — | stays unverified; full title added |
| C-010 | Ossila product pages | none | could not open | — | added: the in-line probe geometry was stated as fact without a source |

Valid: C-001, C-002, C-004 (3 sources). Record lookup (`verify_citations.py`): after adding the preprint year to C-004 and the full title to C-009, all eight entries with an identifier match; C-010 has none. The C-001 and C-004 quotations were found verbatim in the downloaded texts; the C-002 quotation was replaced by a more specific verbatim sentence. The C-003 abstract was re-fetched from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods topic 3, D-01, D-02 | readings 2, 8, 89 → true ratio 6, 100, 1e4 | 5.8, 97, 1.2e4 | own evaluation of the series; independent finite-difference solution on the unstretched square | yes |
| same | R∥ read/true 2, 9, 100 | 2.2, 8.8, 98 | as above; at 89 the finite differences converge towards the series as the grid is refined | yes |
| same, sensitivity | a 5–7 mm: ratio 80–120, factor 8–10; offset 1–2 mm: factor 6.6–8.3 | 79–121, 7.8–10; 6.6–8.3 | series | yes |
| D-02 | R∥ near 105 Ω/□, R⊥ near 10 kΩ/□ | 105, 10.2k | 920/8.8; × 97 | yes |
| Methods topic 3 | isotropic square 1.33 × ln2/π | 1.326 | series and finite differences | yes |
| A-05 | 1/(qnµ) = 0.67, 0.036, 0.0116, 0.137, 1.68 Ω cm; 2.5 wt% ρ 9.8 × Rs·t | same | q = 1.602e-19 C, t = 335 nm | yes |
| A-14, A-16 | Table 2 consistent to 1 % | ratios 1.002, 1.002, 0.992 | 1/(qnµρ) | yes |
| A-15 | slope 3.10e19, intercept 4.29e19, R² 0.9994 | same | least squares, 3 points | yes |
| B-10 | 0.9e21–1.5e21 cm-3 | 0.88e21–1.47e21 | ε∞ε0 m* ω²/q² | yes |
| B-10 | transmission about 76 % at 1030 nm | about 76 % | Fig. 6 image (film on fused silica) | yes; substrate now stated |
| D-03 | f about 0.6–0.7 at 489 mJ/cm2, 0.25–0.35 at 671 | consistent | Fig. 8 image by eye; 1/f = 1.4–1.7 | yes |
| B-04, C-04, A-07 | 2 µs; 32 %; 0.42, 1.07, 2.17, 4.59 at.% | 2 µs; 31.8 %; 0.42, 1.06, 2.17, 4.59 | arithmetic | yes |

## 3. Quotations

All 52 claim texts and all "Claim (verbatim)" lines were matched against a non-layout text extraction, ignoring punctuation and symbols: all found. `build_claims.py` on the layout extraction reports 47 exact, 1 as words only (D-01) and 4 not found (A-05, A-11, A-15, D-03); the four are found in the second extraction, so these are extraction artefacts.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks. Film and pressure statements were checked against the paper: one sentence (B-10) attached a carrier density measured on soda-lime glass to a spectrum measured on fused silica.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The low-pressure film on silica reaches the substrate at a lower fluence (Fig. 7a, 471) than the higher-pressure one (Fig. 5c, 618), as expected if more carriers couple more energy; the 10 wt% film with less density ripples poorly | partly | answered with evidence: single images at unequal fluence, no thresholds, films differ in more than n. Verdict and Critical kept: no narrower form of a role for carrier density is shown | — |
| B-02 | The undoped film was watched over all fluences to 1000 mJ/cm2 and ablates as soon as it is modified (Sec. 3.2) | yes | none; only one image at other d and v is shown | — |
| B-05 | The limit is given only as "~1e19" | partly | wording softened (the 10 wt% film is not "below" it); kept | — |
| B-06 | Coherent ripples are shown over about 50 µm (Fig. 5d) | yes | none | — |
| B-08 | The wording is an interpretation of Fig. 4c | yes | none | — |
| B-09 | Comparison with [50] motivates the three factors | yes | none | — |
| B-10 | It is a parenthesis on which nothing depends | no | severity lowered Major → Minor | abstract and Sec. 4 state the condition as ne above 1e19 cm-3 with no appeal to metallic behaviour; removing the remark leaves them as written |
| A-02 | Sec. 3.3 speaks of preserving visible transparency, and Sec. 4 draws nothing from other properties | partly | kept Major: the abstract states preservation of functional properties, the same weight as C-03 | — |
| A-05 | Sheet resistances and Table 2 carry the doping trend | yes | none; the threshold argument uses the Table 1 densities | — |
| C-02 | Fig. S5 compares substrates under identical conditions | yes (C-11: not supplied) | none; it would not separate conductivity from expansion | — |
| C-03 | Thickness is not repeated in Sec. 4 | yes | none: the abstract asserts it with no data | — |
| C-04, C-05 | 800 fs was run at higher fluence, so the comparison is conservative; "at least partly" | partly | none: cracking against fluence at 350 fs is not shown, and no 800 fs electrical value exists | — |
| D-01, D-02 | A software geometry correction is applied (Sec. 2.3); [4] checked the macroscopic method against microprobes (FTO, R∥ 2.2e4 against 5.7e4) | first yes; second no | second added to D-01, methods, ref_4 and synthesis; verdicts kept (no ZnO check, probe geometry of the microprobes not analysed) | — |
| D-03 | The ridge height on sapphire is unknown; a top view gives width only | no | verdict lowered Contradicted → Unsupported; severity stays Major | Sec. 3.3: ridges "apparently flat" on sapphire; the only cross-section (Fig. 7b) is on fused silica, so the paper's data do not exclude thinner ridges, though they give no evidence of them |
| D-04, D-05 | Under the review's own model the true anisotropy is larger | yes | none: the size and penalty are still not measured | — |
| E-01 | The ratio "remains unchanged within experimental error" | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged Contradicted on an assumed sapphire ridge height | Unsupported; reply stated | group_D, synthesis, claims.json | D-03 | yes |
| 2 | B-10 rated Major though nothing rests on it | Minor; moved out of I-1 list to Sec. 4 of the synthesis | group_B, synthesis, claims.json | B-10 | severity |
| 3 | C-003 quotation not verbatim; HSF explanation given as covering all ripples; single crystals not stated | fixed | citations, group_B, ref_50, synthesis | B-07, B-05 | no |
| 4 | In-line probe geometry stated without a source | C-010 added as unverified, stated in the text | citations, group_D, methods, synthesis | D-01, D-02 | no |
| 5 | Microprobe cross-check in [4] not reported | added | group_D, methods, ref_4, synthesis | D-01, D-02 | no |
| 6 | "Six-fold change in n shows no change in threshold" although no thresholds are reported | reworded, with the authors' best reply | group_B | B-07 | no |
| 7 | B-05 summary and I-1 said ripples occur below the stated "~" limit | softened; Dufft single-crystal result added | group_B, synthesis | B-05 | no |
| 8 | B-10 mixed substrates for density and spectrum | stated | group_B, synthesis | B-10 | no |
| 9 | ITO carrier density in E-04 not from an opened source | marked as unverified judgement | group_E | E-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the old C-003 quotation or wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ITO composition loss, also reported by [4]: E-03, E-04), C-006 (growth conditions; no verdict), C-007 (consistency with Feng: B-11), C-009 (scattering explanation of Yb enrichment: A-08), C-010 (in-line geometry of the probe, on which the model behind D-01, D-02 and the related reading of D-03 to D-05 depends; none of these is Critical or Contradicted).
