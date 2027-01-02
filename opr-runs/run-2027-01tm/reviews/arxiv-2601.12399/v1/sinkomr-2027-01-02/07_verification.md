# Verification log

Done in a fresh context: yes
Web access: yes (sources checked against the copies downloaded during this run; record lookups run again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Tan et al., arXiv:1709.05007 | full_text | error | misattributed | year corrected from 2018 to 2017; content supports its use |
| C-015 | Vinnikov et al. [23] | metadata | could not open | — | stays unverified |
| C-016 | Durán et al. [25] | metadata | could not open | — | stays unverified |
| C-017 | Hubert and Schäfer [26] | metadata | could not open | — | stays unverified |
| C-018 | Sakurai and Shimada [27] | metadata | could not open | — | stays unverified |
| C-019 | Maksimov et al. [12] | metadata | could not open | — | stays unverified |
| C-020 | record of ref [9] | metadata | could not open (record only) | — | added to the table, unverified |
| C-021 | record of ref [20] | metadata | could not open (record only) | — | added to the table, unverified |

Valid: C-001, C-003 to C-014 (13 sources). The recorded quotation of each was found in the downloaded text. The record lookup flags C-018 only because the registry stores the author's full name as the family name.

Equation from C-002: the text gives W_b as the cube root of (4/π²)(0.0185 W_s)D², derived by its authors from Hubert and Schäfer. W_s is an average width of flower-like surface domains and W_b a stripe-domain width from the stereological formula, so both are widths (half-periods), as the review takes them. With their values (W_s = 1.8 µm, D = 300 µm) it returns the 10.7 µm they state. The source therefore supports the use made of it as an order-of-magnitude check. It applies to strong uniaxial anisotropy; the paper itself describes the majority pattern as typical of that case.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | W_b 5.6-6.3 µm | 5.6-6.3 µm | cube root of 0.00750 × (0.9 to 1.3) × 160² | yes |
| D-01, I-1 | 14-16 µm with W_s = whole period | 14.0-15.9 µm | same with W_s = 1.8 to 2.6, doubled | yes |
| D-04 | layer 3-5 µm | 2.6-5.3 µm | 160 / 7.8² to 160 / 5.5² | yes (rounded) |
| D-04 | "a thousand septuple layers" | 2000-4000 | 3-5 µm / 1.36 nm | no; now "thousands" |
| C-05, I-3 | boundary density 0.094 / 0.105 / 0.103 | 0.094 / 0.106 / 0.103 | colour changes per pixel, horizontal plus vertical; 48 px tiles, lowest and highest 20 % contrast; noise with the same definition | yes, except 0.105, now 0.106 |
| C-04 | mean period of Fig. 3e = 14.7 µm | 14.8 µm | mean of 16.0 (horizontal) and 13.6 (vertical) | yes, within rounding |
| C-04 | λ2 = 2.65 µm from Fig. 3f | 2.65 µm | mean of 2.84 (horizontal) and 2.47 (vertical) | yes |
| A-02 | µ0Ms = 0.11 T | 0.109 T | 2 µB / 213 Å³ × µ0 | yes |

Independent test of the Fig. 3(f) finding (C-05), trying to refute it. Fig. 3(f) follows the threshold of Fig. 3(d) (93 % of pixels). In the 20 % of tiles with least contrast in Fig. 3(a), the contrast of Fig. 3(d) is about a quarter of that in the busiest tiles, yet Fig. 3(f) has nearly the same boundary density. A strongly contrast-stretched Fig. 3(a) shows mottling and a few faint marks there, no stripe network. The SEM image of the same field (Fig. 3b) shows no particles there. An approximate registration of Fig. 3(a) with 3(b) was too weak to use for a pixel-level test and is not relied on. The finding was not refuted. Noise band-passed over a different range gives boundary densities from about 0.09 to 0.10, so the noise comparison does not depend strongly on the reviewer's pass band.

## 3. Quotations

All 30 claim texts were matched against the paper's text: 22 exact, 5 with symbols or numbers ignored, 3 not found by the script (C-02, D-03, E-03). The three are interrupted in the extraction by a figure caption, a line-break hyphen or a footnote; C-02 and E-03 were compared by hand and D-03 matches on letters. Two quotations in the synthesis were not verbatim ("two structures", "scale with the effective layer thickness") and were corrected. Quotations in the scrutiny blocks that are not from the paper are from sources or are the reviewer's wording.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis tables were updated to match for E-05, E-06 and D-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Branching should cover a uniform plate, but under 10 % of the surface shows two scales | no | answered: branching does not explain the restriction, and neither is it a measurement of decoupling; verdict and severity kept | — |
| D-02 | "can be interpreted" is hedged, and the conclusion asks for verification | partly | kept Critical: the abstract asserts the two subsystems outright | — |
| D-03 | The mechanism is worded as a possibility ("can be attributed", p. 4 "may", Sec. IV "plausible", "requires further ... verification") | partly | answered, severity kept. The rule on stated limitations does not cap it: the abstract gives the attribution without the need for verification, and it rests on D-01. A headline claim with no established narrower form is Critical; plausibility does not enter the verdict | — |
| D-04 | Only an "additional contribution" is claimed, as a possibility; it need not set the fine period | partly | answered (the block now says the estimate does not rule out a contribution); severity kept for the same reason as D-03 | — |
| C-05 | Bare areas may hold domains that collected no particles, and faint stripes may be extracted by the filter | partly | answered; verdict and severity kept: Fig. 3(a) and 3(b) record no such pattern, and p. 3 states that particle density follows flux density | — |
| D-07 | Only a "possible link" is suggested, with a test proposed | no | severity lowered, Major to Minor | Sec. IV, "suggests a possible link" and "would enable testing a possible correlation": no headline claim rests on it and a caveat on thickness and technique is enough |
| E-05 | "Sub-domain" means coexisting sub-systems as in [29], not branched domains | partly | verdict kept (Sec. IV uses the term for two spatial scales), severity lowered, Major to Minor | Sec. IV, first sentence: the discovery claimed is for MnSb2Te4 and does not depend on the priority remark |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 did not mention that [29] reports "relatively weak correlations", so part of the claim holds | verdict Unsupported to Partially Supported | group_E, ref_29, citations, synthesis | E-06 | yes |
| 2 | E-05 rated Major though no conclusion rests on it | Minor; moved to section 4 | group_E, synthesis | E-05 | no |
| 3 | D-07 rated Major | Minor; moved to section 4 | group_D, synthesis | D-07 | no |
| 4 | Branching estimate said to account for both scales with no mention of the restriction to under 10 %; "exactly this kind" overstated | reply added, wording narrowed | group_D, synthesis | D-01 | no |
| 5 | Nearly random antisite distribution (atomic sites, [17]) used as if it excluded micrometre or depth variation | scope stated | group_D, ref_17, synthesis | D-03 | no |
| 6 | Statements about who wrote ref [24] (content-only review) | removed | group_D, ref_24, synthesis | D-03 | no |
| 7 | Septuple-layer count | "thousands" | group_D | D-04 | no |
| 8 | Year of C-002 | 2017 | citations | — | no |
| 9 | Records of refs [9] and [20] used but not in the citations table | added as unverified | citations, synthesis | E-03 | no |
| 10 | Two inexact quotations | corrected | synthesis | — | no |
| 11 | Attribution of MFM imaging of Nd2Fe14B to [C-001], which used magneto-optics | "magneto-optics" | group_E | E-05 | no |

Final sweep: no source was marked as unsupported or nonexistent; no phase file still gives the wrong year for C-002.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [23] (B-01, decoration method), [25] (B-02), [26] (C-02; the branching relation is taken from Tan et al.), [27] (B-04), [12] (A-04), records of [9] and [20] (reference-list remarks, E-03). No Critical or Major finding and no Contradicted verdict rests on any of them.
