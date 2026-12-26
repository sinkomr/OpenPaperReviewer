# Verification log

Done in a fresh context: yes
Web access: yes (sources read from copies downloaded in this run; record lookup run against Crossref and arXiv)

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records match; each recorded quotation was found in the source text. All were read as arXiv versions. C-001, C-002, C-003 and C-007 were reopened for the statements behind D-01, D-02, D-03 and D-05.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-5 | NEP 4.2×10⁻²² W/√Hz | 2.9×10⁻²² | ħω√Γ/η at 5.78 GHz, 1.3 kHz, 0.47. The stated value had an extra √2; C-003 uses ħω√α/η (ħω√85/0.43 = 9.9×10⁻²³ reproduces its 10⁻²²) | no, corrected |
| B-05 | 0.894 | 0.894 | Eq. (9), Table I, wφ = 0 | yes |
| B-06 | data above theory by 0.1 to 0.2 at 150 to 300 ns | 0.08 to 0.10 | points read from Fig. 2e: 0.59/0.51, 0.70/0.60, 0.73/0.66, 0.78/0.70 (and 0.44/0.38 at 100 ns) | no, corrected |
| C-08 | data/model 0.57 to 1.4 | 0.57 to 1.36 | Fig. 3d points over the model curve | yes; summary said 25 to 45%, the 0.8 MHz point differs by 19 to 20%, corrected |
| C-08, I-4 | Lindblad peak 0.41; 0.11 with larger terms in Eq. (7) | 0.414; 0.106 | rerun of the review's script (same code, not an independent implementation) | yes |
| C-03, C-07 | shift about 1 MHz and 17 MHz | 1.08; 17.1 | n̄ = Γm/(η·2θ0²κr); shift = 0.837 MHz × n̄ | yes |
| B-04 | 33.0 and 32.2 mK | 33.0; 32.2 | n = 4Γ/(κD η), Bose occupation at 5.78 GHz | yes |
| B-02 | 1.39 kHz; 6% correction | 1.39; 0.938 | 0.025/18 µs; 1 − exp(−50/18) | yes |
| B-09 | 4.6 MHz | 4.61 | Eq. (8), wφ = 0 | yes |
| D-04 | about 2% | 1.95% | 1.3 kHz × 15 µs | yes |

## 3. Quotations

The 30 claim texts were matched against the paper text: 29 exact, 1 (C-06) as words only. C-06 was checked by hand against Sec. II C: verbatim (the sentence breaks across pages 4 and 5). No claim text was not found.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` (built from the blocks) agree. The synthesis headline table matches the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The abstract sentence is shorthand for superconducting-qubit detectors; the introduction says other platforms can run continuously, and no result depends on it | partly (block: no result rests on it) | severity lowered, Major to Minor | Sec. I, p. 1: "both of these schemes have only been demonstrated in cyclic operation"; restricting the sentence to those detectors leaves every conclusion standing |
| D-03 | Hedged; Basset is a preprint with a high dark rate; Haldar has negligible efficiency. Neither matches this detector | yes (I-1 narrower claim) | none; Basset's dark rate added to I-1. The sentence as written claims no efficiency or dark-rate threshold | — |
| C-03 | Readout broadening only widens the response, so 5 MHz is a lower bound | yes (I-2) | none: height and centre with readout on are unmeasured | — |
| C-04 | 1 µs is the record's sampling; a filtered edge can be localised better than the kernel length | yes (block, Alternatives) | none: no timing measurement is shown | — |
| C-08 | Parameter-free curve gives the maximum (0.51 against 0.47); App. E states that lifetime is omitted | yes (I-4) | none: omitted lifetime cannot raise the model to the high-rate data | — |
| D-05 | Stochastic arrivals need continuous operation, which cyclic sensitivity figures do not capture (Secs. I, III) | yes (I-5 grants this) | none: no application or sensitivity is shown. NEP corrected; cyclic detectors remain about 3 and 10 times better | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | NEP computed with a different convention from the values it was compared with | 4×10⁻²² to 3×10⁻²² W/√Hz | group_D.md, 06_synthesis.md | D-05 | no |
| 2 | Short-pulse data-theory gap overstated | 0.06 to 0.10 | group_B.md | B-06 | no |
| 3 | Range of disagreement in summary | 20 to 45% | group_C.md, claims.json | C-08 | no |
| 4 | D-01 rated Major although no conclusion rests on it | Minor; moved to Sec. 4 of the synthesis | group_D.md, 06_synthesis.md, claims.json | D-01 | no (severity only) |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the old NEP value.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened.
