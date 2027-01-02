# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). All ten records matched in `verify_citations.py`; the two "title not found" lines (C-005, C-007) are shortened or differently typeset titles. C-001 was queried again in XrayDB; the supporting passages of C-002, C-003, C-006 and C-010 were found again in the downloaded preprints, and C-005 was searched. The abstract quotations of C-004, C-007, C-008 and C-009 are as recorded in Phase 4 and were not fetched again; no Critical or Major finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 line positions | 39.88°, 40.19°, 37.52° | 39.88°, 40.19°, 37.52° | d = 1.540598/(2 sin 20.845°) = 2.1647 Å; 2 asin(λ/2d) for 1.47635, 1.48751, 1.39247 Å (XrayDB) | yes |
| A-07 Scherrer | about 90 nm from FWHM 0.09° | 85-100 nm | 0.9 × 0.15406 / (0.0015 × 0.940); width read again on the log-scale panel as about 0.085° | yes |
| A-07, 16 nm Pt | about 0.5° | 0.53° | 0.9 × 0.15406 / (16 × 0.940) rad | yes |
| B-08 Keff | 0.24 (0.30) MJ/m³ | same | 0.80 × 6.0e5 / 2; 0.80 × 7.5e5 / 2 | yes |
| B-08 Fig. 5b axis | same factor | same | right-axis 0.67 MJ/m³ at 0.80 T | yes |
| B-08 loop areas (added here) | µ0HK 0.27, 0.13, 0.26, 0.25 T | new | 2 × area between branches: about 135, 65, 130, 127 mT for Fig. 5d, 5e, 7c, 7d | new finding |
| D-08 KU | 0.66 + 0.35 = 1.00 | 0.66 + 0.34 = 1.00 | S p. 11 gives the formula with 0.34 | corrected |
| B-01 moment | 264 expected; 209 is 55 (21 %) low | same | 600 × 3.6e-7 = 216 µemu/cm²; + 6 × 8 = 264 | yes |
| B-02 | about 1.5 layers | 1.53 | 55 / (600 × 0.6e-7 × 1e6 = 36) | yes |
| D-03 half-periods | 0.20, 0.32 µm | 0.20, 0.36 µm (FFT); 0.21, 0.29 µm (chords) | images extracted from the PDF; field 2 µm × 245 / 105 px = 4.7 µm | yes |
| C-02 Langevin at 0.7 T | 0.58-0.64 against 0.82-0.90 | 0.58, 0.64; 0.82-0.90 | L(0.7 a), a from S Fig. 7b | yes |
| C-02 sense of a | larger a = easier in plane | same | ρM ∝ L(a µ0H), in-plane component | yes |
| C-06 | Mo 20-30 % low at 50-200 mT | 19-30 % | 1.25/1.55, 0.75/1.0, 0.40/0.57 from Fig. 7d | yes |

The posteriors quoted for C-02 and C-09 were checked against S Figs. 7 and 8 and agree.

## 3. Quotations

`build_claims.py` first left seven claim texts unmatched (A-01, B-01, C-01, C-05, C-06, C-07, F-03); all were checked by hand. A-01 had "ultra-high" for the paper's "ultrahigh"; C-07 and F-03 carried retyped mathematics and were cut to verbatim text (C-07 now quotes the sentence without its number). B-01 (split across a page), C-01, C-05, C-06 (line-break hyphens) and F-03 (an inline superscript in the extraction) are verbatim and correctly located; the program still lists these five.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt afterwards from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | The Mo scan on a similar substrate has no spikes, so they are not source lines | partly | answered with evidence: origin stated as probable; the width argument stands alone. Major kept: a structural result reported as fact must be withdrawn | — |
| A-10 | Fig. 4c,g shows the breakdown directly | yes | none | — |
| B-01, B-02 | 209 ± 20 is consistent with the one-Pt-interface line | yes | none | — |
| B-08 | Keff came from loop areas, not from HK | no | answered with evidence: the plotted loops give a smaller value still | — |
| C-02 | "Uniform" means every layer is perpendicular; S p. 10 admits limited resolution | yes; the Conclusions call the layers magnetically uniform without that caveat | none | — |
| C-06 | Agreement holds at 700 and 10 mT and for Ta | yes | none | — |
| D-03 | Domain width may be defined as a full period | yes (images and plotted FFTs differ by 3 under any definition) | none | — |
| D-06 | Ta 1.5 and 2.0 nm have nearly the same HK and PMA fraction (Fig. 5a,b), so Fig. 8a vs 8c is a terrace comparison | no | answered with evidence; block and synthesis reworded; confidence High to Medium; headline rule keeps Major | — |
| D-08 | The supplement states the forced DMI and small domains | partly | severity lowered, Major to Minor | S Sec. 3.2, p. 12, states both limits and offers the run only as a coupling test; the Conclusions (p. 9) do not rest on it |
| E-01 | The abstract conditions the claim on minimized terracing | no | narrow-terrace counter-example dropped; Major kept, as no torque or motion is measured | — |
| E-03 | The trade-off is an expectation from the decay length | partly | severity lowered, Major to Minor | Sec. I, p. 1 (exponential spin-current loss, Ta about 2 nm); title, abstract and other conclusions stand with a "not measured" caveat |
| E-04 | Sec. IV.A itself says HK is lower than on Si | yes | none; a headline claim that holds in part is Major by the rubric | — |
| C-09 | All of layers 2-6 have HK > 0 in Fig. 7h, so they do form "with PMA" | no | verdict lowered from Contradicted to Partially Supported; severity Major to Minor | Fig. 7h with the sign convention of Sec. IV.A, p. 5; the Conclusions (p. 9) say only that the first layer loses PMA, which stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the XAS figure was missing. It is S Fig. 2; "as shown in Fig. 2" breaks across a page | Block rewritten, references to a missing figure removed | group_E, 00, 01, 02, 05, 06 | E-07 | Cannot Evaluate, Minor → Supported |
| 2 | "Contradicted" overstated: layer 3 keeps positive anisotropy | Verdict and text revised; issue moved to minor points | group_C, 06 | C-09 | Contradicted, Major → Partially Supported, Minor |
| 3 | The HK values taken as sound are not borne out by the paper's plotted loops | Loop-area evidence added; strongest reading of B-08 revised | group_B, group_C, 05, 06 | B-08, B-09, C-07 | B-09 and C-07: Supported → Partially Supported, Minor |
| 4 | D-08 rated Major although the supplement states the main limits; KU term given as 0.35 | Severity lowered, limits acknowledged, 0.34 | group_D, 06 | D-08 | severity Major → Minor |
| 5 | E-03 severity too high | Lowered | group_E, 06 | E-03 | severity Major → Minor |
| 6 | D-06 did not answer the like-for-like Ta reply | Reworded, confidence lowered | group_D, 06 | D-06 | no (confidence Medium) |
| 7 | E-01 used the narrow-terrace film against a claim that excludes it | Removed | group_E | E-01 | no |
| 8 | A-07 did not weigh the spike-free Mo scan | Added | group_A, 06 | A-07 | no |
| 9 | B-01 did not note the lower moment of the single Mo film in Fig. 7d | Added | group_B | B-01 | no |
| 10 | Three claim texts not verbatim | Fixed | 02 | A-01, C-07, F-03 | no |
| 11 | C-005 note said anisotropy is not mentioned | Note corrected | citations.json | F-01 | no |
| 12 | Citation verification stated as partial although every source is confirmed | Set to all | 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts or preprints, as `citations.json` records.

Not verified: the loop areas, XRD widths and line positions, and Fig. 7 values are read from plotted figures, not from data; the XRR fit ranges (A-04) and STEM images (A-10, A-11) were not re-examined.
