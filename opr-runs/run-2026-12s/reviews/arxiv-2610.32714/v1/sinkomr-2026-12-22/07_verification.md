# Verification log

Done in a fresh context: yes (a separate agent with the skill, the review files and the paper, without the reasoning that produced them; same model)
Web access: yes

## 1. Sources

No source is in error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ohta et al., Science 313, 951 (2006), ref. [43] | metadata | could not open | — | kept as unverified; used only to say that the paper's cited source was not read (B-02) |

Valid: C-001 to C-011, C-013 to C-015 (14 sources).

Record lookup (`verify_citations.py`): 11 matches; four year mismatches (C-003, C-010, C-013, C-015) are arXiv preprint years against journal years. The PDF title of C-005 differs from its arXiv listing title (noted in the table). The title of C-014 was completed. Each recorded quotation was matched against the copy of the source fetched in this run. The passages behind C-001 (two cones, weaker lower cone, 2.48 eV segment), C-002 (M saddle point, h-BN contribution and its attenuation) and C-004 (fitted hoppings) were read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, Fig. 2a splitting | 0.38 → 0.63 eV | 0.38 → 0.63 eV | EDC peaks in the embedded image at k = −1.70 and −1.40 Å⁻¹ | yes |
| A-04, reviewer TB (2.45°, 2188 atoms) | 0.38 → 0.65 eV | 0.38 → 0.65 eV | model rebuilt independently; cut through a layer's K, k = 0 and 0.3 Å⁻¹ | yes |
| A-04, Bernal comparison | "γ1 about 0.4 eV" only | 0.42 → 0.67 eV | four-band model, C-004 hoppings, K̄ to 0.3 Å⁻¹ toward Γ̄ | incomplete; added |
| A-04, Dirac-point separation | 0.07 Å⁻¹ | 0.071 Å⁻¹ | 2 × 1.703 × sin 1.2° | yes |
| A-04, Fig. S1 apexes | −0.06, −0.45 eV at +0.015 Å⁻¹ | −0.07, −0.45 eV at +0.014 Å⁻¹ | EDC and MDC peaks | yes |
| A-04, Fig. S1 at ±0.07 Å⁻¹ | peaks at −0.3 and −0.4 eV | main peaks −0.3 to −0.37 eV; weak shoulder near −0.2 eV on one side; intensity at −0.06 eV 5–13% of the apex | pixel values of the embedded image | yes, reworded |
| A-04, second apex expected (added) | 30% of the first | 30% | continuum model, w = 0.11 eV, lower layer weighted 0.3 (100% with no attenuation) | new |
| B-07 | ratio 16.7 | 16.7 | 1.14 × 10⁶ / 6.82 × 10⁴ | yes |
| A-02 (Minor) | about 6.4 nm, 2.2° | 6.45 nm, 2.19° | 2/(√3 × 0.179); 2 arcsin(2.46/128) | yes |
| B-10 (Minor) | about 0.64 | 0.63 | α = 0.11/(6.6 × 0.0713) = 0.234 | yes |
| C-02 | nothing flat at −2.6 eV beyond M̄ | same | rebuilt TB along Γ̄–M̄ to 2.15 Å⁻¹ | yes |
| C-03 | about 2460 atoms; one sixth | 2460; 0.16 | (61/2.46)² × 4; 390/2460 | yes |
| Methods, Topic 5 | effective dimer coupling 0.175 eV | 0.175 eV | −0.35 + 3 × 0.35 × e^(−0.805/0.45) | yes |

Fig. 2b was looked at again for B-05: the ridge beyond M̄ lies above the dispersive branches, as stated.

## 3. Quotations

All 24 claim texts were matched against the paper's text: 21 exactly. A-02, B-02 and C-02 contain symbols that the extraction mangles; they were compared by hand and are verbatim. Page locations were checked against the PDF pages. A-01 and a few methods page references were one page high (corrected).

## 4. Consistency

Before the repairs, `claims.json` agreed with the blocks. It was rebuilt afterwards with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Critical) | Both flakes are monolayers, tear-and-stack, so a bilayer signal must come from the twisted overlap (p. 2) | no | answered with evidence: it gives a bilayer region, not the local twist angle. Verdict and severity kept | — |
| A-04 | The splitting in Fig. 2a grows toward Γ̄ as the 2.4° TB predicts, unlike a constant Bernal γ1 | no | answered with evidence: a Bernal model with measured hoppings grows from 0.42 to 0.67 eV | — |
| A-04 | S1 looks single because the lower-layer cone is attenuated | partly | answered with evidence: a perpendicular cut would still show offset cones; band pairs are concentric and the second apex is absent | — |
| A-04 | The "Ā" cut is not perpendicular to Γ̄–K̄ | partly | stated as the assumption; Confidence stays Medium | — |
| B-05 (Major) | The paper allows an h-BN contribution (p. 7); h-BN is attenuated through two layers | partly | evidence added (C-002). The abstract and p. 5 still assert a distinct TBG flat band, so Major stands | — |
| D-03 (Major) | The paper calls the origin unidentified and words this as "consistent with" | no | severity lowered to Minor; verdict kept | p. 6 ("do not by themselves identify its microscopic origin"), p. 7, p. 8 ("may contribute"): no conclusion relies on the mechanism |
| E-01 (Major, Contradicted) | The earlier study is near 30°, not a small angle | yes: the claim says "TBG" without an angle | none; it carries the paper's stated gap, so Major kept | — |
| E-02 (Major) | The segment in [17] is on a mini-zone cut at 12.2° | yes | none; headline claim survives only in narrower form | — |
| E-03 (Major) | "To the best of our knowledge"; [17] is a different cut | yes | none | — |
| E-04 (Major) | "not necessarily confined" is a mild general statement | yes | none: it says these findings demonstrate it, which they do not | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Both apexes at one momentum" was offered as the discriminator, but a 2.4° model also has two states at one momentum at each Dirac point | the argument now rests on concentric band pairs and the missing offset apex, with a simulation | group_A, 05, 06 | A-04 | no |
| 2 | The Bernal fit to Fig. 2a rested on γ1 ≈ 0.4 eV alone, which does not give the observed growth | calculation with C-004 hoppings added | group_A, 06, citations | A-04, B-02 | no |
| 3 | The monolayer-only preparation was not considered | reply stated and answered | group_A, 06 | A-04 | no |
| 4 | Attenuation of h-BN emission (in C-002) was omitted | added | group_B, 06 | B-05 | no |
| 5 | D-03 rated Major although the paper states the limit | Minor; moved to minor points; later main problems renumbered | group_D, 06 | D-03 | severity only |
| 6 | Page numbers one high | corrected | registry, 00, group_A, group_C, group_D, 05 | A-01, C-03, D-02 | no |
| 7 | Incomplete or unexplained source records | title completed, notes added | citations | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [43]); only the remark in B-02 that the paper's cited source was not read. No verdict or severity rests on it.
