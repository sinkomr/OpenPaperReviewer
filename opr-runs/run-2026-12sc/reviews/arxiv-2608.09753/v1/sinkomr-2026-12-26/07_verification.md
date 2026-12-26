# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; sources were re-read from the copies downloaded in this run)

## 1. Sources

No source was found in error. None of the sources a finding rests on could not be opened.

Valid: C-001 to C-011 (11 sources): records matched by identifier (titles that the script could not match contain mark-up and agree by hand), and each recorded quotation was found in the downloaded copy (C-009 by eye; a line break defeats the match). The statements attached to C-001 to C-004, which the Major findings lean on, were re-read in the sources.

C-012 to C-065 are the paper's other references, added in this phase because phase files name them or their number range. They are unverified (record lookup only, or none for refs. [36], [38], [52], [56]).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 set-point argument | local flat change of ρ cancels | same | I = c(r)∫₀^{eV}ρ, so dI/dV / I_set = ρ(V)/∫ρ; a factor on ρ drops out, also with a superconducting tip | yes |
| D-03, Eq. (1) | ±5% ρ0 moves ε by 0.019 meV | 0.0187 | K = 0: A² = (1-ε/Δ)/(1+ε/Δ); ε = 0.37, Δ = 0.60 gives A = 0.487; A×1.05 gives ε = 0.351 | yes |
| D-03, Eq. (1) | ρ0 -15% to +30% covers central 90% | -14% to +29% (all sites), -14% to +24% (>1 nm) | ε = 0.424, 0.261, 0.278 give A = 0.416, 0.627, 0.603 against 0.487 | yes, rounded |
| C-01 | site spacing 0.35 or 0.40 nm | 0.346 and 0.394 nm | 56.7 px spacing / 164 px and 144 px bars (600 dpi) | corrected to 0.39; "both above 0.333 nm" overstated for Fig. 3a (4%) |
| Topic 3, I-3 | r ≈ -0.12 at a, ≈ +0.5 at 2a | -0.12, 0.43-0.51 | reran digit2.py and dir.py; separate reading with positions from Fig. 3a | yes |
| Topic 3 | periodogram 27 vs shuffled max 14; 15% of variance | 26.9, 13.6, 14.5% | dir.py rerun | yes |
| Topic 3 | range 0.107-0.479 meV | 0.107-0.479 (0.105-0.467 second reading) | as above | yes |
| C-05 | β range about 0.24 meV | 0.14-0.38 | Fig. 4a re-read | yes |
| D-04, D-05 | width 0.09 to 0.065 meV | same | Fig. 4d re-read | yes |
| New in Topic 2 | neighbor height differences 1.6 pm, 3% LDOS, 0.012 meV; 7.6 pm needed | new | exp(0.0205×1.6)-1 = 3.3%; ×0.0037 meV/% = 0.012; 0.061/0.0037 = 16.8%; ln(1.168)/0.0205 = 7.6 pm | new |

## 3. Quotations

All 29 claim texts were matched by script: 25 exact. A-02, A-04, C-04 and F-01 were not matched because of line-break hyphenation or a figure between pages; all four were checked by hand and are verbatim and correctly located. Short paper quotations in the synthesis and blocks were spot-checked.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after all changes. The synthesis Appendix A was updated to match. No disagreement was found before the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | the visible patterns disperse; nothing later depends on excluding a pinned CDW | partly | severity lowered to Minor | Fig. S2 and S2 A (dispersion); Sec. III, "our measurements do not reveal static CDW order": the conclusions infer defect-induced lattice relaxation, which a coexisting pinned CDW would not remove |
| B-03 (Major) | the assignment and the Nb idea are worded as suggestions | no | severity lowered to Minor | Sec. II C, p. v ("we believe ... may", "remains speculative"); Sec. III ("suggests"): no headline claim uses the orbital label |
| D-02 (Major) | the topograph shows no comparable variation | no | answered with evidence; verdict and severity kept (the number is still not derived from the maps) | — |
| D-03 (Major) | a 5 mV topograph is sensitive to integrated LDOS and is featureless (Fig. 3a; p. iii, p. v) | no | verdict raised to Partially Supported, confidence Medium; severity kept (the paper does not quantify it) | — |
| D-04 (Major) | asymmetry shows no trend while ε varies fourfold; K is also a local coupling | yes (phase of wave function; no model) | none | — |
| D-06 (Major) | topograph limits ρ0; Δ excluded | partly | answered with evidence; confidence Medium; severity kept (K and the orbital ρ0 remain) | — |
| E-01 (Major) | local coupling change at equivalent sites is by definition a local environment change | yes (no step from coupling to crystal field) | confidence Medium | — |
| E-02 (Major) | nothing else explains it and topography is featureless | yes (no structural evidence) | confidence Medium | — |
| E-03 (Major) | several vacancies would scramble any smooth pattern (p. v) | yes (untested) | added the two defects just outside the array | — |
| F-02 (Major) | the mapping works whatever the mechanism | yes (stated as what stands) | confidence Medium | — |

No finding is Critical. The headline claims E-01 and E-02 were checked against that test: each keeps a narrower form (a local coupling change not due to Δ; an inhomogeneity not evident in topography), so Major stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review did not consider that the constant-current topograph follows the integrated LDOS, and presented a density-of-states origin as wholly open | added a reading of Fig. 3a and its limits; reworded summary and I-1, I-2 | 03 (D, E, F), 05, 06 | D-02, D-03, D-06, E-01, E-02, E-05, F-02 | D-03: Unsupported to Partially Supported; D-03, D-06, E-01, E-02, E-05, F-02 confidence High to Medium |
| 2 | A-02 and B-03 rated Major with no headline claim or conclusion needing change | Minor | 03 (A, B), 04/ref_35, 06 | A-02, B-03 | severity only |
| 3 | C-01 said both scale bars conflict with the lattice constant | only the Fig. 3d bar is well outside tolerance | 03 (C), 05, 06 | C-01 | no |
| 4 | Missed: site labels 1-5 differ by one site between Fig. 3a and 3c | added | 03 (C), 05, 06 | C-03 | no |
| 5 | Missed: two defects just outside the mapped array | added | 03 (E), 06 | E-03 | no |
| 6 | Ref. [63] described as if read | marked as title only | 03 (E) | E-05 | no |
| 7 | Sources named in phase files had no citation entry | C-012 to C-065 added as unverified | citations.json, 06 | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 to C-065. The only statement about their content is that ref. [63] concerns polytypism (from its title, E-05). No verdict or severity rests on any of them.
