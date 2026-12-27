# Verification log

Done in a fresh context: yes
Web access: yes (publisher hosts and the cryocooler maker's site not reachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Wu et al., Small 2018 | metadata | could not open | none | stays unverified; A-05 does not rest on it |
| C-007 | SHI RDK-101D specification | none | could not open (host name did not resolve on retry) | none | stays unverified; E-01 is Minor, Low confidence |
| C-008 | Gurevich and Mints 1987 | metadata | could not open | none | stays unverified; D-02 rests on C-002 |
| C-009 | Viña et al. 2003 | metadata | could not open | none | stays unverified; no finding rests on it |
| C-010 | Carapella et al. 2010 | metadata | could not open | none | stays unverified; F-03 is Cannot Evaluate |
| C-011 | G. Hu et al. 2025 | metadata | could not open | none | stays unverified; F-02 rests on C-004 and the paper's reference list |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Their quoted passages were found in the text extractions of the opened sources. For C-001, the definition Ic+ ≠ Ic− and efficiency equation (7) were also read. For C-002, the statement that an overdamped characteristic is non-hysteretic (used for D-05) is in its introduction.

Record lookup (`verify_citations.py`): 10 matches, 1 without identifier (C-007). A repeat run at the end of this phase had one lookup fail; the first run stands. Sources C-008 to C-011 and C-006 were not retried beyond their records.

## 2. Numbers

Figure values were re-read from crops of Figs. 1, 3a and 4 rendered at 350 to 600 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | Fig. 4a switching 12.2, 12.2 mA; retrapping about 2 mA | +12.1, −12.0; −2.2, +2.1 | pixel positions against axis ticks | yes (within ±0.5 mA) |
| C-06, I-1 | Fig. 4c +11.5, −12.1; ∓1.2 mA | +11.5, −12.0; ∓1.1 | same | yes |
| C-04 | Fig. 4b switching ±4, retrapping ∓3 mA | +3.8, −3.9; −3.1, +3.0 | same | yes |
| C-04 | η(Mo, CCR) = 0.71 | 0.714 | (12−2)/(12+2) | yes |
| C-06 | η(NbN) = 0.84 | 0.84 | (11.5−1)/(11.5+1) | yes |
| C-04 | η(14 T) = 0.14 | 0.143 | (4−3)/(4+3) | yes |
| C-04 | polarity η = 0, ±0.03 and ±0.09 | 0.03, 0.09 | 0.71 mA / 24 mA; 0.71 mA / 8 mA | yes |
| C-05 | 77.5 %, 4.4 | 77.5 %, 4.44 | 0.55/0.71; 0.71/0.16 | yes |
| Topic 2 | η uncertainty ±0.06, ±0.1 | 0.062, 0.102 | δI = 0.5 mA on each current, in quadrature | yes |
| C-01, C-02 | R = 7.3 and 2.7 Ω, ratio 2.7 | 7.35, 2.73, 2.7 | 0.147/0.020; 0.0545/0.020 | yes |
| D-03 | retrapping 3.3 mA | 3.29 | 2 × √(7.3/2.7) | yes |
| E-04 | tape 69 K/W, Si 0.020 J/K, 1.4 s | 69.4, 0.0196, 1.36 | as in the block | arithmetic yes; inference wrong (see 6) |
| E-04 (new) | holder 5.5 J/K, 380 s | 5.50, 382 | 8933 × 385 × 1.6×10⁻⁶; × 69.4 | yes |

## 3. Quotations

All 33 claim texts were compared with the text extraction. 29 matched exactly. C-04 and C-05 differ only in how the extraction renders η and were checked by hand. D-04 and E-02 were missed only because of line-end hyphens and match after joining them. The quotations added in this phase (§3.2.4) match. Fig. 3a was viewed for the Contradicted verdict on A-04: the prominent peaks are marked MoO₂.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No claim differed in verdict, severity or confidence.

## 5. Defence pass

Each severity was re-rated on the rubric's tests. None was changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | §3.2.4 says the result is diode-like transport, not evidence that intrinsic critical currents differ between polarities | only in part | answered with evidence: §3.1 and §3.2.4 still state that switching currents differ between polarities; the figures show equal values | — |
| B-03 | "Asymmetry" in field means the two sides of one sweep | yes, I-1 | none | — |
| C-01 | The 14 T loop is plainly narrower | yes (narrower form kept) | none | — |
| C-02 | §2: same instruments and four-probe scheme | not explicitly | answered in the block: this does not fix tap positions or sample state, and R differs 2.7 times | — |
| C-03 | Same instruments; Fig. 4d may be a zoom; temperature is not an electrical condition | partly | none: the 4d trace itself ends at ±4 mA inside the frame and has one sweep | — |
| C-04 | η follows exactly from the paper's own definition | yes (numbers reproduce; the quantity is not a diode efficiency) | none | — |
| C-06 | Within one sweep the two sides differ | yes, I-1 | none | — |
| C-07 | The 4d trace has no switching jump, so the response has gone | partly | answered with evidence: V/I at 4 mA is about 15 Ω, below the CCR normal slope of about 65 Ω, so a switch at higher current is not excluded. Lowering to Major was considered and rejected | — |
| D-03 | Hedged as an attribution; heating is physically reasonable | yes (D-02 keeps heating as origin of hysteresis) | none | — |
| D-04 | The paper itself names sweep history | yes (narrower form kept) | none | — |
| D-06 | Narrowing of the loop with cooling shows a thermal role | yes (narrower form kept) | none | — |
| D-07 | "Asymmetry" is meant as diode-like appearance | yes, I-1 | none | — |
| E-02 | Exchange gas adds a heat path | yes (expectation, not measured) | none | — |
| E-04 | §3.2.5 states the model is qualitative, has no Joule source and omits helium flow | not explicitly | answered in the block: the Conclusion still relies on it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 1.4 s time constant was set against the minutes of Fig. 6 as a discrepancy. It omits the 4 cm copper holder, which through the tape gives about 380 s | Replaced with the holder estimate; the discrepancy is no longer claimed | 03_scrutiny/group_E.md, 06_synthesis.md | E-04 | no |
| 2 | The paper's own caveat in §3.2.4 against reading the asymmetry as unequal intrinsic critical currents was not addressed | Added with an answer | 03_scrutiny/group_B.md, 06_synthesis.md | B-02 | no |
| 3 | C-07 did not say why a smooth 4 mA trace cannot show that switching has gone | Added the V/I comparison | 03_scrutiny/group_C.md | C-07 | no |
| 4 | C-02 did not address the §2 instrument statement | Added one sentence | 03_scrutiny/group_C.md | C-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. [31] concerns MoO₂ by its title; A-05); C-007 (RDK-101D capacity and maker; E-01, synthesis §4); C-008 and C-009 (refs [32], [33], recorded as unread; D-02); C-010 (ref. [16], recorded as unread; F-03); C-011 (identity of ref. [15]; F-02). No Critical or Major finding and no Contradicted verdict rests on any of them.
