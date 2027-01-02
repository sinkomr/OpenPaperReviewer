# Verification log

Done in a fresh context: yes (an agent with the phase files, the review folder, the paper, the deposited data and the downloaded sources, without the reasoning of Phases 0 to 6)
Web access: yes (some hosts, among them SSRN and DTIC, blocked by network policy; not worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (13 sources).

How they were checked:

- Records: `verify_citations.py` on the citations table gave 12 matches and 1 not found (C-012, a Zenodo DOI). C-012 was confirmed through the Zenodo record API (title, authors, record 23692408 under concept DOI 10.5281/zenodo.23665522).
- Text re-read in this phase: C-001, C-007, C-008, C-009, C-010, C-013 (downloaded PDFs), C-004 (quotation matched in the downloaded text; no Cu-Ta or Cu-W value found in it), C-012 (CSV files and ReadMe). C-002 and C-003 abstracts re-read at OpenAlex.
- C-005, C-006, C-011: the recorded abstract quotations support only the limited statements attached to them; not re-opened.
- C-013: the extracted text reads "ΔH=2 27"; the page image shows that 27 is the page number, so the value is 2 kJ/mol.
- C-005 (the paper's ref. [32]) was read as an abstract only; no verdict rests on its contents.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-1 | smallest d 22 / 35 / 48 nm (Ta/Zr/W); largest H 4.25 / 4.13 / 3.65 GPa | same | read from the Fig. 3 and 5 CSV files | yes |
| E-06, I-1 | Ta 11.2; Zr 4.1-5.5; W 13.3-13.5 | 11.25; 4.14-5.53; 13.3-13.45 | 3.6/0.32; 1.326/0.32, 1.77/0.32; 4.259/0.32, 4.304/0.32 | yes |
| E-06 | factor 17 is the fit at 22 nm, 26 nm past the data | 17.5 | 6.9 - 0.062×22 + 1.5e-4×22² = 5.61; /0.32; 48 - 22 = 26 | yes |
| D-05, I-2 | aexp - acalc at 4.1, 5, 6 % Ta: -0.005, -0.012, -0.016 Å | -0.0054, -0.0120, -0.0164 | acalc linear between 0, 3.125, 6.25 % | yes |
| D-05 | mean slopes Ta 0.0046 vs 0.0074; W 0.0053 vs 0.0055 Å/at.% | same | (3.643-3.6152)/6.0; (3.641-3.6152)/4.9 | yes |
| D-05 (added) | slopes of alloyed films, up to 3 % and all | Ta 0.0056, 0.0039; W 0.0057, 0.0049 | least squares, pure Cu excluded | added |
| E-01 | r² 0.90 with Cu three times, 0.88 once | 0.900, 0.879 | `fit.py` rerun | yes |
| E-02 | H = 1.78 + 12.7 d^-1/2, r² 0.899 | 1.784 + 12.70, 0.899 | `fit.py` rerun | yes |
| E-04 | Zr - Ta intercept 0.31 ± 0.27 GPa | 0.316 ± 0.273 | 2.194 - 1.878; sqrt(0.216² + 0.167²) | yes |
| Methods, Topic 6 | MD solute-neighbour ratios | 0.72, 0.60, 0.52; 3.4, 2.8, 2.2; 1.8, 2.6, 2.2 | `md.py` rerun on the deposited coordinates | yes |
| D-02 | 3.690 Å | 3.6904 | volume average at 6.25 % Zr | yes |

Figure readings checked on the page images: Fig. 4a ends at 3.0 %; Fig. 5b's axis ends at 4×10^-7 Ω·m, with the Cu-W films at 48 and 50 nm above it.

## 3. Quotations

All 32 claim texts were matched against the paper's text by `build_claims.py`: 32 exact, 0 not found. The abstract quoted in Phase 0 and the quotations of page 8 used in this phase agree with the paper's text.

## 4. Consistency

Before the corrections, `build_claims.py` reported no difference between the scrutiny blocks and `claims.json`, and the synthesis table agreed with them. `claims.json` was rebuilt from the blocks after the corrections.

## 5. Defence pass

The nine findings that were Major when this phase began.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The conclusions rest on the signs of Hmix, which are right; the three metals still span negative and positive cases | no | severity lowered to Minor | Conclusions, p. 11 ("different signs of their mixing enthalpy"): no conclusion uses the Ta-W order, so all stand once it is corrected |
| B-04 | No Zr particles, lattice shortfall and MD enrichment leave boundaries as the place for the rest; p. 8 says only part segregates | partly | answered with evidence in the block (elimination is not observation); Major kept, as a headline claim that stands only in narrower form | — |
| B-05 | p. 6 says zones are seen in experiment and simulation; W rests on MD by a method the paper says combines both | yes, I-3 | none: no W particle is shown in any film, and the conclusion does not say it rests on MD | — |
| C-03 | p. 8 states that at most part of the Zr segregates and that slower growth matters "perhaps even more importantly" | no | verdict changed to Partially Supported (the steeper Zr refinement is established); severity lowered to Minor | Sec. 3, p. 8, with Conclusions p. 11: the paper itself gives the other mechanism and no conclusion says segregation causes the steepness |
| C-04 | It is a passing observation; the text moves on to melting temperature | no | severity lowered to Minor | Conclusions, p. 11, and abstract: the statement is not repeated, and every conclusion stands without it |
| D-05 | The claim speaks of Fig. 4a, where most Ta and W points do lie above the lines | partly | answered with evidence: within the plotted range the Ta slope is shallower than calculated and the W slope equal within error; Major kept | — |
| D-06 | Ta particles and low solubility already show not all solute is substitutional; points at low content sit above the lines | partly | wording qualified for a possible shared offset; confidence lowered to Medium; Major kept, since p. 8 calls it "the main conclusion" and the Conclusions repeat the premise | — |
| E-05 | "Independently of the alloying metal" refers to the common H(d) curve | yes, I-1 | none: the sentence says the films achieved it, and Cu-W did not | — |
| E-06 | p. 10 says the factors come from the fitted formulae | yes, I-1 | none: the abstract and conclusions state them as achieved costs | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Mixing-enthalpy order rated Major although no conclusion depends on it | Severity Minor; moved from main problems (former I-4) to minor points | group_A, synthesis, claims.json | A-04 | no |
| 2 | Same for the refinement-Hmix statement | Severity Minor | group_C, synthesis, claims.json | C-04 | no |
| 3 | C-03 judged without weight on p. 8's second mechanism, and Unsupported although a narrower form holds | Partially Supported, Minor | group_C, ref_34, synthesis, claims.json | C-03 | yes: Unsupported to Partially Supported |
| 4 | I-2 and D-06 said no excess was left, without saying most low-content points lie above the lines | Offset stated, slopes added, D-06 confidence Medium, D-07 summary reworded | group_D, synthesis, claims.json | D-05, D-06, D-07 | no |
| 5 | I-3 omitted that the Ta preprint also reports particles, and that p. 8 gives a second mechanism | Both added | synthesis | B-05, C-03 | no |
| 6 | B-04 did not state the paper's elimination argument | Added and answered | group_B | B-04 | no |
| 7 | Supported blocks had no basis entry | Basis lines added | group_A to F, claims.json | Supported claims | no |
| 8 | Source notes incomplete; [51] missing from the record statement | Notes added for C-002, C-010, C-013; sentence completed | citations.json, synthesis | — | no |

Final sweep: no source was marked as an error, so none needed removal.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the review's sources. Read as abstracts only: C-002, C-003, C-005, C-006, C-011. Paper references that could not be opened beyond their abstracts ([10], [31], [32], [43]) are listed in the limits of the review.
