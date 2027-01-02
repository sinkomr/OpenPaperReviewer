# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning that produced them)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 16 matches, 2 without an identifier (C-014, C-018). Quotations of the full-text sources (C-001 to C-009, C-012) matched mechanically against the downloaded copies. The key passages behind C-001 (b = −2.3 eV, Fermi-level condition), C-003 (positive MR for B⊥ in plane, 300 arcsec, fully strained), C-004 (tilt, 9 meV), C-006, C-007 and C-012 (no mention of negative MR or anomaly) were read. The abstract of [17] (C-010) was fetched again from OpenAlex and matches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Cano et al. 2017 | full_text | source valid; review's use went further than the source | unsupported (one sentence) | E-03 and I-1 reworded: the source treats gapless four-band crossings, not a strain-gapped phase; the gapped case is now labelled the review's own open question |
| C-011 | Dyakonov, Khaetskii 2017 | metadata | could not open | — | stays unverified |
| C-013 | Polak et al. 2017 | abstract | abstract does not settle the point | — | stays unverified |
| C-014 | Yoshizaki, Tanaka 1976 | none | could not open | — | stays unverified; E-06 rewritten so that it does not claim a contradiction |
| C-018 | Khaetskii 1984 | none | could not open | — | stays unverified |

Valid: C-001 to C-006, C-008 to C-010, C-012, C-015 to C-017 (13 sources). C-015 to C-017 were checked against the record lookup and their recorded abstract quotations only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 strip model, potential | V = (2ρI/πt) ln cosh(πL/2w) | same | conformal map of the insulating strip to a half plane, source and sink on one edge, voltage on the other | yes |
| B-01 ratio to Hall bar | 0.68 against 1.10; 0.62 | 0.679 / 1.100 = 0.617 | L = 660 µm, w = 600 µm | yes |
| B-01 sheet resistance | near 210 Ω/□ | 214 | 132 / 0.617 | yes |
| B-01 weights | 1.26, −0.26 | 1.261, −0.261 | ½(1 ± u tanh u / ln cosh u), u = 1.728 | yes |
| B-01 corrected MR at 7.5 T | −25 %, +8 % | −24.7 %, +8.2 % | nonlinear two-equation solve, assumes in-plane isotropy | yes |
| E-01 Fermi level | 30–75 meV | 30–74 meV | ħ²(3π²n)^(2/3)/2m*, n = 2.67–3.41×10¹⁷ cm⁻³, m* = 0.024–0.05 m0 (0.05 is an assumed upper value) | yes |
| A-04 strain splitting | about 9 meV | 9.2 meV | 2 × 2.3 eV × 0.0020 | yes |
| E-07 longitudinal MR at 1.5 T | about a tenth of 7.5 T | 0.11, 0.10, 0.11 | 3.5/32, 2.0/20, 3.1/27 | yes |
| E-07 spin Hall angle | γ near 0.5 needed | not reproducible as a benchmark | the order of magnitude γ² is generic; that 0.5 is implausible for these bands was unsourced recollection | removed |
| C-10 | B² would need a ratio of 3.5 | (7.5/4)² = 3.52; observed about 2.3 | Fig. 2a | yes |
| D-02 mobilities | 5250, 6340 | 5250, 6341 | slope/(R□·t) | yes |
| A-03 strains | −0.0012, +0.0009; ±0.0014 | same | Table I | yes |

Figure values read again at 200 dpi: Fig. 3a (−32, −20, −27 % at 7.5 T), Fig. 3b (−3.5, −2.0, −3.1 % at 1.5 T), Fig. 3c (S1 minimum −15 %, crossing 5.2 T, +18 %; S2 about 0; S3 −5.5 %), Fig. 3d (−10.5, −4, −7 %). Fig. 1b: the voltage amplifier is on B2–B3.

## 3. Quotations

All 43 claim texts were compared with the paper text: 33 exact, 10 not matched by the script because of column breaks, vector symbols, hyphenation and page breaks (B-01, C-02, C-03, C-10, C-11, D-02, E-01, E-04, F-03, F-07). All ten were compared by hand and are verbatim. One location was wrong: C-10 is on p. 9, not p. 10.

## 4. Consistency

No differences between blocks and synthesis table were found before the changes below. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | With the Fermi level far above the nodes, as the review estimates, no anomaly is expected, so the negative MR in these films must be something else. Sec. I says only 'dominant mechanism'. | no | answered with evidence; Major kept; confidence High → Medium | — |
| E-03 (Major) | The TI-phase films show the same effect without Dirac points; field-created nodes are not shown for a gapped film. | partly | answered; C-007 use narrowed; Major kept; confidence High → Medium | — |
| B-01 (Major) | The rewiring is disclosed, S2 and S3 are proper bars, signs agree. | partly | verdict Contradicted → Partially Supported (the claim holds for S2, S3); Major kept; confidence High → Medium | — |
| A-06 (Major) | It is an expectation in the introduction; the substrate is non-conducting; the conclusions rest on signs, judged elsewhere. | no | severity lowered Major → Minor | Sec. I, p. 2 ('we expect'); Sec. II B, p. 3 (substrate); Fig. 3. The headline statements narrowed for geometry and interpretation are narrowed by B-01, E-01 and E-03; A-06 adds a caveat only |
| E-05 (Major) | The sentence is about the HgTe experiment, and [17] gives a non-anomaly explanation for it. | no | verdict Unsupported → Partially Supported; severity Major → Minor; block on E-06 removed | Sec. III, p. 5 (the sentence's paragraph); Sec. IV, p. 6 uses HgTe only to say negative MR can be induced in a TI phase, which stands |
| E-06 (Major, Contradicted) | 'A wide range of fields' is the range below the crossing; the sentence cites [24], not [17]. | no: the review's strongest reading conceded it | verdict Contradicted → Partially Supported; severity Major → Minor | Sec. III, pp. 5–6: the paper goes on to describe a field-induced reduction of the gap; with the abstract of [17] the statement holds below HM, and no conclusion depends on more |
| E-07 (Major) | It is offered as 'may'; the field range is 'ωcτ ≳ 1'; neither abstract nor conclusion rests on it. | partly | severity Major → Minor; verdict Unsupported kept; unsourced spin-Hall-angle argument removed | Abstract, p. 1 and Sec. IV, p. 6 say 'other mechanisms' without naming this one; that statement rests on the B⊥ data (E-02) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 'Contradicted' for the no-crossing statement, though the abstract of [17] allows it below HM and the cited [24] was not read | Partially Supported, Minor | group_E, ref_17, synthesis | E-06 | yes |
| 2 | HgTe sentence judged as a statement about the films | Partially Supported, Minor; block removed | group_E, ref_17, synthesis | E-05 | yes |
| 3 | B-01 rated Contradicted although the claim holds for S2, S3 | Partially Supported | group_B, synthesis | B-01 | yes |
| 4 | A-06 severity too high | Minor, confidence Medium | group_A, synthesis | A-06 | no |
| 5 | E-07 severity too high; spin Hall angle benchmark unsourced | Minor; argument removed | group_E, synthesis | E-07 | no |
| 6 | C-007 applied to a strain-gapped film | reworded and labelled as the review's own question | group_E, synthesis, citations.json | E-03 | no |
| 7 | Reply from the review's own Fermi-level estimate not addressed | added | group_E, synthesis | E-01 | no |
| 8 | C-02, C-03 rated Minor for wording | Cosmetic | group_C, synthesis | C-02, C-03 | no |
| 9 | Summary said all films are metals with high Fermi level; α-Sn density was not measured | limited to SnGe | synthesis | E-01 | no |
| 10 | C-10 location p. 10 | p. 9 | registry | C-10 | no |

Final sweep: no source is marked removed or nonexistent; a search of the phase files found no remaining use of the overstated C-007 sentence or of the 'Contradicted' reading of [17].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-018 ([26], [25]: the spin-orbit mechanism, E-07); C-013 ([18]: alloying leaves the topology unchanged, A-01); C-014 ([24]: no Landau-level crossing, E-06). No Critical finding, Major finding or Contradicted verdict rests on them.
