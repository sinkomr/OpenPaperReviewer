# Verification log

Done in a fresh context: yes
Web access: yes (some publisher, repository and society hosts refused by network settings)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | [18] Marshall et al. 1969 | metadata | could not open | - | B-03 recomputation marked as using a recalled susceptibility |
| C-011 | [49] Meade et al. 1992 | abstract | could not open | - | unverified; A-04 rests on the paper's Fig. 7 |
| C-012 | [50] Kohara and Suzuya 2005 | abstract | could not open | - | unverified; A-04 rests on the paper's Fig. 7 |
| C-013 to C-017 | [2], [15], [17], [25], [36] | metadata | record only | - | unverified; cited only for record remarks |
| C-029 | ASA statement on p-values | none | could not open | - | unverified checklist benchmark; no verdict rests on it |

Valid: C-001 to C-008, C-010, C-018 to C-028 (20 sources). C-001 was opened in full (arXiv v1); the others as abstracts. For C-004, C-006 and C-007 the confirmation covers only what the review says the abstract contains, not the paper's use of the source.

`verify_citations.py`: 27 records match, C-029 has no identifier, C-017 mismatches on first author (registry typo). Notices: addendum (C-018), correction (C-023), erratum (C-026); none opened. The paper's references listed by number in Phase 1 only as record checks, with no statement attached, have no entry.

Ref. [1] statements rechecked in the source: hydrogen upper limit, constant initial asymmetry, biexponential with factor of about 10, low-temperature rise to about 50 K, fraction curve (Fig. 12a), hole burning (Appendix D), 10 ms and second timescales, paramagnetic background, further fused-quartz sample, c-axis channels.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | λf/λs about 30–90 | 33, 94, 70, 54 | 2.3/0.070; 3.75/0.040; 3.5/0.050; 1.4/0.026 | yes |
| D-02, I-1 | λs 0.04 near 220 K to 0.07 at 300 K | same | read from Fig. 4a | yes |
| B-02 | 11 %, 25 %, 13 % | 10.9, 25.2, 12.9 % | 22.4/20.2; 25.3/20.2; 25.3/22.4 | yes |
| B-03 | N = 0.79; −14 to −15 ppm | 0.789; −14.5 to −15.4 ppm | Aharoni prism; (N − 1/3)χ = 5.5–6.4 ppm for χ = 1.2–1.4×10⁻⁵ (recalled), added to −9 | yes, within −13(3) |
| A-03 | about 0.5 ppb | 0.52 ppb | 1.21×10⁷ / (3.5×10⁻⁷ cm³ × 6.6×10²² cm⁻³) | yes |
| A-06 | 0.97 is about −3.8σ | −3.8σ | √(2/31936) = 0.0079 | yes |
| C-07 | 14 MHz | 14.2 MHz | (8.465 − 6.302) MHz/T × 6.55 T | yes |
| D-09 | crossover below about 70 K | about 80–85 K | Fig. 6 and Ref. [1] Fig. 12a | no; corrected |
| D-06 | fast-rate sample difference about 1 s⁻¹ at 75–100 K | up to 1.2 s⁻¹ at 90–105 K | read from Fig. 4b | restated |

## 3. Quotations

All 42 claim texts match the paper's text exactly (`build_claims.py`). Quoted phrases in the synthesis and scrutiny blocks were matched against the paper and Ref. [1]. One was not verbatim: the typographical error "equibilbrium" was transcribed wrongly in synthesis section 4; corrected. The other unmatched strings are wording the review suggests.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding `claims.json` from the blocks. Final counts: 17 Supported, 9 Partially Supported, 7 Unsupported, 4 Contradicted, 5 Cannot Evaluate; 0 Critical, 4 Major, 19 Minor, 2 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The claim says "like the crystal"; Ref. [1] shows it for the crystal, and a glass hole-burning measurement was made | yes, the data are still not shown | none | — |
| D-02 | §4 says "either absent or substantially shifted up" and asks for higher temperatures | yes: the abstract and §5 drop the caveat | none | — |
| D-03 | A peak moved up means slower hopping; the glass rises at 300 K where the crystal falls | yes, plausible but not measured | none | — |
| D-04 | "apparent" and "strongly suggests" are hedged | yes: neither barrier nor prefactor is measured, and §5 carries it as a conclusion | none | — |
| D-06 | EMS points rise to 65–100 K and fall by 115–145 K, which is a broad maximum; the claim names no temperature; the Fig. 4 caption notes sample differences | no | Partially Supported, Major to Supported | Fig. 4b and caption: all four traces have a broad maximum, so the sentence holds as written |
| E-01 | The claim names no mechanism; any fluctuation that relaxes the spin at 30–100 K is a low-energy excitation, and §5 hedges it | no: the narrower form given was the claim itself | Partially Supported, Major to Supported | Fig. 4 and §5 ("perhaps due to a characteristic defect site"): the unidentified mechanism is not part of the claim; the untested fit constraint stays noted under D-05 |
| E-03 | A hedged suggestion in discussion | yes, verdict stands | severity Major to Minor | §5 and the abstract do not repeat it; their statements (maxima in both rates, excitations absent in the crystal) stand without it |
| E-05 | "probably"; the paper's introduction itself describes the crystal's channels | yes, verdict stands | severity Major to Minor | §4 offers it as a likely reason only; abstract and §5 do not use it, so naming the channels as an alternative is a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | EMS fast rate described as having no maximum | Block, synthesis (former I-3, headline table) rewritten | group_D, synthesis | D-06 | yes |
| 2 | E-01 narrowed to a form equal to the claim | Verdict raised; I-3 removed | group_E, synthesis | E-01 | yes |
| 3 | E-03, E-05 rated Major although no conclusion depends on them | Severity Minor; former I-3 and I-4 moved to section 4 | group_E, synthesis | E-03, E-05 | no (severity) |
| 4 | E-07 judged Contradicted from an abstract that also mentions a compilation of other glasses | Partially Supported | group_E, ref_39, synthesis | E-07 | yes |
| 5 | D-09 crossover temperature | About 80 K | group_D, synthesis | D-09 | no |
| 6 | "No maximum" stated more firmly than the last two points allow | "No maximum resolved up to 300 K" | group_D, synthesis | D-02 | no |
| 7 | D-07 did not consider a dropped "than" | Noted as likely cause | group_D, synthesis | D-07 | no |
| 8 | Phase 1 said [15], [17], [25], [26] have no DOI (Appendix C: four unchecked) | Only [26] and [32] lack one; wording on [17] corrected | 01, synthesis | — | no |
| 9 | Sources used but missing from the table ([18], [19], [49], [50], checklist benchmarks) | Added to citations.json and Appendix B | citations.json, synthesis, group_A, group_B | A-04, B-03 | no |
| 10 | Misquoted typo | "equibilbrium" | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [18] (susceptibility value in the B-03 recomputation, recalled); [49], [50] (not relied on for A-04); [2], [15], [17], [25], [36] (bibliographic record remarks); the ASA statement (checklist benchmark for effect sizes). No Critical severity or Contradicted verdict rests on an unverified source.
