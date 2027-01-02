# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Spiecker et al. 2024, Ref. [42] | metadata | could not open (full text not sought) | — | kept as unverified; C-02 verdict does not rest on it |
| C-010 | Phillips 1987, Ref. [43] | metadata | could not open (no open copy found in Phase 4) | — | kept as unverified; no verdict rests on it |
| C-011 | Anderson et al. 1972, Ref. [44] | metadata | could not open (full text not sought) | — | kept as unverified; no verdict rests on it |
| C-012 | Burnett et al. 2019, Ref. [4] | metadata | could not open (record and correction notice only) | — | kept as unverified; no claim leans on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). The record lookup matched all 12 entries. For C-001 to C-007 the recorded quotation was found in the arXiv text. For C-001 the fit law, Eq. (1) and Fig. 3c were read again. For C-007 the further statement used in E-06 (a better qubit can make long-lived TLSs visible) was found in the source. C-008 had no reference file; the passage quoted was read in the arXiv text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1: qubit-limited full width | 21 kHz (16–32 kHz) | 21.2 kHz (15.9–31.8) | 1/(π × 15 µs); 1/(π × 20 µs), 1/(π × 10 µs) | yes |
| D-05, I-1: on-resonance exchange time | 13 µs | 13.2 µs | 2g²/Γ with g = 2π × 8e3 s⁻¹, Γ = 6.67e4 s⁻¹ gives 7.6e4 s⁻¹ | yes |
| D-05, D-03: rate from p. 11 dip | about 70 µs | 70.6 µs | 1/(1/33 − 1/62) | yes |
| D-03: g from area | 7.5 kHz | 7.47 kHz | g² = (π/2) × 1.42e4 × 1.0e5 = 2.22e9 s⁻² | yes |
| E-02: exponent 1.44 | 11 ms, 21 ms | 10.6 ms, 21 ms | 1 µs × 625^1.44; 1 µs × 1000^1.44 | yes |
| E-02: exponent 2 | 0.4 s, 1 s | 0.39 s, 1.0 s | 1 µs × 625²; 1 µs × 1000² | yes |
| E-02: anchor g = 1 MHz | 1–40 ms | 1.0–40 ms | 125^1.44, 200^1.44, 125², 200² µs | yes |
| E-03: lifetime ratio | 2.6 (3.3 with frequency), against 13 | 2.56; 3.3 to 5.6; 13.3 | (8/5)²; × (3.948/3.044)^n, n = 1 to 3; 4/0.3 | partly: frequency factor is convention-dependent, corrected |
| A-01 | 3.14, 3.97 GHz | 3.136, 3.971 GHz | √(8 E_J E_c) − E_c | yes |
| A-03 | half the standard shift | half | α → ∞ gives Ω²/(8πΔ) against Ω²/(4πΔ) | yes |
| A-05 | 3e-7; 33 mK | 3.0e-7; 32.7 mK | e^(−0.150/0.010); 0.150 K / ln 99 | yes |
| D-02 (sample) | 8.5 kHz at T2 = 20 µs | 8.45 kHz | 5 × √(20/7) | yes |
| E-04 (sample) | 6–80 and 60–800 times | 6–80, 60–800 | 0.3 and 4 s over 50 ms and 5 ms | yes |
| Topic 4 (sample) | about 100 kHz | 100 kHz | 2e-3 × 50 MHz | yes |

The Phase 3 refit of digitised points (D-01, D-02) was not repeated; no Major or Contradicted finding rests on it.

## 3. Quotations

All 30 claim texts were matched against the paper's text: 29 exact. D-04 was not matched because a figure splits the sentence on p. 2; checked by hand in the layout text, it is verbatim. The quoted phrases in I-1 and D-05 agree with p. 4 and the Fig. 4 caption.

## 4. Consistency

No claim differed in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json`. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Major) | With δ in MHz and Γ = 0.067 µs⁻¹, Eq. (1) has a full width of 0.13 MHz, so 0.1 MHz is close; or Fig. 4a is saturation-broadened | partly (saturation only) | answered with evidence: mixed units; the peak rate and the p. 11 on-resonance trace do not depend on the width | — |
| D-06 (Major) | The text says "suggests", and dephasing is to be measured directly (p. 5) | yes, in the D-06 block | none. The conclusion still calls the objects a coherent memory channel, and the width cannot carry that | — |
| E-02 (Major) | The standard model allows any small tunnel splitting, and an ideal S⁻² law reaches seconds | yes, E-01 and E-02 | none. The written extrapolation starts from Ref. [45], whose fit gives 10–20 ms; "can account for" needs a calculation the paper does not give | — |
| E-03 (Major) | The wording is only "consistent with", and the same sentence asks for further tests | partly | none. The further work named is about microscopic origin, not about whether three objects show a scaling; the statement survives only as an ordering of three cases | — |

Severities re-rated on the rubric's tests: D-05 and D-06 stay Major (the coherence conclusion must be weakened), E-02 and E-03 stay Major (a conclusion about the tunneling model needs evidence it lacks; the compatibility statement E-01 survives). No headline claim fails.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Frequency factor in the g⁻² ratio given as a single value (3.3) | range 3.3 to 5.6 | group_E.md, 06_synthesis.md | E-03 | no |
| 2 | Extrapolation from Ref. [45] described as "tens of milliseconds" though the stated values are 11 and 21 ms | "about 10–20 ms"; added the source's average near 10 MHz | group_E.md, 06_synthesis.md | E-02 | no |
| 3 | D-05 did not answer the unit-convention reply and leaned on the p. 11 dip width against saturation | reply added and answered; the dip width marked as a rough check | group_D.md, 06_synthesis.md | D-05, D-06 | no |
| 4 | Refs. [4], [42], [43], [44] named by the review had no citation entry | added as C-009 to C-012, unverified | citations.json, 06_synthesis.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (C-02 notes that the fit follows the Solomon treatment of Ref. [42]); C-010 and C-011 (the paper's tunneling-model references, named as unread); C-012 (the correction notice on Ref. [4]). No verdict rests on any of them.
