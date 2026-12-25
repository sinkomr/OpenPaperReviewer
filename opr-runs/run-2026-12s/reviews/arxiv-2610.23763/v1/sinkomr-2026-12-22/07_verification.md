# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Kohno et al., arXiv:2210.08304 | full_text | error | misattributed | year given as 2023; the arXiv record is 2022. Patched. Also narrowed what it is used for (correction 6) |
| C-010 | Fulara et al. 2019 (paper's ref. 9) | metadata | could not open (not verified for the point) | — | was leaned on in C-04 without an entry; now marked unverified |
| C-011 | Slavin and Tiberkevich 2009 (paper's ref. 37) | metadata | could not open | — | same, C-04 and D-05 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). C-001 to C-006 and C-008 quotations were matched mechanically against the downloaded texts; C-007's against the OpenAlex abstract; C-009 was opened in this phase (arXiv:1406.7635v3). Record lookup: all identifiers matched apart from the C-008 year.

## 2. Numbers

Figure values were re-read from renders at 600-900 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, B-04, Fig. 2c | peak near 1.05 mA, 68 % | plateau 66-68 % over 0.85-1.10 mA | points 66, 67, 66, 66.5, 68, 66 | values yes; "rises until 1.05 mA" no, corrected |
| B-03 | 49 %/mA | 49.4 | ΣIy/ΣI² = 35.17/0.7125 for 0-0.45 mA | yes |
| B-04 | 5.8e11 A/m² | 5.83e11 | 0.7 mA / 1.2e-15 m² | yes |
| B-05 even part, 180 deg | 0.10, 0.18, 0.40, 0.67 uV | same | e.g. (4.39+2.47)/2 - 2.76 = 0.67 | yes |
| B-05 even part, 0 and 360 deg | not given | 0.43 and 0.33 uV at 0.8 mA | (4.15+2.78)/2 - 3.04; (3.81+2.56)/2 - 2.86 | no: size depends on angle, corrected to 12-24 % |
| B-05 nonlinear-response illustration (added) | 16 % | 0.16 | 1/(1-x) = 1.59 gives x = 0.37; (1.59 + 1/1.37)/2 - 1 | new |
| Methods Topic 2 heating | 10-20 kΩ; 20-65 K at 1 mA | 10-20 kΩ; 20-67 K | R = ρL/(wt); ΔT = P ln(4L/w)/(πκL) | yes (inputs assumed, from recollection) |
| C-06 AO area | 7.6, 9.7, 9.2 | 7.7, 9.7, 9.2 | (π/2)AΓ | yes |
| C-08 area fall | about 40 % | 40 % | 3.65×0.58 / (6.4×0.55) | yes |
| C-09 (added) | 43 % | 43 % | 1 - 3.65/6.4 | new |
| D-02 simulation at 0.4 and 1.0 mA | 6 %, 84 % | 9 %, 83 % | 0.28/3.22; 2.68/3.22 (6 % is the 0.35 mA point) | no, corrected |
| D-06 threshold estimate | 0.90 mA at I = 0.8 | 0.90; minimum margin 0.09 mA; holds for onset > 0.69 mA | 0.775(1+4z²) - (0.6+z), z in mA; minimum at z = 0.16 | yes; assumptions now stated |

## 3. Quotations

All 31 claim texts were matched by `build_claims.py --paper`: 29 exact, A-02 matched ignoring symbols, B-05 not matched because a figure page interrupts the sentence; both checked by hand against pp. 4-6 and are verbatim. Quoted fragments in the synthesis were not separately matched.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-12 (was Critical, Contradicted) | Saturation sets in near 0.85 mA, where the AO mode (Fig. 3c) has just reached full intensity; "turnover" includes saturation | partly: it relied on the 1.05 mA point, which is within the plateau | verdict lowered to Partially Supported, severity to Major, confidence Medium | Fig. 2c (plateau from 0.85 mA) and Fig. 3c (AO maximum 0.775-0.85 mA). A narrower statement survives: saturation sets in with the mode present and near full intensity. The decrease and "emergence" do not coincide |
| C-11 (Contradicted) | The mode has "formed" at its maximum (0.775 mA), and the propagating BLS signal does fall from there | no | verdict Unsupported, confidence Medium; severity stays Major | Fig. 3c,d. The sequence is compatible; the diversion of energy is still not shown |
| C-09 | "Mirroring" means both are nonmonotonic | yes, strengthened: BLS falls while transport rises | none | — |
| B-04 | 51 % and 0.7 mA come from another data set | yes | none | — |
| B-05 | The sentence is hedged ("suggesting"); a fall despite more torque needs an extra process | yes (heating alternative) | wording tightened | — |
| C-02 | Onset, localization, redshift and polarity in transport are what SOT auto-oscillation predicts | yes | none | — |
| C-07 | Linewidth growth with drive is the known signature [C-006] | yes | none | — |
| D-06 | The paper claims only qualitative reproduction | yes | estimate restated with its assumptions | — |
| D-02 (was Major) | The simulations are stated to capture qualitative trends only | partly | severity lowered to Minor | p. 15 Methods ("intended to capture qualitative trends rather than absolute magnitude") and p. 11 ("reproduces the qualitative turnover"). Reading "agrees well" as qualitative, no conclusion changes; necessity of the damping term is rated in D-06 |
| E-01 | Saturated spin injection would give a plateau, not a decrease (p. 11) | no | answered in E-01 and I-1; stays Critical: the reply does not show the extra process is nonlinear loss | — |
| E-02 | Nonlinear damping under strong SOT is established [C-005][C-006] | yes | none | — |
| E-03 | The Discussion limits it to "this geometry" | partly | none: the Conclusion states it without that limit | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coincidence finding rested on a maximum "at 1.05 mA" within a flat plateau | Plateau 0.85-1.10 mA; defence pass result | 03 B, C; 05; 06 | B-02, B-04, C-12, E-02 | C-12 Contradicted/Critical → Partially Supported/Major |
| 2 | C-11 stated as contradicted | Rewritten | 03 C, 06 | C-11 | Contradicted → Unsupported |
| 3 | Simulated amplitudes said to be near single-precision round-off: unjustified. Small transverse components keep relative precision in floating point, and MuMax3's quoted FFT noise in its test is near 1e-8 of saturation [C-009] | Statement removed as a finding; only the missing noise floor and the 1e5 ratio are kept; marked speculation | 03 D, 05, 06 | D-02, D-06 | D-02 severity Major → Minor |
| 4 | Current-even part given from one angle only and called the signature of heating | Range 0.33-0.67 uV; a nonlinear spin-torque response also gives an even part; heating marked speculation | 00, 03 B, E; 05; 06 | B-05, C-04, E-01 | no |
| 5 | Damping-threshold estimate stated with one assumption and as fact ("contains no auto-oscillation") | Three assumptions and the margin stated; conditional wording; no under-gate simulated spectrum | 03 D, 06 | D-06, E-02 | no |
| 6 | Heating collapse in [C-008] cited without its regime | Added: needs heating towards the Curie temperature, different geometry | 03 B, 06 | B-05 | no |
| 7 | Redshift expectation leaned on unopened refs | Marked recollection; C-010, C-011 added | 03 C, 06, citations.json | C-04 | no |
| 8 | Kohno year; MuMax3 access; D-02 figure ratio; [C-003] polarity wording ("for one polarity" though both were tested) | Fixed | citations.json, 01, 03, 04 | D-02, C-02 | no |
| 9 | Statements not labelled by kind | Labels [Paper], [Established], [Calculation], [Speculation] added to the synthesis summary and main problems; findings renumbered I-1 to I-5 | 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011 (the paper's refs 9 and 37), used only as background in C-04 (marked as recollection) and D-05. No verdict rests on them. The Pt resistivity and MgAl2O4 thermal conductivity used in the heating estimate are recollected assumptions with no source.
