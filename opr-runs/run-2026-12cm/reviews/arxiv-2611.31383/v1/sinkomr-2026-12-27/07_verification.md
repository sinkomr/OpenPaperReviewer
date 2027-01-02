# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All eight records match on identifier lookup (verify_citations.py). No source has an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-008 (8 sources). C-001 and C-002 quotations and the statements resting on them were checked in the preprint text. C-003 was upgraded from abstract to full text (arXiv:1710.06966v3). C-004 and C-005 remain at abstract level; no open copy was found, and the statements resting on them are within what the recorded quotations and abstracts say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: model fields | A0 = 3, 6, 10 = 12.6, 25.1, 41.9 MV/cm | 12.6, 25.2, 42.0 | E = A0 × 0.164 V / 3.9 Å | yes |
| D-03: internal and vacuum | 45 → about 25; 41.9 ← 76; 16 → 8.8; 30 → 16.5 MV/cm | 24.8; 76; 8.8; 16.5 | factor 0.55 (SI 10) | yes |
| D-03: doublon increase at A0 = 6 | about 0.1 | about 0.095 | Fig. 4b, n from about 0.03 to 0.125 | yes |
| D-03: HH19 shift at 30 MV/cm | about 0.2 eV | about 0.19 eV | Fig. 1d | yes |
| B-01: phase and shift | 0.3–1.2 rad; 1.3–16 meV per order | 0.29–1.20 rad; 1.3–16 meV | independent script; ħΔφ/τ, τ = 50–150 fs | yes |
| B-01: plasma energy from nc | 1.0–2.0 eV for m* 0.5–1 | 1.9, 1.3, 0.9 eV for m* 0.5, 1, 2 | n = 1.27 × 10^21 cm^-3 | mass range corrected |
| B-01: metallized skin depth | 0.1–1 µm | 0.06–1.1 µm | c / (ω Im N) as field depth | corrected |
| B-01: observed shift per order | 3 (HH5) to 14 meV (HH19) | same | 0.27/19; Fig. 1d for HH5 | yes |
| E-01, I-3: dephasing rate | ħαN ≤ 0.44 and 0.85–0.94 eV | formula gives that; plotted T2/T gives total ħ/T2 of 0.14–0.58 eV | ħ/T = 0.026 eV; Fig. S30 | corrected |
| E-01: band width (Fig. S28) | "order 8th = 2.4 eV" | 1.2 eV per band; 2.4 eV interband span | Fig. S28 | corrected |
| F-02 and A-05, random checks | 100 fs envelope; α5 = 4.8 | same | SI 16, Fig. 1 caption | yes |
| B-06, random check | 11-photon crossing at 22–24 MV/cm; ≤ 38 meV | same | SI 13 | yes |

## 3. Quotations

All 31 claim texts were matched against the paper text: 25 exact, 5 as words only, 1 not found. The Major and Contradicted claims among these (B-02, E-01) were checked by hand and are verbatim apart from line breaks and symbols. C-04, not found by the match, was checked by hand and is verbatim. A-01, A-05 and B-05 (words only) were not checked by hand.

## 4. Consistency

build_claims.py reported no difference in verdict, severity or confidence between blocks and claims.json after rebuilding. The synthesis table was updated for E-01, E-02 and F-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Fig. S16 shows no drive shift; SI 12 gives under 2.8 meV | partly | answered with evidence: reflected phase under the same parameters added; verdict and severity kept | — |
| B-02 | CEP and propagation are handled; semiconductors show no shift | yes | none | — |
| D-03 | ED gates at A0 = 6, the top experimental internal field, and carrier densities agree | partly | answered with evidence: Fig. S24 still shows trailing-edge emission at A0 = 6, and the onset range is A0 of 2–4; kept | — |
| D-04 | SBE runs with a gate blueshift (Fig. S33) | yes | none | — |
| G-01 | The shift tracks the photoexcited state whatever its cause | yes, narrower form stated | none | — |
| E-01 | The golden-rule estimate makes α a per-carrier coupling, and 4.4–8.5 eV does exceed the band width | no | verdict lowered (Contradicted to Partially Supported), severity lowered to Minor | SI 17.3 golden-rule step; Fig. S28: the literal statement holds, the rates are what need qualifying |
| E-02 | The required coupling is beyond any weak-coupling value | no (rested on E-01) | basis redone; severity kept, confidence lowered to Medium | — |
| F-02 | Fig. S20 shows the chirp growing with wavelength | no | verdict lowered (Unsupported to Partially Supported); severity kept | Fig. S20 and SI 15.2: the outcome is simulated, the stated reason and crossover balance are not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 treated the per-carrier coefficient as an error and misread the band width | Rewritten; rates read from Fig. S30 | group_E, synthesis, methods | E-01, E-02 | E-01 yes |
| 2 | E-02 was blocked by E-01 | Basis redone on the dephasing rates; block removed | group_E, synthesis | E-02 | no |
| 3 | F-02 did not credit Fig. S20 | Narrower established statement given | group_F, synthesis | F-02 | yes |
| 4 | B-01 did not quantify the reflected phase; mass range and skin depth off | Added and corrected | group_B, synthesis | B-01, B-02 | no |
| 5 | D-03 did not note trailing emission at A0 = 6 or th ≈ 0.6 eV in the ED | Added | group_D, synthesis | D-03 | no |
| 6 | C-003 at abstract level; verification line "partial" although all sources are confirmed | Full text read; line set to all | citations.json, run.json, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004 to C-008 were read at abstract level only.
