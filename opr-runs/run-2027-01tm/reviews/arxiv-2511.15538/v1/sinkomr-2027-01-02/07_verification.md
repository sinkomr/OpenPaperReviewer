# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder, the paper and the downloaded sources, not the reasoning that produced them)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 16 of 16 records match. Every recorded quotation with an arXiv copy was matched mechanically against that copy's text (15 of 15 verbatim; C-012 rests on the Crossref abstract, not rechecked). No source is nonexistent or misattributed. Two uses were wrong or incomplete.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Moreno et al., arXiv:2508.04867 | full_text | error | unsupported | B-05 said it states the bulk is normal at its 100 mK. The sentence belongs to a vortex-pinning argument at applied fields, and v1 itself gives a bulk Tc of about 0.4 K. Statement dropped. Other uses hold. |
| C-003 | Veyrat et al., arXiv:2101.01620v2 | full_text | error | other (incomplete) | The review set the millitesla field against "flakes, not the bulk crystal" without the macroscopic crystal in the same source's supplement (Figs. S15, S16). Added; B-05 and I-1 rewritten. |

Valid: C-002, C-004 to C-016 (14 sources).

Noted without error: C-002's 60 mT is a resistive half-value at 100 mK; the passage does not restate the field orientation (Fig. 7b of that source is along c, and [31] finds the crystal transition isotropic). C-005's specific heat covers 0.4-10 K, so it cannot speak to a 0.35 K transition; now stated. C-004 numbers are the preprint's.

## 2. Numbers

Scripts and renderings were kept outside the review folder.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, Fig. 3c peaks | ±0.43 mV (1 nA), ±0.70 mV (100 nA) | ±0.44, ±0.69 | peak pixels on a 900 dpi crop against the axis ticks | yes |
| D-02, Fig. 3b zero bias at 1.0-2.8 K | 0.09, 0.30, 0.57, 0.85 | 0.08, 0.29, 0.57, 0.84 | 900 dpi crop | yes |
| D-02, BCS model | 0.05, 0.25, 0.56, 0.86 (3.0 K); 0.71 (3.5 K); 0.59 constant gap | same | reran the model script | yes |
| C-04, refit of Fig. 2e | exponential 122 to about 570 nm | same numbers, but 570 has a fitted baseline of −0.73; positive-baseline fits span 122-320 | reran the fit; points compared with a 900 dpi crop | no: reworded |
| C-04 | ξ > 180 nm | 181 nm | (Φ0/2π·0.01 T)^½ | yes |
| B-01 | zero bias 0.51, peaks ±0.092 mV | 0.51, ±0.093 | Dynes, Γ = 0.025 meV, 138 mK | yes |
| B-02 | Tc 0.349 K | 0.349 K | 0.053/(1.764 × 0.08617) | yes |
| D-05 | 3.25; 2.46; 3.5 | 3.25; 2.46; 3.48 | 2Δ/kTc | yes |
| B-05, I-1 | bulk field at least six times the STM bound | two to six times | [30] 60 mT; [31] Fig. S16 about 20-45 mT; bound 10 mT | no: corrected |
| D-06 | 77.5 μS = "2e²/h ÷ 2" | 2e²/h = 77.5 μS | 7.748e-5 S | no: corrected |
| D-06 | "a few kΩ" shifts the peaks as seen | 2.5-5 kΩ | series-resistor model, Δ = 0.42 meV, broadening 0.002-0.1 meV | yes |
| E-04, Fig. 4c | reference point about 2 nm from defect | about 1.4 nm | cross separation against the 2 nm scale bar | no: corrected |
| E-04 | ξ ≈ 13 nm | 12.8 nm | (Φ0/2π·2 T)^½ | yes |
| E-07 | ARPES gaps 3-5 times larger | 3.3-4.8 | 1.4/0.42, 2/0.42 | yes |
| E-01 | vortex spacing about 70 nm at 0.5 T | 69 nm | 1.075 (Φ0/B)^½ | yes |

## 3. Quotations

All 34 claim texts were matched against the paper: 31 exactly; A-04, B-07 and D-05 differ only by end-of-line hyphenation in the extraction and were checked in the PDF text. Quoted strings in the scrutiny blocks and synthesis were matched mechanically; none was unmatched. Source quotations: see section 1.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis appendix was updated for C-04, D-06 and E-04, and Appendix B for C-001 and C-003.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | p. 4 gives both the suppression temperature (0.5 K) and the fitted Tc (0.35 K); "~0.5 K" is where the gap vanishes | yes | none: the abstract calls it Tc, and a headline claim that holds only in narrower form is Major | — |
| B-05 | Resistive fields have no single value; flakes give millitesla and the crystal's zero-resistance state is fragile | partly | answered with evidence; ratio corrected | — |
| C-02 | One vortex is what a few-mT remnant field gives | yes | none: no lattice is shown | — |
| C-03 | With Δ near kBT, core states merge, so a filled core is the expected signature | no | added to the block; verdict kept: a filled core does not resolve bound states | — |
| C-04 | "~200 nm" is hedged, agrees with ξ > 180 nm from Fig. 2a and with [31] | no | verdict raised to Supported; severity removed (was Major) | Abstract and p. 7 "about ξ ~ 200 nm"; Fig. 2a; Fig. 2e. The claim is an order of magnitude and stands; only the printed ± 14.3 nm fails |
| D-06 | One tip condition saw small gaps elsewhere, which a gapped tip could not | partly | severity lowered, Major to Minor | p. 8 and Fig. 3d (same tip, two spectral types); Δ is taken at 1 nA, where a series drop is negligible, so D-01 and the tip conclusion stand |
| D-07 | Fig. 3d shows two tight families with no intermediates | yes | none: without counts, positions or a boundary, "two distinct phases" lacks evidence | — |
| E-01 | pp. 9 and 12 report maps over multiple areas and fields; [49] agrees for flat terraces | yes | none: no map is shown | — |
| E-04 | The spectrum on the defect is fully gapped with no in-gap state, whatever the reference | no | severity lowered, Major to Minor | Fig. 4d and p. 9; the conclusion that this defect does not set the area dependence stands and needs only the one-defect caveat |
| F-01 | Two gap scales are directly seen | yes | none: follows B-05 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Bulk-crystal field stated only as 60 mT, "six times" | Added [31] crystal, "two to six times" | group_B, 06, ref_30, ref_31, citations | B-04, B-05 | no |
| 2 | [49] cited for a normal bulk at 100 mK | Dropped | group_B, citations | B-05 | no |
| 3 | [35] specific-heat range not stated | Stated | group_B, 06, ref_35, citations | B-05 | no |
| 4 | Refit range included an unphysical fit; finding overstated | Reworded, verdict Supported | group_C, 06 | C-04 | yes |
| 5 | Same-tip contrast not weighed in severity | Defence added, Minor | group_D, 06, 05 | D-06 | severity only |
| 6 | Wrong formula for 77.5 μS; unquantified "few kΩ" | Fixed | group_D | D-06 | no |
| 7 | Defect distance 2 nm | 1.4 nm | group_E, 06, 00 | E-04 | no |
| 8 | On-defect gap not weighed in severity | Defence added, Minor | group_E, 06 | E-04 | severity only |
| 9 | Synthesis did not mark the ARPES gaps as preprint values | Marked | 06 | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits that remain: published versions of the preprint-read sources were not opened (C-004's gap values could differ); C-012 was read as an abstract; bulk-crystal fields from [31] are read by eye from a figure.
