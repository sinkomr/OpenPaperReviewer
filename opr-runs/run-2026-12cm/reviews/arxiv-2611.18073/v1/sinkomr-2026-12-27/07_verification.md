# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were checked with `verify_citations.py` (first author, year, identifier): nine matched. C-005 differed only in year (arXiv 2012, journal 2013); a Crossref lookup of doi:10.1103/RevModPhys.85.219 matched the reference. Quotations were matched against the downloaded source texts: seven matched mechanically, C-005 and C-006 were confirmed by hand (hyphenation).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Wulferding et al. 2025 (Raman) | abstract | could not open (full text) | - | status changed to unverified; C-06 stays Cannot Evaluate |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources). C-007's recorded quotation only described the method and was replaced by one on the continuum and its difference from single-chain spinons.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, first row of Table S3 | -128.0 K vs printed -168.60 | -128.0 K | sum of multiplier × Table I J | yes |
| A-03, all-parallel row | 97.6 vs 173.54 K | 97.6 K | same | yes |
| A-03, fitted couplings | -29.5, 42.2, 5.1, 1.85, 17.0, 27.3, 23.8, -0.95 K | -29.53, 42.23, 5.11, 1.85, 16.99, 27.26, 23.81, -0.95 K | least squares, 48 rows; E column rms 0.0024 K, GGA+U column rms 0.93 K, max 1.84 K | yes |
| A-03, Table I misfit | (not stated) | rms 27 K, maximum 76 K, no row within 1 K | E - A·J(Table I) | - |
| D-03, J1b from caption | 4.4 meV = 51 K; 4.3 meV | 4.40 meV = 51.1 K; 4.32 meV | 0.22/0.05; 0.054/0.0125; 1 K = 0.08617 meV | yes |
| D-03, spin-wave bound | 123 K = 10.6 meV | 10.60 meV (Cu2); 7.9 meV (Cu1) | 2J1b + 2Jnnn + J1c..J1f | yes |
| D-03, same with Table S3 set | (not stated) | 15.8 meV | same formula | - |
| D-03/D-01, Fig. 4c top points | about 12 meV; lower branches "4-5" | 12.0 meV; about 5 meV | figure rendered at 300 dpi | yes, wording adjusted |
| C-01, width at H = 1 (Fig. 3b) | 1.0 ± 0.2 meV | 3.40 to 4.45 meV (above background); 0.6 meV at H = 2 | pixel colours mapped to the colour bar | yes at H = 1 |
| C-01, ratio to low modes | about ten | about 4 | 1.0 / 0.25 meV, both from Fig. 3b (same Ei) | **no**, corrected |
| A-06 | 28% larger moment, 1.7 times angles | 1.28; 1.73 and 1.64 | 0.60/0.47; 38/22, 36/22 | yes |
| B-07 | about 2.5 | 2.4 | 3.1/1.3 | yes |
| B-08 | 0.8-0.9 and about 0.5 | 0.93 and 0.81 (J1e); 0.55 and 0.47 (J1f) | against J1b and J1a | yes |
| A-04 | rms 0.93 K, max 1.84 K | same | Table S3 ΔE | yes |

**The bound argument.** For isotropic exchange, each neighbour contributes S|J|cos θ to a site's diagonal term and at most S|J| in total to the normal and anomalous off-diagonal terms. Gershgorin's theorem applied to the Bogoliubov matrix then gives ω ≤ max over sites of 2S Σ|J| = Σ|J| for S = 1/2, including noncoplanar order. The bound is valid for harmonic one-magnon energies. It does not bound DDMRG spectra, which include quantum renormalization and continua, and the crosses in Fig. 4c may mark continuum boundaries as well as modes (Sec. S7, Fig. S8 caption). It is now presented as supporting evidence only.

## 3. Quotations

All 34 claim texts were matched with `build_claims.py`: 31 exact, 2 as words only (A-03, E-01: fractions and symbols), 1 not found (C-04). C-04 was checked by hand against the layout text (Conclusion) and is verbatim. A-03 and E-01 are verbatim apart from the typesetting of 1/2.

## 4. Consistency

After the repairs, verdict, severity and confidence agree for all 34 claims between scrutiny blocks, synthesis Appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Only collinear DFT is possible; the noncollinear order comes from DMRG | partly | answered in the block; verdict kept: no classical minimization of the spin model is shown | — |
| A-03 | A transcription slip in Table I, or a single convention factor | partly | answered: ratios run from -1.0 to 5.7, so no factor reconciles the sets; a slip would still need correction of the model the reader is given | — |
| B-08 | "Interchain" means the effective coupling after frustration | yes | none: p.3 speaks of interactions; p.2 itself calls J1e comparable to the J1a value; neither coupling set gives a factor of ten | — |
| C-03 | Two hybridizing magnons give sharp avoided crossings; sharp low modes are an internal control | partly | answered: this holds in harmonic theory and does not cover decay. The weak H/D-disorder alternative was dropped | — |
| C-04 | A classical ordered magnet has sharp magnons | yes | none: large-S noncollinear magnets broaden by decay [C-006] | — |
| C-05 | Sec. S7 shows weight moving to magnons as coupling grows; the claim is hedged ("appears") | no | answered in the block; verdict and severity kept: nothing on momentum dependence or "most" weight | — |
| C-01 (Supported, width checked) | - | - | ratio corrected to about 4 | — |
| D-01 | Bandwidth scales with J, so it fixes U better than static values | yes | none: no other U is compared | — |
| D-02 | The paper states the 6 vs 4 meV, moment, angle and zone-boundary discrepancies | partly | kept Major: the unstated excess of the lower branches (about 5 vs 3.1 meV) and untraceable couplings remain | — |
| D-03 | Table I is wrong, Fig. 4 uses another DFT+U set and nothing was tuned; the S7 rescaling concerns only the λ study | no | **verdict lowered**, Contradicted to Unsupported; severity Major kept | Table S3 (a second DFT+U set with J1b = 42 K, near the scale of the caption); Sec. S7 (rescaling stated for Fig. S8 only). The claim is untestable, not shown false |
| D-06 | The claim is only a likeness, which Fig. 4c shows; the paper says "We note" | no | **verdict lowered**, Unsupported to Partially Supported; **severity lowered**, Major to Minor | p.4 and Fig. 4c (diffuse dome near ξ = ±1 above dark-centred branches); Sec. S7, last paragraph (it weakens as interchain coupling rises). The origin of the measured width is judged, at Major, under C-03 |
| E-01 | The abstract says "weaker than" and the frustration reduces the effective coupling | yes | none: tabulated J1e is comparable to the intrachain values and the confinement account relies on weak coupling | — |
| E-02 | Gradual confinement is expected theoretically | yes | none: the claim is that rouaite shows it, which depends on C-03 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" for parameter-free agreement rested partly on a spin-wave bound applied to quantum spectra and a rescaling stated only for Fig. S8 | Unsupported; bound marked supporting only; alternative reading added | group_D, synthesis, claims.json | D-03 | yes |
| 2 | Resemblance claim judged as if it asserted spinon origin | Partially Supported, Minor | group_D, ref_20, synthesis, claims.json | D-06 | yes |
| 3 | 4-meV feature "about ten times wider", comparing different incident energies | about four times, same panel | group_C, synthesis, claims.json | C-01 | no |
| 4 | H/D site disorder listed as an open alternative without support | removed | group_C | C-03 | no |
| 5 | A factor-of-two convention suggested as possibly reconciling the tables | stated that no single factor reconciles Table I with Table S3 | group_A, synthesis | A-03, D-03 | no |
| 6 | C-003 marked confirmed for a comparison its abstract does not state | unverified | citations.json, synthesis | B-10, C-06 | no |
| 7 | C-007 quotation did not support the statement | replaced | citations.json | C-03 | no |
| 8 | Defence replies not addressed (p.2 collinear restriction; Sec. S7 weight transfer) | added | group_A, group_C | A-02, C-05 | no |

Final sweep: no source was found to be in error, so none needed removal. C-003 is used only for statements marked as unverified or Cannot Evaluate.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Wulferding et al.), full text not reached: the 1.8 meV Raman mode (B-10, where the verdict rests on the paper's own extrapolation) and the Raman continuum with onset at 3 meV (C-06, Cannot Evaluate). No Contradicted verdict or Major finding rests on it.
