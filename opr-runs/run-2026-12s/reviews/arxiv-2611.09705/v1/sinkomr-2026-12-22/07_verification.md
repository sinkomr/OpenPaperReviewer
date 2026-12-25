# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked: europepmc.org, pubmed.ncbi.nlm.nih.gov, research-repository.st-andrews.ac.uk; pmc.ncbi.nlm.nih.gov returned a browser check)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Berger 1997 | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-007 | arXiv:2601.05372 | abstract | error | other | Phase 1 record mismatch withdrawn: version 1 matches Ref. [28] |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-001 and C-005 full text, C-002 and C-004 abstract, C-003 arXiv version. Record lookup: C-002 to C-005 matched; C-001 and C-006 were rate-limited in the table run and found on a retry by identifier. Ref. [44] was not reached and is cited for nothing. The data DOI (E-04) again returned HTTP 404.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 | ρp 0.465; 12.2; ρSH 0.176; 25.6; 11.6 | same | πx = F(1−x²), ρ = x²; Eq. (1) | yes |
| D-01, D-02 | 56 | 56.0 (55 at exactly 8 of 17 meV) | (1.4646/0.5354)⁴ | yes |
| D-01 | measured contrast | about 170–370 at ±8 meV | (T̄peak/T̄)² from Fig. 1d vector curve, two modes; floor not subtracted | added |
| D-02 | method 2 at most 9–12 | 7.6 (Airy), 9.3 (Lorentzian); 26 at zero cavity offset and up to about 170 for the Fig. 2a curve | P(8S)/P(5S), 2.5 meV apart | no: model-dependent, removed |
| D-03 | 13–15, rising to 18 | 9 at offset 0; 11–15 at 1.5 meV; 22–27 maximum | Fig. 3c fitted curves, axis from tick marks | no: corrected |
| D-04 | linewidth about 4 meV | T̄p 2.9–4.3 meV; T̄p² 2.1–3.0 meV | widths from vector curves | in part |
| D-06 | 18.6, about 1σ | 18.6, 1.2σ | Eq. (1), cos Θ = 0 | yes |
| A-07 | Δn 0.014; group indices 2.9, 4.7 | 0.0143; 2.92, 4.68 | λ/4lc; hc/(2LΔE) | yes |
| A-02 | spacings 6.1, 3.2 meV; F 2.0 | same; T(0) spacing about 5.3 meV | E·F/Q | yes |
| A-08 | at most 0.8 GPa | 0.81 | 3 × 112 GPa × 8×10⁻⁶ × 300 | yes |
| D-07, E-01 | 1.9×10⁻⁴; 1.4×10⁷, 5.3×10³ | same | as in blocks | yes |

## 3. Quotations

build_claims.py matched 32 of 33 claim texts exactly. The one not found, D-05, was checked by hand on p. 5 and is verbatim (a word hyphenated across lines defeats the match). Claim texts of D-01, D-02, D-03 and A-07 were also checked against the page images and are verbatim.

## 4. Consistency

build_claims.py rebuilt claims.json from the registry and blocks after the changes below; blocks, synthesis table and claims.json agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The real, angle-integrated pump response is not Airy, so the pump-only contrast could be below 21 | no | answered with evidence: Fig. 1d gives a larger contrast; verdict and Critical kept | — |
| D-01 | Eq. (1) predicts up to about a factor 2 from a phased SH cavity | yes, in Strongest reading | none: a model, not an analysis of data | — |
| D-02 | The paper says absolute enhancement is hard and quotes G "inside the microcavity" (p. 4) | partly | answered: abstract and conclusion still state an enhancement and an efficiency increase; Major kept | — |
| D-03 | The pump lineshape allows large ratios, and raw points reach 40 | no | answered in part: a lineshape argument against 40 removed; value still not shown; Major kept | — |
| D-06 | The wording is hedged ("at least partially"), and p. 5 allows an uncontrolled phase | yes, in block | none: it is the only quantitative support offered for the SH contribution | — |
| A-07 | The phase is treated as possibly uncontrolled, and no result uses the 20 µm value | no | severity lowered Major to Minor; verdict kept | p. 5: "verifying this is experimentally challenging, so we also consider an uncontrolled phase". The measured results and Eq. (1) do not use the coherence length, and the abstract and conclusion do not mention phase matching |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-07 rated Major although no conclusion depends on it | Minor | group_A, synthesis | A-07 | no (severity) |
| 2 | "Method 2 at most 9–12" assumed an Airy or Lorentzian shape the paper's Fig. 2a curve does not have | removed; agreement described as no independent check | group_D, 05_methods, synthesis | D-02, D-03 | no |
| 3 | Fig. 3c ratios misread | 11–15 near resonance, at most 22–27 | group_D, synthesis | D-03 | no |
| 4 | D-04 judged Contradicted although the Fig. 2a squared lineshape is narrower than the separation | Partially Supported | group_D, synthesis | D-04 | yes |
| 5 | A-06 confidence High on an abstract only | Medium | group_A, synthesis | A-06 | no |
| 6 | Ref. [28] called a record mismatch | withdrawn, C-007 added | 01_checklist, citations, synthesis | none | no |
| 7 | Fig. 1d contrast not used | added as support | group_D, synthesis | D-01, D-02 | no |
| 8 | One Critical issue held Major claims; unread recollection of refractive indices in the synthesis | issues split; recollection dropped from synthesis | synthesis | D-02, D-03, D-06, A-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Berger 1997). The form of Eq. (1) and of η = T_SH T_p² G is taken as printed in the paper (D-01, D-05, D-07, E-01).
