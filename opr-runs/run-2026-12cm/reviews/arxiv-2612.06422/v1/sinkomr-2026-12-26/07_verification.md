# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Hofmann et al. 2020 | full_text | error | unsupported | The review (F-02 block, synthesis I-5) said phase-steered responses were measured there. The effect is measured; the phase-steered response (App. F, Fig. 5) is calculated. Statement corrected; C-007 carries the measured part. |
| C-010 | Hu et al. 2021 | metadata | could not open | none | Kept as unverified; only the Minor finding F-03 mentions it, as not read. No new open-copy search: Phase 4 logged one. |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009 (8 sources).

Method: record lookup on all ten entries (nine matched; C-008 differed only in year, because the reference carried the journal year printed in the paper for an arXiv record of 2023; reference text changed to the arXiv record). The recorded quotations of C-001 to C-009 were matched against the downloaded texts; all nine were found. Passages reread for this phase: C-002 (Eq. (10), Eqs. (8)–(9), App. SVIII), C-006 (App. A and F), C-007 (input-response section). C-002 does say what F-02 attributes to it; the block now adds that its symmetry is reciprocity for spinful systems, not H(k) = H^T(−k).

## 2. Numbers

The review's scripts were rerun. Their assumptions were checked against SM S1, S4 and S5.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 | driven cell 45–58% of squared amplitude; corner 0.16–0.50 | 0.454–0.584; 0.16–0.50 | pixel values of the six Fig. 4 maps | yes |
| I-1 | V(n,m) = C(n+m,n)/2^{n+m} | same | ideal sector: diagonal 4/R, two upstream couplings of 2/R each, so V = mean of upstream neighbours; with V = 0 outside the quadrant this gives the formula; matches the nodal solve | yes |
| Group C table | rms 0.009–0.026 | 0.009–0.026 | nodal solve, nominal parts, ideal sources | yes |
| B-03 | about 2%; residual sd 15 Ω, max 50 Ω; spread 72 Ω | 2.1%; 14.8; 49.6; 71.8 | Fig. S2 images | yes |
| B-04 | chains 7, 5, 3, 1; 8 eigenvectors | same | sector matrix (4/R)·1 − (2/R)(S⊗1 + 1⊗S), S a 4-site shift; S⊗1 + 1⊗S is the sum of two spin-3/2 lowering operators, 3⊗3 = 3 + 2 + 1 + 0; numerically rank 24, N^7 = 0 ≠ N^6 | yes, for the ideal point only |
| B-04 | median 19, range 14–30; overlap 0.73 | same | 500 uniform-tolerance boards | yes |
| B-04 (added) | nominal parts at 4.94 kHz | 15 corner-peaked, 32 modes | same script | the review had omitted this |
| B-05 | 19 of 32, 10 near-ties | same | Fig. 3(c) pixels | yes |
| E-05 | 0.992 at the edge, 14 cells | 0.992 | 1D solve rerun | yes |
| E-05 (added) | all 12 channel states | 0.992 at intended end, < 10⁻¹² at opposite end | full R = 14 dodecagon solve, current source at centre, grounded boundary | changes the reading |
| B-01 | 4.92 and 4.98 kHz | 4.921; 4.978 kHz | 1/(2πRC); R/(2πL) | yes |
| E-04 | about 0.2 of source at corner | 0.19, 0.18 | 16×16 sector solve | yes |

## 3. Quotations

All 29 claim texts were matched against the paper's text: 26 exact, 3 not found mechanically (A-06, E-04, F-04). A-06 and F-04 are verbatim (column and dash breaks). E-04 was not verbatim: the registry had "vertical input lines", the paper (Fig. 5 caption, p. 9, read from the page image) has "vertical lines". Corrected. The quoted phrases from Sec. I, Sec. III and the Fig. 3 caption used in the revised blocks were matched.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was updated to the same values. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The claim is about abundance of corner states, not individual modes; 19 against 4 expected is robust | no | verdict raised to Supported; sensitivity kept as a Minor note in the text | Sec. III, p. 5 and Fig. 3 caption, p. 6: the sentence asserts abundance only; SM S1 states the exceptional point; the review's own ensemble (14–30) keeps it |
| C-04 | "Routes" means direction; corner cells get only their sector; decay is unavoidable in a passive circuit; corner accumulation is shown in modes and time evolution | partly | answered with evidence: driven response equals that of an infinite lattice; Sec. I claims accumulation seen in the driven measurement. Kept Major | — |
| D-01 | The anomaly's manifestation, as defined in Sec. II, is sector-dependent drift, which Fig. 4 shows; no more is claimed in the abstract | partly (conceded in "strongest reading") | verdict raised to Supported, severity removed | Sec. II, pp. 2–4 and Fig. 4(c): a charge-like input splits the sectors in opposite directions. The missing dipole extraction is a note |
| D-03 | Each corner cell receives only its own sector, at both source positions; that is demultiplexing, and no efficiency is claimed | no | verdict raised to Supported, severity removed | Fig. 4(a–c), p. 7: corner cells read the matching sector (0.16–0.50) and ≤ 0.03 otherwise. The claim does not assert accumulation; attenuation is a caveat |
| E-05 | The S4 circuit works as a router; the claim is a design principle and does not assert edge accumulation in the circuit | no; the review's 1D solve was read as against the claim | verdict raised to Supported | SM S4, "Circuit realization of the reciprocal router", table S51: solving that circuit puts each channel at its own edge only. Fig. 5(b) is labelled as time evolution |
| E-06 | The paper says it is simulated | partly | verdict raised to Supported; wording kept as a Minor note | Sec. I, p. 2 ("we propose and simulate"), Fig. 5 caption, SM S5. A limitation the paper states is at most Minor, and a headline claim cannot be Partially Supported with a Minor severity |
| F-02 | The claim is a route to demultiplex internal degrees of freedom, which the Z2 work did not propose; earlier reciprocal skin effects are credited | partly | verdict raised to Supported; prior work kept as a Minor note | Sec. I, p. 1 credits reciprocal skin effects and asks the question for internal degrees of freedom. Okuma's 2D example uses non-commuting matrices and has no skin effect with both directions open (C-002, App. SVIII) |

Severity changes: B-04, D-01, D-03, E-05, E-06, F-02 went from Major to none (verdict Supported); C-04 stays Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 judged against a claim about individual modes; nominal-part spectrum omitted | Rejudged; nominal result added | group_B, synthesis, claims.json | B-04 | yes |
| 2 | Router solve reported as not delivering separated outputs; it does | Full 12-state solve; rejudged | group_E, 05_methods, synthesis, claims.json | E-05 | yes |
| 3 | Defence pass, rows D-01, D-03, E-06, F-02 above | Rejudged | group_D, group_E, group_F, ref_18, 05_methods, synthesis, claims.json | D-01, D-03, E-06, F-02 | yes |
| 4 | C-04 did not cite the paper's statement of observed accumulation or note boundary independence | Added | group_C, synthesis | C-04 | no |
| 5 | C-006 said to have measured phase-steered responses | Corrected | group_F, ref_31, citations.json, synthesis | F-02 | (see 3) |
| 6 | C-002 reciprocity not distinguished from H = H^T(−k) | Qualified | group_F, ref_18 | F-02 | no |
| 7 | E-04 claim text not verbatim | Fixed | 02_claims_registry, claims.json | E-04 | no |
| 8 | C-008 year mixed journal and arXiv records | Reference text now the arXiv record | citations.json, synthesis | A-02, D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Hu et al. 2021), listed in F-03 and the reference section as not read; no verdict or severity rests on it.
