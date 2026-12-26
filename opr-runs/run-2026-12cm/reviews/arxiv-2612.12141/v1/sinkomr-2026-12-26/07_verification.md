# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records looked up with `verify_citations.py`: 11 of 11 match (titles of C-002 and C-003 compared by hand).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | McCusker et al., J. Appl. Cryst. 1999 | abstract | error | unsupported | patched: expectation on phase fractions, overlap and amorphous content labelled as the review's judgement |
| C-011 | Freysoldt et al., Rev. Mod. Phys. 2014 | abstract | error | unsupported | patched: statement narrowed to what the abstract says; the dilute-limit judgement labelled as the review's |

Valid: C-001, C-002, C-003, C-004 (preprints or accepted versions, texts searched for the values used), C-005, C-006 (now read in full as the OSTI accepted manuscript), C-007, C-008, C-009 (9 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | φΣμ peak 2.2–4.3 × 10^-3 | same | read from Fig. 5c at 300 dpi | yes |
| I-1 | ratio 250–1800 | 233–1818 | 1/0.0043; 4/0.0022 | lower end no; corrected to 230–1800 |
| D-04 | excitation 2.33 eV | 2.33 | 1239.84/532 | yes |
| I-1 | L = 21 and 120 nm | 21, 119 nm | sqrt(4e-3 × 0.0257 × τ) | yes |
| I-1 | τ2 about 3 windows | 3.1 | 1380/440 ns | yes |
| B-01, I-4 | crossing 0.13 eV; 0.23 per site | 0.13; 0.23 | Fig. 3d,e; exp(−0.13/0.0882) | yes |
| B-01 | levels 0.24 and 0.29 eV from edges | same | Table S4; 1.86 − 1.567 | yes |
| B-07 | 2.06/2.05 eV at α = 21 % | same | Fig. S10b | yes |
| E-03 | 1.50 and 1.80 eV | same | Fig. 6d legend | yes |
| A-06 | medians 1.50 and 1.66 eV; 6 of 13 | 1.50, about 1.66; 6 of 13 | C-004 Table S2; Table S3 | yes |
| A-01 | 32 negative, 13 within 35 meV; 32 of 46 above 1.5 eV | 32 + 1 zero, 13; 32 as plotted | Tables S1, S3 (31 if NaZnGaP2's indirect 1.50 is taken) | yes |
| A-05 | median 26, 17 above 25 meV/atom | same | Table S1 | yes |
| D-09 | 72 % mass gain for full oxidation | 72.2 % | 128/177.3 | yes |

Fig. 5e readings (about 104, 111, 123 %) agree with the figure.

## 3. Quotations

`build_claims.py`: 34 claim texts exact, 3 matched as words only (A-01, A-02, F-01; spacing of AMM′P2 and line breaks), 1 not found (A-04; hyphenation at a line break in "octet-rule-satisfying"). All four checked by hand and are verbatim. The SI Note 2 quotation and the source quotations used for Major findings were checked against the texts.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was updated to match. Changes are listed below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | Many alkali compounds exceed 1.5 eV; the cited ternary map has a lower median | partly | answered with evidence; severity kept | — (no passage compares matched compositions) |
| B-01 | Cation–anion antisites are costly; p. 10 flags disorder | yes | answered in block; kept (abstract and conclusion drop the caveat) | — |
| D-03 | Hedged "initial results"; ternary stability was also shown by PXRD | no | answered with evidence (KZnAlP2 case; TG onset 300 against 425 °C); confidence High to Medium | — |
| D-04 | Hedged; ternary lifetimes are also TRMC decays; a CaZn2P2 film has a similar yield-mobility | partly | answered with evidence; confidence High to Medium | — (conclusion states long lifetimes unhedged) |
| D-05 | The sentence itself says the two processes are not yet understood | no | severity lowered, Major to Minor | Sec. 2 p. 15, "While more careful characterization will be necessary…"; the conclusion does not repeat the cross-material comparison, so every conclusion it states is judged under D-04 |
| D-06 | "Preliminary", "likely" | no | answered; kept (conclusion extends lifetimes to numerous candidates) | — |
| D-10 | It reports what PXRD showed | yes | kept; confidence High to Medium | — |
| F-01 | "Promising" rests on the gaps, computed across the family and measured for four | no | verdict raised to Supported (was Partially Supported, Major) | Figs. 2e, 5b, 6d and Sec. 2 p. 7 on promising bandgaps; lifetime and stability overreach stays under D-03, D-04, F-02 |
| F-02 | Conclusion summarises a screening and first tests | yes | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 judged on lifetime and stability, which its wording does not assert | Supported, no severity; headline assessment now "established" | group_F, 06, claims | F-01 | yes |
| 2 | D-05 rated Major although the paper states the caveat | Minor; moved to minor points | group_D, 06, claims | D-05 | severity |
| 3 | D-05 said all comparisons were across methods; ternary ones are TRMC with TRMC | corrected | group_D, 06 | D-05 | no |
| 4 | Synthesis said the abstract states a long lifetime without hedge; it says "initial results" | corrected | 06 | D-04 | no |
| 5 | Ratio 250–1800 and a garbled "about 1000 times" summary; estimation method not noted | 230–1800, approximate | group_D, 06, ref_6 | D-04 | no |
| 6 | Ternary stability test not described (it was PXRD and TG) | added | group_D, 06 | D-03 | confidence |
| 7 | Plain-language text said all four gaps suit a tandem top cell | corrected | 06 | — | no |
| 8 | I-3 and F-02 omitted that SI reports two analogs stable for two weeks | added | 06, group_F | F-02 | no |
| 9 | A-06 did not note that C-004 gaps are HSE+SOC | added | group_A | A-06 | no |
| 10 | C-010, C-011 attributions went beyond their abstracts; C-006 only abstract | narrowed; C-006 read in full | group_B, 05, 06, citations | B-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. Published versions of C-001 to C-004 and C-006 were not opened. Recalled values (AlP) and judgements on Tauc-fit and stability-test practice carry no citation and are labelled as such.
