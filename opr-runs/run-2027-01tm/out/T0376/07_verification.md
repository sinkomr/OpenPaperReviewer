# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review files, the paper and the downloaded sources, not the reasoning that produced them)
Web access: yes (record lookups run in this phase; source texts read from the copies downloaded in Phase 4)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Yu et al. 2016 | full_text | error | other (misdescribed: the review said it gives no angular range; it gives a critical angle between field and tilt) | statement corrected in F-03, ref_10 and the synthesis; F-03 verdict and severity unchanged |
| C-014 | Kajita et al. 2014, paper's ref. [1] | metadata | could not open | none | entry added as unverified; no verdict or finding rests on it |

Valid: C-001 to C-010, C-012, C-013 (12 sources). C-004's reference string lacked the year; 2019 added, and the record lookup then matched. Record lookup after that: 14 of 14 match (C-001 and C-007 titles carry markup and were compared by eye). The quotation of each of C-001 to C-013 was found in the source text.

Opened again for the findings that rest on them: C-001 (Kharitonov, Secs. IV C, V E and VI), C-002, C-003, C-004 (Sato et al., the Fig. 2 and 3 discussion), C-010 and C-011. C-001 does not support the high-field statement: at laboratory fields it says transitions cannot be induced by varying the field magnitude, and it names tilting as the way to favour the ferromagnet. It does support that a larger Zeeman energy at fixed perpendicular field favours that phase.

## 2. Numbers

Values read from the figure rasters were re-read at pixel level.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, B-06 | RzzS at 13 T: 3650, 1085 (1.0 K); 2900, 930 (1.7 K) Ω mm² | 3650, 1100; 2920, 940 | log-axis position in Fig. 2b | yes, within 3% |
| B-06, I-1 | Rzz 16.7, 16.1 kΩ; 13.2, 13.8 kΩ | same | 3650/0.219; 1085/0.0675; 2900/0.219; 930/0.0675 | yes (differ by 4%) |
| B-05 | ratios 3.4, 3.1 | 3.36, 3.12 | 3650/1085; 2900/930 | yes |
| B-06, I-1 | perimeter law predicts R2/R1 = 1.67, RzzS ratio 1.94 | 1.67, 1.94 | 1.89/1.13; (0.219/0.0675)/1.673 | yes |
| B-06 | surface conductivity 0.04, 0.07 e²/h | 0.041, 0.071 | Lz/(Rzz L), Lz = 0.05 mm, e²/h = 3.874e-5 S | yes |
| E-04, I-3 | at ±90°, 10 T: bar about 20 or less, Corbino about 120 h/e² | bar 14 to 20, Corbino 118 to 127 | Fig. 5 pixels | yes |
| E-04, G-03 | at −45°: bar 203, Corbino 182 h/e² | 202, 180 | Fig. 5 pixels | yes |
| G-03 | at 0°: bar 92, Corbino 242 h/e² | 93, 241 | Fig. 5 pixels | yes |
| E-04, I-3, Topic 3 | factors of 5 to 10 at 2 T | about 4 (0°) to 12 (±90°) | Fig. 5: 108/25; 105/9 | no, corrected |
| C-02, I-2 | Rzz 3700 (0°), 2900 Ω (15 to 22°) at 9.8 T | 3400 to 3850 beside 0°, 2880 to 2980 | Fig. 3 colour scale | yes; comparison with other angles added |
| D-03 | 20.8 K at 31 T | 20.8 | 0.6717 × 31 | yes |
| B-04 | at 3.6 K, #2 about 30% above #1 | 1.35 at 13 T | Fig. 2b | yes |

## 3. Quotations

All 38 claim texts were compared mechanically with the paper text: 35 exact. A-04 and B-06 span a page break with a running header; G-02 spans a line break at "Dirac-fermion". All three were checked by hand and are verbatim. E-08 had dropped the opening words "This suggests that", which removed the paper's hedge; restored in the registry and block.

## 4. Consistency

Scrutiny blocks, synthesis Appendix A and claims.json (built from registry and blocks) were brought into agreement after the changes below; the validator is run on the result.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The saturated channel does not follow area, so it is not bulk; rough faces spoil the perimeter estimate | yes; this paper does not state the roughness caveat, and #2 would need a 1.67 times more contorted face | none | — |
| C-02 | The claim says "around" the line; the rise is weaker there than well away from it | no: only 0° was compared | verdict lowered as a finding: Partially Supported, Major to Supported | Fig. 3, p. 3: at −30° and 45° Rzz is higher and rises about two to three times as fast from 7 T. The observation stands; the link to a face stays under C-03 |
| C-03 | The model predicts the resonance for field along a face | yes: no face angle is measured | none | — |
| C-05 | Qualitative agreement with the model is enough for "well explained" | yes: no fit, no face angle; "compatible" is what stands | none | — |
| D-04 | The sentence says stability grows with Zeeman energy, which [3] shows | yes in part; that is true at fixed perpendicular field only | answered with evidence (Sec. V E of [3]) | — |
| D-05 | Persistence agrees with the other evidence | yes: persistence does not discriminate | none | — |
| E-04 | The dip's presence or absence does not depend on geometric factors | yes, under "Strongest reading"; the pair is single and unmatched where no edges exist | none | — |
| E-08 | The mechanism is offered only as a suggestion | no: the hedge had been cut from the quotation | severity lowered, Major to Minor | Sec. 2(4), p. 5, "This suggests that …"; Sec. 4, p. 6 does not restate the mechanism. Whether the dip is an edge signature is carried by E-04 |
| F-05 | Sec. 3 rests on the Corbino comparison and concerns the dip | yes: the geometric reason covers the in-plane dip; the abstract's wording is wider and interlayer data are untested | none | — |
| G-01 | "Consistent with" is a weak statement and the angle and geometry data fit | partly | answered with evidence: the size result fits only with an irregular-face assumption that this paper does not state; block amended | — |
| G-02 | Several independent observations converge | yes: none is specific to helicity or spin polarization | none | — |
| G-03 | Near 0 to 22° the bar conducts far better than the Corbino | yes: not so near −45°, and the normalization is unchecked | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 judged on a comparison with 0° only | compared with −30° and 45°; finding withdrawn | group_C, synthesis | C-02 | Partially Supported / Major to Supported / none |
| 2 | E-08 quotation dropped the paper's hedge; severity too high | hedge restored; Minor | registry, group_E, synthesis | E-08 | severity only |
| 3 | F-04 marked Contradicted although the sentence names no geometry and holds for the interlayer data | narrowed | group_F, synthesis | F-04 | Contradicted to Partially Supported (Minor kept; confidence Medium) |
| 4 | [10] said to give no angular range and not to support | it gives a critical angle about the tilt direction: supports in part | group_F, ref_10, synthesis, citations | F-03 | no |
| 5 | Bar and Corbino factor at 2 T overstated as 5 or more | 4 or more; summary of E-04 reworded | group_E, synthesis, methods | E-04 | no |
| 6 | A-04 described [4] as led by another group member, a statement about people that was not checked | phrase removed | group_A | A-04 | no |
| 7 | D-04 did not quote the strongest passage; G-01 did not answer the wording "consistent with" | added | group_D, group_G, synthesis, ref_3, citations | D-04, G-01 | no |
| 8 | C-004 without year; C-005 use for A-02 not listed; ref. [1] without an entry | fixed; C-014 added | citations | A-01, A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the paper's ref. [1], not opened). No verdict, finding or synthesis statement rests on it; A-01 was checked against C-003. All sources the findings rely on were opened. Preprint versions were read for all of them except [6], which is itself the cited work; published versions were not compared. The paper's publisher version was not opened.
