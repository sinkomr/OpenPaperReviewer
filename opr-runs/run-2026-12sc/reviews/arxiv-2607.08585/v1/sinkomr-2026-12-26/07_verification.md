# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Golod, Rydh and Krasnov, PRL 104, 227003 | full_text (arXiv v2) | error | misattributed | arXiv title given with the PRL reference; published title put in place. The argument is unaffected |

Valid: C-001 to C-005 and C-007 (6 sources).

C-008 to C-015 (Refs. [37–40], [56], [57], [65], [66] of the paper) were added to the table as unverified; they were named in Phase 3 and not opened.

How checked:

- Records: `verify_citations.py` on C-001 to C-007 gave six matches and, for C-007, "not found". C-007 is a lookup of a DOI that does not resolve, so "not found" is the finding and not a citation error. The Handle System was queried again: responseCode 100 for the data DOI, 1 for two control DOIs (one 10.3929).
- C-006: the script passed the title on partial word overlap; a comparison by eye found the difference.
- C-001 (PubMed Central), C-002, C-004: the recorded statements used for D-07, D-08, D-03, D-04, C-08 and the Major findings were found in the downloaded texts.
- C-003: the recorded quotation described the geometry, not the result; replaced by one that supports the Bessel-function form.

## 2. Numbers

Rates and actions were extracted again from the vector graphics of page 10 with a new script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-2: U, fixed ν0 | 2.61–2.65 K | 2.61, 2.64, 2.63, 2.64 K | T ln(2×10^11/Γv slow), 100–115 mK | yes |
| D-01: free fits | 2.7 K/5×10^11 (105–115); 2.0 K/4×10^8 (95–115) | 2.74/5.2×10^11; 1.96/4.3×10^8 | least squares of ln Γ on 1/T | yes; the 100–115 mK fit (2.50 K, 6×10^10) was missing and is added |
| D-01: entry rate | U 1.4 K, ν0 ~10^6 Hz | 1.43 K, 3×10^6 Hz | same, Γnv fast, 105–115 | yes |
| D-02: distant-state U | 1.97–2.04 K | 1.97–2.04 K | T ln(7.2×10^11/Γv fast), 80–95 mK | yes |
| D-03: Γv(fast) | 2.7, 4.9, 5.6, 7.1, 14, 27 Hz | same | marker heights | yes |
| D-03: rise 70 to 80 mK | 2.6 | 3.0 | 13.9/4.6 | no; block rewritten |
| D-04: Γv(fast) "curves gradually from 40 to 90 mK" | — | 4.9, 4.6, 4.8, 5.6, 4.6 Hz at 40, 45, 50, 65, 70 mK: flat, then steep | marker heights | no; statement removed |
| D-06: implied ν0 | 1.00×10^11 Hz | 0.99–1.00×10^11 Hz | Γ e^S, three channels | yes |
| D-05: cyan S | 28.6–29.7 | 28.58–29.67 | marker heights | yes |
| C-03: rate ratios | 12 and 60 | 11.8 and 60 | 2.67/0.227; 1.73/e^(-28.9)×10^11 | yes |
| C-08 | factor 1.30; 1.8 K without it | 1.304; 1.83 K | 1 + 334/1098; refit 85–95 mK | yes |
| C-09 | 6900 and 1260 s^-1 | 6912 and 1257 | 2πf | yes |
| A-04 | j0 3.5×10^4; 2ξJ 3.1 µm | 3.46×10^4; 3.04 µm | formula of Sec. II A | yes |
| D-07, D-09 | 0.83 K; 2.7 K; 3.3–3.5 ξ | 0.83; 2.69; 3.26–3.46 | ρs = U/π; ε0 d; 1.5 qb | yes |

## 3. Quotations

`build_claims.py` with the paper text: 23 claim texts exact, 6 matched as words only (A-03, B-05, C-04, D-03, D-06, D-07), 3 not found (A-02, D-02, E-02). The nine were compared by hand; they differ only in symbols, superscripts, an ellipsis or a page break. C-03 was verbatim but cut off the abstract's "are interpreted in terms of"; it now quotes the whole sentence.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | The abstract offers an interpretation, not a result; the voltage sign fits Fig. 4(b); quasi-stationary vortices are seen with strong leads; junction metastability is argued against | partly; the hedge had been cut from the quotation | quotation and alternatives corrected; kept Major | — (the hedge does not reach Sec. VI, "The latter control the former", and the distant-state barrier of Sec. V rests on the identification) |
| D-01 (Major) | Over the stated range a free fit agrees with the quoted U and ν0; entry is excepted in Sec. V; a lower barrier crosses over at lower T | partly | answered with evidence; kept Major | — (the abstract states activation without the Sec. V limit; four points and no plot) |
| D-03 (was Major) | "About constant below ≈ 80 mK": the change to 75 mK is at most about threefold, as for the other channels, and the steep rise is above 80 mK | no | verdict raised to Supported; severity Major to none | Sec. IV B, p. 8 ("rapidly increasing in the interval 80 mK < T < 100 mK"); Sec. V, p. 9 ("the slight decrease upon increasing T …"); Fig. 6(b), (d). Saturation survives because the variation below 75–80 mK is small against the rise above |
| D-04 (was Major) | The claim says only "suggestive"; rates saturate while Ic still changes; S has the expected size; both exit channels bend sharply | partly: the block already accepted the suggestion | verdict raised to Supported; severity Major to none | Abstract ("is suggestive of"); Fig. 2; Sec. V with Fig. 6(d). The untested noise alternative limits the claim to a suggestion, which is what it says |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 judged on the 80 mK endpoint as if it lay below the range; one ratio wrong | Supported, with the residual rise kept as a caveat; summary and I-3 removed | group_D, 05_methods, 06_synthesis | D-03 | Partially Supported (Major) to Supported |
| 2 | D-04 asked more than a claim worded "suggestive" asserts; shape of Γv(fast) misdescribed | Supported; noise alternative and unhedged introduction kept as notes | group_D, 06_synthesis | D-04 | Partially Supported (Major) to Supported |
| 3 | D-01 omitted the free fit over the stated range | Added | group_D, 06_synthesis | D-01 | no |
| 4 | C-03 quoted without its hedge; junction rearrangement listed as untested | Quotation, alternatives and I-1 corrected | 02_registry, group_C, 06_synthesis | C-03 | no |
| 5 | C-006 title | Published title | citations.json, ref_48, 06_synthesis | A-01 | no |
| 6 | C-003 quotation; Basis lines missing for A-02, A-03, E-02 | Replaced; added | citations.json, ref_49, group_A, group_E | A-02, A-03, E-02 | no |
| 7 | Departure from cubic-parabola S(T), reported in Ref. [47], noted under D-04 only as part of a Major finding | Kept under D-09 and in the minor points | group_D, 06_synthesis | D-09 | no |

Final sweep: the old title of C-006 is used nowhere as its published title; no other source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 to C-011 (that earlier relaxation saturation was read as creep, D-04 block), C-012 (the method the paper cites for the alternative in B-04), C-013 (that the digitisation follows Ref. [57], C-07), C-014 and C-015 (the values the paper says it agrees with, D-08). No verdict or severity rests on them. The supplement of Ref. [46] was not opened (A-03).
