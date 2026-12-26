# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

- C-001 to C-006 were checked by record lookup (all match) and against the recorded text. C-001 was re-read by page fetch (first 100,000 characters). C-002 and C-003 were re-opened as downloaded preprints, including the figures that findings rest on (C-002 Figs. 2 and 3; C-003 Fig. 2). C-004 to C-006 were checked against their quotations in the downloaded text.
- C-005 and C-006 had quotations that did not carry the statement they were attached to (one broke off mid-word). Both were replaced; the statements were right.
- C-007 was added: the review corrected the volume of the paper's ref. 28 without a citations entry.
- C-005 carries a published correction (doi:10.1038/s41467-024-54993-6) that was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 05_methods Topic 3, FM stacking | La(1) 54 mT on half, O(1) 98 mT on half | 54.3, 98.1 | new point-dipole sum, same geometry | yes |
| same, slipped | 27 mT, 49 mT on all | 27.1, 49.0 | shift by one tetragonal spacing | yes |
| same, canted b | 65, 145 mT per unit sin θ, half; 0 on the other half of O(1) | 64.6, 144.6, 0 | canting sign following the stripe | yes |
| same, canted c | 10, 243 mT | 10.3, 242.7 | same | yes |
| D-08, I-2 | θ ≈ 9.8°, 25 mT | 9.7°, 24.7 mT | asin(11/65); 145 × 0.169 | yes |
| B-01 | K(O2) 0.036 %, K(O1) 0.19 % | 0.035 %, 0.197 % | Fig. 3(a) vector points; (f − 69.077)/69.077 | yes |
| B-08 | O(2) 69.102 → 69.079; O(1) 69.210 → 69.195 MHz | 69.101 → 69.078; 69.213 → 69.195 | 160 and 120 K points | yes, within 5 kHz |
| D-01 | O(1) excess 15.7, 8.7, 4.1, 0.5 | 14.4, 8.3, 4.0, 0.0 | peak minus line joining 69.155 and 69.25 MHz | yes, baseline-dependent |
| D-02, C-03 | O(2) half width 22–26 kHz; 49 kHz at 20 K | 21–26; 47–49 kHz | half width at half maximum, low-frequency side | yes |
| D-04, D-07 | La(1) width 230, 240, 257 kHz at 120, 100, 20 K | 223, 232, 254 kHz | full width at half maximum, Fig. 4 points | yes, within 8 kHz |
| D-07 | ref. 19 splitting already large at 137 and 110 K | about 60 and 77 kHz | read from C-003 Fig. 2(d) | yes |
| C-04, I-6 | fitted O(2) total 1.0 against 2 | 1.0 against 2 | 0.5 + 0.5 | yes |
| I-1, B-06 | K(O3,4)/K(O2) ≈ 8 | 8.25 | 0.33/0.04 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 18 exact, 12 as words only, 4 not found (A-03, B-03, E-01, E-03). The Critical and Major ones that did not match exactly (B-03, B-05, B-06, D-07, E-02) and the four not found were compared by eye with the layout text. They are verbatim apart from two-column line breaks, symbols and omitted reference superscripts.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` before the corrections below. `claims.json` was rebuilt from the registry and blocks afterwards. The verification line read "partial" although every relied-on source was confirmed; it is now "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | La2NiO4+δ shows that an apical site couples strongly (0.35 %) when d3z2−r2 is unquenched, so the small shift reflects a small susceptibility; T1, the fall of K below TSDW and other probes agree | partly | answered with evidence; verdict and Critical kept | — (Sec. B, p.4 itself calls the paths practically negligible at O(2); the other observations also fit weak coupling or SDW gapping; "consistent with singlets" is not the claimed demonstration) |
| B-06 | Planar lines broaden and shift far more than the apical ones, so planar orbitals carry the spin | yes, in B-06 | none; rests on B-05 | — |
| B-02 | The paper says Korb cannot be identified, ref. 25 supports a small value, and an offset of 0.01 % changes no conclusion | no | severity lowered Major → Minor | Sec. B, p.3, "cannot be precisely identified at present"; O(2) stays far below planar O with such an offset, and the singlet inference is judged in B-05 |
| B-03 | Another nickelate shows a ten times larger apical shift | yes, in B-03 | confidence High → Medium (a judgement experts may weigh differently); Major kept | — |
| C-04 | O(1) and O(3,4) match the site ratio; O(2) has the longest T1 and T2, so its weight is suppressed; the stripe model does not rest on the weights | no | verdict Contradicted → Partially Supported; severity Major → Minor | Sec. A (T1 and T2 longest for peak 2); Sec. C (TR = 1.5 s; stripe consistency argued from which lines broaden and which stay narrow), so C-03 and C-05 stand |
| D-03 | The paper calls broadening "most likely" and the O(2) line shows nothing comparable | yes, in D-03 | none | — |
| D-07 | The canted state is only "suggested"; IIa remains; the ref. 19 field may be sample-specific | yes, in D-07 and I-2 | answered: the ref. 19 field starts near 150 K, so it cannot show canting below 115 K; La width argument softened | — |
| D-08 | In IIa the tiny spins give the other half a field; a different canting pattern would reach all O(1) | partly | answered with evidence; a uniform canting would put a field at every La(1) | — |
| D-09 | 88.3° is not 90°; a few degrees of tilt are enough and ref. 16 only says "most possible" | no | verdict Contradicted → Unsupported; Major kept | Sec. D, p.6 (θ "close to, but not exactly, 90°"): a small tilt is not excluded, so it is unshown, not refuted; the DM argument still lacks its premise |
| E-02 | Ref. 16 itself offers singlet-like cancellation as a cause of the small moment | yes, in E-02 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated above what its effect supports | Major → Minor; moved to minor points | group_B, synthesis, claims.json | B-02 | no |
| 2 | B-03 confidence overstated | High → Medium | group_B, synthesis, claims.json | B-03 | no |
| 3 | B-05 did not answer the La2NiO4 reply | reply and answer added | group_B, synthesis (I-1) | B-05, B-06 | no |
| 4 | C-04 too strong | Partially Supported, Minor; former I-6 moved to minor points | group_C, synthesis, claims.json | C-04 | yes |
| 5 | D-09 labelled Contradicted though the review's own reading was "not shown" | Unsupported; I-3 rewritten | group_D, ref_16, synthesis, claims.json | D-09 | yes |
| 6 | D-07 and D-08 did not address IIa or other canting patterns; La width argument overweighted | text added and softened | group_D, synthesis (I-2, limits) | D-07, D-08 | no |
| 7 | Weak or truncated quotations for C-005, C-006 | replaced; notes added to C-002, C-003 | citations.json | E-01, E-02 | no |
| 8 | Ref. 28 statement had no citations entry | C-007 added | citations.json, synthesis | none | no |
| 9 | Verification line "partial" | "all" | synthesis, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use. The former I-6 (C-04) left the major findings and the former I-7 became I-6; a search found no stale reference.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not read, and not relied on for any verdict: supplementary material of refs. 19 and 24, the correction to ref. 12, and the paper's references not on the reading list. Refs. 12, 16, 19, 25 and 26 were read as preprints. The published JPSJ version of the paper was not read.
