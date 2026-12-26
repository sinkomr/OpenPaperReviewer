# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's outputs, not the reasoning behind them)
Web access: yes (only the record lookup used it; sources were re-read from the copies downloaded in Phase 4)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Kitagawa et al., review [20] | full_text (preprint) | error in the review's use | unsupported (in part) | The same preprint reports processed forms (thin films, wires) of the first alloy above 10⁵ A/cm², which D-04 and ref_20 had not allowed for. D-04 re-judged; source kept |
| C-007 | Ref. [75] | metadata | could not open (not attempted beyond the record) | — | added to the table as unverified; no verdict rests on it |
| C-008 | Recalled handbook values | none | could not open (no work named) | — | added as unverified; reliance reduced (see corrections) |

Valid: C-001 to C-006 (6 sources; C-003 valid for every other use). Passages re-read: Cook toughness values, processing and grain size; Sharma's "exceeds" sentence; Kitagawa's as-cast, annealed and pinning-form passages; Seki's as-cast Jc; Jacko's a_TM and a_HF; Jangid's Hc2 and McMillan formula. Record lookup: C-001, C-002, C-003, C-006 match; C-004 and C-005 differ only in year (preprint 2023 and 2008, journal 2024 and 2009); [75] record found (Nature 2026).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 ΔM at 0, 1, 1.5, 2 T | 3.23, 2.82, 2.14, 1.54 ×10³ emu/mol | 3.19, 2.80, 2.15, 1.57 ×10³ | marker positions taken from the vector graphics of Fig. 6a, independently of the earlier reading | yes |
| D-01 conversion | Jc = 21.7 ΔM | 21.67 ΔM | V = a³N_A/2 = 11.08 cm³/mol; 20(ΔM/V)/[0.1(1 − 1/6)] | yes |
| D-01 Jc from loop | 7.0, 6.1, 4.6, 3.3 ×10⁴ | 6.9, 6.1, 4.7, 3.4 ×10⁴ | as above | yes |
| D-01 Fig. 6b | 48, 23, 16.5, 12 ×10⁴ | 48.4, 23.1, 16.5, 12.1 ×10⁴ | vector markers, log axis | yes |
| D-01 ratios | 6.9, 3.8, 3.6, 3.6 | 7.0, 3.8, 3.6, 3.6 | quotient | yes |
| D-01 largest jump | ≲1.2×10⁵ | 1.10×10⁵ (same field), 1.18×10⁵ (peak to trough) | 21.67 × 5.07 and 5.44 ×10³ | yes |
| E-02 A/γ² | 45.5 | 45.50 | 8.1279×10⁻⁴ / (4.2264×10⁻³)² | yes |
| E-01 phonon term at 50 K | 1.6 vs AT² 2.0 µΩ cm | 1.62 vs 2.03 | Bloch-Grüneisen n = 3, Θ = 260 K, scaled to a 22 µΩ cm rise at 300 K | yes |
| C-03 McMillan λ | 0.80 | 0.795 | ln(249/11.165) = 3.105; (1.04 + 0.13·3.105)/(0.919·3.105 − 1.04) | yes |
| C-03 paper's route | 1.07 | 1.07 | Eqs 16, 18 with ω_ln = 115 K | yes |
| B-04 orbital limit | 5.92 T | 5.92 T | 0.693 × 1.11 × 7.7 | yes |
| B-04 GL at t = 0.33 | 5.74 T | 5.74 T | 7.14 (1 − 0.109)/(1.109) | yes |
| B-08 χ ratio | 3.6 | 3.57 | 3.15 / (11.08/4π) | yes |
| A-04 | ΔS 1.275 R, VEC 4.70 | 1.275 R, 4.70 | nominal composition | yes |

`figures/jc_check.png` was opened and matches the table. Figs 3a, 4, 5b, 6, 7a and 8 were looked at again.

## 3. Quotations

All 44 claim texts were matched against the paper's text by script: 38 exact. The six not matched (B-05, B-08, B-09, C-01, C-04, E-01) were checked by hand in the layout text and are verbatim apart from line breaks, hyphenation and an interleaved equation.

## 4. Consistency

After the changes below, `claims.json` was rebuilt from the registry and blocks, and the synthesis table was edited to match. No other differences. The stated citation verification ("partial") did not follow from `citations.json`, which then held only confirmed entries; the review did rely on or name unlisted material (ref. [75], recalled values), now listed, so "partial" stands.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | A different sample dimension or a plotting normalization explains the factor | yes (I-1) | wording on normalization softened | — |
| D-02 | The record is meant for single-phase alloys (p.10 "pure-phase"), so NbScTiZr does not count | partly | added to I-1; the record still fails because it rests on D-01 | — |
| D-03 | The widest flux-jump excursion reaches 10⁵ | yes (≲1.2×10⁵, not a critical-state width) | none (Major) | — |
| D-05 | A slip in one sentence; abstract and figure indicate grain-boundary pinning | no | severity Major → Minor | Abstract ("strong vortex pinning at grain boundaries") and Fig. 6 inset (h^1/2(1−h)^2): correcting p.10 leaves every conclusion as written |
| D-06 | Peak position and curve match surface pinning | yes | none (Major) | — |
| D-07 | The text says "could enhance" and "likely responsible" | yes | none (Critical): the abstract asserts a basis, and no narrower form has a test behind it. A judgement another reader could rate Major | — |
| E-01 | The T² curve fits; a wider window fixes A | now added | severity Major → Critical: by the rubric's test, if A is not an electron–electron coefficient the headline claims E-02 and E-03 do not stand | — (raised) |
| E-02 | "Near the heavy-fermion line" on a log plot; disorder caveat on p.10 | yes | none (Critical): the abstract ignores the caveat, and A is not isolated | — |
| E-03 | The paper itself offers disorder and phonons as the origin | yes | none (Critical): the abstract and conclusion still claim correlations | — |
| B-04 | GL is a standard extrapolation | yes | none (Major) | — |
| C-02 | A single s-wave gap fits well | yes | none (Major): isotropy is in the headline and untested | — |
| C-03 | Jump and gap ratio independently show coupling above weak BCS | yes | none (Major): the headline number depends on the route | — |
| F-06 | 0.086 Å exceeds the 3d alloys in Fig. 8b | partly | none (Major, borderline): it is about half of several refractory alloys there | — |
| G-01 | The composition is known to be tough; p.3 says the ingot was hard | partly | remark on "hard" added to G-01 | — |
| G-02 | The source's abstract reads the same way; no conclusion uses the range | partly | severity Major → Minor | p.2 (596 MPa at room temperature) and the Conclusion, which states robustness with no temperature range; G-01 carries the substantive gap |
| G-03 | Superconductivity and pinning are shown | yes | none (Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged as if the sentence said "as-cast"; processed forms reach 10⁵ | Partially Supported, confidence Medium | group_D, ref_20, 06, claims.json | D-04 | Contradicted → Partially Supported |
| 2 | Severity of D-05 | Minor | group_D, 06, claims.json | D-05 | no |
| 3 | Severity of E-01 | Critical | group_E, 06, claims.json | E-01 | no |
| 4 | Severity of G-02 | Minor | group_G, 06, claims.json | G-02 | no |
| 5 | B-05 rested on "recalled" WHH theory | argument now rests on the paper's own Eq. 5 and p.6 | group_B | B-05 | no |
| 6 | E-02 (Critical) used a recalled γ for Nb | replaced by the paper's Fig. 7a | group_E | E-02 | no |
| 7 | C-03 used a recalled McMillan formula | tied to an opened preprint (C-006) | group_C, citations.json | C-03 | no |
| 8 | Recalled constants and ref. [75] not in the citations table | added C-007 and C-008; A-04 shown not to depend on them | group_A, 01, citations.json, 06 | A-02, A-04, A-07 | no |
| 9 | D-02 block referred to "the same group" | refers to the cited work [19] | group_D | D-02 | no |

Final sweep: no source was found nonexistent or misattributed; the one use corrected (C-003 for D-04) was searched for in every phase file and updated.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref. [75]; only the note that it was not opened); C-008 (recalled lattice constants for A-02, melting points for a side remark in A-04, Ti 2p splitting for A-07). No Contradicted verdict or Critical severity rests on either.
