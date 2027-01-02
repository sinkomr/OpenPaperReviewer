# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 13 records match; C-014 has no identifier. Recorded quotations were matched mechanically against the opened text for C-001, C-002, C-003, C-007 to C-013; C-006 was checked by eye (the sentence is split by line numbers) and C-004 against the PubMed Central page. The passages behind Critical, Major and Contradicted findings (C-010, C-011, C-012) and the C-008 statements were read in the source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhang et al., Nat. Phys. 5, 438 (2009) | metadata | could not open | — | stays unverified; no Critical, Major or Contradicted finding rests on it |
| C-014 | Klimovskikh et al., ACS Nano 19, 36411 (2025) | none | could not open | — | stays unverified; no Critical, Major or Contradicted finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources; C-004 at abstract level). One description of C-012 in the F-01 block was wrong and is corrected (section 6); the citation itself stands.

## 2. Numbers

Fig. 2, 4, 5 and 6 values were re-extracted from the PDF's vector paths with a separate axis calibration from the tick labels; Fig. 3 widths from a rendered crop.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07: Fig. 2a peaks | −0.369, −0.227, −0.155 eV | −0.370, −0.226 to −0.229, −0.155 to −0.158 eV | peak of each EDC | yes, within 3 meV |
| C-07: Fig. 2b points | −0.331, −0.229, −0.158 eV | −0.330, −0.228, −0.158 eV | marker centres; 24% offset 0.370 − 0.330 = 40 meV (stated 38) | yes, within reading error |
| C-07: Fig. 2c, Fig. 4 | Δk 0.147 and 0.163 Å⁻¹ | 0.147 and 0.162 Å⁻¹ | 0.0806 + 0.0817 = 0.1623 | yes |
| D-03: Fig. 5a widths | 0.0154, 0.0062; ratio 2.5 | 0.0157, 0.0063 (means); 2.5 | 0.0157 / 0.0063 | yes |
| D-03: Fig. 4 widths | 0.0134 (negative k), 0.0053 (positive k) | 0.0134, 0.0053 | FWHM of the curves | yes |
| D-03: Fig. 3a, b widths | 0.009 / 0.015 and 0.015 / 0.007 (left / right) | 0.0086 / 0.015 and 0.014 / 0.007 | FWHM of image rows at −0.01 and −0.03 eV | yes |
| F-01: flattening | 50% curve least flat at 2–6 K | dlnρ/dlnT about −0.02 to −0.04 (50%), −0.02 to −0.03 (40%), −0.003 to −0.01 (24%) | log slope of Fig. 6 curves | yes |
| F-01: mean free path | 26 nm, 0.26 µm, 2.6 µm | 26 nm, 0.26 µm, 2.6 µm | t/ρ = 1e-3 cm / 2.4 Ω·cm = 4.17e-4 S = 10.8 e²/h, 5.4 per surface; l = 2 × 5.4 / 0.042 Å⁻¹ = 256 Å; scales with t | yes |
| F-01: ARPES length | about 20 nm | 20 nm | 1 / 0.005 Å⁻¹ = 200 Å | yes |
| F-03: composition | x ≈ 0.39, 0.67, 0.83 | 0.39, 0.67, 0.83 | Table I means: Te/(Se+Te) = 23.2/59.45; ≈40/60; 51.65/62.05 | yes |
| E-05: unit | text Ω·cm, axis mΩ·cm | 4.0 mΩ·cm | Fig. 6a at 1–3 K | yes |
| E-06, E-09 | factors about 160 and 590 | 156, 590 | 628/4.02; 2370/4.02 | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text: 36 exact. A-02, E-04 and E-06 were not matched because of line-end hyphenation or a page break with figure captions between; each was compared by eye and is verbatim and correctly located. None of the three belongs to a Critical or Major finding.

## 4. Consistency

Before corrections, verdicts, severities and confidences agreed between scrutiny blocks and the synthesis table; `claims.json` was built from the blocks with `build_claims.py --write`, and rebuilt after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | ARPES shows no bulk band at E_F at 50% Te, so the low-temperature channel is the surface; the wording is "indicates" and "we interpret" | partly | answered with evidence; Critical kept, since no data separate the channels and no narrower form of surface dominance is established | — |
| F-02 (was Critical) | Only a possibility is claimed, and the ARPES and insulating bulk make these crystals candidates | no | verdict Unsupported → Partially Supported; severity Critical → Major (a narrower form stands) | Fig. 1f (no bulk band at E_F), Fig. 6c (insulating bulk), Sec. IV "appear to be excellent platform": these support candidacy without the dominance claim |
| D-03 (Major) | A legend may be swapped in Fig. 4 or 5a; the factor is roughly right | yes: Fig. 3a and 3b differ in sense too | none; Major kept, since the asymmetry is presented as a new effect needing theory and holds only as spot-dependent | — |
| D-04 (Major) | One scan rules out changes during acquisition | yes: it does not rule out spatial or detector effects | none | — |
| F-03 (was Major) | The formula is a notation slip; the crystals are identified as "50 % Te" throughout and listed in Table I | no | severity Major → Minor: correcting the formula leaves the conclusion about the measured crystals as it stands (their suitability is judged under F-01, F-02). Verdict unchanged | Table I; Sec. IV "for the 50 % Te concentration. These samples appear to be excellent platform" |
| C-05 (was Major) | A lower E_F and smaller Fermi contour mean fewer electrons; the paper does not say valence changes, and the conclusion says "consistent with" | partly | severity Major → Minor: the mechanism is missing, but the observed shift and every abstract conclusion stand. Verdict unchanged | Sec. IV "consistent with decreased electron concentration"; Figs. 1a–c, 2c show the smaller contour |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ren et al. [C-012] described as showing a low-temperature upturn; their crystal saturates below 10 K | wording corrected; the saturation noted as further reason a plateau does not decide | group_F.md, 06_synthesis.md | F-01 | no |
| 2 | F-01 did not answer the ARPES-based reply | answer added | group_F.md, 06_synthesis.md | F-01 | no |
| 3 | F-02 rated as not standing in any form | see defence pass; main-problem I-3 and headline table rewritten | group_F.md, 06_synthesis.md | F-02 | yes: Partially Supported, Major |
| 4 | F-03 and C-05 rated above the rubric's test | severity Minor; moved from main problems to minor points | group_F.md, group_C.md, 06_synthesis.md | F-03, C-05 | no |
| 5 | Jiang et al. [C-008] cited for ~100 meV drifts without its condition and its report of otherwise no significant aging | both added | group_C.md, 05_methods.md, 06_synthesis.md | C-10 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the "upturn" description of C-012.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (reference [5], a prediction cited in A-02); C-014 (reference [17], cited in A-07). No Critical, Major or Contradicted finding rests on either.
