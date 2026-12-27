# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Moriyasu et al., J. Infrared Millim. Terahertz Waves 34, 277 (2013) | metadata | could not open (not retried; not reached in Phase 4) | — | stays unverified; no Critical or Contradicted finding rests on it |

Valid: C-001 to C-007 and C-009 to C-013 (12 sources). The record lookup gave 11 matches; C-003 and C-004 differed in year only because their identifiers are preprints, and the journal DOIs (10.1103/PhysRevB.77.024421, 10.1103/PhysRevB.64.024403) match. The C-003 and C-004 full texts, the C-005 publisher abstract and the other abstracts (OpenAlex) were re-opened; each supports the statement attached to it.

## 2. Numbers

Recomputed with separate scripts from `pdftocairo -svg` output of pages 3 and 4; the Fig. 2a fit curves were read from their clip-path outlines.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: Fig. 2a fit-curve phases (9, 40, 60, 86, 93 K) | 153, −165, 177, 173, −131° | 155, −162, 179, 176, −130° | least squares, A e^(−t/τ)cos(2πft+φ)+c, t = 0 at dashed line | yes (≤3°) |
| D-01: fit to plotted 9 K data | 174 ± 9° | 176 ± 9° (60, 86 K: 179, 176°) | same model, t > 0.3 ps | yes |
| D-01: Fig. 4a drawn curve | −119 to −124° at 0.84 THz | −118° at 0.835 THz | fit to the drawn segments | yes |
| D-01: free fit to Fig. 4a data | 0.80 THz, −70° | 0.80 THz, −66 to −77° (by start time) | free-frequency fit | yes |
| A-02: match of Fig. 4a to 9 K trace | 0.24 ps, r ≈ 0.83 | 0.24 ps, r = 0.78 raw, 0.88–0.90 smoothed | cross-correlation | shift yes; r restated as 0.8–0.9 |
| B-07: data minus model | +0.028 to +0.080 (70–93 K) | identical | marker centres minus curve | yes |
| B-07: error bars | vertical half-bar 0.019 | no vertical bars; 0.019 is the cap height of the horizontal bars | vector paths and 1600 dpi crop | **no**, corrected |
| A-02: walk-off | 0.78 ps, 0.65 period, amplitude 0.44 | 0.779 ps, 0.647, 0.441, delay 116° | (√20.6 − √4.85)·100 µm/c; sin x/x, x = πfΔt | yes |
| F-05 / F-01 | 3.580 and 3.25 meV; 3.8 % | 3.580 and 3.254 meV; 3.77 % | √(2·E_E·E_A) | yes |
| F-01/F-02 in kelvin | 11.3, 7.5, 10.4 K | 11.27, 7.51, 10.35 K | meV / 0.08617 | yes |
| B-06 | 0.61; Brillouin 0.64 | 0.615; 0.639 | T/TN = 0.788 | yes |
| C-03 | 4 and 16 GHz | 4.2 and 15.9 GHz | 1/(πτ) | yes |
| I-2 width ratio | 3–10× | 4–12× (more for the ≳80 ps bound) | 49/4.2, 64/15.9 | **no**, corrected |
| C-04; C-01 | χ² ≈ 5; ≈ 48; factor 2.7 | 4.9; 48.8; 2.8 | weighted mean, σ = CI/1.96 | factor corrected |

## 3. Quotations

All 33 claim texts were matched against `plain.txt`: 25 exact, 4 as words only (C-05, E-03, E-05, F-02), 4 not found (B-04, B-06, B-07, G-01). The eight were checked by hand in the layout text: each is verbatim apart from superscript numbers, symbols and column or page breaks. The paper quotations in the D-01, D-02, D-03 and E-04 text were also compared and are verbatim. Fig. 1(d)'s line was checked on the image (red; caption says orange).

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` (rebuilt from the blocks). 18 Supported, 8 Partially Supported, 3 Unsupported, 2 Contradicted, 2 Cannot Evaluate; 1 Critical, 10 Major, 4 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | 29° is measured from the sine limit (Fig. 4b: sine 90°, −cos 180°), so the Fig. 4a curve at 119° is sine-like; a birefringence sign is arbitrary; walk-off shifts the apparent phase | partly | answered with evidence: the notation reading is now conceded; a sign flip turns −cosine into cosine, still not sine; p. 2 and the Fig. 2 caption state one origin for all traces; removing ≈116° of walk-off makes Fig. 2a sine-like but Fig. 4a cosine-like. Verdict, severity and confidence kept | — |
| A-02 (Major) | a common stage origin is all the sentence claims | yes: the two figures disagree and time zero at the sample is absent | none | — |
| B-07 (Major) | ±2 K temperature error and the good fit below 70 K | partly (error bars misdescribed) | corrected; the gap at 86–93 K is still about four times the ±2 K allowance | — |
| C-02 (Major) | no decay is visible; the data are compatible with 80 ps (about 1σ in 1/τ) | yes: compatibility is not a lower bound, and the fits also allow ≈40 ps | none | — |
| C-03 (Major) | faster decay at 93 K is visible | yes (block concedes the trend) | none: the two values still need intervals | — |
| C-04 (Major) | the signal vanishes by 101 K | yes | none | — |
| D-02 (Major) | Refs. 9 and 10 give the NiO response | yes: no phase is shown or quoted; only abstracts were read (confidence Medium) | none | — |
| D-03 (Major) | "consistent with" is modest; Zeeman is symmetry-favoured | yes | none | — |
| E-01 (Major) | NiO signals are known from Refs. 9 and 10 | yes: no calibrated or matched value | none | — |
| E-03 (Major) | "associate" and "consistent with" are already hedged | yes | none: the domain and walk-off alternatives are not stated in the paper | — |
| E-04 (Major) | p. 5 says only "can be governed" | no | noted in the block; the abstract's "demonstrate" stands, so kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3a was said to have vertical error bars (≈0.019) | Only temperature bars are drawn; comparison restated | 00, group_B, 05, 06 | B-05, B-07 | no |
| 2 | D-01 did not say that 29° is evidently the offset from the sine limit in Fig. 4b's labelling | Conceded; the finding now rests on Fig. 2a; sign and walk-off replies answered; 93 K noted | group_D, 06, claims.json | D-01 | no |
| 3 | Linewidth ratio "3–10 times" | "about 4–12 times" | 06 | C-02–C-04 | no |
| 4 | Lifetime "40 ± 20 ps" not tied to temperatures | 9 and 40 K named (60 K fits longer) | 06 | C-02 | no |
| 5 | r ≈ 0.83 depends on smoothing | r ≈ 0.8–0.9 | group_A, 06 | A-02 | no |
| 6 | Amplitude factor 2.7 | 2.8 | group_C | C-01 | no |
| 7 | E-04 omitted the hedged wording on p. 5 | Added | group_E | E-04 | no |
| 8 | Preprint years unexplained; ε∞ quotation not recorded | Notes added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Ref. 26): the attribution of the model and comparison points to it (B-07) and a search-summary remark about damping near TN that C-04 says it does not rely on.
