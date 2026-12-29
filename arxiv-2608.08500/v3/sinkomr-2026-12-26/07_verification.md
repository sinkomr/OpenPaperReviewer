# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; source texts were the copies downloaded in Phase 4)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Ambegaokar and Baratoff 1963 | metadata | could not open | none | keep as unverified; π/2 limit used as textbook result |
| C-010 | Kulik and Omelyanchouk 1978 | none | could not open | none | keep as unverified; no identifier to look up |
| C-011 | Beenakker and van Houten 1991 | metadata | could not open | none | keep as unverified |
| C-012 | Beenakker 1991 | metadata | could not open | none | keep as unverified; D-12 does not rest on it |
| C-013 | Koch et al. 2007 | metadata | could not open | none | keep as unverified; EJ/EC arithmetic is standard |

Valid: C-001 to C-008 (8 sources). Records: 12 matched, 1 without identifier. Recorded quotations of C-001, C-002, C-003, C-005, C-006, C-007 and C-008 were found in the downloaded texts; C-004 (abstract) rests on the Phase 4 record. No open-copy search is logged for C-009 to C-013; no Critical or Major finding depends on their wording.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10 | Δ = 56.5 µeV; 532 µeV | same | 1.764 × 86.17 µeV/K × 0.372 K; × 3.5 K | yes |
| B-02, B-04 | IcRN 108, 89, 93, 109, 82, 58 µV | same | ISW × RN from Table 1 | yes |
| B-02, B-04 | ratios 1.91 to 1.02; 0.11 to 0.21 | same | IcRN / 56.5; IcRN / 532 | yes |
| B-02 (added) | EJ/kB ≈ 13 K | 13.4 K | ħ × 0.562 µA / 2e kB | yes |
| C-06 | d_eff 11.4 nm | same | 1.5 + 2 × 29 × tanh(10/58) | yes |
| C-06 | ΔB 80 and 10 mT | 79.7, 10.5 mT | Φ0 / (17.3 µm × d) | yes |
| C-06 | paths below 0.9 and 0.1 µm | 0.92, 0.12 µm | Φ0 / (1.5 T × d) | yes |
| B-06, D-12 | N 5.9e8; 67 units; τ 1e-7; 72 channels | same | kF = (3π²n)^1/3; A kF²/4π; 12.9 kΩ/192 Ω; /0.93 | yes |
| E-03 | 1.9 kA/m²; 69 fF/µm²; 3.9 µm²; 1.44 GHz; 3.1 GHz | same | J = I/A; εε0/d; A² = 50πe²/(Φ0 J C'); (2πJ/Φ0C')^1/2/2π; kB × 0.15 K / h | yes |
| C-05 | 0.083 T, 1.81 T, 0.69 T | same | Φ0/2πξ²; √12 Φ0/2πξt; Δ/√2 µB | yes |
| B-11 | Fig. 4b at 160 mT "about 0.65" | 0.63 to 0.75 µA at ±150 mT | read from Fig. 4b (21 mK) | no, corrected |
| Fig. 3, Fig. 4 readings (C-06, D-01, D-10) | no minima; 500 to 760 nA; 530 to 685 nA | confirmed | page images | yes |

## 3. Quotations

build_claims.py on 49 claim texts: 43 exact, 2 as words only (D-12, E-04), 4 not found (B-05, C-03, D-04, D-05). All six were compared by eye with the text; differences are superscripts, symbols and fraction layout. B-02's three-word quotation is verbatim in the Abstract and Conclusion; p. 2 reads "a strong Josephson coupling".

## 4. Consistency

claims.json rebuilt from registry and blocks after the changes. Synthesis Appendix A updated row by row. Group summary counts for A, B and E updated. No pre-existing mismatch was found in the rows behind Critical or Major findings.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The gap that governs the supercurrent is the junction's own; ISW vanishes at 0.37 K and the perpendicular field scale agrees with weakened superconductivity | partly | verdict lowered (Unsupported to Partially Supported); severity lowered (Critical to Major); confidence Medium | p. 3, assumptions (i) and (ii) and the B⊥ estimate; Fig. 4a. A narrower coupling statement survives, so the headline claim is not lost. The caveat is not repeated in Table 1 or the conclusion, so not Minor |
| B-04, B-10 | Same; the text says "estimated" | partly | verdict lowered to Partially Supported; severity stays Major | p. 3 and Table 1 caption: the values are correct for the stated gap, which is an estimate |
| B-03 | Zero-resistance current with temperature and field dependence is the usual evidence | yes | confidence High to Medium | — |
| B-06 | It is worded as an expectation and the conclusion leaves the nature open | no | severity Major to Minor | p. 5 "is expected to"; Conclusion, thickness studies "would help clarify the nature of these junctions". No conclusion depends on it |
| C-06 | Disorder or misalignment could hide interference | yes | none | — |
| D-03 | Worded as an attribution; field and temperature scales fit | yes | none; low-pass-filter source now described with its finite-dV/dI signature, absent here | — |
| D-10 | Saturation and field-induced rise at fixed bath temperature imply an effective temperature | yes (noise alternative) | none | — |
| D-12 | The curve does follow the data; τ carries no conclusion | no | severity Major to Minor | Fig. 4a; Abstract and Conclusion make no use of τ |
| D-15 | The closing sentence says only "unlikely"; finite dV/dI expected from a filter is not seen | partly | synthesis notes both; verdict and severity unchanged, since "ruled out" still stands in the text | — |
| A-05 | STEM shows continuous crystalline layers where imaged; ref. 16 adds a fuller material study; the sentence does not assert uniformity | no | verdict raised to Supported (severity none) | Fig. 1d and caption; p. 2, ref. 16. Uniformity is judged under B-03, composition under A-04 |
| E-02 | It says "potential route", and the paper says suitability is not established | no | verdict raised to Supported | p. 2, "suitability for qubits remains to be established through microwave-loss and coherence measurements" |
| E-03 | The claim is only about EJ/EC, which the review's own estimate confirms | no | verdict raised to Supported; frequency kept as a note | Conclusion; Table 1 (recomputation) |

Headline flags were left as registered (A-01, A-05, B-02, B-03, D-01, D-03, E-02).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Critical on a headline claim that survives in narrower form | B-02 re-rated; no Critical remains | group_B, synthesis, claims.json | B-02, B-04, B-10 | yes |
| 2 | Findings answered by the paper's own wording | A-05, E-02, E-03 to Supported; B-06, D-12 to Minor | group_A, B, D, E, synthesis, claims.json | A-05, B-06, D-12, E-02, E-03 | A-05, E-02, E-03 |
| 3 | Low-pass-filter source described without its dV/dI signature | nuance added | group_D, ref_34, synthesis | D-03, D-15 | no |
| 4 | Fig. 4b reading in B-11 | range corrected | group_B | B-11 | no |
| 5 | Ref. 16's 0.5 nm Si growth recipe not noted | noted | ref_16, synthesis | A-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 to C-011 (the π/2 and π limits, B-04), C-012 (the model form, D-12), C-013 (transmon relations, E-03). All are used as standard textbook results.
