# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Daimon et al. 1995 [6] | metadata | error: the DOI given (...02477-0) has no record; correct is 10.1016/0368-2048(95)02478-6 | misattributed | identifier corrected; content could not be opened, so status stays unverified; no finding rests on it |
| C-016 | Yeh and Lindau 1985 [31] | metadata | could not open | — | stays unverified; D-06 no longer leans on it |
| C-021 | Pescia et al. 1985 | metadata | could not open | — | stays unverified; named only as literature to check (F-01, D-09) |

Valid: C-010, C-011, C-012, C-013, C-014, C-015, C-017, C-018, C-019 (9 sources). C-015 and C-017 were raised from unverified to confirmed at abstract level (OpenAlex). C-018, C-019 are Zenodo identifiers, which the Crossref lookup does not cover: C-018 re-checked on the doi.org handle API (code 100, not registered; Zenodo API 404), C-019 resolves to zenodo.org/records/24569569. Record titles of C-012 completed by hand. No correction or retraction notice reported.

## 2. Numbers

Checked with an independently written sp3s* model (in the work folder, verify7/tb.py) and by rerunning the review's scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-4 | B/A coefficient ratio 1 at (0,0,±0.74) | 1 for s, pz, s* | own diagonalization | yes; but ±66.6° if k·τ is counted in the atomic amplitude (added to the review) |
| D-08 | −k0/+k0 = 1.00 per orbital; 0.25 (zone 12) | 1.000; 0.247 | rerun of run.py | yes |
| D-09, E-03 | HH/LH factor 0, 0.33, 0.65, 0.84 (l = 12) | same; l = 10 gives 1.16 at kz = 0.74 | \|a1 + e^{-iG·τ}a2\|² / (\|a1\|²+\|a2\|²) | yes |
| E-03 | "complete for all valence states at Γ" | lowest valence band: factor 2 at l = 12, 0 at l = 10 | same | **no**, corrected |
| D-09 | CB cancellation exact | exact for kx or ky = 0; small residual when both nonzero | same | yes, wording narrowed |
| D-02 | flux falls 1.5-2.5× | about 1.6, 2.4, 4 for the three gratings | read from Strocov Fig. 7 | **no**, corrected |
| D-01 | attenuation would make −k0 stronger | it makes the lower-energy −k0 weaker, ratio about 0.8 | exp(−2/1.65) / exp(−2/2.0) | **no**, corrected |
| C-03 | zone means 0.11/0.13/0.17 (−3 eV), 0.05/0.09/0.10 (−6 eV) | 0.108/0.134/0.165, 0.050/0.093/0.095 | rerun of disk.py | yes |
| D-01 | 0.36, 0.33 | 0.359, 0.333 | 0.28/0.78; 0.09/0.27 | yes |
| D-03 | 0.47, 0.12, 0.16, 0.11 | 0.469, 0.119, 0.160, 0.111 | rerun of run.py | yes |
| E-02 | 54% s and s*, 46% pz | 0.17 + 0.37 = 0.54; 0.46 | own diagonalization | yes |
| F-03 | about 43 and 112 eV | 43, 112 | ħ²k²/2m at (4∓0.85)·2π/a, V0 = 12 eV, φ = 4.5 eV | yes |

## 3. Quotations

All 37 claim texts were matched by script: 29 exact, 1 ignoring symbols. F-03 and the 7 unmatched (A-02, B-01, C-03, C-05, F-02, F-05, F-10) were checked by hand and differ only by line-end hyphenation, page breaks or the Fig. 1 block; all are verbatim. The D-08 text was replaced by a longer verbatim passage (p. 9) that contains the step actually at fault. Source quotations for C-010 (replaced with one that supports its main use), C-011, C-012, C-013, C-014 were matched in the copies read.

## 4. Consistency

Scrutiny blocks, synthesis tables and claims.json agree after the repairs (claims.json rebuilt from the blocks; validator run).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | The claim is one observation under the wider effect; zone means are lower, and the conclusion rests on Fig. 2 and −6 eV | no | headline flag removed (not among the paper's headline claims), severity lowered to Minor | pp. 6-8, Fig. 2d, Fig. 3b −6 eV: complementarity stands without the −3 eV panel |
| C-04 (Major) | The claim says "band-edge states" and "zone-dependent"; the zones are given and lifted rules stated | no | verdict raised to Supported | Eqs. (7)-(8), pp. 8-9; p. 10 (\|h\| = \|k\| = 1 lifts selection rules) |
| C-05 (Major) | Two planes plus a general rule cover 3D | yes, after rewording | none | — (p. 8 field-of-view gap and Fig. 4 caveat are not carried into the closing claim) |
| C-07 (Major) | Fig. 2a overlays numbers and the nulls match | partly | wording corrected; confidence High → Medium | — (no number for the valence-band maps) |
| D-02 (Major) | The fall is measured, normalization is disclosed (p. 3), attenuation works the other way (p. 9) | partly | answered with evidence; confidence High → Medium | — (flux could still account for up to all of it, grating not stated) |
| D-06 (Major) | Hedged "at least in part"; the paper says existence, not rate | no | verdict raised to Supported | Sec. V, p. 9 ("accounts for the existence of the decay, but not necessarily its rate"); p. 10 |
| D-08 (Major) | The Bloch phase k·τ between the atoms is opposite for ±k0 and not 0 or π | no | answered with evidence: the paper's next sentence (total phase differs) is still false | — |
| F-05 (Major) | The quantum metric is offered only as future work | no | severity lowered to Minor | abstract (p. 1) and Sec. VI (p. 10) stand without the sentence |
| F-09 (Major) | "Guidance" concerns zones and geometry, not signal; omissions are stated | no | verdict raised to Supported | p. 10 (practical guide); pp. 4, 9 (limits) |
| F-10 (Major) | Only a "foundation" is claimed; the computed framework is right even where the prose is not | no | verdict raised to Supported | Sec. V, pp. 9-10 (read-out presented as future) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 over-rated against limits the paper states | Supported | group_C, synthesis, claims.json | C-04 | yes |
| 2 | C-03 flagged headline, rated Major | not headline; Minor | registry, group_C, synthesis | C-03 | severity only |
| 3 | "No quantitative comparison" overlooked the Fig. 2a overlay | reworded, Medium | group_C, synthesis | C-07 | no |
| 4 | D-01 stated attenuation acts the wrong way | corrected | group_D | D-01 | no |
| 5 | D-02 flux range wrong (1.5-2.5) | 1.6 / 2.4 / 4; reply added | group_D, synthesis, ref_23, citations | D-02 | no |
| 6 | D-05 marked Unsupported although it only states a sign that D-04 accepts | Supported | group_D, synthesis | D-05 | yes |
| 7 | D-06 asked for more than the hedged claim says | Supported | group_D, synthesis | D-06 | yes |
| 8 | D-08 quoted only sentences that are true in one phase convention | claim text extended; convention stated | registry, group_D, methods, synthesis | D-08 | no |
| 9 | D-09 marked Contradicted while part of it holds | Partially Supported | group_D, synthesis | D-09 | yes |
| 10 | E-03 said all valence states extinct at Γ | s-like lowest band has opposite parity | group_E, synthesis | E-03 | no |
| 11 | F-05 severity; mirror plane not stated | Minor; (110) mirror stated | group_F, synthesis | F-05 | severity only |
| 12 | F-09, F-10 over-rated | Supported | group_F, synthesis | F-09, F-10 | yes |
| 13 | Wrong DOI for [6] | corrected | citations, ref_6, checklist | none | no |
| 14 | [33], [37] left unverified although abstracts are open | confirmed (abstract) | citations, ref_33, group_E, group_F, synthesis | E-01, F-05, F-06 | no |
| 15 | C-010 quotation did not support its main use | replaced | citations | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than [6] under its corrected identifier.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [6] Daimon 1995 (only that the paper takes its formalism from it); [31] Yeh and Lindau (the paper's cross-section reference, mentioned in D-06); Pescia et al. 1985 (that earlier selection-rule literature exists and was not checked, F-01 and D-09). No Contradicted verdict and no Major finding rests on any of them.
