# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex, Crossref, arXiv, nature.com; some publisher and repository hosts blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Sharma et al. 2023 | abstract | error | unsupported | patched: "Ag/AgBiS2 cells" reworded to AgBiS2 quantum-dot cells (C-08) |
| C-005 | Kim and Bisquert 2026 | abstract | error | unsupported | patched: attribution removed from E-02; quotation replaced by the passage C-07 relies on |
| C-009 | Lanza et al. 2019 | abstract | error | unsupported | patched: read-voltage, area and compliance points marked as reviewer's judgement (B-11, methods) |
| C-010 | Freysoldt et al. 2014 | abstract | error | unsupported | patched: formation-energy specifics now cite C-014, opened in full text (A-02 to A-04, methods) |

Valid: C-001, C-002, C-003, C-006, C-007, C-008, C-011 (7 sources), and C-012, C-013, C-014 (3 sources added in this phase). Records of C-001 to C-010 and C-012 to C-014 matched by identifier lookup; C-011 matched on the first run and returned HTTP 429 on a later rerun. No retraction flag on the OpenAlex records fetched.

C-012 and C-013 were added because G-03 described the paper's references [12] and [37] without their having been opened. The mentions of [50] and [53] now say that nothing rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-2 | 9.0% to 7.0% (SET) | 9.0%, 7.0% | 0.019/0.21; 0.041/0.588 | yes |
| B-07, I-2 | 7.8% to 13.9% (RESET) | 7.8%, 13.9% | 0.081/1.041; 0.090/0.649 | yes |
| B-07 (added) | SET 0.040/0.038 V, RESET 0.08/0.075 V | from bar heights in Fig. 2c,d | weighted standard deviation of bars read by eye, events near -0.45 V omitted | approximate |
| B-04 | 4.7 sigma; about a fifth | 4.7; 21% | (0.21-0.12)/0.019; 420/(30+420+1120+460) | yes |
| B-11 | 1.6e3, 1e3, 5e4, 1e3, 7e4 | 1600, 1000, 5e4, 800, 7.1e4 | 8 mA/5 uA; 4e-2/4e-5; 5e-2/1e-6; 40 mA/5e-5; 50 mA/7e-7 | yes |
| C-06, E-05 | LRS about 12 ohm; HRS about 20 kohm | 12.5 ohm; 20 kohm | 0.1 V/8 mA; 0.1 V/5 uA | yes |
| E-08 | 110 to 22 ohm | 111, 22 ohm | 0.2 V/1.8 mA; 0.2 V/9 mA | yes |
| F-02 | HRS drift about 70-fold | 71 | 5e-5/7e-7 | yes |
| A-07 | about 9e8 per s | 9.3e8 | 1e13 x exp(-0.24/0.02585) | yes |

Figures re-rendered for Fig. 2a,b,c,d,e and Fig. 6a,b; the readings behind B-06, B-07, C-06 and F-01 agree with them.

## 3. Quotations

All 52 claim texts were matched mechanically against a plain-text extraction: 45 exact, 5 as words only (A-05, B-01, C-01, E-05, F-01), 2 not found (A-07, G-01). The seven were checked by hand against `paper.txt`; the differences are line breaks, hyphenation and symbols. Short quotations inside the blocks were not all matched separately.

## 4. Consistency

`claims.json` is built from the registry and blocks. The synthesis table was updated for every change below; the validator reports no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Settings are in the SI; Fig. 1c names the chemical potential | partly | severity lowered Major to Minor | Sec. 4 (p.15) and Fig. 1c caption (p.5): a missing statement of settings; its consequences are carried by A-03 and A-04 |
| A-03 | The text says "suggest", and disorder makes some sites cheap | yes, in the block | none | — |
| A-04 | Ag_i is below V_Ag | yes | none | — |
| B-05 | The paper states multiple devices were tested | yes | none | — |
| B-06 | Fig. 2b transitions are softer than Fig. 2a | yes | none | — |
| B-07 | SET spread relative to V_SET is smaller; fits are poor | no | answered with evidence; confidence High to Medium; verdict kept, since no measure shows RESET spread reduced | — |
| B-09 | Two stacks and thicknesses do change the I-V shape | yes | none | — |
| B-10 | 0.08 V refers to the 71 nm devices (p.11) | yes | none (wording: histogram centres, not medians) | — |
| B-11 | Fig. 2e and most later cycles of Fig. 6b exceed 1e4 | no for Fig. 6b | answered with evidence; confidence High to Medium; verdict kept, since the same stack gives about 1e3 in Figs. 2a and 5 | — |
| C-05 | The thick PMMA layer blocks Ag from the electrode | yes | none | — |
| C-06 | RESET voltage rises with compliance | yes; Fig. 2e reading added | none | — |
| C-07 | Abrupt steps, ohmic LRS, compliance dependence | yes | none | — |
| C-08 | DFT plus electrical data are consistent with Ag filaments | yes | none | — |
| D-02 | The bump is one stage of an evolution that ends in switching | yes | severity lowered Major to Minor | Fig. 4d and p.10-11: the end state is shown whatever causes the bump; breadth rated under D-04 |
| D-04 | Fig. 4a-d show the progression | yes | none | — |
| E-02 | Worded as a suggestion and used nowhere else | no | severity lowered Major to Minor | p.11-12 ("suggests", "may be"); the Conclusion (p.15) does not use the SCLC assignment |
| E-05 | Arc sizes show the device never SET during EIS | no | answered in block and synthesis: no state or DC-current record shows it | — |
| E-06 | A side comparison; the NC itself is shown | no | severity lowered Major to Minor | Fig. 5c,d (p.13) and Conclusion (p.15) rest on the NC measurement, assessed under E-05 |
| E-08 | The current does accumulate under pulses | yes (E-07 Supported) | none | — |
| F-01 | The drift is stated by the paper itself | no | severity lowered Major to Minor | 2.4, p.13-14: "vary during extended cycling"; switching persists in Fig. 6a,b |
| F-04 | Body text says "likely associated" | yes | none | — |
| G-05 | "Promising" is a modest claim | yes; headline rule gives Major | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Four attributions went beyond what the abstracts opened say | see section 1 | group_A, group_C, group_E, group_B, 05, 01, citations.json | A-02, A-03, A-04, B-11, C-07, C-08, E-02 | no |
| 2 | Five findings rated Major that leave every conclusion standing | severity Minor | blocks, synthesis (I-5 to I-10, section 4) | A-02, D-02, E-02, E-06, F-01 | severity only |
| 3 | B-07 did not address the fit quality or the relative-SET reply | bar-based estimates added; confidence Medium | group_B, synthesis | B-07 | no (confidence) |
| 4 | B-11 omitted Fig. 6b, which favours the claim | added; confidence Medium | group_B, synthesis | B-11 | no (confidence) |
| 5 | B-10 carried an unsourced remark on Ag-electrode cells and called fit centres medians | removed; reworded | group_B | B-10 | no |
| 6 | G-03 described [12] and [37] without opening them | opened, added as C-012, C-013 | group_G, citations.json | G-03 | no |
| 7 | E-08 said 200 mV exceeds or equals V_SET; Fig. 2c centre is 0.21 V | "comparable to or above" | group_E, synthesis | E-08 | no |
| 8 | Doubled "et al." in the source table | table rebuilt | synthesis | — | no |
| 9 | Citation verification marked partial although every source relied on was opened | set to all; abstract-level limits stated | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked above as an error.

## 7. Outcome

Citation verification: all (of the outside sources the review relies on; most at abstract level only).
Sources still unverified and the statements that rest on them: none. The paper's other references were checked by record or bibliographic search only, and no finding rests on their content.
