# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Xu et al., PRB 104, 125127 | full_text | error | unsupported | statement patched (A-02 block, reference file); A-02 re-judged |
| C-007 | Lv et al., Phys. Rev. Materials 10, 094803 | metadata | could not open | — | record completed; no finding rests on it |

Valid: C-002, C-003, C-004, C-005, C-006 (5 sources). Their recorded quotations were matched mechanically against the downloaded copies, as was C-001's. C-001's other uses (out-of-plane Hc2, 50% criterion, field along b, which is perpendicular to the layers in its orthorhombic setting; 0.14 T at 1.9 K from its Fig. 2d) were checked on the page and hold.

Record lookup: C-001, C-003, C-004, C-005 match; C-002 and C-006 differ only in preprint year against publication year; C-007 differed because the entry had no authors or year, now added from Crossref. Background references [45], [48] and [49] of the paper, which the triage left to this phase: first author and year match their arXiv records.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | 6.3 mT | 6.32 mT | Φ0/(2π × 303.3 nm × 171.6 nm) | yes |
| D-02 | 128 nm, 30 nm, 489 nm | 128, 30.4, 489 nm | ξ = (Φ0/2πB)^½; triangular lattice (2Φ0/√3B)^½ | yes |
| D-01 | map axis ratio 1.09-1.14 | 1.14-1.17 (thresholds 0.35-0.75) | own colour-bar inversion and second moments on a 600 dpi crop | no, corrected |
| D-01 | drawn ellipse 1.2 | 1.20 | 518/430 pixels | yes |
| D-02 | cuts 270-280 nm | 270, 283 nm; map about 300 nm | arrow lengths against the 60 nm bar | yes |
| C-04 | depth at 0.8 K 0.17 ± 0.05 | about 0.19 (0.6 K: 0.41) | pixel depths below the ±1.5 mV level | yes, reworded to about 0.2 |
| C-04 | thermal depth 0.97-0.98 | 0.965-0.976 | Dynes with Δ(T), Γ 0.02-0.05 meV, thermal convolution | yes (about 0.97) |
| C-05 | 18 times | 17.8 at 0 K, about 17 at 0.4 K | 356/20 | yes, reworded |
| Topic 2 | 18, 6.5, 3.3, 1.6° | 18.5, 6.5, 3.2, 1.6° | sin²t(Γ² − 1) = 1.14² − 1 | one entry corrected |
| D-06 | 3.5 to 0.35 µeV | same | (0.42 meV)²/E_F | yes |
| B-03, B-05, B-07 | 2.1; 65%; 1.35 | 2.1; 66%; 1.35 | from plotted extremes | yes |

Figure readings checked: Fig. 2c,d against Fig. 3b,f (minima 90° apart: confirmed); Fig. 4e (the statement that coherence peaks are gone by 0.6 K was too strong: 0.7 K shows weak ones); Fig. 5b,c (no visible splitting: confirmed).

## 3. Quotations

All 31 claim texts were matched against the paper's text: 27 exactly. B-02, B-07, D-04 and E-02 were not matched (line-break hyphens and symbols) and were checked by hand: verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated by hand for the changes below; the validator compares the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | the Z2 values are the published ones | no | verdict raised to Supported | Results, p. 4, with [C-003], [C-001]: same values at the same U |
| A-03 | refined a = b (Fig. S3); transport samples oriented by single-crystal diffraction | no | answered: no stacking result is reported for those pieces; Major kept | — |
| B-04 | the modulation is already flat near the top of the transition | partly | severity lowered to Minor | Fig. 2c (2.2 K), Fig. 3e (2.5 K): amplitude is gone at near-normal resistance, so only a sweep above Tc is missing and no conclusion changes |
| B-09 | domains; tilt needs large anisotropy | partly | answered with evidence; tilt wording weakened; verdict and Critical kept on the opposite phases and untested stacking | — |
| C-04 | temperatures or surface differ; series is only illustrative | yes | none | — |
| C-05 | Fig. 3f zero-resistance field is about 20 mT; these crystals have lower fields than Xu's | no | answered in the block; confidence High to Medium | — |
| D-01 | linecuts show more elongation than the map (about 1.4) | no | added to the block; Major kept | — |
| D-02 | cut arrows only mark directions; decay length loosely called coherence length | partly | added; ξ still conflicts with the 10 mT imaging field | — |
| D-03 | Figure S10 shows it | yes (unseen) | none | — |
| D-04 | Figure S10 orthogonal cores exclude tip effects | no | answered with evidence: stacking domains would remain; Critical kept | — |
| D-06 | the claim only says "consistent with"; no splitting disfavours a clean trivial core | no | block rewritten; confidence High to Medium; Major kept (a headline claim that stands only in narrower form is Major by the rubric) | — |
| D-07 | wording is "supports ... possible" | yes | none; synthesis now states that non-splitting counts against a clean trivial core | — |
| E-01 | the paper calls it "the nonsymmorphic superconductor", not claiming to discover superconductivity | partly | block reworded; Major kept because the title's other two parts do not stand | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Xu et al. compute topology only for the orthorhombic structure, and missed that Wu et al. report the paper's exact Z2 values | A-02 rewritten; C-001 marked corrected | group_A, group_D, ref_39, ref_53, synthesis, methods, citations | A-02, D-07 | A-02: Partially Supported/Major to Supported |
| 2 | A normal-state sweep was presented as able to expose tilt or stacking terms, which act through Hc2 | removed as a decisive test | group_B, synthesis, methods | B-04, B-09 | B-04 severity Major to Minor, confidence High to Medium |
| 3 | Tilt presented as needing only a few degrees, without noting published evidence against large anisotropy | stated as dependent on unmeasured anisotropy | group_B, methods, synthesis | B-09 | no |
| 4 | Map axis ratio understated (1.09-1.14); linecut elongation omitted | 1.14-1.17, drawn 1.2, guides about 1.4 | group_D, synthesis, methods | D-01, D-02, D-04 | no |
| 5 | D-06 did not acknowledge that non-splitting counts against a clean trivial core | rewritten | group_D, synthesis | D-06, D-07 | D-06 confidence High to Medium |
| 6 | C-05 did not face the sample-difference reply | added | group_C, synthesis | C-05 | confidence Medium |
| 7 | Coherence peaks said to be gone by 0.6 K | weak or absent from 0.6 K up | group_C | C-04 | no |
| 8 | [C-007] listed without authors, year or date; treated as possibly prior work | record completed; noted as later than the preprint with overlapping authors | citations, group_E, checklist, synthesis | E-01 | no |
| 9 | Replies from single-crystal diffraction (A-03) and Figure S10 (D-04) not addressed | added | group_A, group_D | A-03, D-04 | no |
| 10 | Tilt table entry 3.3° | 3.2° | methods | B-09 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the misdescribed statement of C-001.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [C-007], cited only as a later report that was not read (E-01 block, references section, limits). No verdict or severity rests on it. Reference [52] of the paper was not opened and no statement rests on it.
