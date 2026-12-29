# Verification log

Done in a fresh context: yes
Web access: yes

The Phase 7 agent ran under the same model identifier as the rest of the review (claude-sonnet-5-6). Its harness showed a numeric reasoning-effort value (1.5) and no named level; `run.json` keeps the level recorded for the run.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Brujić et al. 2003 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-010 | Princen 1983 | metadata | could not open | — | stays unverified; Eq. 9 is taken as the paper and C-002 write it |
| C-011 | Teece et al. 2011 | none | could not open | — | stays unverified; no DOI confirmed |
| C-013, C-014 | Royall et al. 2008, 2018 | metadata | not opened | — | record only; no verdict rests on them |
| C-015 | Elbers et al. 2015 | none | not opened | — | record only; no verdict rests on it |

Valid: C-001 to C-008, C-012 (9 sources). For C-001 to C-008 the record lookup matched all eight and each recorded quotation was found in the text read. C-009 to C-015 were missing from the citations table and were added. C-003 is valid for what D-02 uses (detection pressure), but it reports no force measurement; the wording in the synthesis (Sec. 6) and `ref_62.md` that said it supports a "fluorescence–force link" was narrowed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 F_max | 0.5, 1.1 pN | 0.52, 1.15 pN | αε/2, α = 39.048/2.7 µm, k_BT = 4.07×10⁻²¹ J | yes |
| D-02 γ/R | 6.8 kPa | 6.81 kPa | 9.2×10⁻³ / 1.35×10⁻⁶ | yes |
| D-02 area, radius | 0.8–1.7×10⁻¹⁶ m², 5–7 nm | 0.76–1.69×10⁻¹⁶ m², 4.9–7.3 nm | A = F/(γ/R); r = √(A/π) | yes |
| D-02 load for 0.1 µm radius | 200 pN | 214 pN | 6.8 kPa × π(0.1 µm)² | yes |
| D-02 pressures | 700 Pa; 0.1 Pa | 681 Pa; 0.103 Pa | 0.1 σ/r; 500 × k_BT/(2.7 µm)³ | yes |
| D-02 gravity | 10⁻¹⁶ N | 10⁻¹⁶ to 10⁻¹⁵ N | Δρ V g, Δρ = 0.8 or 10 kg m⁻³ | corrected to "10⁻¹⁵ N or less" |
| D-02 adhesion facet (new) | — | 3.5–5.2 nm | θ = √(W/γ), W = z k_BT 2R_g, a = Rθ | added |
| D-04 rescaling | hundreds of times | about 10² | F = 68 pN per (0.1 µm)² facet, about 10 contacts, box 1.5d: about 14 Pa against 0.1 Pa | wording corrected |
| C-01 factor | 9.24 | 9.24 | 1 + 3/(2 × 0.182); Eq. 4 at r = d, checked on the page image | yes |
| C-02 AO B2* | −1.500 | −1.500 | numerical integration, q = 0.182, depth 3.337 | yes |
| C-02 Morse B2* | −1.501 | −1.46 to −1.55 | σ_eff = d; Barker–Henderson to u = 0; Barker–Henderson over the repulsive part (−1.47) | no: corrected |
| C-02 ε list | scales with c_p | 8.9, 11.1, 17.8, 22.2, 38.9 | 3.337 c_p/0.03 | 0.16 g/L differs (17.6): noted |
| A-02 Debye length | about 3 nm | 3.0 nm (ε_r 79), 2.6 nm (60) | λ_D, 10 mM, 295 K | yes |
| A-06 Table I Δρ | 0.0030, 0.0014, 0.0008, −0.0019, −0.0030 | same | k_BT/(l_g V g), d = 2.7 µm | yes; 10–26 times smaller than the table |
| A-06 d needed to reconcile 0.14 | 1 µm | 1.4 µm | Δρ ∝ d⁻⁴ when l_g is in units of d | no: corrected |
| A-06 Fig. 2b slopes | agree with l_g | 0.14 and 0.33 roughly; 0.09 gives 23 µm against 14 µm | read from page 6 | no: corrected |

Figure readings checked on the page images: Fig. 6a,b (peaks and legend colours, point at Z = 15), Fig. 6c,d, Fig. 7b (5.3 to the right of 11.7), Fig. 8, Fig. 11a,b (all values used by C-05 to C-09), Fig. 13. They agree with the review.

## 3. Quotations

All 39 claim texts were matched against the paper's text: 36 exactly, one (C-01) with symbols ignored, and two (D-06, D-08) not matched because they run across a page or column break; those two and Eq. 7 were checked by hand against the page images and are verbatim. The D-02 claim text omitted the opening words "By mapping our system carefully to computer simulation", which carry the authors' main reply; the registry and block now quote the full sentence.

## 4. Consistency

No verdict or confidence differed between blocks, synthesis table and `claims.json`. `claims.json` was built from the registry and blocks. C-09's severity was changed in the block and the table together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Forces are quantified "by mapping" to simulation; absolute experimental stresses (Figs. 9a, 13a) lie in the simulated range | no | answered with evidence; Critical kept | — (Sec. II E uses no contact measurement; no voxel-to-stress conversion is stated) |
| D-02 | A facet below resolution still changes voxel count through brightness; or adhesion, not Princen loading, sets the facet | partly | answered with evidence; Critical kept | — |
| D-01 | Figs. 4 and 5 show signal between droplets | yes | none | — |
| D-04 | Same tensor, box and trace in both | yes | none | — |
| D-06 | Absolute axes in Figs. 9 and 13 agree | partly | answered with evidence | — |
| D-07 | As D-06 | yes | none | — |
| D-09 | The longer simulated tail or the bumps near 2.4 are the "shoulder" | yes (bumps present at all strengths) | none | — |
| D-10 | Full stress includes attraction; Fig. 10 gives full and repulsive stress jointly | partly | answered in block; Major kept, because a headline claim that stands only in narrower form is Major by the rubric | — |
| A-04, A-07 | The earlier system was not density matched, and the long l_g shows the gain | yes | none | — |
| B-05, B-06 | The legend of Fig. 6 is reversed | yes | none: C-04 then reverses | — |
| C-04 | The paper says the simulated shifts are smaller | yes (direction, not size, is the finding) | none | — |
| C-05 | The paper says "structures differ slightly" | yes | none | — |
| C-09 | The paper calls the shift "minor" and draws no conclusion from it | no | severity lowered, Major to Minor | Sec. III D, pp. 13–14 ("minor shift"); Abstract and Sec. IV do not use the trend, so every conclusion stands after a correction. This also matches C-07 and C-08 |
| E-02 | The claim is of association, not cause | partly | answered in block; Major kept (narrowed to simulation) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 quote cut the words on mapping; authors' reply unanswered | full quote; reply and answer added; adhesion-facet and stress-scale checks; gravity figure | registry, group_D, synthesis, claims.json | D-02 | no |
| 2 | "hundreds of times" | "about two orders of magnitude" | group_D | D-04 | no |
| 3 | D-06 did not weigh the absolute axes of Figs. 9 and 13 | added | group_D, synthesis | D-06 | no |
| 4 | C-09 rated Major, unlike C-07 and C-08 | Minor; removed from major issue I-2 | group_C, synthesis, claims.json | C-09 | no (severity only) |
| 5 | Morse B2* value not reproduced; 0.16 g/L ε not noted | range given; 1% difference noted | group_C, synthesis | C-02 | no |
| 6 | d needed to reconcile Table I; Fig. 2b agreement overstated | 1.4 µm; 0.09 exception stated | group_A | A-06 | no |
| 7 | [62] described as supporting a force link | narrowed | synthesis, ref_62, citations.json | D-02 | no |
| 8 | Seven sources missing from the citations table | added as C-009 to C-015 | citations.json, synthesis | C-06 (C-012) | no |
| 9 | E-02 did not separate association from cause | added | group_E | E-02 | no |

Final sweep: no source was found to be in error, so there is no erroneous use to remove.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009, C-010, C-011 (synthesis Sec. 6 and limits: stated as not read); C-013 to C-015 (bibliographic records in reference triage only). No verdict or severity rests on any of them.
