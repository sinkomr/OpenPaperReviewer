# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` on `citations.json` gave 13 matches of 13. The only notice is the author correction on C-001, already recorded. Quotations were matched mechanically against the downloaded arXiv copies; C-005 was read by eye because its italic symbols do not survive extraction. Opened again for the Major finding, the Contradicted verdict and the priority finding: C-001, C-002, C-003, C-007, C-008, C-013.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Wang and Liu, Phys. Rev. Lett. 128, 176403 (2022), read as arXiv:2109.10325v2 | full_text | error | unsupported | The review cited it for layer-set Chern numbers of twisted rhombohedral stacks. Its models are Bernal-stacked. Removed from B-02, G-02 and G-03; kept, as corrected, for what the paper's reference [17] supports. Quotation replaced, since "by twisting two" supported nothing. |

Valid: C-001 to C-007, C-009 to C-013 (12 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | h/4e², h/5e² | 6.453, 5.163 kΩ | 25.8128/4, /5 | yes |
| C-02 | 95%, 99% | 94.5%, 98.8% | 6.1/6.453; 5.1/5.163 | yes |
| C-02 | ρxx/ρyx ≈ 0.2; factor about 6 | 0.20; 6 | 1/5.1; 6/1 (ED Fig. 8i and Fig. 3f, values checked on the page images) | yes |
| C-02 | other configuration 4.4 against 4.8 kΩ | read 4.4-4.5 | ED Fig. 8e | yes |
| D-09 | 6.4 kΩ at 9 K; 4.5 of 5.16 kΩ at 7 K | 6.42; 4.48 | e^1.86; e^1.5 | yes |
| D-07 | C = 4.7 | 4.67 | 0.34 × 9.975×10¹⁵ / (3 × 2.418×10¹⁴) | yes |
| D-01 | Δν = 0.229 | 0.229 | 3 × 3 × 2.418×10¹⁴ / 9.52×10¹⁵ | yes |
| D-05 | Δν = 0.23 | 0.232 | 4 × 2.5 × 2.418×10¹⁴ / 1.044×10¹⁶ | yes |
| F-02 | 85-95% | 87%, 95% | 4.5/5.16; 4.9/5.16 | yes |
| G-05 | 68% | 68% | 3.5/5.163 | yes |

Figure crops: `figures/fig3f_1plus5.png` shows the top panel of Fig. 3f as its caption says. `figures/ed9cd_gapfit.png` shows ED Fig. 9c,d; "no remanent Hall signal" at 9 K was changed to "almost no", since the two sweeps still differ slightly.

## 3. Quotations

All 43 claim texts were matched against `pdftotext` output: 39 exact, 3 on words only (C-02, F-05, F-07), 1 not found (E-02). All four were compared by hand with the layout text and are verbatim; symbols and a hyphenated line break caused the misses. Page numbers of the claim locations were checked by page-wise extraction: 35 claims pointed one page early and were corrected in the registry, the blocks, `claims.json`, and the matching page references in `00_extraction.md` and the deep-dives.

## 4. Consistency

Before correction, `build_claims.py` reported no difference between blocks and `claims.json`. After correction `claims.json` was rebuilt from the registry and blocks, and the synthesis table was edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The claim says only that Ryx is quantized and "indicative of" the state; Rxx in Fig. 3f may include geometry (ED Fig. 8i gives ρxx ≈ 1 kΩ); 99% quantization holds over a ν and D range at 50 mK (Table 1); Sec. II quotes 3.5 kΩ from Fig. S4. | yes, in I-1 and the block: even ρxx/ρyx ≈ 0.2 is not vanishing dissipation, and Table 1 grades Ryx only | none; Partially Supported, Major | — |
| D-09 (was Major) | The (1+5) points lie on a good straight line over several points (ED Fig. 9f), and the caption states the fitted form. | partly; the straight line is now addressed in the block | verdict kept; severity lowered to Minor | Abstract (p. 2) and Sec. IV (pp. 9-10) use no gap value; C = n rests on Figs. 3 and 4. Every conclusion stands if the two values are withdrawn. |
| G-03 (was Major) | The introduction credits theory and recent realizations; Sec. IV goes on to say earlier studies treated single structures, and the note cites the (1+5) report; the new thing is the unified series. | partly | severity lowered to Minor | Introduction, p. 3 ("allowing the Chern number to be selected by appropriate layer combinations [16–18]"); Sec. IV, p. 9, the following sentence [19, 20, 30]; closing note, p. 10. Only the priority wording needs correction; C = n and the design rule stand. |
| G-07 (Contradicted, Minor) | The sentence means the electron-side states pushed away from the moiré interface in the stacks studied here. | yes, in the block | none: the sentence says "independent of layer number" with no such restriction, and the opened source reports C = 2 in a trilayer on hBN | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-008 cited as a model of twisted rhombohedral stacks; it treats Bernal stacks | Attribution removed; C-007 alone carries the point; status corrected; deep-dive verdict on [17] now Supports in part; synthesis section 6 says so | group_B, group_G, ref_17, citations.json, 06_synthesis | B-02, G-02, G-03 | no |
| 2 | D-09 rated Major although no conclusion uses the gaps | Severity Minor; issue moved to section 4 | group_D, 06_synthesis, claims.json | D-09 | no (severity only) |
| 3 | G-03 rated Major although the paper itself credits the precedents | Severity Minor; issue moved to section 4 | group_G, 06_synthesis, claims.json | G-03 | no (severity only) |
| 4 | Page numbers one early | Corrected | 00_extraction, registry, scrutiny files, deep-dives, claims.json | 35 claims | no |
| 5 | "no remanent Hall signal"; ambiguous range in G-06 bullet; G-07 bullet without the carrier side | Reworded | 06_synthesis | D-09, G-06, G-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.

No source the review relies on is unverified. All were read as arXiv copies, by abstract and located passages, not every page; published versions were not opened.
