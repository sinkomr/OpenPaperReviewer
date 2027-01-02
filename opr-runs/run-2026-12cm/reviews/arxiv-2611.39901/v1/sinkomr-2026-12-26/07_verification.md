# Verification log

Done in a fresh context: yes
Web access: yes (records and abstracts through OpenAlex; full texts from the copies saved in Phase 4)

The folder already held some verification text from a checker that was stopped early (a second Raman re-fit in C-07, the author reply in D-01, the effect line in B-11). It was not relied on: the numbers and passages were checked again.

## 1. Sources

No source was found to be in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | De Silva et al. 2018, ref. [3] | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-009 | Bichara et al. 2011, ref. [19] | none | could not open | none | kept as unverified; B-06 rests on the paper |
| C-010 | Brusko et al. 2024, ref. [13] | metadata | could not open | none | kept as unverified |
| C-011 | Guerrero-Contreras 2015, ref. [20] | metadata | could not open | none | kept as unverified |
| C-013 | Corrigendum listed as ref. [9] | metadata | could not open | none | kept; synthesis says it rests on the record only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-012, C-014, C-015 (10 sources). The record lookup matched 14 of 15; C-009 has no identifier. C-001, C-002 and C-007 passages were re-read in the saved arXiv versions. C-007 says nothing on vacancy clusters, as C-04 states. C-014 was raised from metadata to abstract.

## 2. Numbers

Fig. 3 was re-fitted from the embedded image (Lorentzians fitted to the drawn blue and red curves, free baseline; axis 1000 to 1800 cm-1).

| Sample | D height (px) | D width (cm-1) | G height (px) | G width (cm-1) | Height ratio, fit | Area ratio, fit | Area ratio, printed ID/IG x width ratio |
|---|---|---|---|---|---|---|---|
| GO | 75.8 | 140.0 | 82.2 | 63.4 | 0.92 | 2.04 | 2.03 |
| GO-AA 1 | 98.8 | 75.6 | 80.0 | 51.2 | 1.24 | 1.83 | 1.91 |
| GO-AA 2 | 97.2 | 79.4 | 72.3 | 51.3 | 1.34 | 2.08 | 2.17 |
| GO-AA 3 | 86.7 | 88.2 | 66.5 | 53.1 | 1.30 | 2.16 | 2.19 |
| GO-AA 4 | 102.1 | 73.6 | 74.5 | 48.8 | 1.37 | 2.07 | 2.07 |
| GO-AA 5 | 93.5 | 74.0 | 67.2 | 53.9 | 1.39 | 1.91 | 1.96 |

La, LD and nD, from the Table 1 ratios r, with La = 2.4e-10 λ^4 / r, LD^2 = 1.8e-9 λ^4 / r and nD = 1.8e22 r / λ^4:

| Sample | r | La at 532 nm | La at 457 nm | La in Table 2 | LD at 532 nm | LD in Table 2 | nD at 532 nm (1e11) | nD at 457 nm (1e11) | nD in Table 2 (1e11) | nD = 1e14/(π LD^2) (1e11) |
|---|---|---|---|---|---|---|---|---|---|---|
| GO | 0.92 | 20.90 | 11.38 | 11.38 | 12.52 | 12.52 | 2.07 | 3.80 | 3.80 | 2.03 |
| GO-AA 1 | 1.29 | 14.90 | 8.11 | 8.11 | 10.57 | 10.57 | 2.90 | 5.32 | 5.32 | 2.85 |
| GO-AA 2 | 1.40 | 13.73 | 7.48 | 7.48 | 10.15 | 10.15 | 3.15 | 5.78 | 5.78 | 3.09 |
| GO-AA 3 | 1.32 | 14.56 | 7.93 | 7.93 | 10.45 | 10.45 | 2.97 | 5.45 | 5.45 | 2.91 |
| GO-AA 4 | 1.37 | 14.03 | 7.64 | 7.64 | 10.26 | 10.26 | 3.08 | 5.65 | 5.65 | 3.02 |
| GO-AA 5 | 1.43 | 13.44 | 7.32 | 7.32 | 10.04 | 10.04 | 3.21 | 5.90 | 5.90 | 3.16 |

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-2 | D 136-141 to 71-88; G 63-66 to 48-56 cm-1 | D 140 to 74-88; G 63 to 49-54 | table above | yes |
| C-07, I-2 | area ratios GO 1.9-2.05, treated 1.7-2.2 | GO 2.04, treated 1.83-2.16 | table above | yes |
| D-02, D-03, I-3 | twelve La and nD entries match 457 nm; factor 1.84 | all twelve match; (532/457)^4 = 1.84 | table above | yes |
| F-01 | acid to GO about 9:1 | 9.1 | 106/11.6 | yes |
| B-13 | GO 65.5 %, GO-AA 1 81.5 % | same | read from Fig. 2d | yes |
| B-04 | C-O maxima AA1 > AA2 > GO > AA5 ≈ AA4 > AA3 | same | read from Fig. 2b | yes |
| B-10 | treated C=O maxima about equal | same; GO-AA 3 slightly lower | read from Fig. 2c | yes |

## 3. Quotations

All 39 claim texts were matched mechanically: 36 exact, 1 as words only (B-04, superscripts), 2 not found (D-04, F-02). Both were checked by hand and are verbatim; the match fails on words hyphenated across lines ("low-defect-/density", "L-/ascorbic"). One quoted phrase in the synthesis, "low-defect regime", was changed to the paper's "low-defect-density regime".

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for B-04 confidence. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | Treated spectra lack the sharp bands of pure acid powder (Fig. 2a), so free acid is gone; Sec. 2.1.A mentions washing | washing yes; spectra no | answered with evidence | — |
| F-02 | ID/IG rises and is the usual disorder measure | yes, C-07 | none | — |
| F-04 | Every treated sample exceeds GO | yes | none | — |
| C-07 | As F-02 | yes: widths and areas | none | — |
| D-02, D-03 | The trend does not depend on wavelength, or the laser was 457 nm | yes: relations invalid; Sec. 2.3 and eq. 4 state 532 nm | none | — |
| A-03, B-14 | Oxygen bands remain | yes: residue | none | — |
| B-03 | GO-AA 3-5 lie below GO at 980 cm-1 | yes | none | — |
| B-04 | GO-AA 1 to 3 fall in order | no | confidence lowered to Medium (no normalisation stated); verdict and severity kept | — |
| B-06 | Sec. 3.1 cites lactone and dioxan bands of the acid | yes: these are bands of the acid itself | none | — |
| B-10 | The C=O band is present at all times | yes: narrower form | none | — |
| C-04 | Worded as "suggesting" | yes: Conclusions state it firmly | none | — |
| C-06 | The dip at 45 min is within scatter | yes: scatter not given | none | — |
| D-01, D-04 | All LD values are at least 10 nm | yes, D-01 | none | — |
| D-05 | Three quantities move together | yes | none | — |
| E-03 | "Smooth" means flat regions in treated samples | yes: Fig. 5a is wrinkled, Sec. 3.3 says treated are less wrinkled | none | — |
| E-04 | Offered as an explanation | yes | none | — |
| E-05 | Some treated samples are porous | yes: GO-AA 4 is compact (Sec. 3.3) | none | — |
| F-03 | Lactone and dioxan bands show chemistry beyond reduction | yes, through F-01 | none | — |

Severities were re-rated on the rubric's tests. One changed: B-11, Major to Minor (made by the stopped checker, checked afterwards and kept). The passage that answers it is Conclusions ¶2, 'Instead of restoring a pristine sp² carbon network', so no conclusion rests on the sentence in Sec. 3.1.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The strongest reply to F-01 was not answered | reply and answer added | group_F, synthesis | F-01 | no |
| 2 | B-04 confidence High although bands are not normalised | Medium | group_B, synthesis, claims.json | B-04 | no |
| 3 | "D narrows by about half" (measured 37 to 47 %) | values given instead | group_C, claims.json | C-07 | no |
| 4 | [5] listed as unread although an abstract is available | read; C-014 confirmed | citations.json, group_A, synthesis | A-04 | no |
| 5 | "repeat FTIR and XPS", but the paper has no XPS | "repeat FTIR, add XPS" | synthesis | F-01 | no |
| 6 | Paraphrase set as a quotation; DOI note for ref. [9] not marked as record only | fixed | synthesis | D-04 | no |
| 7 | B-12 had no Basis line; C-06 was in no issue heading (both reported by the validator) | added | group_B, synthesis, claims.json | B-12, C-06 | no |
| 8 | B-11 severity Major while no conclusion rests on the sentence; change was not yet logged | Minor, logged in section 5; duplicate re-fit sentence removed from C-07 | group_B, group_C, synthesis, claims.json | B-11, C-07 | severity only |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 [3], C-009 [19], C-010 [13], C-011 [20] (the review says only that they were not read); C-013 (that the listed DOI of ref. [9] is a corrigendum, from its record title). No Contradicted verdict or Critical severity rests on any of them.
