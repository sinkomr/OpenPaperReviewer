# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Angelkort et al. 2001 | metadata | could not open | - | kept as unverified; E-04 does not rest on it |
| C-012 | Birkholz 2005 | metadata | could not open | - | kept as unverified; named as a method benchmark only |
| C-014 | Dimitrova et al. 1999 | metadata | could not open | - | kept as unverified; no finding rests on it |
| C-015 | Horne, thesis 2025 | none | could not open | - | kept as unverified; C-06 stays Cannot Evaluate |
| C-016 | published record of the paper | metadata | could not open (text not read) | - | kept as unverified |
| C-017, C-018, C-019 | paper refs [11], [12], [15] | metadata | not opened beyond the record | - | added to the table; no finding rests on them |

Valid: C-001 to C-010 and C-013 (11 sources). The record lookup matched every DOI after the C-016 reference text was completed with its authors and title (the first run reported a first-author mismatch because the entry gave none). For C-008 and C-009 the lookup did not find the record title in the reference text (subscript markup and a dash in the record); the titles were compared by eye and agree, as do authors and years. C-010 was checked in arXiv 1407.5945; C-003 in arXiv 2408.17256v2, fetched again in this phase (identical to the copy used before), including Table II and Fig. 7.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | n(382) 1.995-2.038; n(890) 1.906-1.950 | same | Eq. 1 on the eight rows of Table I; 4.0, 200 °C: 2.0377 | yes |
| B-02 overlay | 4.0, 200 °C curve near 2.016 at 384 nm | plotted curves at the left edge: highest 2.027, none at 2.038 | overlay figure viewed | yes |
| I-1, C-01 | 281/346 Ω/sq, 9.36/11.42 K; [3] 20 nm, DC 100 W | same | [3] Table II and Sec. II | yes |
| C-01 | RRR 0.86, 0.83 in [3] against 0.83, 0.81 | 0.857, 0.826 | 281/328; 346/419 | yes |
| D-04 | differences 0.03 K, 0.02 K | same | 11.45-11.42; 12.12-12.10 | yes |
| D-01 | gains 2.06-2.09 K, 1.36-1.38 K | same | Table III differences | yes |
| E-02 | 15-23%, 58-73% | 14.9-23.1%, 57.7-72.7% | 323/281, 346/281; 306/194, 335/194 | yes |
| A-05 | 74.6°, 0.6% and about 5.7% | 74.64°; 0.5%; 5.6% at a = 4.375 Å | cos = 0.265; 3.11/3.094; 11.32/10.72 | yes |
| A-02 | 0-1.1% | -0.04% to 1.1% | 3.11 over 4.40/√2 and 4.35/√2 | yes |
| C-03 | 33 at.% Ti | 32.7 at.% | (20/47.87)/(20/47.87 + 80/92.91) | yes |

## 3. Quotations

All 33 claim texts were matched against `paper.txt` by `build_claims.py`: 32 exact. C-03 was not matched by the script (a line break inside "x-ray"); it was compared by eye with Sec. III and is verbatim. Quotations attributed to [3] in the synthesis and blocks were compared with its text.

## 4. Consistency

The synthesis appendix was compared by script with `claims.json` (tier, verdict, severity, confidence; 33 rows): no difference after the changes below. The group A and E summary counts were checked and group E's updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The NbTiN pair has no counterpart in [3] and shows the same near-equality; the NbN RRR values differ from [3]'s ratios, so the rows may be new films. | partly | answered in I-1; kept: the NbN comparison still lacks a stated buffer | - |
| C-02 (Major) | The paper says XRD confirmed the texture at 50 nm. | yes: no data shown, and the thick 0.30 film already has a (002) component | none | - |
| C-04 (Major) | NbN on these underlayers is expected to be (111), and the TC values do not depend on stating it. | yes: the lattice-match inference (E-03) needs the film structure | none | - |
| D-04 (Major) | The claim says "similar", and Table III shows gains within 0.03 K for both materials. | yes: the textures named are not shown (blocked by C-02) | none | - |
| A-04 (was Major) | Background statement; the paper's own 0.30 films are (101), and the conclusions rest on buffers made for this study. | no | severity lowered to Minor | Sec. II, Table II and Fig. 2 (0.30 films are (101)); Sec. III (buffers deposited and checked for this study). No headline claim or conclusion rests on A-04; the reuse question stays Major under C-01. |
| E-02 (was Major) | The paper says only that roughness "could explain" the rise, plans to determine its effect, and draws no conclusion from it. | no | severity lowered to Minor; verdict unchanged | Sec. III, paragraph after the AFM results ("could explain"; "In future work, we plan to ... determine its effect"); Sec. IV does not use roughness or sheet resistance, so every conclusion stands. |
| E-03 (Major) | The wording is "suggest" and "primarily", and both textures give the same gain. | yes: textures and film structure not shown | none | - |
| E-04 (was Partially Supported, Major) | The claim asserts only consistency, calls the barrier a hypothesis and names the test still needed. That the barrier is untested is the paper's own statement. | no | verdict changed to Supported (severity none, confidence Medium) | Sec. III ("We hypothesize ..."; "This hypothesis is consistent with ..."; "In future work ... could be used to test this hypothesis"). The claim as written is borne out by the TC gain fading with thickness (Table III) and a reported scavenging reaction (C-008, in TiN); the Rsq rise does not exclude a barrier acting beside another effect. |
| F-01 (Major) | Scoped to "the low-temperature polycrystalline regime studied here". | yes: "demonstrate" still needs verified textures | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 rated Major although no conclusion rests on it | Minor; moved to section 4 | group_A, 06 | A-04 | no (severity Major to Minor) |
| 2 | E-02 rated Major for a hedged side explanation with no conclusion resting on it | Minor; moved to section 4 | group_E, 06 | E-02 | no (severity Major to Minor) |
| 3 | E-04 judged a mechanism claim; the paper claims only consistency and states the barrier is untested | Supported; caveats kept as a note in section 4; I-4 removed; headline table updated | group_E, 06 | E-04 | yes (Partially Supported, Major to Supported) |
| 4 | Summary and I-1 heading implied both matching NbN entries came from a different buffer; one is the unbuffered film | reworded | group_C (C-01 summary), 05, 06 | C-01 | no |
| 5 | A-01 summary said [4] does not show the attribution, though only its abstract was read | reworded | group_A | A-01 | no |
| 6 | Finding count in the synthesis summary | nine to six | 06 | - | no |
| 7 | Sources [11], [12], [15] named in the review had no table entry | added as C-017 to C-019 | citations.json, 06 | - | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the Nb part of the oxygen-scavenging support, E-04); C-012 (method benchmark in checklist item P-21 and Methods Topic 1); C-014 (none); C-015 (the NbTiN gas-ratio optimum, C-06); C-016 (existence of a published version); C-017 to C-019 (method references, none).
