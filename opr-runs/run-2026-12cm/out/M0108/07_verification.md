# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-009 (9 sources). Records of all nine match the registry lookup. C-002 to C-006 quotations matched the downloaded preprints; C-007 and C-008 were checked against the abstract in OpenAlex. C-001: the recorded abstract sentence did not itself support the vacuum-noise statement, so the arXiv full text was opened, the relevant section read and the quotation replaced. C-003: a second quotation added for the parameter-independence statement. C-009 (the paper's reference [37]) was opened and added. Correction notices on references [35], [37] and [52] confirmed in Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, D-03 | amplitude 0.22 at 0-50 ps | 0.21 | single-sine fit to Fig. 3a pixels, T = 10.98 ps | yes |
| C-02 | single cycles 9.6-13.3 ps | 9.6-13.2 ps (maxima) | spacing of extrema, Fig. 3a | yes |
| D-01, D-03 | 0.048; windows 0.039, 0.089, 0.076, 0.044; T = 10.92 ps | 0.048; 0.038, 0.090, 0.076, 0.044; 10.94 ps | fit to Fig. 4a pixels | yes |
| B-02 | scatter rms about 0.019 | 0.019 (2 ps running mean); 0.009 (1 ps) | high-pass of Fig. 4a trace | yes, window now stated |
| B-02 | 3.8×10⁻⁴ | 3.8×10⁻⁴ | 1/√(7×10⁶) | yes |
| C-02 | 11.18, 14.77 ps | same | 4135.67/370, /280 | yes |
| C-07 | about 110 and 75 ps | 112, 75 ps | 50/ln(0.86/0.55); 50/√ln(0.86/0.55) | yes |
| E-04 | 308 µeV; factor 1.7 | same | 2√(0.035²+0.15²); 0.15/0.087 | yes |
| E-05 | 0.26 | 0.258 | 16/(16+2×23) | yes |
| Topic 3 | ρ(0), ρ(T/2): −0.49/+0.47; 0.00/+0.50; −0.20 flat | −0.49/+0.47; 0.00/+0.50; −0.10 with \|a\|²=4, −0.20 with \|a\|²=8 in the active mode | new Monte Carlo, 2×10⁶ shots | switching row only with the input now stated |
| F-03 | Cov = −2c²s² n_a n_b cos(Δω τ) e^(−τ/τ_c) | same | ensemble average over the uniform relative phase | yes |

## 3. Quotations

All 37 claim texts were matched against a plain-text extraction of the paper: 36 exact. B-06 (a formula) was checked by eye on the rendered p. 7 and is correct.

## 4. Consistency

`claims.json` was built from the registry and blocks. No mismatch with the synthesis table after repair.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (was Major) | The abstract scopes Josephson physics to coupling through a tunnel barrier; [C-002] couples ballistically and says it is unlike a conventional bosonic Josephson junction. All four cited junction observations are pulsed. | partly: the earlier block noted the restriction but did not apply it | verdict raised to Supported; missing citation kept as a minor point | Abstract, second and third sentences; p. 3 (two-state tunnelling junction). The conclusion survives because no tunnel-junction counterexample was found. |
| F-03 (was Major) | The alternatives at issue are switching and thermal states, both excluded by negative oscillating ρ. Two modes of different energy have a relative phase Δω t with an offset that no cw experiment can fix; their coexistence with coherent fields is the superposition meant. | no: the block treated unrelated drifting phases as a different state | verdict raised to Supported; the gap in the Eq. 10 argument kept as a minor point | p. 5 (alternatives stated); p. 3 (no time reference under cw); Figs. 2a, 3a,b. The conclusion survives because the data exclude both stated alternatives and no conclusion needs correlated mode phases. |
| D-03 (Major) | The sentence states what the decay measures, not a value; pp. 8-9 give "order of 200 ps" and "beyond 200 ps". | now yes | none: the first scale is the single-mode phase variance, the second is not extracted; an abstract measurement claim still lacks its value | — |

Severity changes: F-01 Major to none and F-03 Major to none, for the reasons and passages above. The rubric ties a headline claim judged Partially Supported to Major, so a finding that leaves the claim standing as written is recorded as Supported with a note.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-01 narrowed although the paper's context already makes the restriction | Supported, Medium; synthesis issue removed | group_F, ref_uncited_1, checklist close-out, synthesis | F-01 | yes |
| 2 | F-03 counted a coherent two-mode superposition with arbitrary phase offset as an unexcluded alternative | Supported, Medium; block, Topic 3, checklist close-out and synthesis rewritten | group_F, 05_methods, synthesis | F-03 | yes |
| 3 | B-06 Contradicted, though "width" is undefined and the formula matches limiting cases | Unsupported, Minor, Medium | group_B, synthesis | B-06 | yes |
| 4 | Switching row of Topic 3 did not follow from the stated inputs | active-mode intensity stated | 05_methods | F-03 | no |
| 5 | Triage said no claim leans on [37]; F-01 cites it and it had not been opened | opened (pulsed, as used); C-009 added | 01_checklist, group_F, citations, synthesis | F-01 | no |
| 6 | Scatter figure depended on an unstated window | window stated | group_B, synthesis | B-02 | no |
| 7 | D-01 did not say how weak the long-delay fit is; D-03 wording on "mutual coherence" inconsistent with F-03 | added and reworded | group_D | D-01, D-03 | no |
| 8 | Synthesis point on delay-arm labelling had no source in the scrutiny | added to C-05 | group_C | C-05 | no |
| 9 | C-001 quotation did not support the statement it is attached to; Topic 5 implied [C-002] gives fit uncertainties | full text read, quotation replaced; wording fixed | citations, 05_methods | B-01 | no |
| 10 | Citation verification marked partial although every source in the table was opened | set to all | run.json, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The paper's other references were checked for bibliographic record only, and no verdict rests on them. The published versions of C-001 to C-006 and the full texts of C-007 and C-008 were not opened. The search for earlier stationary-state Josephson observations was not exhaustive.
