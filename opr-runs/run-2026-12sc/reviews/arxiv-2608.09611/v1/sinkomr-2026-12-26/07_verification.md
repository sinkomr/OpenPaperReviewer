# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Gubser and Soulen 1973 | metadata | could not open | — | kept as unverified; B-07 rests on C-002 |
| C-011 | Raub 1984 | metadata | could not open | — | kept as unverified; B-07 rests on C-002 |
| C-012 | Morgan et al. 1992 | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-013 | Rahman et al. 2005 | metadata | could not open | — | kept as unverified; no verdict rests on it |

Valid: C-001 to C-009 (9 sources).

Record lookup: 12 records match. C-001 is a DataCite DOI, which the lookup does not cover; it was confirmed through the Zenodo API (title, authors, licence), and the checksum of the archive used matches the record. For the sources behind Major findings and Contradicted verdicts, the statements used were read again in the saved full texts: C-002 (mobility not degraded; midpoint definition), C-003 (400 °C anneal, Pt reaching the well, no extended defects), C-005 and C-006 (benchmark mobilities), C-008 (4 nm spacer). The archive (C-001) was re-read directly for probe currents, frequencies, sample names, dates and the SQUID fit code.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1 context | 10 nA; about 100 nA | 10.0 nA; 99.5–101.7 nA | `lockins_curr_A` (sample a); `Iac` (sample b) | yes |
| B-04, I-1 | midpoint 1.92 T at 84 mK | 1.915 T | 0.5 Rn crossing, 10 mT bins | yes |
| B-02, I-1 | midpoint 1.65 T; 0.75 Rn 1.73 T; zero ends 1.50 T | 1.65; 1.73; 1.50 T | ds_155, smoothed | yes |
| B-05 | 0.16 Rn and 0.8 Rn at zero field | 3.3/20.8 = 0.16; 16.6/20.8 = 0.80 | zero-field median over Rn; file titles are swapped as stated | yes |
| C-01 | 1.23 × 10⁶ at 4.23 × 10¹¹ | 1.230; 4.229 | vector points of Fig. 2b against tick positions; 1.3/1.23 = 1.06 | yes |
| D-08 | 14.8, 32.6 against 13.0, 21.9 nA | 14.82, 32.56; 12.95, 21.85 | stored notebook outputs and fit code | yes |
| A-05, I-3 | QW interface about 23 nm below surface | 21 nm (row 118 − row 91) × 0.78 nm; about 22 nm at 0.8 nm per pixel | embedded HAADF panel | corrected to 21–23 nm |
| A-05, I-3 | alloy ends about 5 nm above the well | 5 nm to the visible edge; a tail reaches the interface | excess brightness under the arrow over the unmetallised side: 54, 37, 23, 12, 6 grey levels at 6, 5, 3, 2, 0 nm above the interface | partly: wording weakened |
| E-04 | 30–45 % below | 32–46 % | 1.9 vs 2.8 and 3.4 T; 1.85 vs 2.6 and 3.4 K | yes |
| D-09 | 10.5 µm² | 10.50 µm² | Φ0 / 0.197 mT | yes |
| D-11 | screening parameter about 0.03 | 0.029 | 2 × 1.9 nH × 15 nA / Φ0 | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 38 exactly. D-07 matches only when symbols are ignored (it contains an ellipsis); B-06 was not matched because of a line-break hyphen ("out-ofplane"). Both were checked by hand and are verbatim and correctly located. The phrases "a separate test thin film" and "structurally pristine" are in the paper.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections below. `claims.json` was rebuilt from the blocks afterwards. Appendix B of the synthesis had doubled "et al." in several entries.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The paper's conclusions are about proximitisation, shown electrically; contact is a structural description, and non-uniformity is acknowledged | partly | severity lowered, Major to Minor; verdict kept | Abstract and Sec. V state proximitisation, not contact; Sec. IV, Fig. 3a, c show gate-controlled supercurrent; Sec. V asks for further work on a uniform interface. Every conclusion stands with or without contact |
| A-06 | Hall-bar mobility also checks integrity (p. 2; Sec. III), and the Si map is continuous | no | answered with evidence: transport is away from the contacts and says nothing about structure beneath them | — |
| B-06 | Sample b is openly described as a separate film from the same process, "up to" 1.9 T, and is itself on a Ge/SiGe heterostructure | partly | answered with evidence; confidence High to Medium. Severity stays Major: the Abstract joins the values to another wafer's mobility, and the device-chip film's Tc is unmeasured | — |
| C-03 | 1.2 × 10⁶ at 25 nm depth is far above the 22 nm benchmark on Si, so any loss is modest | yes, in the block | none: the benchmarks differ in depth and substrate, and density has no comparison at all | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 Contradicted, although the sentence can be read as taking the field dependence from the single fits, which the code does for the junction areas; only the amplitudes are refitted, at a different gate setting (Sec. IV, pp. 4–5) | Partially Supported, with the narrower statement | group_D, 05_methods, ref_35, synthesis | D-08 | yes: Contradicted to Partially Supported |
| 2 | STEM depth estimate stated more strongly than the image allows: the 5 nm gap is comparable to the blur, a brightness tail reaches the interface, and Si under the arrow is weaker a few nm above the well, not simply comparable | Block, issue I-3 and figure caption say that neither contact nor a barrier is established; depth 21–23 nm | group_A, synthesis | A-05 | no |
| 3 | A-05 severity (see defence pass) | Major to Minor; I-3 now covers A-06 alone, A-05 listed under minor points | group_A, synthesis | A-05 | severity only |
| 4 | Figure caption did not say that the paper's arrow and scale bar are absent, how the image was enlarged, or how precise the lines are | Caption rewritten; image file unchanged | synthesis | A-05 | no |
| 5 | B-01 argued wrongly that an unrecorded divider could not exist; it did not say the sample a current is a software constant; the 17 Hz frequency of four sweeps was missed | Reasoning rewritten; frequency added. The contradiction holds: the plotted ohms are computed with 10 and 100 nA | group_B, 05_methods, synthesis | B-01 | no |
| 6 | B-06 confidence High for a judgement experts might weigh differently | Medium | group_B, synthesis | B-06 | no |
| 7 | Doubled "et al." in Appendix B; C-001 note silent on the record check | Fixed | synthesis, citations.json | — | no |

Final sweep: no source was marked as an error, so none needed removal from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011 (elemental Ir and Pt transition temperatures, B-07, which also rests on C-002); C-012 and C-013 (diffusion directions and void suppression by Pt, mentioned under A-03, which is Cannot Evaluate for lack of the supplement).
