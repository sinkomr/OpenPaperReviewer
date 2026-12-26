# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Liu and Fu 2015 | full_text | error | unsupported | even-layer quotation applied to a 21-layer slab; patched with the odd-layer result, A-01 re-judged (unchanged) |
| C-012 | Dynes and Fulton 1971 (added to the table) | metadata | could not open | - | kept as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Records matched by lookup except C-002, whose lookup timed out and was confirmed on the arXiv abstract page. Quotations were matched against the downloaded texts (C-005's two-column layout checked by eye). C-003's abstract was re-read from OpenAlex; the previously listed aggregator page is blocked by this run's network settings.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 refit | τ 0.20 to 0.98, rms 3.2 to 4.0 % | τ 0.18 to 0.98, rms 2.8 to 3.4 % | own pixel reading of Fig. 3b. The earlier script set the log scale from an assumed 34 nA at 20 mK; the axis ticks give 805 px per decade and 31.8 nA | conclusion yes; values corrected |
| D-01 | EJ 0.83 K at 35 nA | 0.83 K | ħ(35 nA)/(2e k_B) | yes |
| B-01 | minima 0.23 from peaks 49:78 | 0.23 sinusoidal; about 0.27 at τ = 0.805 | (78-49)/(78+49); Eq. 1 sum | yes, for the two peaks only |
| B-02 | I2/I1 0.27, 0.43, 0.19, 0.14 | same | (1-r)/(1+r), sinusoidal | yes; skewed-CPR limit added |
| B-03 | 0.31 meV, 2.0 K, 550 nA | same | ħI/2e; Δ/1.76k; 2eΔ/ħ | yes; helical case doubles the gap |
| B-04 | 12.5 nm; nodes 160, 320, 480; maxima 230, 390 mT | same | 2000 nm × 1/160; nΔB; 1.43ΔB, 2.46ΔB | yes |
| B-01 | Leff 0.52 µm | 0.52 µm | Φ0/(2 µm × 2 mT) | yes |
| C-04 | 11.5 T | 11.5 T | Φ0/(50 nm × 3.6 nm) | yes |
| E-02 | 0.11, 0.19, 0.58, 0.77 µA | same | fraction × zero-field Ic | yes |

Figure values behind C-01 (Fig. 2d, ED Fig. 4) and ED Figs. 5, 8 and Fig. 5 were looked at again and agree.

## 3. Quotations

All 29 claim texts were matched against the paper's text: 23 exact, 4 as words only (D-01, D-03, E-01, E-02: symbols), 2 not found (D-02: hyphenated line break; E-04: overlined symbol). D-02 and E-04 were checked by hand and are verbatim. The quotations from p.12 used in A-06 and F-01 are verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table agrees after the changes below. C-03 and D-02 listed a blocked-by claim although each fails for reasons of its own; the entry was removed (D-02 keeps D-01 as a dependency).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | opposite spin on counter-propagating branches at both strains | yes | none | - |
| A-06 | ARPES plus calculation plus interferometry; discussion hedges | yes (abstract states it without the hedge) | none | - |
| A-07 | junctions at d = 11 to 15 show edge current; two strains calculated | no | verdict lowered from Unsupported to Partially Supported; severity Major kept | p.10-11, Figs. 4a-c, 5: a narrower form (strain at d = 10 in calculation, edge-weighted current at d = 11) holds; helicity across thickness does not |
| B-02 | minima are lifted by the skewed CPR | no | answered with evidence: skew with equal edges cannot reach the JJ-10A, 10C, 10D minima | - |
| B-03 | SQUID period and persistence show two narrow paths | yes | helical mode bound added | - |
| B-04 | order of magnitude follows from a 160 mT scale | yes | none | - |
| C-01 | dips persist to 700 mT (10B) and faintly to 800 mT (10A) | yes | none; headline claim holds in narrower form, so Major | - |
| C-03 | several hundred periods of oscillation require narrow paths | in part | verdict lowered from Unsupported to Partially Supported; severity Major kept | p.7, Fig. 2e, ED Fig. 4c: narrow interfering paths follow; single-mode 1D channels do not |
| C-04 | interference survives By = 1 T and Ic survives 6 T | yes (flux geometry) | none | - |
| D-01 | Eq. 1 fits the data closely | yes | refit redone with corrected axis calibration | - |
| D-02 | JJ-10D, L = 200 nm, follows the short-junction form | no | answered with evidence in the block and synthesis | - |
| F-01 | the discussion says "likely" and names the trivial alternative | yes (abstract does not) | none | - |
| F-02 | the window is the calculated dispersion, which needs no gate | yes | none | - |

No severity was changed. Re-rated on the rubric's tests, the Minor and Major ratings stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Even-layer result of C-005 applied to a 21-layer slab | odd-layer result used | group_A, ref_27, ref_28, citations, synthesis | A-01 | no |
| 2 | Log-axis calibration of the Fig. 3b reading | refit redone | group_D, 00_extraction, synthesis | D-01 | no |
| 3 | Skewed CPR not considered as a cause of lifted minima; two-peak estimate presented as the whole profile's | both stated | group_B, synthesis | B-01, B-02 | no |
| 4 | SQI evidence for thickness robustness omitted | added | group_A, synthesis | A-07 | yes |
| 5 | Width bound from persisting oscillations understated | restated | group_C, synthesis | C-03 | yes |
| 6 | JJ-10D argument not addressed | addressed | group_D, synthesis | D-02 | no |
| 7 | Ref. 36 missing from the citations table | added as unverified | citations, synthesis, ref_36 | B-01, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Dynes and Fulton); only the statement that it was not opened rests on it. The validity limits of the inversion are taken from C-001, which was read.
