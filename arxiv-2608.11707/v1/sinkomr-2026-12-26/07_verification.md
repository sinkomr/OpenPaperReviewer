# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error. C-005 stays unverified (record only); it supports only the remark that ref. [16] is, by its title, a review of two-dimensional transitions (F-03).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Goldman et al., Physica E 18, 1 (2003) | metadata | could not open | none | keep as unverified |

Valid: C-001 to C-004, C-006 to C-012 (11 sources). `verify_citations.py`: 12 records match; titles of C-002, C-004, C-011 and C-012 carry markup in the registry record and were compared by hand. C-001, on which the Contradicted verdict F-02 rests, was reopened here (abstract on OpenAlex, no open copy listed; a web search found no preprint). The other supporting quotations were taken from the Phase 4 record and not reopened; no Critical severity rests on an outside source alone.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-4, C-07 | 16.9, 17.4, 166 kΩ·nm | 16.9, 17.4, 165.6 | 90×188, 200×87, 9200×18 | yes |
| C-07 | Tc0 falls 13.5 K | 13.5 | 73.5 − 60.0 | yes |
| C-01 | ratios 2.2 and 2.16 | 2.22, 2.16 | 200/90, 188/87 | yes |
| C-06 | 3.7 times | 3.75 | 34.5/9.2 | yes |
| C-06 | slopes per K, 40–100, 100–200, 200–300 K | −0.0095, −0.0052, −0.0023 | Δln R/ΔT from 34500, 19500, 11600, 9200 Ω | corrected from −0.0097, −0.0051 |
| C-06 | slopes against 1/T | 38, 104, 139 K | Δln R/Δ(1/T), same points | corrected from 39, 102, 138 |
| C-06 | exponential plus constant | about 31 kΩ predicted at 40 K, 34.5 read | fit to 100, 200, 300 K: T0 = 84 K, B = 37 kΩ, constant 8.2 kΩ | added |

Figure readings rechecked on 300 to 600 dpi renders: contact positions in Figs. 1e and 4c (I3+ and V3+ on the top square, V3− and I3− on bare YBCO), Figs. 3a, 3d, 3f, 3g, 4a, 4b.

## 3. Quotations

All 33 claim texts match the paper's text (`build_claims.py --paper`). Quoted strings in the scrutiny blocks and synthesis were matched mechanically; the two misses were fragments picked up across separate quotation marks, not quotations.

## 4. Consistency

No disagreement found between blocks, synthesis table and `claims.json` before the corrections below; `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | The circuit zero (62.3 K for S3) is well below the YBCO arm's 78 K, so the circuit is not just reading YBCO | no | answered with evidence: a parallel overlayer cannot make a superconducting path resistive; the YBCO in the path differs from the arm shown. Severity kept | — |
| D-04 (Critical) | S3 behaves like S1 and S2, and S4 differs strongly, so the top layer matters | yes, D-04 and D-06 | none; resemblance is expected from the underlayer, and S4's normal state points to a different YBCO or contacts | — |
| E-01 (Critical) | Abstract and p. 13 offer only a scenario "consistent with" the data | no | answered: p. 12 asserts it, and data expected without it do not test it. Severity kept | — |
| E-02 (Critical) | S4's lower Tc0 and upturn show weakened pairing "to some extent" | yes, D-06 | none; no probe of pairing and no isolated 1.2 nm data | — |
| F-05 (Critical) | The bilayer does superconduct where the single 18 nm film does not | yes, D-03 | none | — |
| B-02 (Major) | Current does cross the interface | yes, strongest reading | none | — |
| B-06 (Major) | Three arms on one substrate share a growth run | partly | verdict lowered from Unsupported to Partially Supported; severity kept | Sec. 2.4, p. 5: arms share a run; the proximity test still fails |
| C-04, C-05 (Major) | 87 nm superconducts and 18 nm does not, as claimed | yes | none; one film each, data stop at 40 K, critical value not bracketed closely | — |
| C-07 (Major) | The 188 nm resistance is unreliable (connection problem, p. 8) | no | caveat added; a gradual disorder rise is still not shown. Severity kept | — |
| D-06 (Major) | S4's Tc0 is far below S3's | yes | none | — |
| D-07 (Major) | Injection would give Tc0 near 78 K and act more in thinner films (p. 12) | no | answered in D-07: assumes each YBCO matches Fig. 3d. Severity kept | — |
| E-03 (Major) | Localized pairs are a known route to such an insulator | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Circuit argument stated without its condition | Added: YBCO under and between the voltage probes must be superconducting | group_B, synthesis | B-02, D-03 | no |
| 2 | The sub-78 K bilayer Tc0 was not answered as a reply to the circuit finding | Answer added | group_D, synthesis | D-03, D-07 | no |
| 3 | Fig. 3a used without saying the top thickness is unstated | Said | group_B, synthesis | B-02 | no |
| 4 | Insulating control described as if it could show recovery | It only shows what the wiring gives | synthesis | D-03 | no |
| 5 | B-06 judged Unsupported although its block granted a narrower form | Partially Supported | group_B, synthesis | B-06 | yes |
| 6 | C-06 confidence too high for a sentence that may be loose wording; slopes slightly off | Confidence Medium; slopes recomputed | group_C, synthesis | C-06 | no (confidence only) |
| 7 | 188 nm low-temperature reading stated as 5 to 10 Ω throughout | About 0 to 10 Ω | group_C, synthesis | C-01 | no |
| 8 | Resistivity comparison omitted the 188 nm connection problem | Caveat added | group_C, synthesis | C-07 | no |
| 9 | E-01 did not mention the paper's "consistent with" wording | Added | group_E | E-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. [16]): only that it is not the torque study, judged from its title, with the torque result matched to ref. [18] by its abstract (F-03, Cosmetic).
