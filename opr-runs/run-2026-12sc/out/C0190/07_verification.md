# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. None that Phase 4 opened failed to open again in the copies held.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | [14] Haberkorn 2022 | metadata | could not open | — | unverified; dependent statements marked in the synthesis |
| C-018 to C-030 | background references [1]-[5], [8], [17]-[19], [21], [25], S2, S6 | metadata | could not open (not attempted beyond the record) | — | added to the table as unverified; [17] marked where A-02 uses it |

Valid: C-001 to C-010, C-012 to C-017 (16 sources). Record lookup: 30 of 30 identifiers match. Quotations of C-001, C-004, C-005, C-007, C-010, C-012 to C-017 were matched mechanically in the downloaded text, C-008 by eye (two-column layout), and C-002, C-003, C-004, C-006, C-007, C-009 against the OpenAlex abstracts. Sources behind the Major findings (C-001, C-004, C-005, C-016, C-017) were opened again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, 5 µV | 78%, 85% | 78%, 85% | (0.570-0.072)/0.642; (0.370-0.029)/0.399 | yes |
| I-1, 43 µV | 64%, 70% | 64.0%, 69.7% | (0.57-0.125)/0.695; (0.37-0.066)/0.436 | yes |
| I-1, 1 mV | 25%, 20% | 24.6%, 20.2% | (0.516-0.312)/0.828; (0.372-0.247)/0.619 | yes |
| I-1, jumps | 11%, 4% (7% at 3.2 K) | 11.1%, 4.2%, 7.2% | (0.516-0.413)/0.929; (0.372-0.342)/0.714; (0.437-0.378)/0.815 | yes |
| I-1, with 0.57 mA | 29%, 16% | 29.3%, 16.0% | (0.57-0.312)/0.882; (0.57-0.413)/0.983 | yes |
| A-01 (Contradicted) | 4.7 K | about 4.7 K | 50% crossing re-read from Fig. 1a | yes |
| C-06 | 35%, 45%; 29%, 41% | same | 0.43/1.25, 2.2/4.95; 0.43/1.50, 2.2/5.31 | yes |
| A-02 | 83 to 91% | 82.8%, 90.6% | parallel sheet resistances 12.5 Ω against 60 or 120 Ω | yes |
| B-03 | 0.26 | 0.259 | 3.8e5/1.466e6 | yes |
| A-06 | about 860 emu/cm3 | 859 | 1.080 T/µ0 | yes |
| E-05 | about 6 mT | 6.3 mT | Φ0/(2√3π × 6 nm × 5 µm) | yes |

Figure values for Fig. 4 were checked against the figure image and are consistent within the stated reading uncertainty.

## 3. Quotations

All 33 claim texts were compared with the paper. 25 matched exactly and 2 as words only in `paper.txt`; the other 6, and those 2, were matched against a second, non-layout extraction and are verbatim apart from symbols lost in extraction.

## 4. Consistency

`claims.json` was built from the registry and blocks; the synthesis table was updated for E-01. No other difference was found by the validator. Appendix B of the synthesis was rebuilt from `citations.json` (it had doubled "et al.").

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | The 5 µV criterion is stated in the Fig. 4 caption, and p. 12 says one branch dissipates at much lower current. | yes, I-1 | none: stating the criterion is not stating that the efficiency depends on it, and the abstract, conclusion and comparison carry no criterion | — |
| F-05 | The sentence speaks only of "potential". | partly | none: it ranks 85% against other devices without matched criteria | — |
| E-01 | The claim is only one of consistency; the net edge field is part of the paper's remanent stripe state. | no | verdict raised to no finding: Partially Supported / Major to Supported | pp. 5-7: the macroscopic edge-field component is superimposed on the stripe fields, the picture is "proposed", and the simulation "does not resolve the vortex distribution or dynamics". The claim asserts compatibility only, which the sign, reversal and angle data give. That stripes are needed remains untested and is said in Sec. 2 and under I-2. |
| E-02 | The wording is "support", and the model's limits are stated (pp. 5, 12). | partly | none: the stated limits concern vortex distribution, not an interface effect, which the paper does not discuss | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01, a statement of consistency, was held to the standard of an attribution to stripes | Supported, no severity, confidence Medium; I-2 now rests on E-02, with the stripe point kept as a note | group_E, 06_synthesis, ref_narita, ref_gutfreund, claims.json | E-01 | yes: Partially Supported (Major) to Supported |
| 2 | Background references cited by the review were missing from the citations table | added as unverified (C-018 to C-030) | citations.json, 06_synthesis | A-02 | no |
| 3 | Statements resting on unopened [14] and [17] were not marked in the synthesis | marked | 06_synthesis | A-02, C-06 | no |
| 4 | Duplicated "et al." in Appendix B | rebuilt | 06_synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-011 ([14]): resistivity, diffusion coefficient and Tc context used in A-02, C-06 and C-07. C-024 ([17]): the FePt resistivity used in A-02. The other background references carry no finding. No Contradicted verdict and no Critical severity rests on an unverified source.
