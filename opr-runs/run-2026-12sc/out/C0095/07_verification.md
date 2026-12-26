# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error, and none that had to be opened could not be opened. `citations.json` holds all entries.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | none | — | — |

Valid: C-001 to C-011 (11 sources). For C-001 to C-010 the recorded quotation was found mechanically in the downloaded preprint. C-001, C-002, C-005 and C-007, on which Major findings rest, were reread around the statements the review attaches to them; the C-011 abstract was reopened through OpenAlex.

C-012 to C-052 are the paper's other references, added in this phase so that every reference the review mentions has an entry. None was opened; all are unverified. Records of C-012, C-016, C-020 and C-033 were confirmed by identifier lookup (access: metadata). Two DOIs tried for [34] and [48] had no registry record and are not given.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, β/γ over 2.75–3.5 THz | 2.1 (paper 2.3 ± 0.5) | 2.12 | sqrt(ΣPSD·0.25): 0.407/0.192; trapezoid 2.4 | yes |
| C-02, other windows | 2.6, 3.0 | 2.61, 2.99 | same, 3.0–3.5 and 3.25–3.5 | yes |
| C-03, β/α over 3.0–3.5 THz | about 3.5 (paper 3.2 ± 0.2) | 3.54 | 0.388/0.110; trapezoid over 3.0–3.67 gives 2.8 | yes; integration rule unstated in the paper, noted in the block |
| C-03, window range | 2.0 to 5.8 | 1.96 to 5.83 | 2.67–3.67 THz and the 3.33 THz point | yes |
| C-02, noise-limited lower bound (added) | 1.8 | 1.80 | floor-subtracted β 0.346 / measured γ 0.192 | yes |
| C-05, C-06 ratios | 3.2, 2.6, 3.4 | 3.24, 2.62, 3.40 | 6.8/2.1, 6.8/2.6, 6.8/2.0 meV | yes |
| E-02, summed power | 0.046, 0.043 meV² | 0.046, 0.043 | (0.031+0.112+0.013)·0.294; (0.013+0.109+0.041)·0.263 | yes |
| E-02, single-frequency fit | rms 0.015, 0.021 | 0.015, 0.021 | 3.325 THz with rectangular-window line shape | yes |
| B-02, response attenuation | 0.07 at 3.1 THz, 0.58 at 1.3 THz | 0.068, 0.624 | exp[−(πfτ)²/(4 ln 2)], τ = 280 fs | **no** at 1.3 THz; corrected to 0.62 |
| B-04 | 3.09 THz | 3.09 | 103 × 0.02998 | yes |
| D-03 | 12.8 meV | 12.8 | 3.1 THz × 4.136 meV/THz | yes |
| E-01 | 2.4 THz | 2.40 | 1.3 × sqrt(132.9/39.1) | yes |

PSD values are the review's readings of the figures; Figs. 2e, 3b–d and 4 were looked at again and the readings on which Major findings rest agree with them.

## 3. Quotations

All 25 claim texts were matched against the paper's text: 22 exact; E-06, F-01 and F-02 match as words only because of subscript spacing and were checked by hand (correct). E-01 had dropped a word ("the") and was corrected. Locations of E-04 and E-05 were p. 5 and are p. 4. The B-04 registry entry listed [30] and [31] as cited for a sentence that cites only [34]. Other quoted strings were matched mechanically; unmatched ones were source quotations (checked against the sources) or the review's own wording.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`, which was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | A denominator at noise level only bounds γ from above, so "over 2" is if anything conservative; an error bar is quoted | partly | answered with evidence; Major kept, since the value and error are unsupported and each band has one run | — |
| C-03 | α shows nothing, so β/α is at least as large as quoted; window is stated | yes, in part | none; the ratio falls to about 2 with one more bin, so "over 3" needs narrowing | — |
| C-04 | Contrast visible by eye; 1.3 THz seen in both bands | yes | none; Major kept (number and replication lacking) | — |
| C-05 | Shifts are read where calculated and measured bands can be identified (p. 3), and the ratios agree | no | answered in the block: the criterion does not explain reading β at E_F | — |
| D-04 | "Points to" is hedged and p. 5 says g is only one factor | yes | none; the paragraph still concludes "significant" contributors despite that caveat | — |
| E-02 | γ has no power at 3.15 THz while its maximum is at 3.41 THz, so β's 3.23 THz response is its own | yes (single-frequency fit) | none | — |
| E-03 | Ref. [35] resolves separate 3.04 and 3.45 THz modes in KV3Sb5 | no | answered in the block and synthesis: supports that the mode exists, not that these data resolve it | — |
| E-06 | The folded-phonon shift alone is a difference | yes | none; a mass shift of one mode is not the claimed additional channel | — |
| F-01 | Two of three family members were measured | yes | none; KV3Sb5 data do not show the selectivity | — |
| F-02 | The body says only "could contribute" (p. 5) | yes | none; the abstract says "intimately contributes" | — |

Severities were re-rated on the rubric's tests; none changed. No finding is Critical: each headline claim survives in a narrower form.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Attenuation at 1.3 THz given as 0.58 | 0.62 | 03_scrutiny/group_B.md | B-02 | no |
| 2 | Temperature argument omitted that [30] (opened) disputes the 60 K onset reading of [33] | added to block and synthesis; summary reworded | group_B.md, 06_synthesis.md | B-05 | no (the paper's own data still do not exclude it and the paper does not discuss it) |
| 3 | Noise argument on the ratios did not say that a noise-level denominator favours a lower bound | added | group_C.md, 06_synthesis.md | C-02 | no |
| 4 | Paper's stated reason for the DFT evaluation regions not addressed | added | group_C.md | C-05 | no |
| 5 | Support in [35] for a separate mode near 3.5 THz not weighed | added | group_E.md, 06_synthesis.md | E-03 | no |
| 6 | Claim text not verbatim | "the" restored | 02_claims_registry.md, claims.json | E-01 | no |
| 7 | Wrong page or reference list | E-04, E-05 to p. 4; B-04 cited reference; H6 location; one paraphrase shown as a quotation | 00_extraction.md, 02_claims_registry.md, group_E.md | E-04, E-05, B-04 | no |
| 8 | Two citation verdicts in one field | single rubric value | 04_references/ref_35.md | E-04 | no |
| 9 | References mentioned without a table entry | C-012 to C-052 added as unverified | citations.json, 06_synthesis.md | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [34] is one of the references the paper cites for B-03, B-04 and B-05 (the review's verdicts there rest on [30], [31] and [33], which were opened). [21], [22] are cited by the paper for F-03 (Supported only as a stated possibility, confidence Low). [48] is one of three references for D-02 (Cannot Evaluate). The remaining unverified entries are background references on which no verdict rests.
