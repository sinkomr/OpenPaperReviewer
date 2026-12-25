# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Rastelli, Regina, Tassi 2003 [55] | metadata (record matches) | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001 (abstract; quotation found verbatim on the publisher page), C-003 (arXiv:1505.00498, opened in this phase; status changed from unverified to confirmed). Records of all three DOIs match (verify_citations.py). Reference [49] and the other list entries in 01 are mentioned only as the paper's references and carry no finding.

## 2. Numbers

Crystal-field and dipolar results were recomputed with code written in this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 4, C-05: levels | 0-27.8 (site 1), 0-106.6 meV (site 2) | same | 16x16 Stevens matrices, Table II | yes |
| Topic 4, C-04: g (ab, c) | (5.63, 8.24), (4.81, 5.79); ratios 1.46, 1.20 | same | g_J matrix elements in the ground doublet | yes |
| C-05: moments 1.8 K | 7 T c 5.20, ab 4.62; 500 Oe c 0.257, ab 0.148 muB | same (2 K ab 0.136) | thermal average, mean of sites | yes |
| C-05: figure values | data c 4.6 at 7 T, ab 0.22 at 2 K; fitted peak near 50, data near 60 meV | same from Fig. 3e-g (ab at 7 T about 4.35) | figure read | yes |
| B-01: susceptibility | ab 2.9, c 2.73; CW 2.81, 2.71; crossing 1.93 K | same | mu_eff^2/[8(T - theta)]; Fig. 2a | yes |
| C-04: intercept ratio; CW ratio | 1.54; 1.41 | 1.54; 1.41 | 4.26/2.76; 9.25/6.55 | yes |
| E-01 | 74 mK; 31 mK | 74.0; 31.1 | 0.6229 mu^2/a^3 | yes |
| E-02: K | 0.03600, -0.01800 | 0.036101, -0.018050 | layer sum with tail correction | no, corrected |
| E-02: neighbouring layer | about 6e-5 | 1.6e-4; two neighbours cancel | shifted-layer sum at c/6 | no, corrected |
| Topic 6, I-3: energies at g (5.5, 8.5) | -0.0848, +0.405, -0.0677, bound -0.0858 K | -0.0850, +0.406, -0.0677, -0.0858 | layer sums on a 24x24 q grid | yes |
| Topic 6 at g (7.56, 10.7) | -0.160, +0.642, -0.107, -0.136 K | -0.161, +0.644, -0.107, -0.136 | same | yes |
| Topic 6: annealing | in-plane ferromagnet; best Ising -0.067, -0.103 K | in-plane ferromagnet; -0.067, -0.107 | 6x6 and 12x12 periodic cells | second Ising value corrected |
| E-03: crossover ratio | about 1.7 | 1.73 | stripe energy scales as g_c^2 | yes |
| B-02 (sample) | slopes 0.22 and about 0.05 muB/T; 2.8 muB/T; 26 K | same | Fig. 2b; (g/2)^2 muB/kT; g muB B/k | yes |
| B-03 (sample) | +0.17, -0.8 K | +0.17, -0.81 | -(1/4) C g^2 D(0) | yes |
| B-05 (sample) | 1.09 to 1.35 R ln 2 | same | (5.5 + Cm/n)/5.76, n = 1 to 3 | yes |
| D-06 (sample) | L = 10.5 about 3 sigma | about 3 | (3.25 - 2.2)/0.35 | yes |
| D-03: stacking | not stated before | ++−− | phase exp(2 pi i k.R) over one magnetic cell; Fig. 4e | finding extended |

## 3. Quotations

All 30 claim texts compared mechanically: 27 exact, 1 as words only (E-04), 2 not found (D-01, D-07). The three were checked by hand: all are verbatim, broken by a page or figure or by subscript spacing. The C-001 quotation is verbatim.

## 4. Consistency

Blocks, synthesis table and claims.json agree after repair (claims.json rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Each sublattice is A-type; Fig. 4e is a minimal model; the in-plane direction is declared undetermined | partly | answered with evidence; kept Major | Fig. 4 caption covers the in-plane direction, not the sublattice angle or the ++−− sequence |
| C-04 | 1.8-5 K CW moments and saturation moments show c as easy axis; the crossing comes from theta | no | answered with evidence; kept Major (headline wording "pronounced") | Sec. III.B gives a ratio of 1.41 to 1.54, which is moderate |
| B-01 | Same as C-04: c is the single-ion easy axis | no | severity lowered to Minor | Sec. III.B, p. 4: mu_eff 9.25 and 6.55, theta -2.14 and -0.11 K, and saturation moments 4.26 and 2.76. The easy axis stands with a caveat about 1.8 K; the word "pronounced" is carried by C-04 |
| C-05 | The set is representative and underconstrained; conclusions rest on the spectra and bulk data | partly | severity lowered to Minor | Sec. III.C, p. 5-6: "should be regarded as a representative solution"; "Nevertheless, the observed excitation spectra together with the bulk magnetic anisotropy support ...". No conclusion uses Table II; the 4 meV gap comes from the data |
| E-04 | The text says dipoles give a "plausible explanation" and "can compete" | yes | kept Major (the abstract says the anisotropies are revealed in determining the ground state) | Sec. IV hedges; abstract does not |
| E-05 | "suggests ... closer to" is hedged | yes | kept Major, as the dipolar explanation depends on it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said that reflections with sublattice interference, or polarized neutrons as a simple route, could fix the Er1-Er2 angle. No reflection of this k has interference | Statement and remedy rewritten | group_D, 05, synthesis | D-03, D-04 | no |
| 2 | Missed that k excludes antiparallel neighbours throughout (++−−, as in Fig. 4e) | Added to D-03, I-1, Topic 5 | group_D, 05, synthesis | D-03 | no |
| 3 | K values and interlayer size | Corrected | group_E | E-02 | no |
| 4 | Ising energy -0.103 K | -0.107 K | 05 | E-04 | no |
| 5 | "none near 63 meV" | nearest 52 and 69 meV | group_C | C-05, C-07 | no |
| 6 | B-01 rated Major | Minor | group_B, synthesis | B-01 | severity only |
| 7 | C-05 rated Major | Minor; old I-3 moved to minor points, I-4 renumbered I-3 | group_C, synthesis | C-05 | severity only |
| 8 | [56] unverified | opened and confirmed | ref_56, citations.json, group_E, synthesis | E-04, E-06 | E-06 confidence Medium to High |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [55] (C-002): the paper's attribution of stripe competition and the dipolar-Heisenberg regime (mentioned in E-03, E-04, E-05); no verdict rests on it.
