# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Pillet et al., Nat. Phys. 6, 965 (2010) | full_text | error | unsupported | patched: D-02 and D-03 had applied its loops (energy against gate voltage) to a gate–phase ring; wording narrowed, verdicts stand |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). Record lookup: all 8 match (authors, title, venue, year). All 8 recorded quotations were matched mechanically to the arXiv text read. C-005, C-007, C-008 at the level recorded (abstract); published versions not opened for any source.

Refs. [13] and [29], on which A-04 rests, were read in their text. [13] (arXiv:1211.3954) reports a phase-induced singlet/doublet transition by tunnel spectroscopy, crossings at φ = π ± δφ/2 for U ∼ Δ, and Γ_S ≳ U. [29] (arXiv:2101.09706) reports flux control of parity, a zero-bias crossing at π at zero field that splits with in-plane field, and a zero-bias map against φ and B∥ (its Fig. 4(e)). Both support the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-2 | Γ/U ≈ 1.8–2.4 for Δφ 0.27π–0.37π | 1.70–2.38 for 0.27π–0.38π | ξ = 0, doublet when Γ·|cos(φ/2)| < U/2, so Δφ = 4 arcsin(U/2Γ) and Γ/U = 1/(2 sin(Δφ/4)); Fig. 4(a) maxima 0.82π and 1.20π give 0.38π | No; corrected to 1.7–2.4 |
| G-02 | device B axis: 2π ≈ 0.072 mT | 0.0720 mT | Fig. 8 raster: 148 px per 0.02 mT; 0 to 2π spans 533 px | Yes |
| G-02 | window under half a period if the period is 0.16 mT | 0.44 | 0.070 / 0.16 | Yes |
| G-02 | loop area ≈ 29 µm² for 0.072 mT | 28.7 µm² | 2.07e-15 Wb / 0.072e-3 T | Yes |
| G-02 (new) | best period 0.07–0.08 mT; 0.16 mT two to three times worse | see calculation | inner resonance of Fig. 8(a), thresholds 0.025–0.035, both signs, free period: E² = a² + b² sin²(π(B−B0)/T): best 0.08, rms 1.5–2.0 µV, against 3.2–3.8 µV at 0.16; E = c + d sin²: best 0.072, rms 1.4–1.9 µV, against 4.6–5.5 µV | New |
| C-02 | 0.172 mT, 7% | 0.1723 mT, 7% | 2.07e-15 / 12e-12; 0.16 against 0.172 | Yes |
| E-03 | threshold Γ/U = 1/(2 cos(φ/2)) | same | E_d = U/2 at ε = −U/2 | Yes |
| D-01 | same separation 0.27π in two scans | 0.28π and 0.27π | 1.13−0.85; 1.12−0.85 | Within ±0.03π; wording adjusted |
| F-02 | about 0.08π per 100 mT | 0.072–0.080 | end points (0.77−0.41)/5 = 0.072; stated fit 0.080 (all readings, not re-derived) | Approximately |

## 3. Quotations

All 30 claim texts matched mechanically against the paper text: 29 exact. G-01 differs only by a line-break hyphen ("phaseinduced" in the extraction), checked by hand. A-02 is quoted with a marked omission. The quotations from the paper in the G-02, E-05 and A-04 blocks were checked against the text.

## 4. Consistency

claims.json rebuilt from the registry and blocks. No verdict, severity or confidence differed between blocks, synthesis Appendix A and claims.json after repair. The A-02 summary line was garbled ("all fields-free settings") and was rewritten.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The paper claims no priority; it cites [13] and [29] for parity transitions, their signature and phase-dependent spectra | yes ('complementary' noted) | none; added that [29] also mapped the field dependence. Re-rated Major: the statement of what is new must be narrowed | — |
| D-06 | No crossing at φ = 0 over 0.5 V and smeared diamonds show strong coupling; [13] uses the term qualitatively | yes | none. Re-rated Major: a headline claim that stands only in narrower form, since the paper itself defines the regime as Γ > U | — |
| G-02 | Fig. 8(a) shows turning points at both ends and the centre: one full period, converted as in the main text | no (review said nothing in the paper decided) | answered partly with a fit; verdict Unsupported → Partially Supported; severity Major → Minor | Appendix C, Fig. 8(a): the resonance shape favours the drawn axis over a 0.16 mT period. Every conclusion, from device A and the recurrence in device B, stands; what is missing is the stated period or loop area |
| G-03 | Two crossings and two gate loops are plainly reproduced | yes for the pattern | severity Major → Minor | Appendix C, Fig. 8(b),(c): replication of the pattern; the remaining caveats (phase scale G-02, regime D-06) are a clarification and a finding already carried by D-06 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-02 overlooked that the Fig. 8(a) dispersion bears on the period | block rewritten; finding I-3 moved from Major to Minor points | group_G, 05_methods, 06_synthesis, claims.json | G-02 | Yes: Partially Supported, Minor |
| 2 | G-03 rated Major on the same ground | re-rated; blocked by G-02 and D-06 | group_G, 06_synthesis, claims.json | G-03 | Severity only: Minor |
| 3 | Γ/U range and Δφ upper value slightly off | 0.27π–0.38π, 1.7–2.4 | group_D, 06_synthesis | D-06 | No |
| 4 | Loops of C-006 applied to the gate–phase ring | wording narrowed; C-006 marked corrected | group_D, ref_12, citations.json, 06_synthesis | D-02, D-03 | No |
| 5 | Methods Topic 3 implied [13] extracted Γ from data or fit | states that [13] gives U, Δ and a bound Γ_S ≳ U | 05_methods | — | No |
| 6 | A-02 summary garbled; D-01 separation wording | rewritten | group_A, group_D, claims.json | A-02, D-01 | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the form that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Cited paper references not opened ([18]–[20], [37], [38] and most background) carry no verdict.
