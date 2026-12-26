# Verification log

Done in a fresh context: yes
Web access: yes

Scope of this phase: record lookup for every identified source, support checked against the Phase 4 downloaded copies, recalculation of the review's numbers, re-reading of Figs. 3, 4 and S1 from 600 dpi renders, and a defence pass on the Major findings.

## 1. Sources

Sources with an error, or not opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Aamir et al. | full_text | error | misattributed (year given as 2025; the record read is 2023) | patched: cited as arXiv 2023 |
| C-015 | McEwen et al. 2021 | metadata | could not open (not attempted) | — | P-15 stays unverified judgement |
| C-016 to C-027 | Core checklist card benchmarks | metadata; C-025 has no identifier and only its URL is listed | could not open (not attempted) | — | unverified; no finding rests on them |
| C-028 to C-030 | Refs. [21], [24], [26] | metadata | could not open (not attempted) | — | unverified; D-04 rests on C-005 |

Valid: C-001 to C-009, C-012 to C-014 (12 sources). C-003 is abstract only. The quotations in `citations.json` were matched against the copies downloaded in Phase 4 (C-003: the OpenAlex abstract). Record lookup: 27 matches, 1 mismatch (C-011), 1 without identifier.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, C-06 | correction gives (p_out − p_ref)/(1 − 2p_ref) | same | assignment m(q) = e0 + q(1 − e0 − e1); calibration points m(p_ref), m(1 − p_ref); (m(q) − m(p))/(m(1−p) − m(p)) = (q − p)/(1 − 2p); numeric check 0.00304 both ways | yes |
| Topic 1 | F = [p(0\|0) + p(0\|1)]/2 | same | normalised Choi states: Tr J_id² = 1/2, Tr J J_id = [p(0\|0) + p(0\|1)]/4 | yes |
| C-07 | F = 1.049 | 1.0490 | amplitude damping γ = 0.1 against identity: 0.9493/0.905; two zero eigenvalues | yes |
| C-01 | 50 and 41 mK; 35 mK ↔ 0.27 % | 50.2, 41.2 mK; 0.271 % | hf/k = 206.8 mK; T = (hf/k)/ln((1−P)/P) | yes |
| C-03 | 0, 29.8, 33.2, 35.5, 37.3 mK | 29.8, 33.2, 35.5, 37.3 | P = k/1024; points re-read at 24.7 and 21.4 mK | yes |
| C-04 | 29.6 ns; delay 27 and 31 ns | 29.55 ns; 27.4, 31 ns | 1/(4 × 8.46 MHz); divided by √2 for 2g↔1e | yes |
| A-06 | 3.46, 4.03 GHz; Γ 0.003, 0.905 MHz; R between 4 and 1: 1.40, 1.52 | same | independent node-basis eigenvalue solve of Table S1 and Eq. (S3), Cr scanned 0–30 fF; no Cr gives both rates | yes |
| D-01 | ≥ 44 mK; ≤ 35 mK | 44.4, 35.3 mK | 0.94 % at 4.309 GHz; 0.66 % at 3.687 GHz | yes |
| D-02 | 30.0 mK | 30.0 | 35 × 3.687/4.309 | yes |
| B-01 | mean 45, s.d. 21, ±22 µs; 28 %; about a fifth | 45.2, 21.5, ±22.6; 27.9 %; 23 % | Table S3; 2.571 × s.d./√6 | yes |
| B-03 | 3–4 × 10³ s⁻¹, 240–350 µs | 2.9–4.2 × 10³ s⁻¹, 237–349 µs | (g/Δ)² × 2πΓ, both modes | yes, to the rounding given |
| Fig. 4(b) readings (C-05, C-08) | large-n ε 0.002–0.006 | about 0.0028–0.0052 | re-read at 600 dpi | no, corrected |
| Fig. 4(c) (C-10) | 0.07 at n = 1; two points at n = 6 (0.019, 0.19) | same | re-read at 600 dpi | yes |
| C-10 | amplitude offset "0.4 %" | about 6.6 MHz of detuning | 177 MHz / (0.227 − 0.2) × 0.001 | framing corrected |

## 3. Quotations

All 25 claim texts were matched mechanically: 22 exact, 1 as words only (D-04, citation numbers), 2 not found (C-04, C-09). Those two and D-04 were compared by hand and are verbatim; both of the former run across a page break. The outlook passage quoted in B-01 was checked (p.5).

## 4. Consistency

`claims.json` was built from the registry and blocks. C-10's confidence was changed in both its block and the synthesis table. No other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | Tq is stated to include a fixed measurement offset, so it is a comparison; the bootstrap median handles sampling | yes | none; severity Major stands | — |
| C-05 (Major) | One qubit, small errors, same reset before calibration and tomography, so consistent (p.13) | yes, via C-06: consistency is what makes a common residual cancel | none; Major stands | — |
| C-06 (Major) | The bias is small | yes: small in absolute size, not against 0.0028 | none; Major stands | — |
| C-10 (Major) | n and T are also scanned; 6.6 MHz is comparable to the coupling, not a trivial offset | partly | amplitude offset restated in MHz; confidence High → Medium; Major stands (one offset and sign per pulse parameter) | — |
| B-01 (Major) | Simulated Purcell limit > 300 µs; the drop near the mode is not Purcell by Fig. S1 | the second point was not | added Fig. S1 and the p.5 outlook to the block; Major stands (power of the comparison) | — |
| D-05 (Major) | The paper calls it extensible and lists open challenges (p.5) | no | added the passage; Major stands because the abstract states a practical large-scale solution regardless | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Large-n ε range misread | 0.003–0.005 | group_C, 00_extraction | C-05, C-08 | no |
| 2 | "one small offset", "0.4 %" (a percentage of an arbitrary flux-bias value) | offset given as about 6.6 MHz | group_C, 06_synthesis | C-10 | no; confidence lowered |
| 3 | T1 drop near the mode used without noting that Fig. S1 does not predict it | added, with the p.5 decoherence caveat | group_B, 06_synthesis | B-01 | no |
| 4 | "low error needs about 10 rounds (about 3 µs)", contrary to Fig. 4(b) | 10 rounds is the 0.0028 setting; about 0.004 at 5 rounds, T = 200 ns | group_D, 06_synthesis | D-05 | no |
| 5 | Ref. [27] said not opened, but it is C-006, read as a preprint | D-04 and references section corrected | group_D, 06_synthesis | D-04 | no |
| 6 | Blocked by listed where the claim fails on its own evidence | lines removed (Depends on kept in the registry) | group_C, group_D | C-11, D-02, D-05 | no |
| 7 | 10-round tomography duration set against the 2 µs statement, which concerns the temperature | reworded | 06_synthesis | C-11 | no |
| 8 | Circuit solve said to reproduce frequencies without qualification | qualified (simulated values, charging-energy correction, not both rates) | 06_synthesis | A-05, A-06 | no |
| 9 | Aamir et al. year | 2023 (arXiv) | 06_synthesis, citations | — | no |
| 10 | Garbled source quotation for Reed et al. | clean substring | 04_references/ref_17 | B-03 | no |

Final sweep: after corrections, no use of the wrong year for C-011 or of the other corrected statements was found in the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (checklist item P-15, leakage, unverified judgement); C-016 to C-027 (checklist card benchmarks; no finding); C-028 to C-030 (named in D-04 as not opened; no finding). C-003 was read as an abstract only (D-03, Supported, Medium). Preprint versions were read for published sources.
