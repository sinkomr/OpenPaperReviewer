# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the earlier scratch scripts, not the writer's reasoning)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Azevedo et al. 2026 [44] | full_text | error | unsupported | D-02 reworded: "lowest threshold near f⊥" now rests on C-003; C-006 kept only for the sharp change of threshold in a field sweep, with a new quotation |
| C-007 | Serga et al. 2012 [45] | full_text | error | unsupported | dropped from D-02 only (it compares thickness modes, not pump frequencies); still used for A-04 |
| C-010 | Correction notice to [49] | metadata | could not open (text not read) | — | added to the table as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009 (7 sources); C-006 and C-007 are valid as now cited (status corrected). Records of C-001 to C-008 and C-010 match; C-009 is a DataCite DOI, confirmed through Zenodo (access_right "restricted", file list HTTP 403, rechecked). The C-001 quotation was rechecked against the Europe PMC abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, reference τ | 0.122 µs | 0.1216 µs | line at y = 316.61; 0.1 + (322.92 − 316.61)/291.7; ticks at 322.92, 293.75, 264.58 = 0.1, 0.2, 0.3 µs | yes |
| C-07, ratios | 2.08, 2.05 | 2.08, 2.05 | 0.253/0.1216; 0.249/0.1216 | yes |
| C-07, lower band edges | 1.8 | 1.84, 1.82 | 0.224/0.1216; 0.221/0.1216 | yes |
| C-07, 40 dBm refit | 0.16–0.235 (median 0.20), about 1.65 | correct for all windows ≥ 0.4 µs, but not representative | windows 5.55–5.6 to 5.8–5.9 µs give 0.25–0.31 µs (residual of ln I 0.03–0.05); 5.46–5.5 to 5.85–6.2 µs give 0.18–0.22 µs (0.11–0.15) | **no**: finding rewritten |
| B-06 | 1/1000 of two-pulse maximum | 1/350 (maximum), 1/640 (median) | 0.0075/2.64; 0.0041/2.64 | **no**: corrected to below 0.3 % |
| B-03 | 0.21 and 0.15 µs | 0.209, 0.153 | log fit 5.5–6.0 µs | yes |
| E-03 | 5.77, 6.09, 6.25 µs | same | last time above 0.015 | yes |
| D-01 | ratio never below 0.85 | 0.85 | dep.py | yes |
| Topic 4 | levels 0.61–0.95, ratio 1.5 | same | 0.94/0.61 = 1.54 | yes |

Axis calibration of Fig. 3a–c was checked against the tick paths.

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text: 34 exact. Source quotations of C-002 to C-008 were matched against the downloaded texts.

## 4. Consistency

`claims.json` was built from the registry and blocks. No difference in tier, verdict, severity or confidence against the synthesis appendix.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The paper says (p. 3) it does not separate direct feeding from replenishment through nearby states | yes | none; that sentence concerns the feeding route, and the title and Fig. 3 still speak of condensate lifetime | — |
| E-03 | Longer persistence is visible without any fit | yes | none; it is shown for the band signal | — |
| C-07 | τ was fitted on intervals that looked linear, and the plotted 40 dBm trace has such a stretch giving 0.25 µs or more | no | answered in part; wording and basis rewritten. Severity stays Major: over the whole decay the factor is below 2, so the headline number needs its fit rule. This is the least firm of the Major findings | p. 4 covers the choice of interval, not the sensitivity to it |
| B-08 | Seeding by the low-energy population is itself the claimed enhancement; pulse 2 alone shows the drive is not enough | no: the block had listed linear seeding as an alternative to the claim | block and I-3 rewritten; verdict and severity unchanged, because other residues of pulse 1 are not excluded | — |
| D-02 | The 16 GHz pulse is not weak: after pulse 1 it gives a large delayed maximum, yet no depletion | no | added to the block; absorbed power still unknown, so unchanged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 said refitting does not reproduce the published value (about 1.65×); the median over all windows mixed segments of different slope | Says the factor is 1.5–1.8 over the whole decay and 2.1–2.5 on the flatter stretch; the published value is compatible with the trace | 03_scrutiny/group_C.md, 05_methods.md, 06_synthesis.md | C-07 | no (Partially Supported, Major, Medium) |
| 2 | B-08 treated seeding as an alternative to a claim it would satisfy | Alternatives, test and I-3 rewritten | 03_scrutiny/group_B.md, 06_synthesis.md | B-08 | no |
| 3 | B-06 factor 1/1000 | below 0.3 % | 03_scrutiny/group_B.md | B-06 | no |
| 4 | Threshold statements attributed to C-006 and C-007 | Re-attributed to C-003; C-006 narrowed | 03_scrutiny/group_D.md, 06_synthesis.md, 04_references/ref_44.md, citations.json | D-02 | no |
| 5 | Synthesis applied "grows with P2" without naming the frequency | "at fmin" added | 06_synthesis.md | C-06 | no |
| 6 | Correction notice to [49] had no table entry | C-010 added | citations.json, 06_synthesis.md | none | no |
| 7 | Topic 4 wording on pulse 2 "within a period" | Reworded | 05_methods.md | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source for the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (correction notice to [49], metadata only), which supports only the statement that [49] has a correction notice. No verdict or severity rests on it.
