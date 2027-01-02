# Verification log

Done in a fresh context: yes
Web access: yes (some hosts are refused by the network policy; none was worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Corrigendum to the journal article | metadata | could not open | none | entry added (the synthesis cites it); unverified; only its existence is relied on |

Valid: C-001 to C-011 (11 sources). Full text re-opened in Phase 7: C-001, C-002, C-003, C-005, and, newly at full text, C-006 and C-008 (both open at the publisher). Abstracts re-read at OpenAlex: C-004, C-007, C-009, C-010, C-011. C-008 had been cited for statements its abstract does not contain; the full text supports those on fit range, the constant term, slope and intercept. The record check reports first-author or year mismatches for C-011 (the DOI record lists an institution as an author) and C-012 (the reference gives no volume and abbreviates the authors); both identifiers resolve to the works named.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-2: ZFC moment at x=0 | −0.11 μB/f.u. | −0.113 | −6.3 × 100 Oe = −630 emu/mol; /5585 | yes |
| D-03, I-2: cooling field | order −20 Oe | −22 Oe | −630/29, assuming a linear FC response | yes, as an order of magnitude |
| A-05: radii | Ge2+ 0.73, Mn2+ 0.83 Å | same | read from C-005, six-coordinate, high spin | yes |
| A-01: no R-3m line near 27.8° | none between 26.57° and 28.65° | same | Bragg law, a=4.239, c=41.15 Å, λ=1.54060 Å; shoulder seen in Fig. 3 at x=1.05 | yes |
| D-06: finite-field dM/dH maxima | about 2.8 and 3.5 kOe | 2.8–3.0 and 3.5 kOe | Fig. 9 read again | yes |
| C-13, A-02 | 4.91 μB per Mn, about 16% below 5.84 | 4.91; 15.9% | 5.42/√1.22 | yes |
| A-02 | Mn 17.4 against 14.3 at.% | same | 1.22/7, 1/7 | yes |
| §2: moment per Mn | about 1.6 to 3.3 μB | 1.63 to 3.3 | 1.99/1.22; 0.33/0.10 | yes |
| D-10 | 11% | 11.1% | (1.99−1.77)/1.99 | yes |
| C-05 (added in Phase 7) | T* about 11 K for MnSb2Te4 | 11 K | 0.4 × 27 K, from C-002 | approximate |

## 3. Quotations

All 37 claim texts were matched against the paper's text. 31 matched exactly. Six did not (C-07, C-12, C-13, D-05, D-08, D-12) and were checked by hand: each is verbatim, broken in the extraction by a hyphenated line end ("spinflop") or by a column, page or figure-caption break. The source quotations of C-001, C-002 and C-003 were found in the saved full texts; C-004 to C-011 were compared with the text re-read as listed in section 1.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks afterwards. Group C verdict count corrected to match the new verdicts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 Critical | the antisite moments freeze or vanish below T*, leaving ferromagnetic order | partly | answered with evidence (T* and antisite state from C-002); kept | — |
| C-06 Critical | ref. 37 reports an antisite order-disorder transition, and §3.4 says "may involve" | partly | verdict Unsupported → Partially Supported; Critical → Major; High → Medium | §3.4, p. 6; C-002 finds the antisite sublattice of MnSb2Te4 ordered below about 11 K, so freezing on cooling stands as a possible origin for the parent compound |
| C-11 Critical | cusps and field-induced steps show antiferromagnetic interaction appearing with Ge | partly (D-08 accepted competing interactions) | verdict Unsupported → Partially Supported; Critical → Major; High → Medium | §3.4, p. 5 with Fig. 6, and p. 8 with Fig. 9: a narrower statement (antiferromagnetic-like signatures at x=0.32 and 0.55) stands; "progressively" and "intralayer" do not |
| D-03 Critical | x=0.32 and 0.55, measured the same way, give positive ZFC, so the magnet is not at fault | no | answered with evidence (those samples have little hysteresis); kept; confidence High → Medium, as the mechanism comes from an abstract | — |
| A-01 Major | peaks are indexed and c varies smoothly | yes | none | — |
| A-02 Major | Table 1 prints the measured formulas, and only x=0 departs much | no | severity Major → Minor | Table 1 and §3.1, p. 3: the departure is disclosed; the trend conclusions use measured x and stand with a caveat on x=0 |
| A-06 Major | Mn falls as Ge rises and c grows | yes | none | — |
| C-01 Major | "paramagnetism" means a wider paramagnetic range | yes (strongest reading) | none; attribution to C-008 reworded | — |
| C-02 Major | split below 5 K and TC of 6.9 K at x=0.75 | yes | none | — |
| C-08 Major | Fig. 7 shows the dome | yes | none | — |
| D-04 Major | the negative ZFC signal is itself the bias | yes (D-03; no loop shift) | none | — |
| D-05 Major | the zero-field step is one transition and the 3 kOe step the other | yes | none | — |
| D-06 Major | the fields may be onsets; the conclusions do not use them | partly | severity Major → Minor | Abstract and §4, pp. 8–9, quote no field values and stand after the numbers are corrected; only the side inference in §3.4 (D-07, already Minor) falls |
| D-08 Major | a field-induced step implies competing interactions | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 rated without crediting the cited NMR result | re-judged; I-1 rewritten | group_C, synthesis, ref_37, claims.json | C-06 | yes |
| 2 | C-11 had a narrower supported form | re-judged; I-3 moved to Major and rewritten; summary reworded | group_C, synthesis, claims.json | C-11 | yes |
| 3 | A-02 and D-06 severity above the rubric's test | Minor; the x=0 composition issue moved to the minor list | group_A, group_D, synthesis, claims.json | A-02, D-06 | no |
| 4 | D-03 confidence High on an abstract-based mechanism; obvious control not answered | Medium; reply added | group_D, synthesis, claims.json | D-03 | no |
| 5 | C-01 attributed to C-008 a sentence it does not contain; A-01 overstated C-006 | reworded to what the full texts say | group_A, group_C, citations.json | C-01, A-01 | no |
| 6 | C-006, C-008 read as abstracts; C-004 without author; C-007 quotation did not include the point cited | upgraded to full text; completed | citations.json, synthesis | — | no |
| 7 | Corrigendum cited without a citations entry | C-012 added, unverified | citations.json, synthesis | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012, the corrigendum, whose text was not obtained; the review states only that it exists and that any finding may already be corrected there. Also open: supplementary Figs. S1–S10 and Tables S1–S2 were not available; C-004, C-007, C-009, C-010 and C-011 are at abstract level.
