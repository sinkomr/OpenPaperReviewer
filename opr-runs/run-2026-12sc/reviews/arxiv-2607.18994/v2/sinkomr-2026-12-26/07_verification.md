# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources were checked against the copies downloaded in Phase 4)

## 1. Sources

No source was found in error. Records of all 11 entries match (identifier lookup). Sources that could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [27], annealing study (2024) | metadata | could not open | none | stays unverified; A-06 remains Cannot Evaluate |
| C-009 | [28], WHH (1966) | metadata | could not open | none | stays unverified; no negative verdict rests on it |
| C-010 | [35], Kawabata (1980) | metadata | could not open | none | stays unverified; amplitude checked against C-007 |
| C-011 | [31], NbRe strips (2023) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources, preprint versions). The quotations of C-006 and C-007 were replaced by ones that support the statement the review attaches to them.

## 2. Numbers

Recomputed from the vector graphics with a separate script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08 GL fit, N20-30min | 12.0 T | 12.03 T | least squares of B0(1-t^2)/(1+t^2), 17 points | yes |
| B-08 GL fit, A8 and A20 | 9.8, 10.5 T | 9.82, 10.49 T | same | yes |
| B-09 Bp and fraction | 11.6 T, 43% | 11.59 T, 43% | 1.84 x 6.30; 5.0/11.6 | yes |
| B-09 WHH from data | 9.5 T (free fit 9.8) | 8.9-9.8 T | WHH slope fitted to points above t = 0.9, 0.85, 0.8, 0.75, all: 2.04, 2.05, 2.09, 2.12, 2.24 T/K; B0 = 0.693 x 6.30 x slope | partly; range now stated |
| B-07 excess at t = 0.64 | about 9% with the data slope | 9% (2.17 T/K) to 16% (2.04), 20% (1.96) | 5.01/WHH(0.64) | no; range now stated |
| B-07 near-Tc slope | 2.1-2.2 T/K | 2.0-2.2 T/K | linear fits of the last 4-8 points: 1.97-2.12; WHH windows 2.04-2.09 | no; corrected |
| I-1 factor | 1.44 | 1.443 | 1/0.693 | yes |
| D-03 amplitude constant | 481 S/m/T^1/2 | 480.6 | e^2/(2 pi^2 hbar) x sqrt(e/hbar) | yes |
| D-03 resistivity, excess | 7100, 3300 microohm cm; 50x, 10x | 7130, 3264; 49.9, 9.9 | A_K/481; divided by 143, 330 | yes |
| D-04 fixed-Bso refits | N150 rms 0.101-0.106; A150 0.26-0.37 (e-3) | 0.101-0.106; 0.264-0.366 | Bphi and A_K refitted | yes |
| D-02 rms | 0.26, 0.10, 0.21 e-3 | 0.26, 0.094, 0.21 | Eqs. (3), (4), (7) with Table II | yes |
| A-03 peak and lattice | A20 40.2-40.4 deg; a = 9.37, 9.49, 9.46 A | 40.36-40.46 deg; 9.372, 9.491, 9.465 A | peak fits; Bragg | yes |
| A-04 Scherrer | 2.0, 6.9 nm | 1.7, 7.3 nm (own width fit) | 0.9 lambda/(B cos theta) | yes, within reading error |
| C-01 Eq. (2) | 1.1e-3 at 7 T; fits (528, 77), (896, 119) | 1.09e-3; (529, 77), (898, 119) | direct evaluation; least squares | yes |
| B-01 Tc | 6.84, 4.78 K | 6.83, 4.79 K | 50% points | yes |
| B-06 D and Borb | 0.56 cm2/s, 8.52 T | 0.560, 8.52 | 1.097/1.96; 0.69 x 6.30 x 1.96 | yes |
| D-07 inset at 9 K, 7 T | both near -6e-3 | -4.5e-3, -5.0e-3 | points read from inset | no; corrected |
| D-01, C-02 values at 7 T | -7.6e-3 (N150) | -7.7e-3 MC; 7.8e-3 MR | points | no; corrected |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 27 exact. A-04, A-06, B-06, B-10, D-01 and D-05 were not matched because of line breaks, symbols and page breaks; they were compared by hand (fragments and page images) and are verbatim. B-12 omitted the clause that names singlet-triplet mixing as a co-cause; the quotation now includes it.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the program reports 0 problems. The synthesis table was updated for A-03, B-12 and D-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | "Strong WAL" means the regime; Bso/Bphi rises from 21 to 82 | no | answered with evidence; confidence High to Medium (a judgement on wording) | — |
| D-03 | The text only says "consistent with"; the fit reproduces the data; A_K is called a fitting prefactor | partly | answered with evidence | — |
| D-06 | N150 Bso is bounded from below, so its ratio stays above A150's | no | answered with evidence | — |
| D-04 | Table II gives a shorter Lso | yes | none | — |
| B-09 | GL extrapolation exceeds Bp; a related preprint also gives 13 T | yes (12.0 T is 3% above Bp; WHH is below) | none; Blocked by B-08 removed, as it fails without it too | — |
| B-08 | A different Tc or point set gave 13 T | yes | none | — |
| B-10, B-07 | Data lie above the orbital curve | yes | numbers corrected | — |
| B-11 | ASOC makes NCS different | yes (B-12) | none | — |
| B-12 | The excess is attributed to ASOC combined with singlet-triplet mixing, which can give two gaps | partly; the quotation left the mixing out | verdict Contradicted to Unsupported; severity stays Major | Sec. II D, "Combined with the potential mixing of spin-singlet and spin-triplet components, this enables...": the route is named, not shown, so the claim is unestablished rather than contradicted |
| A-03 | Nothing rests on the lattice parameter | no | severity Major to Minor | Abstract and Sec. IV do not use it; Sec. IV's microstructural conclusion rests on peak sharpening (Sec. II B, Fig. 1a), which holds |
| C-01, C-02 | A typing error or swapped labels | yes; correcting the values reverses the Sec. III A conclusion | none | — |
| E-01 | Table I shows D unchanged | yes (other films) | none; Blocked by removed, as it fails independently | — |
| E-02 | Two independent measurements agree | yes (other films, no link) | none; Blocked by removed | — |
| E-03 | The fitted parameters do change with annealing | yes (I-3) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-12 judged Contradicted on a quotation that omitted part of the argument | quotation completed, verdict lowered, block rewritten | registry, group_B, synthesis, claims.json, ref_7, methods note | B-12 | Contradicted to Unsupported |
| 2 | A-03 rated Major | rated Minor; synthesis item moved to section 4, later item renumbered | group_A, synthesis, claims.json, methods note | A-03 | severity Major to Minor |
| 3 | D-01 confidence | High to Medium; reply answered | group_D, synthesis, claims.json | D-01 | confidence only |
| 4 | Data slope and orbital excess given as single values | ranges stated | group_B, synthesis, claims.json | B-06, B-07, B-09, B-10 | no |
| 5 | 9 K inset values misread | -4.5e-3 and -5.0e-3 | extraction, group_D, synthesis | D-07, D-03 | no |
| 6 | N150 values at 7 T | 7.7e-3 (MC), 7.8e-3 (MR) | extraction, group_C, group_D, synthesis | C-02, D-01 | no |
| 7 | Bulk lattice parameter given as 9.64-9.65 A from Karki et al. | they measure 9.63 A and quote 9.641 A | group_A, citations.json | A-03 | no |
| 8 | Karki's empirical value described as "well above" WHH | "above", with the authors' wording | group_B | B-09 | no |
| 9 | Quotations of C-006 and C-007 did not show the point relied on | replaced | citations.json | D-03 | no |
| 10 | "No measured field exceeds 5 T" did not say which film | "on the annealed film" | synthesis | B-09 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (A-06, Cannot Evaluate; the sourcing of the grain sizes in A-04), C-009 (WHH named as the standard framework in B-04), C-010 (none; the model was checked against C-007), C-011 (none).
