# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Chen et al. (preprint of [29]) | full_text | error | other | Review said the source holds no disorder interpretation; its introduction says substitution introduces disorder that limits Tc. Patched; F-09, F-10, F-05, E-08 re-judged. Fig. 1c value at 133 GPa corrected |
| C-005 | Yagasaki et al. | abstract | error | unsupported | The abstract also relates metallic-phase resistivity to the hopping function. A-04 wording patched |
| C-010 | Prozorov and Giannetta | full_text | error | unsupported | "Strong scatterers rapidly suppress Tc" reversed the source, which says this of Born-limit scatterers. E-04 patched |
| C-013 | Anderson 1959 | metadata | could not open | — | Stays unverified; no verdict rests on it |
| C-014 | Oomi et al. 1995 | metadata | could not open | — | Stays unverified; F-04 is Cannot Evaluate |

Valid: C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012 (9 sources). The record lookup matched all 14 records. Quotations were compared with the local source texts (C-001, C-006, C-008 to C-011) or with re-fetched abstracts (C-002 to C-005, C-012, and the OSTI page for C-007); those the plain match missed (C-004, C-006, C-009, C-011: markup and two-column layout) were found by hand.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-3, Topic 5: lambda at 1e-2 Ohm cm | about 6 um | 6.2 um | (hbar rho / pi mu0 Delta0)^0.5, Delta0 = 1.764 kB x 2.9 K | yes |
| I-3, E-07: rho from lambda = 1.09 um | about 3e-4 Ohm cm | 3.1e-4 (x = 0.4: 3.8e-4) | same relation inverted | yes |
| I-3, E-07: kF l | 5 to 9 | 4.5 to 9.0 | 3 pi^2 hbar / (e^2 rho kF), kF = 4.3 to 8.6 nm^-1 | yes |
| E-06: mean free path | 0.16 to 0.66 nm | 0.16 to 0.66 nm | the same over kF^2, rho = 1e-3 Ohm cm | yes |
| C-06: lambda | 1.09, 1.29 um | 1.090, 1.292 um | Eq. (4) with Table I | yes |
| E-02, I-4, C-03: chi-squared | 31.2, 34.9, 28, 41.9 | same | fit.py rerun on the digitised points | yes |
| E-08: phase stiffness | about 40 K | 41 K | hbar^2 a / (4 mu0 e^2 lambda^2 kB) | yes |
| D-04: deviation at 3 T | 0.044 MHz, 5.5 eps_B | 0.044, 5.5 | 0.068 - 0.090 f(3/5.41) | yes |
| D-03: sigma_c with Eq. (10) | 0.048 MHz | 0.048 | fit.py | yes |
| F-07: resistance at 133 GPa | about 0.6 Ohm | about 0.5 Ohm | Fig. 1c of the source, re-read from the embedded image; 0.6 is the 122.2 GPa curve | no, corrected |

The digitised points were not re-extracted.

## 3. Quotations

All 44 claim texts were matched mechanically: 38 exact, 3 as words only (A-02, C-01, D-04), 3 not found (E-06, E-10, F-09). The six were compared by hand: they differ only through symbols, a glyph for v_F and line-break hyphens. The F-10 quotation stopped before "under hydrostatic pressure"; the sentence was completed in the block and registry.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The Appendix A rows of the changed claims were updated to match; the validator checks the rest.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-09 (Critical) | It is offered as a proposal; p.4 calls the underlying idea a conjecture; the cited study says substitutional disorder limits Tc | partly | kept Unsupported and Critical; counter-evidence tempered. The conclusion drops the conjectural wording, no quantity relates disorder to Tc, and a disorder-first ordering is not a narrower form the evidence supports. An expert could read it as a hypothesis and rate it Major | — |
| F-10 (was Critical) | The sentence says "cleaner or structurally reorganized regimes"; Tc does reach 18 K in reorganised phases and rises with falling resistance from 18 to 79 GPa | partly | verdict lowered: Contradicted to Partially Supported; severity Critical to Major | p.5 conclusion ("or structurally reorganized regimes") and p.4 (SC-I driven by the transition to an orthorhombic structure): the structural half of the statement stands, so a narrower form survives |
| F-07 | Resistance comparable with the low-pressure value is reached only once SC-II has appeared | no | verdict lowered: Contradicted to Partially Supported; severity Major kept | p.4 sentence read literally, and Fig. 1c of the source; it does not isolate SC-II, because SC-I persists to about 184 GPa (p.4) |
| C-03 (was Major) | Offered as "some form of inhomogeneity", supported also by the susceptibility; no conclusion uses it | partly | severity lowered to Minor | p.2 (susceptibility sentence) and p.4-5 conclusions, which do not rest on inhomogeneity; s-wave consistency holds with or without a Tc spread |
| E-02 | Isotropy follows from the dirty limit, which the paper argues | yes (E-04, I-4) | none; added that the nodal fit needs a Tc above the bulk value | — |
| E-04 | The paper says "potential" anisotropy, and averaging is standard | yes | none; source description corrected | — |
| E-07 | The resistivity comes from the cited literature | yes (grain boundaries) | none; noted that the relation neglects localisation | — |
| E-08 | The cited study says substitution disorder limits Tc; near the transition, localisation can lower Tc | no | answered: the source gives no data; kept Unsupported and Major with the caveat added | — |
| F-05 | Stated as what the observations "suggest", a conjecture; the source calls pressure disorder-free | no | answered: "disorder-free" describes the tuning method, not removal of disorder; the conclusion builds on the conjecture | — |
| F-08 | The abstract says only "potential link" | partly | none; block now says the verdict concerns "strongly suggests" on p.4 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-07 called Contradicted although the sentence holds as a statement about pressure | Partially Supported | group_F, ref_29, synthesis, claims | F-07 | yes |
| 2 | F-10 Contradicted and Critical although half of its disjunction stands | Partially Supported, Major | group_F, registry, ref_29, synthesis, claims | F-10 | yes |
| 3 | C-03 rated Major with no conclusion depending on it | Minor; issue I-5 moved to section 4 | group_C, synthesis, claims | C-03 | severity only |
| 4 | Source [29] described as having no disorder interpretation | Its introduction statement added and answered | group_F, group_E, ref_29, synthesis, citations | F-05, F-09, F-10, E-08 | with 2 |
| 5 | Resistance at 133 GPa given as 0.6 Ohm | 0.5 Ohm | group_F, ref_29, synthesis | F-07 | no |
| 6 | C-010 misdescribed | Born-limit and unitary-limit cases stated correctly | group_E, citations | E-04 | no |
| 7 | C-011 used without its limit (localisation neglected) | Caveat added | group_E, methods, synthesis | E-07, E-08 | no |
| 8 | A-04 said hopping is placed only below the transition | [17]'s metallic-phase relation added | group_A, ref_17, synthesis, citations | A-04 | no |
| 9 | F-09 used phase coexistence as if it excluded disorder; F-09 and F-10 listed as blocked although each fails on its own | Tempered; blocked-by removed | group_F, claims | F-09, F-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statements. No source is marked removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Anderson 1959; no verdict, E-04 rests on C-010 and C-011) and C-014 (Oomi et al. 1995; F-04, Cannot Evaluate). The published versions of the sources read as preprints were not opened.
