# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review, not the reasoning that produced them; same model)
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

- All eight DOIs matched on record lookup (first author and year; titles compared by hand where the record carries markup or the lookup did not match them).
- C-001 to C-007: quotations matched mechanically or by hand against the downloaded preprint text. All are preprint versions; published versions were not opened.
- C-008: the NIST author manuscript (PMC7919059) was read in Phase 4 through a web-fetch sub-agent, whose model is not reported. Direct curl of that page returns a bot-check page, so this phase did not re-match the quotation; it was confirmed only from the Phase 4 record. No Critical or Major finding rests on it; F-03 also rests on C-002 and C-003.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-1 | printed formula gives 0.5 at p = 1, q = 0 | 0.5 | 3/6 | yes |
| D-06, I-1 | corrected A/A0 = 7.3 | 7.27 (q = 0.13); 7.18 (q = 0.129, numerical slope of C3) | (1.037 + 6.115)/0.984. Also checked by a long-wavelength twist-energy argument: A ∝ (1.5 SA²\|J0\| + 4 SA SB J′)/(SA − 2SB) | yes |
| D-06 | printed value 3.6 | 3.63 | 7.15/1.968 | yes |
| D-05, D-01 | gap 1.86 meV, flat mode 3.31 meV | 1.856, 3.308 | 3J′S(p − 2q); 3J′pS | yes |
| B-08, D-06 | new in this phase: MBT stiffness from C-005 couplings | 49.6 meV/(r.l.u.)² at q → 0, 35.5 at K = 0.1; nearest-neighbour A0 14.8 | intralayer J(Q) to seven shells; ω = √(X(X + Y)), X = J(0) − J(Q) + 2SD, Y = 12\|SJc\|; reproduces Fig. 1i (0.99 meV at K = 0.1, 1.55 at 0.25) | — |
| D-06 | corrected model / measured MBT ≈ 2 | 2.1 (q → 0), 2.0 (K = 0.1) | 106/49.6; 0.707/0.355 | yes |
| E-02 | 12 K against 19 K; S² rescaling gives about 17 K | 0.63; 16.8 K | 12/19; 12 × 1.4 | yes |
| D-02 | 6.7–8.5 times MBT values | 6.7–8.5 | 0.75/0.112, 0.75/0.088 | yes |
| D-01 | gap 1.5 meV gives J′ = 0.61 | 0.606 | 1.5/(7.5 × 0.330) | yes |
| A-03 | 15% Mn deficiency | 0.154 | 1 − (0.588 + 2 × 0.129) | yes |
| B-08 (before this phase) | velocities only 30–50% lower | not the right measure | √(E² − Δ²) treats the dispersion as linear; for ferromagnetic layers the gap shifts a roughly quadratic dispersion | **no** |

Figures re-read for Major findings: Fig. 1(e,g,i), Fig. 2, Fig. 4, Fig. A1. The values used for E-01 agree.

## 3. Quotations

All 37 claim texts were matched against the paper's text: 19 exactly, 13 as words only (symbols and subscripts), 5 not found by the script (A-01, D-05, D-07, E-03, E-06). The five were compared again with symbols and hyphenation normalised and against the text by eye; all are verbatim and differ only by a hyphen, a symbol, a column break or a line break. Quoted phrases "reasonably good job" and "conclusively" are in the paper.

## 4. Consistency

No differences after repair. `claims.json` was built from the registry and the blocks with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 (I-1) | A0 means measured MBT, which longer-range couplings make stiffer than the nearest-neighbour estimate; the corrected model is then about 2 times MBT, near 3. The fitted curves follow the correct Eq. (C3) and do not overshoot the data. | only partly (the review said the ratio was "more than twice" the estimate) | answered with evidence (C-005); text softened from "agreement fails" to "agreement is not shown"; confidence High to Medium; severity kept Major | — (Sec. IV.B writes the formula with \|J′/J0\| alone, so on the paper's own definition the ratio is 7; the printed formula and 3.6 are wrong on any definition) |
| E-01 (I-2) | The text claims only that LLD captures the main features that distinguish MST from MBT, and does "a reasonably good job". | yes | none; Major is required for a headline claim that holds only in a weaker form | — |
| E-04 (was Major) | LLD uses the same Hamiltonian as the spin-wave model, and the simulated ridge rises above MBT's gap-subtracted dispersion near Γ. | no | verdict changed to Partially Supported; severity lowered to Minor | Fig. 1g against 1i, and Sec. IV.B with Fig. 4c,d: the stiffening conclusion rests on the spin-wave model, and neither the abstract nor Sec. V uses a simulated stiffness, so the conclusions stand with a caveat |

The severity of D-06 is a judgement. Neither the abstract nor Sec. V quotes the ratio, and the attribution of stiffening to J′ survives. It stays Major because the paper's only quantitative test of that explanation does not stand as written and needs a defined A0 and a stated measurement.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 compared velocities with √(E² − Δ²) and found MBT only slightly less stiff | Compared exchange dispersion above the gap: about 3 times at K = 0.1 | group_B.md, 06_synthesis.md | B-08 | yes: Partially Supported / Minor to Supported / none |
| 2 | E-04 said the simulated ridge is not stiffer than MBT (compared with MBT energies that include its gap) | Ridge is consistent with a stiffer branch; no stiffness extracted | group_E.md, 06_synthesis.md | E-04 | yes: Unsupported / Major to Partially Supported / Minor |
| 3 | D-06 and I-1 implied that the corrected model over-predicts experiment by more than 2 times and that agreement "fails" | Stated the dependence on the definition of A0; agreement "not shown" | group_D.md, 06_synthesis.md, 05_methods.md | D-06 | no (confidence High to Medium) |
| 4 | D-07 relied on the statement that the measured contrast with MBT is modest | Removed | group_D.md, 06_synthesis.md | D-07 | no |
| 5 | Citation tables not yet written | citations.json and claims.json written; [40] reference file lists D-06 and E-04 | citations.json, claims.json, ref_40.md | — | no |

Final sweep: no source was marked as an error. A search of the review files found no remaining use of the superseded B-08, E-04 or D-06 statements outside this log.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: preprint or author-manuscript versions only; C-008 read through a web-fetch sub-agent.
