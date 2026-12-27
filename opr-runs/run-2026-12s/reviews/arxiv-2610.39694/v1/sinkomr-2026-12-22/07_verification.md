# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Gavaler et al. 1972 | abstract | error | unsupported | C-02 attributed to it that A15 formation is sensitive to growth conditions; the abstract does not say so. Sentence rewritten; marked corrected. |
| C-003 | Lee et al., arXiv:1905.10465 | full_text | error | unsupported | D-04 said the calculation gives coupling at 4% mismatch; the source strains Mo(110) to cancel the mismatch. D-04 and ref_uncited rewritten; marked corrected. |
| C-006 | Andreone et al. 1989 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-004, C-005 (3 sources). Record lookup: C-002 to C-006 match after adding the year to three arXiv references. The C-001 lookup matched on the first run of this phase and was rate-limited (HTTP 429) on the second.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, D-01 (Fig. 3a axis) | A15 reference lines 36.03, 40.46, 44.52° | 36.05, 40.47, 44.51° | embedded image of p. 16: ticks 35° at px 140, 40° at 397, 45° at 653 (51.3 px/°) | yes |
| same, hcp lines | match observed hcp peaks | 37.48, 40.18, 42.72° | same calibration | yes |
| peak positions | 35.68, 39.94, 43.9° | 35.66–35.68 (500 °C: 35.60), 39.94–39.99, about 43.85–43.9° | centroids of the coloured traces; the weak peak also by eye on an enlargement | yes |
| D-01 lattice constant | 5.03–5.05 Å | 5.030, 5.040, 5.05 Å | d = 1.5406/(2 sin θ); a = d·√(h²+k²+l²) | yes |
| D-01 mismatch | 2.4% (2.0–2.8%) | 2.2, 2.4, 2.6% for the three reflections | (a/2 − 2.46)/2.46 | yes |
| D-01 card and threshold | 4.98 Å, 1.2%; a ≤ 4.97 Å, (200) ≥ 36.13° | 4.98 Å, 1.2%; 4.969 Å, 36.12° | as above | yes |
| D-02 | 0.6% and 2.5% | 0.63% and 2.4–2.5% | a√3/2 against 4.26 Å | yes |
| D-03 | hcp best 2.4%, (10-10) 5.3% | 2.4%, 5.3% | √3·2.771 vs 2·2.46; 4.486 vs 4.26 | yes |
| D-05 | 42% and 5.1% | 42%, 5.1% | a√2 = 7.00 vs 4.92 and 7.38 | yes |
| E-01 folded K | (−0.065, −0.065); parallel orientation gives (0.43, 0), (±0.42, 0.21) Å⁻¹ | same | \|K\| = 4π/(3·2.46) = 1.703, along a zigzag direction; G = 2π/4.95 = 1.269. K at 45°: (1.204, 1.204) − (G, G). K at 0° and 60°: (0.433, 0), (−0.418, 0.205). Armchair ∥ [100] does not give the point either | yes |
| E-01 Fig. 6b strip | at the folded K | strip centre 0.090 Å⁻¹ from Γ along Γ–M; \|(0.065, 0.065)\| = 0.092 | pixel position on Γ–M | yes |
| F-06 | 7.5% | 7.5% | 5.29/2 vs 2.46 | yes |
| A-05 | IcRN 17–34 µV, 0.014–0.028 Δ/e | same | Ic·80 Ω; Δ = 1.76·kB·8 K = 1.21 meV | yes |

## 3. Quotations

All 30 claim texts were matched by script: 27 exact, D-04 as words only, B-07 and E-03 not found. Those three were compared by hand with the text and are verbatim (line-break hyphens in "high-temperature" and "First-principles"). Page locations were checked for every claim; B-01, B-03 to B-07, C-01, C-02, D-01 and D-05 were one page off and were corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. After the changes below, the synthesis table was edited to match (D-01 confidence; F-01 and F-03 severity).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | θ–2θ gives out-of-plane spacing; a compressed film can have in-plane a near 4.95 Å | partly | answered with the stress estimate; confidence High to Medium. Verdict and severity kept: the paper assumes a cubic cell and measures no in-plane value, and the "< 1%" match does not survive in a narrower form on its data | — |
| B-04 (Critical) | ED Fig. 3 shows hcp next to SiO2 at 500 °C, the temperature of failure | yes | wording made exact (peak A still strong at 500 °C). Kept: film on SiO2, not the contact; causation has no surviving narrower form | — |
| C-02 (Critical) | the same deposition gives columnar A15, and the columns reach the junction | yes | kept: columns are a morphology; no lattice or diffraction at the edge | — |
| D-04 (Critical) | stated only as "one of the key factors" | yes | kept; alternative from C-003 corrected | — |
| F-04 (Critical) | each link is supported in outline | yes | kept | — |
| F-06 (Critical) | the geometry argument applies to A15 chains generally | yes | kept: lattice constants differ across the family | — |
| A-05 (Major) | supercurrent lost, and at 900 °C the resistance rises about tenfold | partly | added the 900 °C rise to the block; kept | — |
| A-06 (Major) | as-deposited device has the largest Ic | yes | kept | — |
| B-02 (Major) | the paper reports MoO2 and hcp itself | yes | kept: composition shift is not considered | — |
| B-03 (Major) | offered as a suggestion of correlation | yes | kept | — |
| B-05 (Major) | every working device used A15-containing films | yes | kept: no comparison without A15 | — |
| D-02 (Major) | 2.5% is still good registry; Conclusions mention only chains | yes | kept: Fig. 5f presents it as below 1% | — |
| E-01 (Major) | grains at 45° may exist in a polycrystal | no | answered in the block; kept | — |
| E-02 (Major) | the paper says composition is uncertain and hedges with "may" | no | added to the block; kept: the stated preference still rests on bulk bands | — |
| E-03 (Major) | "possibly" is a hedge | yes | kept | — |
| F-01 (Major) | motivation only; no result depends on "uniquely" | no | severity lowered to Minor | p. 2 ("one of the most widely used") and Conclusions: no conclusion uses uniqueness; what was found about the authors' own devices stands without it |
| F-03 (Major) | motivation only | no | severity lowered to Minor | p. 2 frames a question; the Conclusions' statements about the contact are judged under F-04, D-04 and F-06 and none rests on MoRe beating elemental metals in transparency |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-003 misdescribed (4% mismatch) | rewritten | group_D, ref_uncited, citations.json | D-04 | no |
| 2 | C-002 given a statement it does not make | rewritten | group_C, citations.json | C-02 | no |
| 3 | D-01 reply on film stress understated | stress estimate added; confidence Medium | group_D, synthesis | D-01 | no (confidence only) |
| 4 | "A15 signal unchanged until 700 °C" overstated | peak A "still strong"; IA/ID "stays high" | group_B, synthesis | B-04 | no |
| 5 | A-05 omitted the 900 °C resistance rise | added | group_A | A-05 | no |
| 6 | E-01, E-02 replies not addressed | added | group_E | E-01, E-02 | no |
| 7 | F-01, F-03 severity too high | Major to Minor; moved to section 4 (I-6 removed) | group_F, synthesis | F-01, F-03 | severity only |
| 8 | page locations off by one | corrected | registry, scrutiny blocks, extraction | 10 claims | no |
| 9 | arXiv references lacked a year | added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 42), the paper's source for a = 4.95 Å. The review says only that it was not accessed; no verdict rests on it.
