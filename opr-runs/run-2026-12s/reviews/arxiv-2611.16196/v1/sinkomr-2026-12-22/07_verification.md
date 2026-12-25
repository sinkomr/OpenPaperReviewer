# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the writing context)
Web access: yes

## 1. Sources

No source was found in error or could not be opened for the statement it supports.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). C-013 (Hirschfeld et al. 1993) stays unverified: only the abstract was read and it does not show the formula; C-05 does not rest on it.

Record lookup (`verify_citations.py`): 11 matched; C-002 differed in year only because the arXiv preprint (1999) precedes the journal record (2000), and its identifier is now the journal DOI; C-006 failed with HTTP 429 and was confirmed by a direct Crossref query (Science 388, 938, 2025). Quotations in the citations table were matched against the downloaded texts; C-012 was matched against the OpenAlex abstract and C-009, C-010 also against the arXiv abstract pages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, paper's formula | 8.44 mΩ, 2.14 Ω ps² | 8.45 mΩ, 2.14 | µ0ωλ·ħω/(2Δ), Δ = 4.646e-23 J, ω = 6.283e10 s⁻¹ | yes |
| C-05, corrected | 0.26 µΩ⁻¹m⁻¹, 2.7 mΩ, 0.68 Ω ps² | 0.256, 2.69 mΩ, 0.68 | σ00 = ħ/(πΔµ0λ²); R0 = µ0ω²λħ/(2πΔ) | yes |
| C-05, prefactor from Eq. 3.11 | 1/π | 1/π | σ2D = e²v_F/(π²ħv_Δ), v_Δ = 2Δ/(ħk_F), n = k_F²/2π | yes |
| B-04 | about 90% of modes 28a needed | 89% | (2.08 − 1.44)/(2.08 − 1.36) | yes |
| B-04, red points | centre near 2 | near 2 | visual re-reading of the Fig. 2a image and inset; pixel median not recomputed | yes (by eye) |
| A-04, √(ρb/ρa) | 1.05, 1.02, 1.005, 0.97, 0.93, 0.70 | 1.05, 1.02, 1.005, 0.97, 0.93, 0.70 | Table II at 0, 3, 6, 8, 10, 20 K | yes |
| D-01 toy model | 2.9, 2.5, 2.15; 2.4, 2.2, 2.05 | 2.85, 2.49, 2.15; 2.39, 2.19, 2.05 | least-squares power law on wkT² + (1−w)T⁴, T/Tc 0.05-0.33 | yes |
| D-04 | ħω/Δ 0.06-0.16 | 0.057-0.157 | 4-11 GHz over 0.29 meV | yes |
| C-01 | Bae 14 mΩ is about 2.8 Ω ps² | 2.80 | 14e-3/(2π·11.26e9)² | yes |
| C-09 | c corner about 50% high | 39-57% | 1.5-1.7 over 1.08 | yes |

## 3. Quotations

All 37 registry claim texts were matched against `paper_raw.txt` by `build_claims.py --paper`: 33 exact, 2 as words only (C-03, D-03: symbols such as ω² and Xs), 2 not found (A-03, D-06). The last two were checked by hand and are verbatim; the extraction drops the hyphen at a line break ("inducedcurrent", "zerotemperature"). None was mislocated in what was checked. Quotations in the Critical and Major blocks and in the synthesis ("could possibly indicate", "conceivable") were compared by eye with the text and are verbatim.

## 4. Consistency

No disagreement was found between blocks and the synthesis table. `claims.json` was built from the registry and blocks by `build_claims.py` after the corrections; `validate_review.py` passes (6 Major, 1 Critical, 15 Minor; 15 Supported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | The title says "evidence", and the body offers surface-to-bulk absorption only as a possibility that matches the arc; TLS and strong scattering are addressed | yes, I-1 | none. A narrower "anisotropic residual loss" drops the surface-state content, which is what D-04 judges (the loss itself is C-01) | — |
| C-01 | The anisotropy also appears in the CVT data of Ref. [31] and matches the σ1-exceptional modes | yes: same group and fit method, not independent | none | — |
| C-02 | The arc is offered as a visual guide over contours | yes, I-2 | none: the conclusions state it as a result | — |
| C-08 | R0/Rs(Tc) = Q(Tc)/Q0 does not depend on G, and Rs²(Tc)/ω (Fig. 5a) is not fixed identically by the fit and shows no arc | partly | answered in the block (a shift of w_i can absorb a G error; the ratio is not shown); severity kept; confidence High to Medium | — |
| A-04 | Fig. 3 already shows large w_a error bars; the fit follows Ref. [31] | yes: those bars exclude resistivity-input error | none | — |
| D-01 | Modes with one weight near zero read near 2, so mixing cannot rescue a single bulk pair; the claim concerns nodes on the Fermi surface | yes: the surface-state route defeats that argument, and the paper's own Ref. [54] supplies it | none | — |
| D-07 | Sec. III says "qualitatively consistent" and notes the TRS problem; the abstract says "possibility" | partly | none: Sec. IV states "more consistent", which has no comparison behind it | — |
| B-02 | The abstract says "in aggregate across modes"; Sec. III says values are close to 2 in aggregate with departures; Fig. 2 clusters on 2 | no | verdict raised to Supported (Major to none) | Sec. III, "The observed values of α are close to this prediction in aggregate, though there are several observed values which depart from this prediction (though not systematically)"; Fig. 2. The exclusions of α = 4, 3 or 1 do not depend on 1.7 against 2.0 |
| B-04 | A tabulation slip; the plotted per-mode values carry the conclusions | partly | severity Major to Minor (correction after which conclusions stand) | Fig. 2a and Sec. II A, III: isotropy and near-2 values are read from per-mode points |
| C-05 | The benchmark is only a yardstick; nothing in the abstract or conclusions rests on it | partly | severity Major to Minor | Sec. III, "This is inconsistent with the simple p- and d-wave cases just discussed"; some modes remain below the corrected value (Table I minima; Fig. 6b inset) |
| D-02 | Line nodes are already excluded by the exponents; this is an added argument, and many modes remain low | partly | severity Major to Minor; verdict kept; blocked-by C-05 removed | same Sec. III passage |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 said Ref. [54] gives T² only for two orientations; the source also states identical T² terms for arbitrary directions, and the surface term supplies T² where the bulk gives T⁴ | block, reference card, synthesis rewritten | group_D.md, ref_54.md, 06_synthesis.md, citations.json | D-05 | Partially Supported (Minor) to Supported; confidence High to Medium |
| 2 | B-02 rated as not holding although the paper's "in aggregate" wording and Fig. 2 answer it | verdict raised; missing aggregate number kept as a note | group_B.md, 06_synthesis.md | B-02 | Partially Supported (Major) to Supported; headline now "established" |
| 3 | B-04 severity above the rubric test | Major to Minor | group_B.md, 06_synthesis.md | B-04 | severity only |
| 4 | C-05 and D-02 severity above the rubric test | Major to Minor; surviving low modes stated | group_C.md, group_D.md, 06_synthesis.md | C-05, D-02 | severity only |
| 5 | C-08 did not address Fig. 5a or the G-independent ratio | added; confidence High to Medium; synthesis says ρeff is what the fit fixes | group_C.md, 06_synthesis.md | C-08 | confidence only |
| 6 | D-06 omitted that the source's surface-bulk features survive strong disorder in the type I limit | added; verdict unchanged | group_D.md | D-06 | no |
| 7 | Synthesis issues renumbered after moving two out of section 3 (old I-6, I-7 are now I-3, I-4) | renumbered | 06_synthesis.md | — | no |
| 8 | C-002 identifier pointed at the preprint while the reference gave the journal | journal DOI | citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Hirschfeld et al. 1993), the attribution of the paper's line-nodal formula to Ref. [48]. The finding that the formula is too large by π rests on C-002, not on C-013.
