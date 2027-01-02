# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

- Record lookup: C-001 has no Crossref record (DataCite DOI); checked in the Zenodo metadata. C-006, C-007 and C-008 now carry the journal DOIs, confirmed at Crossref; the text read stays the arXiv version. C-003 gained its year.
- Quotations: found in the local source texts for C-001, C-003, C-004, C-005, C-006, C-007, C-008 and C-009. C-002 checked against the OSTI abstract (values 1.145 ± 0.05 and 0.135 ± 0.05 eV agree).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, I-1: measured width | 3.0 ± 0.3 MHz | 3.2–3.7 MHz | own complex fits, three windows | nearly; now "3–4 MHz" |
| A-05, I-1: gate-induced difference | 4–7 MHz | 3.3–5.8 MHz | half-power width of \|S(−4 V) − S(V)\|², V = −2, −1, 0 V | no; now "3–6 MHz", with the upper tail noted |
| A-05, I-1: model width | 33 MHz | 30–38 MHz from the deposited simulation | half depth, two baselines and two traces | yes |
| A-05: model difference width | about 35 MHz | 35.7 MHz | Fig. 1b circuit, G = 0 and 2e²/h | yes |
| I-1: port-limited width | 13 MHz | 13.2 MHz; 18 MHz for the full circuit without R_diss | 50/(2π × 605 nH) | yes |
| A-02 | 210 MHz; 236 Ω; 243 MHz | same | 1/(2π√(LC)); series 2.8 pF | yes |
| A-06, E-02 | 125.3 − 5.3i Ω; 27.9 − 2.8i Ω | same | Fig. 1b circuit | yes |
| F-01, F-02 | 364.79→363.55 MHz; −0.60, −0.69 MHz/V | 364.79→363.54; −0.60 ± 0.03, −0.69 ± 0.01 | parabola at each raw VNA minimum, linear fits | yes |
| F-05 | 4.78 fF; 0.032–0.035 fF | 4.78; 0.034 (ε_r = 9.5) | εA/d | yes |
| F-06, F-05 | 3.9 fF | 3.88 fF | 590 fF × 2 × 1.2/365 | yes |
| D-04 offsets | 0, 0, −1.3, −10.3, −21.6, −47 µV | same | notebook text, read as data | yes |
| D-04 conversion | true 0.50 reads 0.56, 0.65, 0.93 | 0.57, 0.65, 0.91 | zero-field polynomial on processed tables | yes (rounding) |
| C-02 noise ratio | about 6 | 4.3 (ratio of medians); 6.2 (median of row ratios) | second differences along bias | only one estimator; now "4 to 6" |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py` against the paper's text: 33 exact, 2 as words only (A-05, A-06), 1 not found (G-01). The three were compared by hand: symbol spacing and a line break in "PbTe-Pb"; all are verbatim. The F-06 claim text omits that the paper says the shift "suggests" this; the block now says so.

## 4. Consistency

Before the defence pass no difference was found between blocks, synthesis table and registry. After the changes below `claims.json` was rebuilt from the blocks, and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-03 (Critical) | The loss is quantified as an effective resistor; the agreement is only claimed to be qualitative | yes: nothing isolates CdTe and the model misses the width | none | — |
| A-05 | Only the dip variation is claimed, and qualitatively | yes: the conclusion goes on to say the effect is quantified | none | — |
| A-07 | The model's 125 Ω impedance is far from 50 Ω, so a small dip follows | yes: the model does not describe the measured line | none | — |
| I-1 | The broad bowl of the raw trace is the modelled resonance | no | answered: the narrow dip would then not be the resonance the paper names | — |
| B-03 | V_SG acts on the device, and V_rf tracks the measured G | partly | severity lowered to Minor | Sec. III, Fig. 2c,d and Fig. 3c,d: the measured correspondence reproduces the dc map, so the resistive-sensing conclusions stand whatever the mechanism |
| C-02, I-3 | Only acquisition time is claimed, and both line cuts are shown | yes: equal noise is needed for a speed advantage | none | — |
| D-04 | Offsets are stated; "mapping" means shape; each field is calibrated | partly | verdict to Partially Supported, severity to Minor | Sec. IV, p. 5 and Fig. 4c: offsets are declared and V_rf and G are measured together at each field, so the field-compatibility conclusion stands with recalibration |
| F-02 | Turn-on comes from a separate scan; a smooth shift does not refute some accumulation | no | verdict to Unsupported; severity stays Major | — |
| F-05 | d and ε are not stated; another oxide could be meant | yes, mostly | note added; none | — |
| F-06 | The paper says only "suggests" | no | wording noted; none, since no noise or time figure exists | — |
| F-08 | Only a gate-tunable cavity shift is claimed in the conclusion | yes: the abstract claims capacitive sensing | none | — |
| G-04 | "Control" means enabling readout; the conclusion says "enable" | yes: the abstract says control is established | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A narrower form was stated but the verdict was Contradicted | Partially Supported | group_A, synthesis | A-02 | yes |
| 2 | Same; the statement holds for the Fig. 5a device | Partially Supported | group_B, synthesis | B-05 | yes |
| 3 | Severity above what the conclusions require | Major → Minor | group_B, synthesis | B-03 | severity only |
| 4 | Shape is preserved after the declared offsets | Partially Supported, Minor; moved to Section 4; main problems renumbered | group_D, synthesis, methods | D-04 | yes |
| 5 | Data fail to show the mechanism but do not contradict it | Unsupported; separate-scan caveat | group_F, synthesis | F-02, F-08 | yes |
| 6 | Line widths and noise ratio stated too precisely | ranges as in Section 2 | group_A, group_C, methods, synthesis | A-05, A-07, C-02 | no |
| 7 | Journal records of three sources lacked checked DOIs | DOIs added | citations.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in `citations.json`. The Al2O3 permittivity used in F-05 is an uncited textbook value.
