# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts were read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-012 (12 sources).

- Records: 11 matched on the first lookup. C-006 was flagged for a missing year; "(2020)" was added to the reference and all 12 then matched. Titles the tool could not compare because of markup agree by eye.
- Quotations: 10 found mechanically in the downloaded texts; C-001 and C-003 are broken by two-column layout and were confirmed by hand.
- Sources under Critical or Major findings or a Contradicted verdict (C-001, C-004, C-005, C-006, C-007, C-008) were reopened at the passages relied on.
- The paper's refs. 18, 39, 43, 44, 45 to 48 and 61 are named in the scrutiny blocks but no statement of the review rests on their content, so they have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, film peaks | (6.268, 8.741), (6.279, 8.783) | (6.268, 8.741), (6.278, 8.781) | pixel positions on a 600 dpi render against the axis ticks | yes |
| A-04, mean and coherent position | (6.2735, 8.762) vs (6.273, 8.760) | same | √6/0.3905 = 6.273; 2/0.2283 = 8.760 | yes |
| A-04, bulk position | (6.233, 8.814) | same | √6/0.393; 6/(√3 × 0.393) | yes |
| E-02, Eq. (4) at ρ' = 1 | +0.36, +0.29 | +0.356, +0.294 | −5.44/(0.449+0.83)+4.61; −19.44/(1.613+1.64)+6.27. Zero crossings at 0.94 and 0.95 | yes |
| E-03, E-04, ratios | 2.63, 1.92; 0.92, 0.95 | same | (5.44/0.449)/4.61; (19.44/1.613)/6.27 | yes |
| E-03, ratios with a skew term | 4.2, 4.1 | 4.7, 4.4 | independent digitisation of Figs. 8(b),(c) by marker colour and least-squares fit; rms 0.043→0.031 and 0.066→0.047 | in direction, not to the digit; wording now "4 to 5" |
| Topic 4, 10 and 20 nm fitted alone | 6.4, 3.7 | 2.0, 7.1 | as above | no; individual values removed |
| C-04 gaps | 39%, 31% | same | 1 − 0.84/1.38; 1 − 0.81/1.18 | yes |
| C-05 | 1.3 σ; 2 to 2.5 σ | same | 0.011/0.0085; 0.006/0.0028, 0.007/0.0028 | yes |
| C-01 | 1.14, 1.28 μB | same | 178/156, 200/156 | yes |
| A-05 | 0.454 nm | same | 2 × 0.227 | yes |

## 3. Quotations

All 32 claim texts were compared with the paper's text: 26 exact, 1 as words only (C-03, numbers checked by hand), 5 not matched (B-03, E-01, E-02, E-03, E-04). The five were checked by hand against pp. 2 and 11 to 12; they differ only by line-break hyphens and symbol extraction.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the script reports no problems. The synthesis table was updated for A-04, C-04, E-03 and E-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Both peaks leave the substrate qx, so the film no longer follows the substrate; tilted domains are a form of relaxation (p. 6, ref. 39). | partly | answered with evidence; confidence lowered to Medium. Severity stays Critical: the average strain, which the comparison needs, is not relieved | — |
| E-05 | The 60 nm film differs structurally, and that difference comes from epitaxy. | no | answered (thickness, not strain, was varied). Verdict changed from Contradicted to Unsupported: a missing strain difference leaves the claim unshown, not disproved. Severity stays Critical | p. 12 leaves microscopic origin open but does not withdraw the strain attribution |
| E-02 | The procedure follows ref. 67 and the fit reproduces the data. | yes (ref. 67 divides by M) | none; stays Major | — |
| E-03 | Ref. 67 expects skew scattering to matter only above 10^6 Ω⁻¹cm⁻¹ and omits it; p. 12 says attribution is open. | no for the first point | answered in the block and synthesis; confidence lowered to Medium. Stays Major: M is not divided out and the abstract drops the caveat | — |
| C-04 | The sentence says only "closer to the SQUID values"; the cause is worded "likely"; low spin rests on SQUID. | no | verdict Unsupported → Partially Supported; severity Major → Minor | p. 9 claims only that the totals are closer; p. 7, Fig. 4(b) gives 1.18 and 1.38 μB from SQUID, so the low-spin conclusion stands whatever the XMCD gap |
| C-05 | Hedged "slight but finite"; 10 and 20 nm agree; no abstract or conclusion rests on it. | yes (errors, reference film) | none; stays Major because it is the paper's only spectroscopic statement that strain changes the electronic structure, and it would have to be withdrawn or newly supported | — |
| C-07 | The fully strained 20 nm film is already low spin, the hardest case for the high-spin reports. | yes, in substance | none; stays Major: "and relaxed" has to be removed | — |
| C-08 | Higher-quality films do help settle a disputed point; p. 3 cites the debate, including ref. 22. | yes | none; stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 was called Contradicted and "cannot be a strain effect", beyond what the data show | Unsupported; summary reworded | group_E, synthesis, claims.json | E-05 | yes |
| 2 | C-04 was judged as if it claimed the oxygen share closes the gap | Partially Supported, Minor; moved to minor points | group_C, synthesis, claims.json | C-04 | yes |
| 3 | A-04 reply not addressed; confidence too high | reply added; Medium | group_A, synthesis | A-04 | no |
| 4 | Agrestini et al.'s remark on M2,3 underestimation did not say it concerns bulk polycrystal data | stated | group_C, ref_22 | C-03 | no |
| 5 | Skew-term ratios given too precisely; the source's reason to omit the term not mentioned | wording widened; reply added | group_E, methods, synthesis | E-02, E-03 | no (E-03 confidence Medium) |
| 6 | E-02 did not say where the fitted curves cross zero | added | group_E | E-02 | no |
| 7 | The Fig. 1(b) substrate offset was not noted | noted; conclusion unchanged | group_A | A-02 | no |
| 8 | Small wording on unopened refs. 18, 43, 44; C-006 year | reworded; year added | group_A, group_E, citations.json | A-06, E-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint or repository versions stand in for published ones as noted in `citations.json`.
