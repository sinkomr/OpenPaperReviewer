# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Shi et al., point-contact study of PdTe | full_text (arXiv) | error | other: reference lacked authors and year; title was the preprint's | reference completed, DOI made the identifier |

Valid: C-001 to C-006, C-008 to C-012, C-014 (12 sources). Each recorded quotation was found in the downloaded copy. Records were looked up with verify_citations.py; C-011's only mismatch was the missing year, now added. The 34 records of the paper's reference list were looked up again: 34 match. [29] and [31] were not opened and no finding rests on them.

## 2. Numbers

BTK-Dynes recomputed with a separately written code (complex-energy coherence factors, thermal convolution), not the code in 05_methods.md.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-03: Fig. 1(a) | peak 1.43 at 0.46 mV, zero bias 1.023 | 1.428, 0.455 mV, 1.023 | Δ 0.475, Z 0.58, Γ 0.08, 0.47 K | yes |
| E-06: Fig. 3(e) share of surface term | 90% / 76% | 90.4% / 75.5% | peak / integral over ±4 mV | yes |
| E-06: Fig. 2(b) inset | 65% / 52% | 65.4% / 51.6% | same | yes |
| E-06: Fig. 4(b), Γs 0.088 | 97% / 89% | 96.5% / 88.8% | same | yes |
| E-06: above 0.6 kG | about 100% / 98% | 99.7% / 97.8% | Γb 2, Δb 0.1 | yes |
| E-02: legend as printed | peak 1.005 near 0.8 mV | 1.0048 at 0.795 mV | Γs 0.88 | yes |
| E-02: curve with Γs 0.088 | reproduces plot | 1.0475, zero bias 1.0039 | green curve read at 600 dpi agrees within 0.001 from 0.47 to 3 mV (axis scale fitted) | yes |
| E-01: one-gap fraction model | peak 1.047, zero bias 1.0025 | 1.0471, 1.0025 | 0.11 × Fig. 1(a) + 0.89 | yes, but up to 0.005 below the two-term curve at 0.6-1 mV; refit added (max 0.0008) |
| D-02: zero bias at 0.05 K | 0.961, 0.958, 0.956 | 0.957, 0.956, 0.955 | 2(1+Z²)/(1+2Z²)² = 0.955 | no, corrected |
| B-02: mean free path | 2-20 nm | arithmetic reproduces; assumption does not hold up | 3π²ħ/(e²kF²ρ); [8] quotes 44 and 305 nm | conclusion withdrawn |
| E-10: f1 and aeff | 0.86, 44 nm | 0.857, 43.5 nm | 1 - 0.13/0.91; 47 × √f1 | yes; (27/47)² = 0.33 and (47/47)² = 1 |
| B-04: 2Δ/kBTc | 4.1 | 4.13 | 0.96/(0.08617 × 2.7) | yes |
| E-06, I-1: Hc2 range | 1.4-2.4 kG at Tc 4.3-4.6 K | 1.47, 2.37/1.87, 2.3 kG | read in C-002, C-004, C-006 | yes |

Values read from figures at 300-600 dpi (Figs. 1(a,c), 3(d,e), 4(b-e); v1 supplement Figs. 1, 2, 3, 5) agree with those used.

## 3. Quotations

All 49 registry texts were matched with build_claims.py: 47 exact, 2 as words only (B-04, E-06, checked by hand, verbatim), 0 not found. All 42 "Claim (verbatim)" quotations in the blocks match the paper's text.

## 4. Consistency

Before corrections the blocks, the synthesis table and claims.json gave the same counts. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | Weight 0.9 is on the bulk term, and nodes broaden it | yes: by the paper's own Eq. (1) and parameters the broad term adds little to the peaks | high-field estimate added | — |
| E-07 (Critical) | ARPES [9] establishes the gaps; PCAR is consistent with it | yes, I-2 | none | — |
| E-11 (Critical) | Abstract says only "suggest"; p. 10 also invokes local current density | yes: hedging supplies no evidence for the nodal link, and the current-density route does not involve nodes | none; the claim is in the abstract and no narrower form keeps the nodal link | — |
| F-01 (Critical) | Field separates two components | yes, E-06 | none | — |
| F-02 (Critical) | The switching is field-tunable and large | yes: switching accepted, its reading is not | none | — |
| A-03 (Major) | "Have indicated" is true of [8] | yes | answered with evidence: [10] is also ambivalent | — |
| B-06 (Major) | [9] finds a gapped surface arc | yes: face not stated, Tc differs from bulk | none | — |
| C-10 (Major) | Ballistic contacts are the spectroscopic, surface-sensitive ones | yes: they do not separate surface from bulk | none | — |
| D-06 (Major) | Local injection current lowers entry anyway | yes: that does not show the nodal effect | none | — |
| E-01 (Major) | The single-gap fit fails and the two-gap fit succeeds (Fig. 4(b)) | partly | answered with evidence: refitted partial-area model reproduces the two-gap curve | — |
| E-03 (Major) | Fig. 4(c,d) give error bars; Figs. 3(e) and 4(b) may be different runs | partly | caveat added; no method for the bars, and Δb is not required (E-01) | — |
| F-03 (Major) | ⟨Δb⟩ is the angle-projected gap of Eq. (4) | yes: no projection is computed or g(k) specified | none | — |
| F-04 (Major) | Error bars are shown | partly | caveat added | — |
| D-02 (was Major) | At finite Γ and T a smaller gap does give lower peaks; Eqs. (5), (10) enter no fit | no; the review's "does not by itself give a weaker signal" was too broad | severity lowered to Minor | Eqs. (8), (11) and the fits of Figs. 3, 4 use free weights and gaps; Fig. 1(a) parameters give peaks falling with Δ, so the conclusions stand once the stated limit is corrected |
| E-10 (was Major) | "Halo" with effective radius aeff; bulk ξ ≈ a | no; the review's own numbers allow it | severity lowered to Minor | p. 10, Eqs. (13)-(14); the observed step (Fig. 2(a)) does not depend on the geometry; the nodal link stays Critical under E-11 |
| E-13 (was Major) | It is a second, optional reason ("can be also due to") | no | severity lowered to Minor | p. 11, lower condensation energy of an induced state is the other reason given; dropping the sentence changes no conclusion |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 numbers slightly off; "a smaller gap does not give a weaker signal" too broad at finite Γ, T | numbers corrected, finite-Γ/T result added, Major to Minor | group_D, synthesis, methods | D-02 | severity |
| 2 | E-13 severity above the rubric's test | Major to Minor | group_E, synthesis | E-13 | severity |
| 3 | E-10 ignored that a core of the bulk ξ covers the contact | reworded, Major to Minor | group_E, synthesis | E-10 | severity |
| 4 | E-09 called Contradicted, but Δs does decrease and Δb falls slightly above Hen on one side | Partially Supported, confidence Medium | group_E, synthesis | E-09 | verdict |
| 5 | Mean free path 2-20 nm rested on an assumed Fermi surface and omitted [8]'s 44 and 305 nm | claim that the contact is not ballistic withdrawn | group_B, synthesis, methods, ref_8, citations | B-02 | no |
| 6 | [10] presented as simply consistent with nodes, plus two gaps | its fully-gapped reading of the low-temperature data added | group_A, ref_10, synthesis | A-03 | no |
| 7 | Gap-fraction comparison matched only selected features | shortfall stated, refit added | group_E, synthesis, methods | E-01, E-06 | no |
| 8 | Differing spectra at 0.4 kG and the error bars not mentioned | caveat added | group_E, group_F | E-03, F-04 | no |
| 9 | Surface-term share not shown at high fields | estimate added (about 99% at peak) | group_E, synthesis | E-06 | no |
| 10 | "Γb several to twenty times Δb" | "1.7 to 20 times" | synthesis | E-06 | no |
| 11 | Eq. (2) could follow another barrier convention, not said | sentence added | group_D | D-01 | no |
| 12 | C-007 and C-011 records incomplete | completed | citations, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-007 stays in use, as context only, with the completed record.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Published versions were not opened where arXiv copies were read, so statements about what a source does not say (C-001 on s-wave or mixed parity, C-009 on the surface barrier) hold for the preprints. The paper's [29] and [31] were not opened; nothing rests on them.
