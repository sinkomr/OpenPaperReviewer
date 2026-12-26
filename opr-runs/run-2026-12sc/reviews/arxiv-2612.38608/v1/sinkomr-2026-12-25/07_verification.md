# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Baumgartner et al., Nat. Nanotechnol. 17, 39 (2022) | full_text (preprint; published version not read) | error | unsupported | The review said the preprint does not show harmonic suppression. It states it as the explanation of a vanishing diode effect. Statement corrected; B-05 re-judged |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). C-006 and C-009 at abstract level (re-read from OpenAlex). For the others, the recorded or replaced quotation was matched in the downloaded preprint or arXiv copy. `verify_citations.py`: 11 of 11 records match.

Quotations replaced by ones closer to the statement they carry: C-001 (efficiency figure behind A-03), C-002 (higher-harmonic condition), C-010 (gate control). No change of access or status.

Not entered as a source: the publisher correction to ref. 3 (doi:10.1038/s41563-022-01340-z), a registry notice that no finding uses. The notice page returned HTTP 503; the synthesis now says it rests on the registry record only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, I-1 sinusoidal current ratio | about 6 | 5.96 | I2 = (348+248)/2 = 298, I1 = 50 | yes |
| A-02 minimum/maximum for width ratio 1.45 | about 18 % vs 71 % | 18 %, 71 % | 0.45/2.45; 248/348 | yes |
| A-02 width ratio | about 1.45 | about 1.4 | arm widths on the embedded micrograph, about 85 and 120 px at 2x | yes |
| A-02 fitted ratio | 3.1 | 3.11 | 168/54 | yes |
| A-03 efficiency in this paper's units | about 36 % | 36.5 % | 73/2 | yes |
| B-10 model | 11.5 %, 64 nA | 11.5 %, 64.0 nA | formula evaluated on a phase-flux grid | yes |
| B-10 parameter search | at most about 77 nA | 64 nA found | random search, critical-current range held at 245-351 nA | not exceeded; wording now "about 65 to 80 nA" |
| B-09 | 6.5e-3 | 6.5e-3 | 42 pH x 320 nA / 2.07e-15 Wb | yes |
| B-06 | 13.9 % | 13.9 % | 83/597 | yes |
| B-03 | 29.3 pW | 29.3 pW | (300 nA)^2 x 326 ohm | yes |
| B-07 | about 17 um^2 | 17.2 um^2 | 2.07e-15 / 1.2e-4 T | yes |

Figure readings behind Major findings (pp. 4-5 rendered at 600 dpi): Fig. 4(b),(c) (D-04) and Fig. 5(f),(i) (D-07) agree with the review, except that Fig. 4(b) at -0.07 Oe reads nearer +28 nA than +20 to +25, and Fig. 4(c) has intermediate excursions the review had not mentioned. The minima in Fig. 5(c),(f),(i) (D-10) agree.

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 37 exact. B-05, C-01 and D-03 failed only on line breaks, hyphenation or symbols and were compared by hand; they match.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the corrections; claims.json is built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Critical current of an SNS junction scales with width, and the arms visibly differ | yes (ratio and harmonic content do not follow from width; no reference junction) | none | — |
| A-03 | No gate and no reliance on edge states | yes (narrower form stated) | none | — |
| C-03 | The dc diode effect already shows higher harmonics | no | answered in the block: it supports their presence, not detection by the half-integer steps; verdict and severity kept | — |
| C-04 | Two sinusoidal junctions with negligible inductance cannot give any diode effect, so higher harmonics are present whatever the Shapiro steps mean | no | verdict raised to Supported; finding removed | pp. 2-3 (inductance estimate) and Fig. 2(b),(c) with the three conditions on p. 1: the claim asserts presence, not size, and the dc data establish presence |
| D-04 | The extraction rule differs and is stated; the jumps are called non-intrinsic | partly | answered in the block; kept (the rule does not remove the dc difference at -0.36 Oe; no test of the explanation) | — |
| D-07 | The power and flux data are all shown; a flux offset or drive effect could explain the reversal | yes | none; a headline claim that stands in narrower form is Major | — |
| E-02 | The strategy gives a working diode | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 marked down for lack of microwave proof, although the dc data require higher harmonics | Block rewritten, block on C-03 removed; finding I-2 now covers C-03 only | group_C, 06, 05 | C-04 | Partially Supported/Major to Supported/none |
| 2 | B-05 leaned on the statement that ref. 43 does not show the mechanism, and did not use the dc requirement for harmonics | Block rewritten; source status corrected; ref_43 updated | group_B, 06, 05, ref_43, citations.json | B-05 | Unsupported/Minor to Supported/none |
| 3 | D-04 omitted the excursions near 0 dBm and understated the dc value at -0.07 Oe | Added and corrected | group_D | D-04 | no |
| 4 | D-01 "within about 5 nA" missed one point near -13 nA | Noted | group_D | D-01 | no |
| 5 | B-10 search bound stated too precisely | Reworded | group_B | B-10 | no |
| 6 | Figure fig5fi.png had panel label and axis cut off | Recropped from the PDF | figures | D-07 | no |
| 7 | Synthesis said verification had not run | Header, appendix and verification section updated | 06 | — | no |

Final sweep: the only source marked as an error (C-005) is now used in its corrected form. `04_references/citations_table.md` is the pre-verification input and keeps the original quotation; `citations.json` supersedes it.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the sources read as preprints were not compared.
