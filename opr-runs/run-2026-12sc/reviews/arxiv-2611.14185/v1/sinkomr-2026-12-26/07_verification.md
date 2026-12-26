# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Lévy, Sheikin, Huxley 2007 | metadata | could not open | — | stays unverified; A-08 stays Cannot Evaluate (search logged in Phase 4, not repeated) |

Valid: C-001 to C-012 and C-014 (13 sources). Record lookup: 13 match; C-003 differs only in year (arXiv 2025 against 2026 as printed in the paper's reference list), noted in `citations.json`. Recorded quotations were matched mechanically against the local copies for all but C-012 (abstract read from OpenAlex, not re-fetched). C-001 and C-002 were reopened at the passages that Critical or Major findings and the Contradicted verdicts rested on; the sources are cited correctly, but the reading of C-001 behind A-03 was too strong (Section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 lines against θ | 105±17, 232±41, 65±5, 83±7° | 104±17, 233±41, 64±5, 83±5° | least squares on values re-read from Fig. 4a | yes, within reading error |
| E-01 ΔM/cos θ | 197±66, 81±13° | 192±64, 79±12° | same | yes |
| E-01 squared fits | 51–61; 66, 129, 113° | 51–61; 66, 130, 110° | same, fitting squares | yes |
| E-02 against Hm | 68±1, 99±10 T | 67±1, 101±10 T | same, from Fig. 4b | yes; the E-02 summary said 67 while the text said 68, now 68 |
| E-02 | 75 T at 63°; 70° at 99 T | 63.0°; 99.4 T | arccos(34/75); 34/cos 70° | yes |
| C-05 ratios | 6.2, 6.7, 7.0, 7.9, 9.0 | 6.2, 6.7, 7.0, 7.9, 9.1 | strain step/ΔM | yes |
| C-05 ratios after cos θ | 6.2, 6.2, 6.0, 6.3, 6.8 | 6.2, 6.2, 6.0, 6.3, 6.8 | ratio × cos θ | yes |
| C-05 spread at 41.5° | 9 % | 11 % | 6.82/6.17 − 1 | no, corrected |
| E-06 predictions at 0°, 33°, 60° | 2.20, 1.42, 0.27 | 2.22, 1.43, 0.25 | cos²θ·b + sin²θ·c on values re-read from Fig. 3b | yes |
| B-01 | ratio 0.62 | 0.62 | 0.19/(1700/5585) | yes |
| C-04 | −6.0 T/GPa | −5.98 T/GPa | 5.38e-5 × (−3.35e-4)/(0.54 × 5.585) | yes |

## 3. Quotations

`build_claims.py --paper` compared all 38 claim texts: 36 exact, 2 (A-09, C-08) matching in words only. Neither belongs to a Critical or Major finding. No claim text was missing. Locations of the claims behind Major findings were checked against the text.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` after the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

Severities and verdicts are as before verification unless the Action column says otherwise. A-03, C-05, C-06 and D-03 were Major before.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | [27] itself calls disappearance near 60–65° plausible | no | Contradicted → Partially Supported; Major → Minor | [27] v1, magnetometry section (ΔMb may follow cos θ or vanish near 60–65°); paper p. 1 says in the same paragraph that no QCEP has been demonstrated unambiguously, so no conclusion leans on the stronger wording |
| C-05 | The sentence is hedged, compares against Hm, and concludes only that Hm tuning is the main effect | partly | Contradicted → Partially Supported; Major → Minor; confidence High → Medium | p. 3, "quite similar", "may be the main effect"; Fig. 4b. Removing cos θ strengthens that inference, so it survives |
| C-06 | It says "may be, at least partly", and the Hm offset shows some a tilt | no | Unsupported → Partially Supported; Major → Minor; confidence High → Medium | p. 2 (higher Hm, tilt towards a) and p. 3–4 hedge; a side explanation on which no conclusion depends |
| D-03 | The sentence speaks of the sensitivity of χ, not of weaker correlations; a tilted χ is less sensitive | no | Partially Supported → Supported; Major removed | p. 2, "a lower sensitivity of χ to the magnetic correlations". The geometric origin is judged in E-06 |
| E-01 | The paper gives ±10°; the highest-angle points and the Fig. 4a guide head towards 70° | yes, I-1 and E-01 | none | — |
| E-02 | ±10° and ±10 T overlap the Hm line, and the ΔM line gives 68 T | partly | answered with evidence (overlap only at the edge; strain gives 99 T) | — |
| E-03 | "Support", not "establish"; both jumps shrink | yes | none: the location is not supported, the weakening is | — |
| E-04 | Absolute probes agree with two earlier indications | yes, I-3 | none | — |
| E-05 | "Beyond a QCEP" describes the meaning of an endpoint, following extrapolation | yes, I-3 | none: the sentence reports it as something found | — |
| E-06 | A relation between pseudo-gap and transition is established for H ∥ b by Tχmax ∼ Hm | yes, I-2 | none: headline survives only in that narrower form | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 treated [27] as inconsistent with disappearance, although [27] offers it as one plausible reading; the synthesis omitted that reading | Verdict and severity lowered; both readings stated; citation verdict Contradicts → Supports in part | group_A, ref_27, synthesis, citations.json | A-03 | yes |
| 2 | C-05 rated as contradicted and Major although the conclusion survives the correction | Lowered; comparison at equal Hm added; spread 9 % → 11 % | group_C, synthesis | C-05 | yes |
| 3 | C-06 rated Major for a hedged side explanation | Lowered; "almost all" → "most" | group_C, synthesis | C-06 | yes |
| 4 | D-03 judged a statement the sentence does not make | Supported | group_D, synthesis, citations.json | D-03 | yes |
| 5 | Former main problem I-2 no longer Major | Moved to Section 4; I-3, I-4 renumbered I-2, I-3; E-01 dependence on cos θ noted in I-1 | synthesis | C-05, C-06 | no |
| 6 | E-02 summary said 67 T, text 68 T; error-range overlap not acknowledged | Fixed and added | group_E, synthesis | E-02 | no |
| 7 | [15] listed as fully supporting although A-07 finds its crossover ends at 28 K | Moved to "in part" | synthesis | A-07 | no |

Final sweep: after corrections, no source is marked as an error, and a search of the phase files found no remaining "Contradicted" verdict or old finding number.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (ref. [41]); only A-08 (Cannot Evaluate).
