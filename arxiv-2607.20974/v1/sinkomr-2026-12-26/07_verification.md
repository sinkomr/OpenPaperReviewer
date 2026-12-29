# Verification log

Done in a fresh context: yes (a separate agent with the phase files and outputs, not the reasoning behind them)
Web access: yes

Numbers from figures were digitised again from the embedded images with new scripts; BCS curves, fits and the Eq. (7), Brandt and McMillan calculations were recomputed independently.

## 1. Sources

No source was found misattributed, nonexistent or not saying what the review attributed to it, and none could not be opened among those a Critical or Major finding rests on.

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-013, C-015 (11 sources). C-014 (McMillan 1968) stays unverified: abstract only, formula from recall; it affects only B-09 (Minor).

Record lookup: 11 matches, 1 mismatch (C-015: the lookup gives the arXiv year 2025; the 2026 journal reference is the paper's ref. [22], unchecked; noted in the table). C-009 has two published corrections, not opened. Quotations for C-001 to C-010 and C-015 were matched mechanically in the downloaded texts.

C-013 (the paper's ref. [23]) had been read only as an abstract, with no search for an open copy. Phase 7 found and read arXiv:1805.09811v2. It reports 2∆/kBTc = 3.51, which the review had missed (correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, Fig. 5a red curve at t = 0.4 / 0.8 | 0.99 / 0.34 | 0.994 / 0.335 | new digitisation | yes |
| E-02, Eqs. (5)–(6) at t = 0.8, 4.07 / 3.53 | 0.47 / 0.39 | 0.471 / 0.388 | new integration; dirty limit with 4.07 gives 0.52 | yes |
| E-02, red and green cross | t ≈ 0.72 | between 0.72 and 0.75 | column medians of both curves | yes |
| E-02, green curve against 3.53 | within ≈ 0.03 | ≤ 0.033 | t = 0.4–0.9 | yes |
| E-02, best s-wave fit to points | ratio 3.65, rms 0.07 | 3.68, 0.067 | 29 points, t = 0.40–0.96 | yes |
| E-01, Eq. (11) at t = 0.8 / 0.875 / 0.95 | 0.31 / 0.07 / 0.007 | 0.27–0.31 / 0.07 / 0.010 | ∆λ(3.8 K) ≈ 16 600 Å, not 17 800 | last value no |
| E-01, λ(0) needed | 160–590 nm; factors 2–9 | about 200 (t = 0.8), 330, 550 nm; factors 2–6 | λ0 = ∆λ/(ρ^(−1/2) − 1) | no; corrected |
| C-01, Fig. 3b curve at t = 0.45 / 0.6 / 0.8 | 0.87 / 0.69 / 0.37 | 0.871 / 0.687 / 0.372 | new digitisation | yes |
| C-01, fitted ratios, plotted points | 3.4, 3.3 | 3.44, 3.32 | 14 points each | yes |
| C-01, with quoted Hc1(0) | 3.2, 3.1 | 3.18, 3.10 | points × 102/110.08, 93/99.82 | yes |
| C-01, dirty-limit ratios | 2.2–2.6 | 2.22–2.62 | (∆/∆0) tanh(∆/2kT) | yes |
| C-01, rms misfit of 4.12 / 4.01 | 0.09–0.13 | 0.089–0.123 | | upper end corrected to 0.12 |
| D-03, Eq. (8), 181.8 nm, 4.12 | 30 Å, 89 Å | 30.0, 89.2 Å | | yes |
| D-03, amplitude factors | 1.4, 0.8 | 1.40, 0.81 | 29 points re-read from Fig. 5c | yes |
| D-03, R² amplitude only, 4.12 / 3.53 | 0.997 / 0.971 | 0.998 / 0.975 | | yes, within reading |
| D-03, R² with offset, 3.53 / 4.12 / 4.65 | 0.995 / 0.997 / 0.997; λ0 170–370 nm | 0.996 / 0.998 / 0.998; 172–369 nm | | yes |
| D-04, a + bT, a + bT², power law | 0.988, 0.994, n ≈ 3.4 | 0.990, 0.996, n = 3.35 | | yes |
| B-07, κ and λ from Brandt | 10.9, 7.6; ≈ 205 nm | 11.0, 7.8; ≈ 210 nm | full α(κ); the review had used α = 0.497 | no; corrected |
| B-06, diamagnetic limit at 10 Oe | −0.073 / −0.146 emu/g | −0.073 / −0.146 | density 10.90 g/cm³ | yes |
| A-05, Eq. (7) at 100 / 300 K | 78 / 145 µΩcm | 78.0 / 145.0 | | yes |
| A-03, B-04, B-09 | 9.5; 37.6 nm; 0.79, 0.87 | 9.5; 37.6; 0.79, 0.87 | | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 30 exact. B-04, D-04 and D-05 were checked by hand (split by a page break, a hyphenated line break and a figure); all three are verbatim.

## 4. Consistency

The synthesis table, scrutiny blocks and `claims.json` agree for all 33 claims after the corrections (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | Reading error, or a different Tc or gap function | yes: misfit far above reading error; points sit at T/Tc with Tc = 4.0 K | none | — |
| E-02 (Critical) | The curve is an adjustable fit, perhaps with another formula | yes: no s-wave curve, clean or dirty, crosses the 3.53 curve as drawn | none | — |
| E-03 | µSR (4.2) and λe-ph ≈ 0.91 support moderate coupling | partly; the contrary results were missing | verdict Unsupported, severity Critical: the headline rests on values not established, and earlier work is split | — |
| E-01 | Eq. (11) does reproduce the plot | yes: it does up to t ≈ 0.75 and fails above; now said | wording and numbers corrected | — |
| B-06 | Demagnetisation was applied but not described | yes | none | — |
| B-07 | κ = (Hc2/Hc1)^½ is a rough estimate | yes, GL relation given | numbers corrected | — |
| C-02 | The s-wave curve does describe the points | yes | none | — |
| C-03 | ρ0 ≈ 11 µΩcm makes the dirty limit likely | yes: no ℓ/ξ0 and a clean-limit formula | none | — |
| D-01 | G is an instrument constant | partly: a calibration still depends on sample dimensions; ref. [28] itself cites it from earlier work | answered with evidence | — |
| D-03 | The amplitude was a free parameter | yes: the text says λ(0) came from the critical fields | none | — |
| D-04 | The comparison as worded is true: BCS has the highest R² | partly | answered in the block; kept, because the abstract says ∆λ has no linear or quadratic dependence | — |
| D-05, E-05 | µSR and Andreev reflection also find an isotropic full gap | yes: the claims are about what these data show | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Outside evidence on coupling strength was one-sided: ref. [23] (3.51) and ref. [20] (weak-coupling specific-heat jump) were missed | Added; C-013 now full text; summary, I-1, I-2, sections 2, 6 and 9 updated | group_E, 06, citations, claims | E-03, E-05 | E-03: Partially Supported, Major → Unsupported, Critical |
| 2 | ∆λ near Tc read about 7 % high; λ(0) range and factors overstated | 0.01 at t = 0.95; 200–550 nm; factors 2–6; figure redrawn | group_E, 06, figure | E-01 | no |
| 3 | Figure caption compared squares with data points that are not drawn | Caption reworded | 06 | E-01, E-02 | no |
| 4 | κ and λ used the large-κ α | κ ≈ 11.0, 7.8; λ ≈ 210 nm | group_B, 06, claims | B-07 | no |
| 5 | rms range and Hc1(0) offset slightly off | 0.09–0.12; 7–8 % | group_C, 06 | C-01 | no |
| 6 | Source of G incompletely described | Ref. [28] takes it from an earlier paper | group_D, 06, citations | D-01 | no |
| 7 | D-04 did not say that the literal comparison holds | Added to Strongest reading | group_D | D-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (McMillan 1968), the λe-ph estimate of 0.79–0.87 in B-09.
