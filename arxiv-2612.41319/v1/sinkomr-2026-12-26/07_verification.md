# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Oba and Inoue 2016 (ref. 60) | metadata | could not open | - | kept as unverified; A-02 does not rest on it |
| C-012 | Chen et al. 2018 (ref. 71) | none | could not open | - | kept as unverified; C-03 does not rest on it |
| C-013 | Doi and Edwards 1988 (ref. 87) | none | could not open | - | kept as unverified; E-08 does not rest on it |
| C-014 | Oba and Inoue 2018 (ref. 54) | none | could not open | - | kept as unverified; no finding rests on it |

Valid: C-001 to C-009 and C-011 (10 sources). C-010 to C-014 were missing from the citations table and were added.

Record lookup: 12 match, 1 flagged, C-013 has no identifier. The flag (C-003, first author) is a misspelling in the arXiv record ("Geneiser"); the PDF prints "Genieser", as the review does. Abstracts of C-001, C-002, C-006, C-007, C-008 and C-011 were fetched again from OpenAlex; full-text quotations of C-003, C-004, C-005 and C-009 were matched against the downloaded PDFs.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | Δn 1.3e-4 at 10 Pa, slope 0.54 | 1.34e-4, 0.535 | digitising script rerun on the embedded Fig. 6 | yes |
| E-02 | 4,000-9,000 times C_PIB | 3,700-9,000 | 1.34e-4/10 = 1.34e-5; 3.3e-4/60 = 5.5e-6; each over 1.48e-9 | lower end corrected |
| E-02 (new) | stress-range mismatch | about 1,000 | Fig. 5c N1 ≈ 8e4 Pa; Fig. 6 α = 5 ends at 68 | - |
| E-02 (new) | gap if the axis is kPa | 4-9 times | 5.5e-9 and 1.34e-8 over 1.48e-9 | - |
| E-02 retardance | 0.7 rad; 0.6 rad | 0.65; 0.60 | 4π × 0.22 mm × Δn / 550 nm | yes |
| E-04 | spread 2.7-3.9 before, 1.8-3.8 after | same | script rerun: 3.91, 3.31, 3.57, 2.69, 1.71; 2.96, 3.03, 3.81, 2.83, 1.82 | yes |
| B-02 | drift of a few µm | about 4 µm | D = 500 × 1e-10 × 0.0057 = 2.9e-10; D/0.0127 m = 2.2e-8 m/s; × 182 s | yes |
| B-02 | secondary flow about 2 cm/s | 1.9 cm/s | Ω = 500 × 0.5/12.7 = 19.7; 1190 × Ω² × (5e-4)² × 6e-3 / 0.036 | yes |
| B-02 | rise 0.9 µm/s | 0.85 µm/s | 2 × 140 × 9.81 × 1e-10 / (9 × 0.036) | yes |
| B-05 | CP "up to about 3" | peak 3.1, time average 1.5 | orange trace digitised from the embedded Fig. 3b | yes, but verdict was wrong |
| B-06 | PP integral tens of µm | 36 µm | trapezoid over the digitised blue trace | yes |
| D-02 | azimuthal range rises with radius | 22-181 (second harmonic, 1.28 s) | re-measured on Fig. 5d at r/R = 0.15-0.9 | yes |
| A-03 | -0.027θ | -0.027θ | 1.46/1.50 - 1 | yes; the printed fraction was misread |

## 3. Quotations

All 29 claim texts were matched against the paper's text: 27 exact. A-03 (a set fraction) and D-02 (hyphenation at a line break) were checked by hand on the rendered page and the text. A-03 was not verbatim: the paper prints n2/n1, the review had n1/n2. D-05 was located on p.9 and is on p.10.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Inward drift toward lower rate is what shear-induced migration predicts | yes (scale estimate, C-001) | none | — |
| B-03 | The CP frames plainly lack the PP cluster | partly: one unmatched pair | none; block corrected | — |
| B-04 | The claim is about mitigation, which the frames show | yes | none | — |
| B-06 | Velocity traces are a quantification | yes: axis and estimator missing | none | — |
| D-02 | δ grows with h, as p.8 says; "homogeneously" means no front | yes, narrower form stated | none | — |
| E-01 | Optics and force are recorded together | yes: no conformational quantity | none | — |
| E-02 | The stress axis is mislabelled (kPa); departures from linearity occur in strong flows | no | answered: gap still 4-9 times, no procedure, curve not validated; Critical kept | — |
| E-04 | Fig. 6b curves agree above a few Pa | yes: they did before projection | none; Critical kept, as no narrower effect of the projection is supported | — |
| A-05 | A design capability statement | yes | none | — |
| A-06 | No parameter is fitted to stress data; N2/N1 is an assumption | no: "Contradicted" not shown | verdict lowered to Unsupported; Major kept | p.1 and Eq. 13 (p.10): nothing shows a fit; the claim survives as unverified, not as false |
| C-01 | The claim is about height-normalised profiles; modulation proportional to h collapses when divided by h | no | verdict lowered to Partially Supported; severity Major to Minor | p.8 ("normalized by the local sample thickness", h(r) = rα): uniform shear rate and the collapse of the modulation stand; only the labelling of Fig. 4g needs correction. Raw-frame grading stays under D-02 |
| E-05 | It is offered only as a possibility needing more work | partly | severity Major to Minor | p.11 ("This hypothesis requires further investigation") and the Fig. 6 caption: a stated limitation; no conclusion uses it |
| B-05 (Minor, checked because the verdict was Contradicted) | "Mean" velocity is the average over the record | no | verdict to Supported, no severity | p.8 and Fig. 3b: average is 1.5 µm/s, under 2 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Missed: Fig. 6 stress axis is about 1,000 times below Fig. 5c stresses | added, with the kPa reading and what it does and does not change | group_E, 05, 06 | E-01, E-02, E-05 | no |
| 2 | Paper's refraction formula misquoted as n1/n2 | n2/n1 | registry, group_A, 00, 06 | A-03 | no |
| 3 | "Few distinguishable beads" in CP at t = 0 is wrong; beads are clearly visible | removed | group_B, 06 | B-03 | no |
| 4 | Contradicted rested on reading "mean" as instantaneous | Supported | group_B, 05, 06 | B-05 | yes |
| 5 | Contradicted although the height-normalised modulation does collapse | Partially Supported, Minor | group_C, 06 | C-01 | yes |
| 6 | Contradicted with no evidence of any fitted parameter | Unsupported | group_A, 06 | A-06 | yes |
| 7 | Hedged remark rated Major; "first milliseconds" argument depends on the axis unit | Minor; argument made conditional | group_E, 05, 06 | E-05 | severity only |
| 8 | Ratio range 4,000-9,000 | 3,700-9,000 | group_E, 06 | E-02 | no |
| 9 | D-05 page; extinction angle in the C-006 abstract not mentioned | p.10; added | registry, group_D | D-05 | no |
| 10 | Five cited sources missing from the citations table; ref. 84 stated from memory | added C-010 to C-014; reworded | citations.json, groups A, C, E, 06 | A-02, C-03, E-05, E-08 | no |

The redrawn figure was not regenerated; its caption now states that it takes the axis as labelled.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (that ref. 60 reports cone-and-plate polarization imaging, by title, A-02); C-012 (ref. 71 as the paper's source for the beam-splitter effect, C-03); C-013 (ref. 87 as the paper's source for N2/N1, E-08); C-014 (none). No Critical or Contradicted finding rests on an unverified source.
