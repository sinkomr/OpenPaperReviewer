# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

- Records: C-001 to C-006 matched by the record lookup (identifier, first author, year, title). C-007 was added in this phase; its record was read at OpenAlex.
- Quotations: C-003 to C-006 match the copies read. C-001's quotation matches the preprint text across a line break. The C-002 quotation was replaced by a contiguous one; the earlier one had dropped a reference marker inside the sentence.
- C-007 (Huefner et al., Ref. [58] of the paper) had not been opened in Phases 1 to 6. Its abstract was read in this phase and supports the statement E-02 takes from it.
- Full texts of C-001 to C-004 are arXiv versions. C-005 to C-007 are abstract level.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | blue-point fit 18.9 nA/V | 18.87 | Σ V·Isw / ΣV² = 7075 / 375 | yes |
| B-04 | 0.133 b; 2 nA/V for b = 15 nA | 0.133 b; 2.0 | Σ abs(V) / ΣV² = 50 / 375 | yes (b itself is an estimate) |
| B-05 | 16 %; ±1.6 V; 12 % | 15.9 %; 1.59 V; 11.9 % | 18.8/118; 188/118; 14.1/118 | yes |
| B-05 | 420 against 283 nA | confirmed on Fig. 1d, Fig. 2f | read from figures | yes |
| B-02 | 363, 282, 428 nA | 363, 282, 428 | 437−74; 405−123; 525−97 | yes |
| D-02 | rms 6, 8; image charge 10, 12; 1/z 15, 10 nA | 6.2, 7.7; 9.9, 11.9; 15.0, 9.7 | script refit of Fig. 3b,c points | yes; the reading "forms match about as well" was not (row 2 below) |
| D-03 | 0.95, 0.70, 0.50 | 0.95, 0.70, 0.50 | exact y integral over arctan ≈ π/2 form | yes |
| D-02, D-03 (added here) | linear term larger than V² | 2µg ≈ 98 meV > tip shift ≤ 68 meV | µg = 27·√3.3 = 49 meV; β√10 = 68 meV. With µg read literally from p. 14 (27·√3 = 47 meV) the result is the same | yes |
| C-05 | a·t about 1.4 times graphene's | 1.37 (1.28 to 1.42) | 14 nm × 67.5 meV = 0.945 eV nm; 0.246 nm × 2.8 eV = 0.689 eV nm | yes |
| D-05 | J2 fitted values differ by 2.9 standard errors | 2.9 | 29 / √(6² + 8²) | yes |
| D-07 | inset centre about 100-125 nA | about 173 nA | inset decoded with its own colour bar (ticks 250 and 500) | **no** (row 1 below) |
| E-03 | ×100, ×54 | 100, 54 | 200/2; 18.8/0.35 | yes |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 34 exactly, C-02 as words only (a page number falls inside the sentence), and A-05 and E-01 not found mechanically (a page break with a figure; end-of-line hyphenation). The last three were checked by hand and are verbatim and correctly located.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | p. 5 says the points are the maximum modulation, and S2.2 (p. 9) reports 14.1 and explains the gap by asymmetry | partly: selection bias and the missing uncertainty are not addressed by the paper | none | — |
| B-05 (Major) | the ratio is a side comparison; a gate offset would leave the slope unchanged | no | severity lowered | p. 6-7 (summary and discussion) use neither the ratio nor the ±1.6 V equivalence, so every conclusion stands with a wider uncertainty; the headline value is judged under B-04 |
| B-10 (Major) | the modulation is called "slightly asymmetric" and the cause "likely"; with a curved Isw(VBG) (Fig. 1d) a static potential could favour opposite sides | partly | severity lowered | p. 7, "We note that SGM maps ... likely originating from ...": a hedged side remark; modulation, simulation, distance and platform conclusions do not rest on it |
| C-01 (Major) | the paper claims consistency, not prediction, and lists all parameters (Table S2) | yes: with tip strength free, a matching slope does not support the model | none | — |
| C-02 (Major) | the next sentences (p. 6) define the features: maximum in the channel, decrease to the edge, persistence over the contacts, and these are reproduced | partly | severity lowered | p. 6, "Maximum switching current modulation is observed within the junction channel ..."; "quantitatively" and "all" need qualifying, and support for the data is judged under C-01 |
| D-02 (Major) | the claim is that the formula reproduces Isw(d), and it does (6-8 nA), better than the alternatives the review tried | no: the block's reason was weak | verdict and severity kept; reason replaced by the derivation (p. 14 against p. 16), which the paper does not answer | — |
| D-03 (Major) | the stated limit has little effect: the exact integral fits equally well | no for the geometric limit; the kernel is the remaining problem | verdict and severity kept; reason rewritten around the omitted background doping | — |
| D-05 (Contradicted, Major) | each distance sweep is fitted on its own; the J1 sweep agrees between signs at 1500 nm (240, 247 nA) and sits lower as a whole, as a shifted baseline would | no | verdict lowered to Partially Supported; severity lowered | p. 18, Fig. S7 and Table S3: the definition holds within the J1 sweep; the decay and model conclusions (p. 6-7) do not use the value of Ic,0 |
| E-07 (Major) | p. 7 names the resolution limit and the abstract says "pave the way" | no: p. 2 and p. 7 state the platform claim without a measurement | none | — |
| A-06 (Contradicted) | p. 2 concerns topography of the junctions; S1 (p. 8) concerns navigation by markers | no | verdict lowered to Cannot Evaluate | p. 2, "to avoid damage to the GJJs", and p. 8, the marker arrays: the two statements can both hold |
| C-05 (Contradicted) | a different lattice constant or hopping definition may apply | yes: neither natural reading of a gives graphene's velocity; no t0 is stated | none | — |
| D-07 (Contradicted) | the inset has its own colour bar | no | verdict changed to Supported (digitization error of the review) | Fig. 3b inset and its colour bar |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Fig. 3b inset was decoded with the Fig. S4 colour bar | Inset centre is about 173 nA and agrees with the 172 nA blue point | group_D, 00, 05, 06, claims.json | D-07 | yes: Contradicted to Supported |
| 2 | D-02 said other smooth forms fit about as well; its own numbers show Eq. (1) fits best of those tried | Statement corrected; finding now rests on the omitted background term in Δn | group_D, 05, 06 | D-02, D-03 | no |
| 3 | A-06 read two compatible statements as a contradiction | Reworded | group_A, 05, 06 | A-06 | yes: Contradicted to Cannot Evaluate |
| 4 | D-05 treated different datasets as one state | Narrowed; dataset differences kept as a finding, with the J2 Fig. S4h against Fig. 3b case added | group_D, 05, 06 | D-05 | yes: Contradicted to Partially Supported; Major to Minor |
| 5 | Severity higher than the rubric's test supports | Major to Minor, with the nonlinearity reply added to B-10 | group_B, group_C, 06 | B-05, B-10, C-02 | no |
| 6 | Ref. [58] unopened while E-02 relies on the cited prior work | Abstract opened, added as C-007 | citations.json, group_E, 06, run.json | E-02 | no |
| 7 | C-002 quotation not contiguous in the source | Replaced | citations.json | A-04 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the withdrawn D-07 reading in any verdict or finding.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened for C-001 to C-007, and C-005 to C-007 were read as abstracts only.

Verdicts after verification (37 claims): 15 Supported, 15 Partially Supported, 4 Unsupported, 1 Contradicted, 2 Cannot Evaluate. Severity: 0 Critical, 5 Major, 17 Minor, 0 Cosmetic.
