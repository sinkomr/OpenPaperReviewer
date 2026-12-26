# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Buga et al. 2024 (Ref. [37]) | metadata | could not open | — | keep as unverified; no finding rests on it |
| C-017 | Landau and Rinderer 1995 (Ref. [21]) | metadata | could not open | — | keep as unverified; D-05 and D-06 say what the paper reports |
| C-018 | Farrer 1969 (Ref. [28]) | metadata | could not open | — | keep as unverified; no finding rests on it |

Valid: C-001 to C-013, C-019, C-020, C-021 (16 sources). Record lookup: 19 of 19 records match (C-009 and C-011 titles contain markup and were compared by hand).

Reopened in this phase: C-001, C-005, C-012 and C-013 against the downloaded texts; abstracts of C-003, C-008, C-010, C-011 and C-021; C-011 also as arXiv:cond-mat/0502341v2, raising its access to full text. For the others the recorded quotation was checked against the statement attached to it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07 | Rg ≈ 99 µm | 99.5 µm | 2.5 / (4πe-7 × 2e10) | yes |
| E-08 | about 6e6 A/m2 with 99 µm | 5.8e6 | 5.84e9 × 99 nm / 99 µm | yes |
| E-09 | ratio 3.4 | 3.42 | 2e10 / 5.84e9 | yes |
| A-05 | shift 0.54 cm−1, 0.22 GPa | 0.543, 0.217 | 1332.785 − 1332.243; /2.5 | yes |
| D-05 | below 3e21 m−3 | 2.6e21 | 1.6 W/m2 / 3.1e-19 J × 500 × 1 µs / 1 µm | yes |
| B-07 | fall of up to 28% | 28% | (9.5 − 6.8)/9.5 | yes |
| A-03 | 415 and 24 ppm | 415, 24 | (FWHM − 2.14)/1.23e-3 | yes |
| E-06 | 5.6 nm | 5.57 nm | sqrt(2.07e-15 / (2π × 10.6)) | yes |
| B-06 | MSC ratios 4.9, 8.5, 4.1 | same | 6.1/1.25, 5.97/0.70, 1.81/0.44 | yes |

Figure values re-read: Fig. 2(a,b), Fig. 4(a) inset, Fig. 5(b), Fig. 8(c,d), Fig. 9. All agree within reading error, except that Fig. 5(b) has three branch minima at positive field, not two, and its branches merge near 11–12 T.

## 3. Quotations

All 54 claim texts were matched mechanically against a plain-text extraction: 52 exact, 2 (F-07, F-09) as words only, none missing. Both were compared by hand and differ only in symbols and line breaks.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after all corrections; the synthesis table was updated to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | Loop closes near 11 T whatever the offset; Hc2(T) extrapolates to the anomaly temperature | no | answered with evidence; reasoning corrected; confidence High to Medium | — |
| F-01 | Only "can be responsible" (p. 15); theory gap conceded (p. 14) | partly | answered; Critical kept, since no narrower attribution is established | — |
| F-08 | Paper is hedged elsewhere and builds on many crystals | partly | answered with evidence | — |
| A-01 | The subtractions are declared where they are made | no | severity lowered to Minor | p. 3 definition of χ and Fig. 5(b) caption; no conclusion rests on the blanket sentence |
| B-02 | Model reproduced earlier data (Ref. [22]) | yes, B-02 and B-05 | none | — |
| B-05 | Fits follow the outline and high field | yes | none | — |
| B-07 | "Largely unaffected" relative to a fall of 4 to 8.5 times in MSC | partly | verdict Contradicted to Partially Supported; Major to Minor | Fig. 8(c,d) and p. 10 ratios; the conclusion that the hysteretic term is most affected stands |
| B-08 | Runs warm to 125 K between temperatures | yes | none | — |
| C-02 | Text says "almost" disappears | yes | none | — |
| C-09, C-10 | Creep interpretation follows Ref. [22] | yes | none | — |
| D-04 | 1.47 eV acts alike, so the 1.7 eV transition is not the cause | only in passing | verdict Unsupported to Partially Supported; Major to Minor | p. 9 and Fig. 8: similar effect at all three energies |
| D-05 | Weak light alters creep in cuprates (p. 13) | partly | answered in D-05 | — |
| E-03 | Arrow marks the Bean penetration minimum | yes | branch count corrected | — |
| E-05 | Tc agrees with where hysteresis ends | yes | none | — |
| E-07, E-08 | "nm" is a slip for "µm"; details in the SI | no | answered with evidence | — |
| E-10 | 6–7 T is still comparable to 10.6 T; Refs. [24, 25] also cited | no | severity lowered to Minor (verdict kept) | p. 11 comparison with Refs. [24, 25]; the order-of-magnitude comparison stands |
| F-02, F-03 | Offered as support and as "more likely", not proof | yes | none | — |
| F-05 | p. 14 states the concentration gap and the pressure range | yes | none; the Conclusions do not carry the caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 inferred a missing diamagnetic slope from an assumed larger sample volume; the paper gives only surface-area constraints | Inference removed; Figs. 2–3 left as undetermined | group_A, synthesis, 05_methods | A-01 | severity only |
| 2 | B-07 verdict did not allow for the comparative reading | Partially Supported, Minor | group_B, synthesis | B-07 | yes |
| 3 | D-04 did not credit the three-energy argument | Partially Supported, Minor | group_D, synthesis | D-04 | yes |
| 4 | E-04 said the loop closes only at the 14 T turning point | Branches merge near 11–12 T; argument rewritten | group_E, synthesis | E-04 | no (confidence) |
| 5 | E-03 counted two branch minima | Three | group_E | E-03 | no |
| 6 | E-10 rated Major though the comparison survives | Minor | group_E, synthesis | E-10 | severity only |
| 7 | Likely replies not addressed | Added to E-07, E-08, E-10, F-01, F-08, D-05 | scrutiny, synthesis | as listed | no |
| 8 | C-011 open copy not used | Read and recorded | citations | F-07 | no |
| 9 | Synthesis lacked Appendices B and C | Added | synthesis | — | no |
| 10 | Reference notes described findings by old ratings | Wording updated | ref_40, ref_47 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (the input Jc of Ref. [37], used in E-07; the unit error does not depend on it), C-017 (what Ref. [21] reports, in D-05 and D-06), C-018 (the 1.7 eV level of Ref. [28], in D-04). No Critical finding or Contradicted verdict rests on them.
