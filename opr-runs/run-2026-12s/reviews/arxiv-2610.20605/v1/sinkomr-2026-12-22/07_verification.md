# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Cao et al., arXiv:2103.12083 | full_text | error | other: F-02 left out that superconductivity survives to 10 T at the displacement fields in question | patched in F-02 and I-5; status corrected |
| C-005 | Lake and Senthil, arXiv:2104.13920 | full_text | error | other: F-02 left out that the same passage calls orbital effects weak at small fields | patched in F-02; status corrected |
| C-008 | Wu et al., Nature 547, 432 | metadata | could not open | — | stays unverified; D-08 Cannot Evaluate |
| C-010 | Kopnin and Volovik, arXiv:cond-mat/9610077 | full_text | error | other: entry gave the year of the cited work, not of the source | reference text fixed; status corrected |

Valid: C-001, C-003, C-004, C-006, C-007, C-009, C-011 (7 sources). Quotations of C-001 to C-005, C-009 and C-010 were matched mechanically against the downloaded text; C-006, C-007 and C-011 were taken as recorded with their URL. Record lookup: all identifiers matched except C-010's year (fixed); one lookup failed once on a later run and passed on retry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 | η 3.5, 3.4 % at 0.3, 0.4 T B⊥ | 3.5, 3.4 % | Fig. 3d points read against the left axis | yes |
| C-01, I-1 | Rxx 8.6–8.9 kΩ at 0.3–0.4 T | ≈8.6, 8.9 kΩ | Fig. 3d right axis | yes |
| B-07, I-2 | Rxx ≈0.04 kΩ at 0.7 T, ≈0.50 kΩ at 1 T; 6–8 % of normal | 0.04, 0.50 kΩ; 5.6–8 % | 0.50/8.9 and 0.50/6.2 | yes (lower end about 6 %) |
| B-07 | η halves by 1 T | 6.3/13.3 = 0.47 | Fig. 2e | yes |
| D-05, I-4 | pair 1/pair 2 angles; 67° at −3.475 V; mean 21° | 135/68; 21.2° | (18+3+5+67+21+21+17+24+15)/9 | yes |
| F-02, I-5 | D/ε0 ≈ 0.37–0.43 V/nm | 0.37–0.42 | n_s = 8θ²/(√3a²), a = 0.246 nm; ν = −3.15 at −3.8 V (Fig. 1d); D/ε0 = en/2ε0 | yes |
| C-02 | kBT 12, 26 µeV | 12.1, 25.9 | 86.17 µeV/K × T | yes |
| C-03 | 69 µeV at 0.8 K | 68.9 | same | yes |
| F-06 | ≈40 µeV at 0.7 T | 40.5 | µB × 0.7 T | yes |

The D estimate depends on an unstated twist angle and on the grounded graphite probe, about 1 nm above the junction, adding little field. A work-function or potential offset to the probe would change it; this cannot be checked from the file.

## 3. Quotations

All 48 claim texts were matched against the plain-text extraction: 46 exact, F-03 as words only, A-02 not found. A-02 was compared by hand with p. 5 and differs only in the extraction of symbols. Quotations from the paper inside the blocks were not all matched mechanically; those behind Major findings were read against the text.

## 4. Consistency

`claims.json` was rebuilt from the blocks; verdict, severity and confidence of the changed claims were set in the synthesis table by the same edit. The build script reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | Bc,∥ can mean onset of resistance | yes | none | — |
| C-01 | the claim says "suppressed", not removed; the caption states the persistence (puddles) | now yes | reply added; stays Major under the headline rule, since the puddle account is untested and pp. 9, 11 conclude without the exception | — |
| C-02 | low-energy origin is what nodes predict | yes (smearing acts on any low-energy feature) | none | — |
| C-03 | at 0.8 K Rxx is about 95 % of normal and η ≈ 0.4 % | partly | answered with evidence (thermal smearing; B⊥ data); stated that the sweep is near-normal | — |
| D-04 | both pairs rotate by 70° or more | yes | none | — |
| D-05 | the text claims only a similar trend | yes: p. 12 claims independence of ratio and direction | none | — |
| E-01 | the jump cannot come from fixed strain | yes | none | — |
| E-03 | the 0.8 K and −4.1 V sweeps show no anisotropy outside superconductivity | no: the review said no normal-state sweep existed | text and I-1, summary, methods corrected; verdict and severity kept | — |
| E-04 | the claim itself names strain | yes | none | — |
| F-01 | p. 2 counts a nematic normal state as nematic superconductivity; p. 12 says "intrinsic origin" | no | verdict lowered to Partially Supported, severity to Minor | p. 12, "the intrinsic origin of the two-fold anisotropy … requires a nematic pairing state": with that condition the sentence holds; whether the condition is met is carried by F-11 and F-12 (Major) |
| F-02 | suppression is partial even at finite D; the paper states the limit | partly | verdict lowered to Partially Supported, severity to Minor | p. 14–15, "Provided that mirror symmetry-breaking is negligible…" and "if the mirror symmetry-breaking is sufficiently strong…": the triplet result is stated as conditional; what ignores the condition is judged in F-03 |
| F-03 | two-fold symmetry breaking is needed whatever the coupling | no | verdict changed to Partially Supported; severity Major kept (need for nodes not calculated for orbital coupling) | — |
| F-06 | the claim is conditional on mirror symmetry (p. 14–15) | partly | reply added; stays Major under the headline rule | — |
| F-10 | nodality also rests on Fig. 1e and Extended Data | yes | none | — |
| F-11, F-12, F-13 | strain only selects a domain (p. 12) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No normal-state sweep at the working doping" overlooked the 0.8 K sweep at about 95 % of normal Rxx | restated | group_C, group_E, 05_methods, synthesis | C-03, E-03 | no |
| 2 | B⊥ data said to be at 105 mK; Fig. 3c,d state no temperature | removed | group_C | C-03 | no |
| 3 | F-02 omitted counter-evidence in C-002 and C-005; did not use C-001's statement in its favour | added | group_F, citations, ref_31, synthesis | F-02 | Unsupported → Partially Supported; Major → Minor |
| 4 | F-01 counted a route the paper includes in nematic superconductivity | restated | group_F, synthesis | F-01 | Unsupported → Partially Supported; Major → Minor |
| 5 | F-03 did not credit the symmetry argument | restated | group_F, synthesis | F-03 | Unsupported → Partially Supported |
| 6 | C-01 and F-06 did not record the paper's own caveats | replies added | group_C, group_F, synthesis | C-01, F-06 | no |
| 7 | C-010 year | fixed | citations, synthesis | — | no |

Final sweep: the statements marked as errors above were searched for in the phase files and none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Wu et al.), on which D-08 (Cannot Evaluate) rests.
