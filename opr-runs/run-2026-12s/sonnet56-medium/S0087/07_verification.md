# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened among those the review relies on. citations.json did not exist before this phase and was built here (C-001 to C-016).

Valid, read: C-001 to C-008 (full text, relevant passages), C-010, C-011 (abstract).
Record only, unverified: C-009, C-012 to C-016. Records looked up with verify_citations.py: all match; C-006 and C-008 first showed a year mismatch (preprint year against journal year), and the preprint year was added to the reference text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | C/T 0.14 at 2 K, 0.25 at 5 K (J/mol K²) | 0.14, 0.25 | S14g re-read: C ≈ 0.28/2, 1.25/5 | yes |
| C-07, F-03 | 18 and 6.6 mJ/mol-metal K²; 210 per V; ratio 14 | 18.4, 6.6, 210, 13.9 | 312/17, 113/17, 420/2, 255/18.4 | yes |
| D-10 | 1e-5 µB/Rh, about 2 ppm Fe | 1.06e-5 µB/Rh; 1.4–2.1 ppm | 4.5e-4 emu/g × 2230 g/mol / 5585 / 17; (3 to 4.5)e-4 / 218 | yes; wording changed to 1–2 ppm |
| D-13 | 0.16 µB/Rh, 0.1% Fe-like | 0.163, 0.11% | C = 0.056; sqrt(8C/17); 0.056/3.0/17 | yes |
| D-09 | 300 K signals in doped crystals exceed parent | confirmed | S4g,h, S6h, S8c, S11c, S13c, S15c re-read | yes |
| E-07, I-3 | WHH about 7.6 T | 7.7 T | 0.693 × 2.5 T/K × 4.45 K | no; changed to 7.7 |
| C-04 | 31 m0 | 30.8 | 3ħ²γ_V/(k²(3π²n)^(1/3)), γ_V = 0.113/2.93e-4, n = 4.7e26 | yes |
| C-08 | about 31 m0 | 31.0 | 30 × (222/217) × (0.260/0.252)^(1/3) | yes (S12f RH read as -0.260) |
| A-06 | factor near 2 | 2.04 | 113/(35.2 × 1.57) | yes |
| B-11 | λ = 0.575 | 0.574 | McMillan, ΘD 472 K, Tc 5.3 K | yes |
| D-02 | 0.03 per decade | 0.027 | 0.3/7.0/log10(719/19) | yes |

## 3. Quotations

All 54 claim texts were matched mechanically against the paper's text: 53 exact. E-03 did not match (line break and reference number in the extraction); compared by hand with p. 9 and correct. Its sentence refers to the parent compound, which the scrutiny had missed (see corrections).

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis table was edited for every changed claim; validate_review.py checks agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | Fit made above Tf on purpose to avoid the glass | partly | answered with evidence: an above-Tf intercept is not a ground-state γ | — |
| C-07 | Per formula unit is the usual unit; 312 exceeds other listed values | yes: depends on C-06, and per-atom comparison | none | — |
| D-09 | Fig. 3f narrows with Fe; doped signal is from Fe, not the parent ferromagnetism | no | answered with evidence: not separated in the paper; remanence does not fall either | — |
| D-10 | Ref. 19: four batches, unsuppressed Tc | no | answered: does not exclude ppm inclusions | — |
| F-02 | Parent gap nodes reported (ref. 17) | no | answered with evidence: ref. 45 disagrees; gap symmetry is not the mechanism | — |
| A-03 | XRD statement gives its own limit | yes: the supporting file goes on to infer intrinsic properties | none | — |
| A-07 | Convention difference | yes: cubic symmetry holds in any convention | none | — |
| B-06 | Claim says only "consistent with" | no | severity lowered Major to Minor | Results p. 5 "consistent with a Kondo-like scattering scenario"; S7c. The compatibility statement stands; only "clear-cut" needs a caveat, and B-07, B-08 carry the rest |
| B-07, B-08 | Field suppression, lnT form, γ enhancement; heavy-fermion resemblance | yes | none | — |
| B-10 | "may be"; nodes reported for the parent | no | verdict Unsupported to Partially Supported; severity Major to Minor; confidence High to Medium | Introduction p. 2 (ref. 17) and Results p. 7 "may be unconventional". The open possibility survives |
| C-04 | m* presented as an estimate | yes: single-band assumption still carries the chain | none | — |
| C-05, D-11, F-01, F-03 | Hedged or partly shown | yes: headline claims judged in part | none | — |
| D-05 | A glass implies competing interactions; the glass is shown | no | severity lowered Major to Minor | Results p. 8, Fig. 3a,b: the glass conclusion does not depend on the mechanism clause |
| D-12, D-13 | Disorder lowers U; moment matches ref. 19 | yes | none | — |
| E-01 | Text says x = 0.67 had no ambient superconductivity | yes: abstract still says reentrant for both | none | — |
| E-04 | Paper defines "insulating" as rise on cooling | no | severity lowered Major to Minor | Results p. 9 "i.e., it increases with decreasing temperature"; S16a,b show it, so the pressure window stands |
| E-06, E-07 | I–V and GL fit are common practice | yes | none | — |
| F-06 | Earlier work was one polycrystalline composition; ref. 19 data not shown | no | severity lowered Major to Minor | Abstract and Results (Fig. 2c, Fig. 3a,c) rest on own data and claim no priority; citing the work leaves them standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | No citations.json or claims.json | Built | citations.json, claims.json | all | no |
| 2 | E-03 judged as if it concerned doped samples; the sentence refers to the parent | Supported, Medium | group_E, synthesis | E-03 | yes (Partially Supported Minor to Supported) |
| 3 | Parent gap-structure literature not opened; B-10, F-02 blocks silent on it | C-010, C-011 added | group_B, group_F, synthesis | B-10, F-02 | B-10 yes |
| 4 | Defence pass | See section 5 | group_B, D, E, F, synthesis (issues regrouped) | B-06, B-10, D-05, E-04, F-06 | B-10 only |
| 5 | Spin-glass specific heat stated more firmly than C-007 says | "can" | group_C, 01, 05, synthesis | C-05, C-06 | no |
| 6 | ppm figure and WHH estimate slightly off | 1–2 ppm; 7.7 T, marked as from memory | group_D, group_E, synthesis | D-10, E-07 | no |
| 7 | Ref. 19's impurity arguments incompletely reported; earlier Fe sample not said to be polycrystalline | Added | group_D, group_F, ref_19, synthesis | D-10, F-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (WHH): the 7.7 T orbital estimate in E-07 and issue I-3; neither verdict rests on it alone.
- C-012 (ref. 46): none; the LiV2O4 value rests on C-003.
- C-013 to C-016 (refs 63, 49, 29, 64): descriptive remarks in D-12, B-09/B-10, A-08, F-05.

D-05 is an abstract clause not marked as a headline claim; the registry's reason (no other conclusion depends on it) was left in place.
