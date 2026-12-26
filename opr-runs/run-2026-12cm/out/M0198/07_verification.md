# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Gao et al. 2018 (ref. 13) | metadata | could not open | | E-02 stays Cannot Evaluate |
| C-012 | Avouris et al. 2008 (ref. 3) | metadata | could not open | | nothing rests on it |

Valid: C-001 to C-010 (10 sources). Record lookup: 11 matches, 1 not found (C-007, a DataCite DOI outside the registry the script queries; confirmed through the Zenodo API, and the data file's md5 matches the record). Quotations of C-001, C-002, C-003 and C-006 matched in the arXiv text; those of C-004, C-005, C-008, C-009 and C-010 matched in the OpenAlex abstract.

C-006 (used by the Critical E-07) was opened beyond the abstract. The recorded quotation did not show the "polarized" part of the statement attached to it; it was replaced with a passage of the same source that does, and the access level and note were updated. The source concerns absorption, not emission.

## 2. Numbers

Recomputed with new scripts from the deposited file and from the vector paths of Figs. 1a, 1c, 2a and 2b.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-04 heating rise | 22.6 %; 22.9–28.6 % | 22.59 %; 22.86–28.60 % | Σ(heated)/Σ(room) − 1 per column; per-bin mean relative to no polarizer up to 1.052 ± 0.009 | yes |
| B-04 correction built from heated-minus-reference spectra | stated | raw heated spectra | L(φ)·H(none)/H(φ) − R(none) matches Fig. 2a to 0.008 µV/Hz rms; the excess-ratio form gives 0.97 | **no, corrected** |
| I-1 same recipe on unpumped film | (new) | B = −436 µV/Hz, against +305 pumped | R(φ)·H(none)/H(φ) − R(none), fit A + B cos²φ, summed; figure labelling | added |
| I-1 anisotropy of pumped film | 17 % of excess, 3 % of raw | 16 %; about 3 % | B/A = 0.162; B / Σ H(none) = 305/11984 | 17 → 16 |
| B-05 band sums and fit | 2244…1997; B/A 0.17 (0.44, 0.07) | 2241…1995; 0.16 (0.41, 0.06) | exact recipe instead of digitized curves | minor, updated |
| B-06 bins with B < 0, file labels | 47 of 50; B/A −0.14 | 46 of 50; −0.14 | same | 47 → 46 |
| B-01 excess "about 22 % at all settings" | 22 % | 22.0 % none; 20.4–29.1 % with polarizer | Σ(laser)/Σ(room) − 1 | **no, corrected** |
| C-04 Fig. 2b against Eq. S.14 | 35 % against 47 % (<6 THz); 28 against 41 | 34 against 46; 28 against 41 | S.14 on exact A, B; Fig. 2b vector curves | updated |
| C-04 parts above the total | 1.25, 1.06, 1.13 | 1.25, 1.06, 1.13 (a fourth bin 1.002) | ratio of Fig. 2b curves | yes |
| C-05 pumped/heated excess by band | 0.93, 0.99, 0.98, 0.98; 0.97 overall | same | Σ(L−R)/Σ(H−R) | yes |
| C-06 B below twice its error above 6 THz | most | 11 of 14 bins | least squares per bin | yes |
| C-02 angular ratio | 3:1, fraction 2B/(2A+B) | same | ⟨cos²α cos²(α−φ)⟩ = 1/4 + cos 2φ/8 | yes |
| C-08 Fig. 2c total | 26.9 µW calculated | 26.9 µW | 0.3·π(2 mm)²·π·ΔB·(pumped/heated), integrated | yes |
| C-09 efficiency | 8.3 µW, 1.7×10⁻⁵ | about 8.4 µW by eye (1.4 aW/Hz × 6 THz) | ÷ 0.5 W | yes |
| C-10 | 1.8×10⁻⁴ | 1.8×10⁻⁴ | 26.5 µW / 150 mW | yes |
| C-11 | 0.33 % | 0.33 % | (1/3)(0.015/1.5) | yes |
| D-02 | about 60 K | 59.7 K | 0.15/(8π·10⁻⁴) | yes |
| I-2 photon estimate | 5×10⁻³; 3×10⁶ s⁻¹ | 4.6×10⁻³; 2.7×10⁶ s⁻¹ | reviewer estimate, not a basis | yes |
| B-02 labels | Figs. 1, 2a reversed against the file | confirmed | rms 0.04 (1a), 0.009 (1c), 0.008 (2a) µV/Hz reversed; 6–41 as filed | yes |

## 3. Quotations

All 31 claim texts were matched by script against the paper text: 25 exact, 2 as words only (C-02, C-11: symbols), 4 not found (A-04, B-06, E-05, E-07). B-06, E-05 and E-07 are verbatim and broken by page headers, page breaks or hyphenation. A-04 had dropped the word "at" before the DOI; corrected in the registry and `claims.json` (the two-column layout still defeats the match).

## 4. Consistency

After the repairs, `claims.json` is built from the registry and the blocks. The only change of severity (C-08) was applied to the block and the synthesis table. No other difference was found. The titles of the B-01, B-04, B-05 and C-05 blocks were brought into line with their summaries.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | A slip of labels in the file or Fig. S2; nothing physical changes | yes: the material does not say which is right | none | — |
| B-04 | The raw room-temperature signal holds a background that is not from the film, so only background-subtracted spectra matter | no | answered with evidence: the paper's recipe uses raw spectra and fails on the unpumped film | — |
| B-05 | The ratio of background-subtracted spectra still varies with angle (B/A 0.16 ± 0.05) | no | answered: one scan per state, no drift measure, different heating geometry; verdict and severity kept, confidence stays Medium | — |
| B-06 | With the figures' labels the maximum is parallel to the pump, as photoselection predicts | yes | none | — |
| C-02 | The β weighting stands for orientational disorder | yes | none | — |
| C-03 | Thermal emission of a random film is unpolarized, so within the model only the interband term is polarized | yes: the model omits other polarized channels | none | — |
| C-04 | Fig. 2b may use a smoothed or different estimator | yes; a part larger than the whole remains | none | — |
| C-05 | A 30 % share could hide in a thermal spectrum of non-uniform temperature | partly; rests also on B-05 and C-02 | wording: size was matched by choice of temperature | — |
| C-06 | The body says "about 6 THz" | yes: the narrower range still depends on C-05 | none | — |
| C-08 | Sec. 3 says Fig. 2c is calibrated with the heated film, Planck's law and 30 % absorptivity | partly | severity lowered, Major → Minor | Sec. 3, Eqs. 2–3 and following text, p. 3. The method is stated; the missing g and A(ν) need a clarification. The effect on η is C-09 and on the split C-04/C-05, each rated separately |
| C-09 | The paper calls it a rough estimate counting only collimated radiation | yes: the stated route (integrate Fig. 2c) gives 17 times more | none | — |
| E-05 | Ref. 11 predicts strong band-edge transitions, and the Conclusions claim no efficiency agreement | partly; no passage supplies a predicted efficiency | none | — |
| E-06 | "Consistent with" is a weak claim | yes: no comparison is made | none | — |
| E-07 | A polarization contrast selects pump-aligned emitters | yes: that does not select the mechanism | none | — |
| E-08 | Forward-looking statement | yes: it rests on C-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 said the correction is built from heated-minus-reference spectra; Appendix C said Fig. 2a could be reproduced only to 1 µV/Hz | Recipe of S.2 on raw spectra reproduces Fig. 2a exactly; finding rebuilt on the unpumped-film null test; best reply added | group_B.md, group_A.md, 05_methods.md, 06_synthesis.md | B-04, B-05, A-04 | no |
| 2 | B-01 summary: "about 22 % at all settings" | 22 % without polarizer, 20–29 % with it | group_B.md | B-01 | no |
| 3 | 47 of 50; 35/47 %; 17 %; digitized band sums | 46; 34/46; 16 %; exact values | group_B.md, group_C.md, 06_synthesis.md | B-05, B-06, C-04 | no |
| 4 | Amplitude agreement with the 80 °C film presented as evidence | Noted that the temperature was chosen to match it | group_C.md, 06_synthesis.md | B-03, C-05 | no |
| 5 | C-08 rated Major | Minor; I-4 now headed by C-09 | group_C.md, 05_methods.md, 06_synthesis.md | C-08 | severity only |
| 6 | C-006 quotation did not show the polarization statement | Quotation, access and note updated | citations.json, 06_synthesis.md | C-03, E-07 | no |
| 7 | A-04 claim text dropped a word | Restored | 02_claims_registry.md, claims.json | A-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 13; E-02, Cannot Evaluate) and C-012 (ref. 3; reference check only, C-01 rests on C-001 and standard reasoning).
