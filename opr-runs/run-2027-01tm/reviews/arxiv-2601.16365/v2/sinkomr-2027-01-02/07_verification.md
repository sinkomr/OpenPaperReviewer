# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Sprague et al. 2024 | full_text | error | unsupported | One statement was wrong (where the hybrid functional puts the Weyl crossing). Patched in B-04, B-06, E-06, ref_16 and the synthesis; B-06 re-rated |
| C-006 | Heinrich et al. 2024 | full_text | error | other | The draft omitted the authors' own attribution of the coexistence to oxidation. E-03 re-judged |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-015, C-016 (13 sources). Records of all 15 matched in `verify_citations.py` (titles with mathematical markup compared by hand).

Quotations: those of C-001, C-003 and C-010 were checked against the OpenAlex abstracts; the others against the source files. Four were replaced: C-004 (the old sentence did not state the classification; now the EuZn2Sb2 row of Table II, and the note's "Table I" corrected), C-008 (the old one concerned the substrate, not in-plane order), C-011 (ended mid-phrase), C-016 (not verbatim).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Topic 2, I-2 | Fig. 4a period 0.0104, about 96 layers (91 to 101) | 0.0105 to 0.0109, about 93 (91 to 95) | plotted points taken from the PDF vector graphics; least-squares cosine on a polynomial-in-log envelope, both sides, several windows | in substance; values corrected |
| D-03, Topic 2 | Fig. 4b period 0.0107, about 93 (89 to 99) | 0.0107 to 0.0112, about 91 (89 to 93) | same | in substance; values corrected |
| D-02 | period for 84 layers 0.0119 | 0.0119 | 1/84 | yes |
| D-01, I-2 | width 0.30 r.l.u., zeros 0.67 and 1.33 | 0.295; 0.667, 1.333 | 0.886/3; 1 ∓ 1/3 | yes |
| E-06, I-1 | three layers about 2.3 nm | 2.29 nm | 3 × 7.617 Å | yes |
| D-03 | 88 layers about 67 nm | 67.0 nm | 88 × 7.617 Å | yes |
| C-04 | 2θ about 92°, factor about 1e-3 | 92.2°, 1.4e-3 | λ = 12398.4/1129.8 = 10.97 Å; sin θ = λ/2d; cos² 2θ | yes |
| Topic 3 | ratios about 1e3 and about 3 | 1.7e3; 3.1 | 0.5/3e-4; 0.40/0.13 | yes |
| Fig. 3 readings (C-02, C-03, extraction) | peak values, background, Fig. 3b values and noise | read again from a 400 dpi render | — | yes |
| Fig. 2 readings (B-02, B-03) | A-point energies, crossing near -0.21 eV | read again from a 600 dpi render | — | yes |

## 3. Quotations

All claim texts were compared with a non-layout extraction by `build_claims.py`: 14 exact, 13 as words only (symbols and fractions), 1 not found. The unmatched one (B-05) was checked by hand against the layout text (Sec. IIIA) and is verbatim. The numbers in the word-only matches were checked against the layout text.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis tables were updated with the changes below. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (as drafted: surface WSM and lower TCI) | It is a proposal; the lower region is some 80 to 90 layers thick, where a bulk class applies, with in-plane moments favoured by bulk data | no, for the lower half | claim split: E-06 (surface) stays Unsupported, Critical; E-08 (lower layers) Partially Supported, Major | Sec. IIIB (Laue thickness, preference for in-plane moments) and Sec. IIIA (class with the cited [15]): a narrower, conditional form of the lower-layer proposal survives. Nothing answers the slab objection for the surface layers |
| B-02 | Sec. IIIA cites Li et al. [15] for the same class; that work computes symmetry indicators and finds a TCI at every U | partly | verdict Partially Supported to Supported; severity Major to none | Sec. IIIA, "a similar conclusion reached by another computational study [15]": the class stands as written. The missing invariant and the Fig. 2e/2g difference are kept as a minor point |
| B-04 | Fig. 2f, h show non-degenerate crossings, and out-of-plane FM agrees with [16] | yes | none | — |
| B-06 | The energy is a calculated value, reported as such; "can support" is not a measurement claim | no | severity Major to Minor | Sec. IIIA presents it as the calculated dispersion; Abstract and Sec. IV state neither the energy nor massless carriers, so every conclusion stands once a Fermi-level caveat is added. The proposal that does depend on the level is judged in E-06 |
| B-07 | "Protection afforded by topology" means protection that needs no crystal symmetry | yes | none; Major kept because Sec. I's contrast with "topologically trivial" lower layers must be withdrawn | — |
| D-01 | The width of the broad signal matches three layers | yes | none; a number with no shown fit on a headline claim | — |
| D-02 | A fit with a depth profile could give 84 | yes | none | — |
| D-04 | Laue counts sum to the total and the widths differ | yes | none | — |
| E-01 | The text says "possibly" (Sec. IIIB, Sec. IV) | partly | answered: Sec. IIIB's last sentence on the mechanism and Sec. IV ("due to oxidation", "unoxidised layers") drop the hedge, so the limitation is ignored by the conclusions | — |
| E-05 | It is worded "We also suggest" and both signals set in near 13 K | yes (onset unresolved, precedent opposite) | none | — |
| E-07 | The REXS does settle AFM against FM: both are present | partly | none: the reconciliation of topology and moment direction still rests on calculation and [11] | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fringe readings and layer counts imprecise | replaced by fits to the plotted points | group_D, 05_methods, 06_synthesis, claims.json | D-02, D-03, D-04 | no |
| 2 | Sprague et al. misdescribed on the Fermi level | rewritten | group_B, group_E, ref_16, 06_synthesis, citations.json | B-04, B-06, E-06 | B-06 severity Major to Minor |
| 3 | E-06 held two claims with different support | split into E-06 and E-08 | registry, group_E, 05_methods, 06_synthesis, citations.json | E-06, E-08 | E-08 new: Partially Supported, Major |
| 4 | B-02 judged without counting the cited calculation | re-judged | group_B, 06_synthesis | B-02 | Partially Supported, Major to Supported |
| 5 | Heinrich et al. said not to report the mechanism | re-judged | group_E, ref_30, 06_synthesis | E-03 | Partially Supported, Minor to Supported |
| 6 | E-01 and E-06 listed as blocked by D-04 although each fails on its own grounds | "Blocked by" removed | group_E | E-01, E-06 | no |
| 7 | Four source quotations weak, cut or not verbatim; one table number wrong | replaced | citations.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the two erroneous statements. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Weber et al., Zhang et al. and Łażewski et al. were reached as abstracts only; the review rests on them only for what the abstracts say, and A-02 and A-03 remain Cannot Evaluate. Preprint versions were read where the published text was not opened.
