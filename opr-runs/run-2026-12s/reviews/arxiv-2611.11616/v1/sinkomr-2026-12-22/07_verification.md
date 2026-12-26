# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by identifier; source texts were the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Author Correction to ref. [9] | metadata | could not open (record only) | — | added to the table as unverified; no claim rests on it |
| C-009 | Author Correction to ref. [22] | metadata | could not open (record only) | — | added to the table as unverified; no claim rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record check first reported a year mismatch for C-003 and C-006, because an arXiv identifier was given for a journal reference; the identifiers are now the journal DOIs and all nine records match. C-005's recorded quotation did not itself show the cited point and was replaced by one that does.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, B-07 | Irec = −12±5 pA at 0.39 | −12±5 | Fig. 1c rendered at 700 dpi | yes |
| B-07 | ratio −7.0±0.4 | −7.0±0.4 | Fig. 1e | yes, but the denominator is the τ = −6.5 ps current, not the Fig. 1c point |
| B-07 (earlier text) | "at least ±2.8" on the ratio | not derivable | assumed the Fig. 1c error applies to the delay-scan baseline | no; removed |
| B-08 | low-field ratio 0.6–1.4 | 0.55–1.35 | Fig. 1e | yes, within reading error |
| B-10, I-3 | γ ∝ 1/E; factors 1.9 and 4 | 1.9; 4 | 0.51/0.27; 1.0/0.25 | yes |
| I-3 | γ ≈ 0.003–0.018 | 0.0033; 0.018 | ħΩR = vF·E/ω, ω = 3.77×10¹² s⁻¹, E = 2×10⁶ V/m: 0.53 eV (10⁶ m/s), 0.095 eV (1.8×10⁵ m/s); γ = 3.5 meV/(2ħΩR) | yes |
| D-05 | crossings ≈0.40 and ≈0.48; doped −0.4 at 0.39 | same; −0.4±0.5 | Fig. 3d | yes; the doped point is consistent with zero |
| D-08 | marker D ≈ +36, +49, ≈99 | +36, +49, ≈100 | (δDtg − δDbg)/2 from Fig. 3a markers (44, −28; 50, −49; 101, −100) | yes; the last marker cannot be tied to a quoted D |
| new, D-05/D-06 | heavily doped D ≈ 104 | 104 | (191.5 + 16.3)/2; check n = ε0(δDtg + δDbg)/e = 9.7×10¹¹ against stated 9.12×10¹¹ cm⁻² | — |
| D-03, D-08 | Δ against D on right axis | 8.4 mV/nm per meV | 39.8 → 4.7, 47 → 5.6, 128.36 → 15.3 meV | 15 meV follows from the axis |
| C-03, I-4 | Fig. 2f is power | yes | (9/30)² = 0.09 at 1.5 THz; (4/30)² = 0.018 at 2.9 THz, as plotted in 2f | yes |
| C-03 | 13×0.59 = 7.7 THz | 7.67 | — | yes |
| E-01 | sign changes 0.08, 0.16; extremes −14/+17 | same | Fig. 4c | yes |
| E-02 (earlier text) | intraband exceeds interband several-fold at 0.16 | no | Fig. 4d: τ = −6 ps intraband and interband curves cross there | no; corrected |
| new, B-06 | I(0) ≈ +7 and +2 pA at 0.31 and 0.25 | — | ratio × 2·Irec(1c): −0.55×(−12); 0.55×4 | compare Fig. 1c ≈140 pA near 0.62, 53 pA at 0.50 |

## 3. Quotations

All 39 claim texts were matched against the raw text: 35 exact, 1 as words only (B-06, symbols; checked by hand, verbatim), 3 not found by the script (A-02, B-02, E-04) because of hyphenation at line breaks; all three match when hyphens are ignored. The paper quotation added to D-05 ("only a slightly different bandgap setting") is verbatim, §4 p.11.

## 4. Consistency

No mismatch between blocks, synthesis table and claims.json was found before the corrections; `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Critical) | the 75 THz control excludes artefacts, the simulation reproduces the flips, and a static function of the summed field does not fit the data | partly | answered with evidence; kept Critical: at τ = 0 the pair is one waveform for any mechanism, so a mismatch is not evidence for coherence; control is in the missing supplement; no narrower form keeps quantum interference | — |
| B-02 | precedent in monolayer graphene; simulation gives a sign change | yes | none | — |
| B-05 | the overlap trace is reversed against the separated-pulse baseline, which is a flip | partly | severity lowered Major → Minor | §2 p.5 defines Irec as the τ = −6.5 ps baseline and Fig. 1c shows it negative; the trace establishes opposite signs, so only the wording needs correcting |
| B-07 | −7 is as plotted and the delay-scan baseline averages many points | no | severity lowered Major → Minor; confidence High → Medium; ±2.8 removed | Fig. 1e and Fig. 2e inset (flat baseline); the literal magnitude stands, and what is missing is an uncertainty and a caveat |
| B-08 | 75 THz gives a ratio of 2 on the same device | yes (A-04) | none | — |
| B-10 | region labels are schematic | yes | none; γ ∝ 1/E holds whatever the prefactor | — |
| B-11 | the model shows the crossover | yes | wording | — |
| B-12 | delay does reverse the current at 0.31–0.39 | no | answered (now stated); kept Major, as high-order and phase control remain unshown | — |
| C-02, C-04 | broad peaks near 3, 5, 7ω0 and simulated odd orders | yes | none | — |
| C-03 | peaks at 9ω0 and above coincide with marked lines | yes | none | — |
| C-05 | the text calls them projections onto the τ axis | yes | none | — |
| D-03 | Fig. 3c shows a nonzero, structured trace at 128 mV/nm; 15 meV follows from the axis | no | verdict Unsupported → Partially Supported; severity stays Major | Fig. 3c and inset; Fig. 3a right axis. A weak signal persists; high-order signatures there do not |
| D-04 | minima recur at all D | yes | none | — |
| D-05 | the onset does move to higher field | yes | kept Major; D confound added | — |
| D-06 | simulation invokes Pauli blocking | yes | strengthened with the D confound | — |
| D-08 | Δ values match the marker heights; 15 meV is an axis extrapolation | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 3a right axis: marker heights give 3.4 and 5.8 meV; D-04, D-07 and the other conclusions do not depend on the exact values |
| E-01 | agreement is meant qualitatively; on-device field uncalibrated | yes | none | — |
| E-02 | channels do cross at both dashed lines | no; the review's description was wrong | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 4d: curves cross near 0.08 (τ = 0) and 0.16 (τ = −6 ps); the channel-balance conclusion holds, only "vanish" is wrong at the second |
| E-05 | the supplement may hold gate-dependent runs | partly (text does not say so) | none | — |
| E-06 | the simulation reproduces field-driven sign change | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Summary and I-2 called the ratio's denominator a single-pulse current | it is the τ = −6.5 ps separated-pulse current; the link to Fig. 1c is marked as an assumption | 06, group_B, 05 | B-05, B-07, B-11, B-12 | no |
| 2 | ±2.8 error propagation | removed | group_B, 06 | B-07 | no (severity, confidence) |
| 3 | E-02 reading of Fig. 4d | corrected | group_E, 06 | E-02 | yes |
| 4 | D-08 judged without the marker heights | re-judged | group_D, 06, 05 | D-08 | yes |
| 5 | D-03 ignored the visible signal | re-judged | group_D, 06 | D-03 | yes |
| 6 | Missed: the doping comparison changes D from about 36 to 104 mV/nm (Fig. 3a) | added | group_D, 06, 05 | D-05, D-06, D-09 | no |
| 7 | Missed: Figs. 1c and 1e imply I(0) unlike the single pulse at twice the field | added, marked as resting on an assumption | group_B, 06 | B-06 | no |
| 8 | Two cited notices had no citation entry; two identifiers; one weak quotation | entries C-008, C-009 added; DOIs; quotation replaced | citations.json, 01, 06 | — | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the removed statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-009 (that refs. [9] and [22] have correction notices; record only). No verdict rests on them.
