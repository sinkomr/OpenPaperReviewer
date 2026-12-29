# Verification log

Done in a fresh context: yes
Web access: no new fetches in this phase; record lookups (verify_citations.py) ran, and sources were checked against the copies downloaded earlier in this run

## 1. Sources

No source has a result of error or could not open among those opened.

Valid: C-001 to C-009 (9 sources). All 11 records match (C-010 and C-011: titles compared by hand; the records carry markup). The recorded quotations of C-001 to C-007 and C-009 were found mechanically in the stored copies; that of C-008 was checked by hand (symbol order in the extraction). C-008 (0.4 ms echo and 44 µs T2* at 10 mT), C-007 (no field-magnitude dependence found by search of both text versions), C-004 (17.6 µs at 1 MHz; hysteresis) and C-003 (sweet-line statements) were also checked in the text. C-010 and C-011 were not opened (record only) and support no finding.

## 2. Numbers

Recomputed with independent code from the G and ∂G/∂V matrices of the Supplement, at 30 mT unless stated.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05: ξ in region III, Q2 / Q1 | 0.009–0.014 / 0.013–0.023 MHz | 0.0093–0.0139 / 0.0157–0.0229 | ξ = [Σ(ΔV β)²]^½, Supp. Table 4 weights, 155–195° | Q2 yes; Q1 lower end is 0.016 on the measured cut (0.013 is the plotted axis range) |
| C-05: ξ at region I maximum | 0.008, 0.015 MHz | 0.0082, 0.0148 | at (90.25°, 32.5°) | yes |
| C-05: T2* from Eq. (1) | 16–24 (Q2), 10–14 µs (Q1) | 16.5–24.1, 9.8–14.4 | 1/(√2 π ξ) | yes |
| C-05: susceptibility share at 180° | 1/28 (4%), 1/9 (11%) | 3.8% (about 1/26), 10.6% | ξ² / (1/(√2 π T2*))² with T2* 3.4 and 3.2 µs | yes; 1/28 changed to about 1/26 |
| C-05: ratio of T2*, T2H between I and III | 6-fold, 50-fold | 5.4–6, about 50 | 21/3.4; 230/4.7 | yes |
| B-01: median \|β\| inside and outside, Q2 P2; Q1 P1 | 0.008 / 0.30; 0.049 / 0.27 | 0.008 / 0.296; 0.049 / 0.264 | 80–100° grid | yes |
| B-01: max inside below max outside | 7 of 8 | 7 of 8 over 80–100°; 5 of 8 within 90° ± 5° | same grid, two windows | yes, but window-dependent; stated now |
| B-02 | 84–96° | 83.75–96.25° | extent of β = 0 contours | yes |
| E-02 | 27 µs at 30 mT, about 80 µs at 10 mT | 27 µs, 81 µs | 1/(√2 π ξ), ξ ∝ B, at (90.25°, 33°) | yes |
| C-01: ξ Q2 at 15° and 32.5° | 0.0087, 0.0082 MHz | 0.0087, 0.0082 | as above | yes |
| A-04 | 7.0° | 7.03° at (88.1°, 86°) | sphere grid | yes |
| A-07 | 0.09–0.10; 10–11 MHz | 0.094, 0.101; 10.4, 11.1 MHz | Δg/ḡ and µB B Δg/h | yes |
| B-04 | 0.49–5.54% | 0.49–5.54% | laboratory-frame \|G'xz/G'zz\| | yes |
| D-04 | exponent about 0.7, local 0.4–2.2 | 0.69; 0.38–2.21 | log–log fit of Fig. 6b values | yes |

Added check: with equal weights on the four gates, the summed susceptibility of Q2 in region III (0.054–0.066 MHz/mV) is no higher than at the two maxima (0.058, 0.063); for Q1 it is at most 1.8 times higher. The C-05 finding does not depend on the fitted weights.

## 3. Quotations

All 31 claim texts were matched against the plain-text extraction: 29 exact, 2 matching as words only (B-04, D-08; citation numbers and symbols), none missing. The quotations used in the Major findings ("indicating that charge noise is the limiting mechanism", "requires the concurrent suppression of charge and hyperfine noise", the Conclusions sentence on the hotspot) were read in the layout text and are correctly located.

## 4. Consistency

No difference between scrutiny blocks, the synthesis table and `claims.json` was found before the changes below. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | With \|nz'\| near zero the hyperfine term is gone, and III is a local maximum of ξ inside a ring of low values (Fig. 5a,b), so charge noise is what limits; noise not captured by ξ is still charge noise | partly | answered in part; verdict changed from Contradicted to Unsupported (the data do not rule the claim out, they fail to show it); Major kept | Fig. 5a,b,e and p. 8 show a local hotspot, not a level that explains 3 µs; Supp. Sec. 5.2 names other channels |
| C-02 | Region IV shows low ξ is not enough, region III shows the plane is not enough, and the echo's field dependence at the optimum points to charge noise (Fig. 6b) | yes for IV; III through C-05; Fig. 6b concerns the optimum, not what III lacks | none (Partially Supported, Major); blocked by C-05 recorded | — |
| C-01 | The paper claims the overlap of both criteria, not that ξ alone predicts, and states Q1's offset | partly | verdict raised to Supported; severity removed | p. 7, "Their overlap with the regions of reduced electrical susceptibility identifies magnetic-field orientations where both dephasing mechanisms can be simultaneously suppressed"; p. 8, Q1's offset and Fig. 5c,d: the common maxima are measured directly |
| B-01 | "Hotspot" means the extremum inside each ring; Q1 B2 and P2 interiors are strongly coloured in Fig. 4b; the Conclusions use only the ring-like sweet spots and the ξ cut | partly | severity lowered to Minor; confidence Medium; counter-examples added | Fig. 4b; Fig. 5e with Eq. (1) carries the region III argument, not this sentence; Conclusions, "ring-like charge-noise sweet spots" stands |
| E-02 | The sentence is an outlook for the combined case ("promises", "becomes"); the echo already matches the projection | partly | severity lowered to Minor | Conclusions with Fig. 6b and ref. [25] establish the echo comparison; Supp. Sec. 5.2 names drifts and higher-order noise; no result rests on the outlook |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 called Contradicted although an unmodelled charge source would be consistent with the data | Unsupported; summary and strongest reading rewritten | group_C.md, 06_synthesis.md, claims.json | C-05 | yes |
| 2 | C-01 rated a Major shortfall although the paper states the two-criteria basis and Q1's offset | Supported, with the caveat kept | group_C.md, 06_synthesis.md, claims.json | C-01 | yes |
| 3 | B-01: severity above what any conclusion needs; block said the darkest colours lie outside the rings and omitted the window dependence | Minor, Medium; description and numbers corrected; former main finding I-3 moved to minor points | group_B.md, 06_synthesis.md, claims.json | B-01 | severity only |
| 4 | E-02 rated Major; "Fig. 6a is flat" overstated | Minor; "no clear dependence"; former I-4 moved to minor points | group_E.md, 06_synthesis.md, claims.json | E-02 | severity only |
| 5 | C-05 share "1/28" | about 1/26 | group_C.md | C-05 | no |
| 6 | D-06 said no Rabi frequency elsewhere is given, but Fig. 1b,c show chevrons at (90°, 24°) | wording corrected | group_D.md, 06_synthesis.md | D-06 | no |
| 7 | C-02 did not record its dependence on C-05 | Blocked by: C-05 | group_C.md, claims.json | C-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011, named only as benchmarks for checklist item P-18, which stands as unverified judgement. No verdict rests on them. Published versions of most cited works were not opened (preprints read).
