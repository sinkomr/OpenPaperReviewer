# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run again; source contents checked against the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Liang et al., Phys. Rev. X 12, 041005 (preprint) | full_text | error | unsupported | E-02 said it reports sliding-dependent interlayer excitons. It probes a single-domain bilayer without switching. E-02 rewritten; status corrected. |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (6 sources). Added in this phase: C-008 (arXiv:2611.13264, concurrent, abstract and switching section read), downloaded in the run but not cited, and relevant to E-02. All 8 records matched in the lookup (C-004 title compared by hand).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Fig. 3d | 3.39 → 2.95 µm² | 3.39 → 2.97 | marker-pixel means against the axis ticks | off-state no |
| C-05, Fig. 3e | 2.95 → 2.54 µm² | 2.94 → 2.54 | same | yes |
| C-05 step | 13-14 % | 12-14 % | 0.42/3.39 = 12.4 %; 0.40/2.94 = 13.6 % | no |
| C-05 on-state difference | 0.44 µm² | 0.45 | 3.39 − 2.94 | yes |
| C-05, C-08 intensity step | 40-50 % | 40-55 % | 7.6/4.9 = 1.55; 6.9/4.9 = 1.41 | no |
| D-03, Fig. 4b turning fields | -0.109, +0.103 V/nm | -0.108, +0.100 | colour-separated curve pixels, parabola or hyperbola fit (±0.005) | yes |
| D-11, Fig. 4f -3P, -1P | -0.103, -0.056 | -0.104, -0.055 | same | yes |
| D-11, Fig. 4f +3P | +0.106 | +0.098 | vertex of the plotted curve | no |
| D-12 potential per interface (3L, 4L) | 69, 68 mV | 68, 66 mV | 0.104 × 0.65; 0.101 × 0.65; bilayer 0.115 × 0.65 = 75 | no |
| D-12 "-1P is about 1.6 P" | 1.6 | 1.6 | 3 × 0.055/0.104 | yes |
| D-04 refit of -2P | 0.5; 0.3 meV, t0 47 | 0.49; 0.24 meV, t0 46; t0 36-76 within 15 % | grid fit with free offsets | yes |
| D-09 refit of -3P | 0.4 meV; d0 near 0.7 | 0.48 meV; d0 0.7-0.9, t0 above 120 | same; best fit at the grid edge | rms no |
| Fig. 3a switched fraction | about half | 0.45-0.65 | pixel energies against the colour bar, two thresholds | yes |
| C-03 map energies | 1.525, 1.545 eV | 1.525, 1.540 | histogram modes | no (upper) |
| Fig. 4a jumps (D-07) | 0.072, 0.08 | 0.072, 0.079 | row edges | yes |
| B-01, B-10, B-11 | 0.29 nm; 69 and 75 mV; 67 meV | same | 0.032/0.11; 0.231 × 0.6/2 and × 0.65/2; 2 × 0.29 × 0.115 | yes |

## 3. Quotations

The claim check matched 46 of 50 claim texts exactly and 2 as words only (A-02, D-12: italic symbols). B-08 and E-04 were not matched because of line-break hyphens ("anti-crossings", "multi-bit"); checked by hand, verbatim. Source quotations for C-001 to C-007 were found in the downloaded texts.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before this phase. After the D-11 change all three were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | The text itself gives the size, "8-15%", and the caption says only "analogous to an on/off switch"; the Methods give a ~1 µm focus, smaller than the imaged areas. | no | answered with evidence; severity kept (the abstract calls it pronounced on/off switching, and the mirror-state mismatch is not addressed) | — |
| D-07 | Fig. 4b shows a 0P branch whose fit runs through zero field. | yes: the fit is an extrapolation and no minor loop is shown | none | — |
| D-11 | Only -1P, of the net values listed, can give a negative offset smaller than -3P, so the label follows from order. | no | severity lowered Major → Minor | p. 12 (list of net polarisations) and Fig. 4f (green branch turns at negative field, between zero and -3P). The assignment stands; the magnitude failure stays Major under D-12. |
| D-12 | The fully aligned offsets alone establish cumulative polarisation; values are in Supplementary Note 19. | yes (narrowed, not rejected) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Argued that a brighter emission raises a 1/e-of-maximum threshold and shrinks the area; uniform brightening cancels | Only a change of profile shape or a background would do this | group_C, 05, 06 | C-05, C-06 | no |
| 2 | "No laser-spot reference" overlooked the ~1 µm focus in the Methods; paper's own "8-15%" not mentioned | Both stated | group_C, 05, 06 | C-05 | no |
| 3 | Diffusion areas, step and intensity percentages | Values in section 2 | group_C, 05, 06, 00 | C-05, C-08 | no |
| 4 | +3P turning field and others | Values in section 2 | group_D, 05, 06, 00 | D-03, D-11, D-12 | no |
| 5 | D-11 severity | Major → Minor | group_D, 06, claims.json | D-11 | severity only |
| 6 | C-004 misdescribed; concurrent multilayer preprint omitted | E-02 rewritten; C-008 added; "multilayer" narrowed to "multilayer quadrupolar" | group_E, ref_27, 06, citations.json | E-02 | no |
| 7 | B-03 summary named 3R-MoS2 with no such basis | Summary fixed | group_B | B-03 | no |
| 8 | "Every PL map" steps at zero field; Fig. 4e does not show it | Limited to Figs. 2a,b and 4a | group_A | A-02 | no |
| 9 | C-03 map energies; D-09 rms; D-14 "not one continuous sweep" (it is the backward sweep, crossing jumps) | Fixed | group_C, group_D | C-03, D-09, D-14 | no |
| 10 | Citation verification "partial" for statements that are recollection, not sources | Set to all from the citations table; recollections still labelled in Appendix C | 06, run.json | A-05, D-10 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the C-004 statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where a preprint was read; C-008 was read only in part. The A-05 spin-orbit remark and the D-10 tunnel-coupling remark are recollection and reasoning without a source.
