# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Khenkin et al. 2020, ISOS consensus | abstract | error | unsupported | patched: methods text had cited it for replicates, temperature, bias and history; now cited only for procedures and reporting, with a new supporting quotation |
| C-001 | Domanski et al. 2018 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-015 | Lv et al. 2026 (DOI printed for reference [10]) | metadata | could not open | — | stays unverified; used only for the record mismatch |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources).

Record lookup (`verify_citations.py`): 15 of 15 records match. Quotations re-matched against the text in this phase: C-002, C-003, C-004, C-005, C-006, C-007, C-012 (copies read in Phase 4) and C-008, C-009, C-013, C-014 (abstracts fetched again). C-010 was opened in full text (PMC6062189) and does not discuss thermal expansion; the full text of C-011 returned a server error, so it stays at abstract level. The data DOI of claim F-11 returned HTTP 404 again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, E-02, F-06, I-1: ET minus control, before cycling | about -0.14° at all angles | -0.11 to -0.16° | own measurement from the embedded Fig. 2a: cross-correlation and centroid of each peak; substrate peak -0.13 to -0.15° | yes |
| B-02, E-02: the same after cycling | -0.16 to -0.25° | -0.19 to -0.24° (cross-correlation), -0.06 to -0.21° (centroid) | embedded Fig. 5a, 6.75 px per degree; the weak 50° peak is the least certain | yes, within about ±0.1° |
| E-02 (added in this phase): after minus before, same sample | — | control -0.06 to -0.12°, ET -0.05 to -0.15°, DMF -0.07 to +0.07°; substrate control -0.08, ET -0.07° | centroids, Figs 2a and 5a | added |
| B-02: strain fixed at (100) | -0.43° at (220), -0.54° at 50° | -0.42°, -0.54° | 0.14 × tan(20.15°)/tan(6.9°); 0.14 × tan(25°)/tan(6.9°) | yes |
| C-05, F-01, I-3: implied Pin, Table 2 | 84.8-85.1 mW/cm² | 84.7-85.1 | 18.54×1.10×75.65/18.14 = 85.0; 18.6×1.09×78.61/18.75 = 85.0; 20.05×1.08×71/18.07 = 85.1; 20.06×1.08×72.78/18.59 = 84.8; 18.82×1.09×71.31/17.28 = 84.7; 18.74×1.09×76.69/18.47 = 84.8 | corrected |
| C-05: Table 1 Pin; AM0 ratio | 99.9; 0.62; 11.3 % | 99.9-100.0; 0.62; 11.3 % | 18.84×1.08×75.51/15.37 = 99.9; 85/136.7; 18.14×85/136.7 | yes |
| D-06, F-02: two-point coefficients | six values | -0.392, -0.369, -0.215, -0.187, -0.135, -0.062 %/°C | (P-1)/130 with P = 0.49, 0.52, 0.72, 0.757, 0.825, 0.92 read at the 150 °C tick of Fig. 4a-c | yes |
| D-02, F-04 | gaps up to 17 points; 48 h advantage 3-7 | 16.7; 3.2-6.8 | 95.0-78.3; 87.1-83.9, 90.7-83.9 | yes |
| D-04 | control integrated JSC -6 % | -6 % | 18.8/20.0 (Fig. 4h) | yes |
| D-01 | ethanol FW 0.82-0.90 | 0.80-0.90 | Fig. 4b | corrected |
| C-02 | control highest median JSC (AM1.5G) | 19.1/19.2 against 17.0/17.1, 17.9/17.4 | Fig. 3c rendered at 450 dpi | yes |
| C-06 (Fig. 3e medians) | not used | control 11.0/12.3, DMF 13.0/14.4, ethanol 14.0/14.3 % | Fig. 3e | used in the defence pass |
| C-03 | 7.6-11.1 % | 7.5-11.1 % | 16.8/15.62; 17.08/15.37 | yes |
| E-06 | about 100-fold rise by recovery | about 70-100 | 3×10⁻³ / (3-4)×10⁻⁵, Fig. 6b | reworded |
| E-06: control shunt | about 50 Ω cm² | 50 | 0.15 V / 3 mA/cm² | yes |
| E-08 | 9.4 µs exponential gives 0.54 at 10 µs | 0.54 | 0.83×exp(-4/9.4) | yes |

## 3. Quotations

All 46 claim texts were compared mechanically with `pdftotext` output: 41 exact, 2 matching as words only (A-01, E-10; numbers checked by hand, verbatim), 3 not found (B-03, D-01, E-08). The three were checked by hand and are verbatim; each breaks over a line at a hyphen. A-02 was verbatim but left out its opening "This trend is consistent with reports that", which makes it the paper's report of other work; see correction 1.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was brought into line for A-02, C-05, C-06, D-02, D-04 and E-08 (short titles, verdicts, severities, confidences). No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-06, B-02 | Fig. S2a may show the shift more exactly; films in tension that relax would move to lower angle | partly | answered with evidence: the substrate peak moves with the film peaks in Fig. 2a; the tension case is now addressed | — |
| E-02 | The comparison is before against after in the same treatment, not ET against control | no | answered with evidence (before-to-after shifts are rigid too, substrate included) | — |
| E-05 | The correspondence is only called qualitative | yes | none | — |
| F-05 | p. 13 links alignment to FF through extraction | partly | answered with p. 9 (no VOC effect) and the lack of any test during cycling | — |
| A-02 | p. 5 only reports what others found | no | claim text replaced by the paper's own statement (p. 7); verdict and severity unchanged | — |
| B-03 | "suggests"; PL quenching is a common proxy | yes | none | — |
| C-02 | Ethanol median JSC is higher under 'AM0' | yes | none; AM1.5G still runs the other way | — |
| C-05 | "AM0-like" names a spectral shape; the numbers are right for that lamp | no | verdict lowered from Contradicted to Unsupported; confidence Medium; severity Major kept | p. 10, Table 2: the values are as quoted and no Pin is stated, so the data do not contradict them; they do not show higher efficiency under AM0 |
| C-06 | Batch medians favour washed layers under both spectra | no | verdict lowered from Contradicted to Partially Supported; severity Major kept | Fig. 3a, e (p. 11): median PCE is higher for washed layers; hysteresis and champion 'AM0' results still do not support the rest |
| D-02 | Fig. 4 caption defines Post; the numbers match Fig. 4d | partly | kept; confidence lowered to Medium | — |
| D-04 | J-V JSC is retained above 95 % | partly | severity lowered Major to Minor | Fig. 4e and p. 12: JSC retention above 95 % for all devices; no headline depends on the EQE wording, and D-05 is judged on its own |
| D-05 | Only the buried interface was varied; "most probably" | yes | none | — |
| D-06, F-02 | The coefficient is defined over the heating stage | yes | "Blocked by D-06" removed from D-07, which also fails on its own grounds | — |
| D-07 | The comparison is only indicative | yes | none | — |
| E-06, F-07 | Ethanol varies least relative to the control and DMF | partly | answered with evidence: true immediately after cycling, reversed at recovery | — |
| E-08 | Fit windows are in Fig. S9; the paper's conclusion is qualitative | partly | severity lowered Major to Minor | Fig. 6d and p. 18: the control recovery decay is visibly later and broader, so the conclusion drawn from TPC stands without the 9.4 µs value |
| F-01 | Vacuum, temperature range and light were applied | yes | none | — |
| F-03, F-04 | The text speaks of "devices"; traces may be representative | partly | wording changed from "one device" to "one trace, device number not stated" | — |
| F-08 | The data are in the supplement; only the best treatment was stressed harder | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 judged a sentence the paper attributes to reports | replaced by the paper's own statement on p. 7 | registry, group_A, ref_26, synthesis | A-02 | no |
| 2 | C-05 called Contradicted on data that only fail to show it | Unsupported, Medium | group_C, synthesis | C-05 | yes |
| 3 | C-06 did not weigh the batch medians and said hysteresis was not suppressed under either spectrum | rewritten; Partially Supported | group_C, synthesis | C-06 | yes |
| 4 | D-04 severity above what the rubric's test supports | Minor | group_D, synthesis | D-04 | severity only |
| 5 | E-08 severity above what the rubric's test supports | Minor; its issue moved to the minor list and later issues renumbered | group_E, synthesis, methods | E-08 | severity only |
| 6 | "One device per group" stated as fact; the paper gives no number | "one trace per treatment, number not stated" | group_D, group_F, synthesis | D-01, D-06, D-07, F-02, F-03, F-04 | no |
| 7 | XRD finding did not answer the before-against-after comparison | evidence added | group_B, group_E, synthesis | B-02, E-02 | no |
| 8 | Small numerical slips (Pin range, ethanol FW range, leakage factor) | corrected | group_C, group_D, group_E, synthesis | C-05, D-01, E-06 | no |
| 9 | C-014 cited for more than it says | narrowed | methods, citations | methods | no |
| 10 | C-010 access level | full text | ref_5, citations, synthesis | F-10 | no |
| 11 | D-07 listed as blocked by D-06 although it also fails on its own | line removed | group_D | D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (Domanski et al.), the paper's XRD peak assignment and specific-power citation, on which no verdict rests (B-01 rests on Fig. 2a); C-015, the statement that the DOI printed for reference [10] resolves to a different work, which rests on the record lookup alone.
