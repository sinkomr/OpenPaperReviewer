# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Pohl, Liu, Thompson (2002) | metadata | could not open | — | stays unverified; D-05 does not rest on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources). Record lookup: 7 matches; the Zenodo DOI is not in Crossref, and the record itself was opened (readme read). Abstract quotations of C-001, C-002, C-006 and C-008 were rechecked through OpenAlex (C-001 and C-008 carry math markup); C-003, C-004 and C-005 quotations match the local copies. For C-004 the OSTI accepted manuscript was also opened, because a preprint alone does not establish an absence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 pair intercepts | 18.0, 13.5 Ω | 18.0, 13.5 Ω | 28.24 − 4.45×2.30; 30.46 − 9.72×1.75 | yes; width caveat added |
| A-03 squares from R(3→40 K) | 10.4, 23.6, 13.0, 33.8 | same | 1.05, 2.40, 1.33, 3.44 Ω / 0.102 (rdc.py rerun) | yes |
| B-01, B-06 | 2.5; 0.40; >12.2 Ω | same | 0.322×(28.24/10.2)²; (28.24/25.24)²; 28.24(1 − √0.322) | yes |
| B-02 | Fig. 4(b) ordering | checked on the figure | 3-8 above 1-4 at 10-40 K; 3-11 below 1-12 at 30 K | clarified |
| A-05 | 8.4 to 40.0 K | same | (median S − S_bg)/A/4k_B R from the band files | yes; wire 1-4 check added (4.4, 13.8, 17.6 K at 5, 15, 20 K) |
| C-03 | 35× and 15× | 33-35×, 13-15× | ΔT = (eE/k_B)²/(5ΓT⁴) | yes |
| C-03 resistance thermometry | 17.0-33.2 and 18.5-32.9 K | same | thermo.py rerun | yes |
| C-05 | 2.13, 6.8 | same | Figs. 8, 9 re-read: 4.75/2.23, 1.68/0.248 | yes |
| D-04 | 33.0 K, 0.06 K | 33.1 K, 0.065 K | √(900 + 1.02e7×1.9e-5) | yes |
| D-05 | ratio 8.8 | 8.8 | (2×30/1.02e7)/(2×5/1.5e7) | yes |
| A-06 | 3.83 µΩ cm | 3.84 | 635×100 nm×18 nm/29.8 µm | yes |

## 3. Quotations

All 31 claim texts were matched mechanically against the paper's text (31 exact).

## 4. Consistency

`claims.json` rebuilt from the blocks; the synthesis table was updated to match. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Contacts are Ohm-level in similar structures (p. 10); resistivity differs between depositions and widths | partly | answered with evidence: equal-width pair still leaves at least 13 Ω | — |
| A-05 | Excess noise is a difference (p. 12), and conclusions are drawn at high bias and temperature | partly | severity lowered Major → Minor | Abstract ("high bias, high temperature limit") and p. 19-20: at 30 K zero-bias noise reads 30.9 K, so the shortfall and substrate conclusions do not depend on the low-T offset |
| B-01 | F is meant for the measured structure; contacts are small | yes | none | — |
| B-02 | Order holds within each deposition and the 30 µm wires are far lower | yes | confidence High → Medium; kept Major (headline that holds in narrower form) | — |
| B-05 | The paper only "suggests", and states the limitation | no | severity lowered Major → Minor | p. 12 (Eq. 7 fits any data set) and Sec. V (the fit may not constrain the model); no conclusion relies on a non-thermal distribution |
| B-06 | "Several ohms" refers to a rough bound | yes, recomputed | none | — |
| D-01, D-06 | Mounting identical, resistances similar (p. 22); "interfacial" includes the oxide | yes | none; headline findings stay Major | — |
| D-02 | Same mounting and wiring (p. 22) | yes: fabrication not controlled | none | — |
| D-04 | Model is called empirical and a(T_0) is declared (p. 22-23, Fig. 10) | partly | wording narrowed; kept Major because a headline claim holds only for the two temperatures shown | — |
| E-01 | Novelty means this range in Au; the trend is called "expected" (abstract) | yes: the sentence says the trend itself | kept Major (the lead statement of the conclusions must be narrowed); confidence High → Medium (abstracts only) | — |
| E-02 | The wire may be in the published supplement | partly | verdict Contradicted → Unsupported (absence, not inconsistency); severity kept, since the control is also undescribed in this paper | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Series resistance stated without the width assumption; "about half of the shortest wire" | Caveat and lower bound added | group_A, synthesis | A-03 | no |
| 2 | Zero-bias finding rated on effects the conclusions do not depend on; resistance thermometry and current noise not weighed | Block revised, Minor | group_A, synthesis | A-05 | severity |
| 3 | Limitation stated by the paper rated Major | Minor | group_B, synthesis | B-05 | severity |
| 4 | Ordering in Fig. 4(b) incompletely described | Wording fixed, Medium | group_B, synthesis | B-02 | confidence |
| 5 | D-04 omitted that a(T_0) is declared; synthesis said the paper claims a test of Γ | Wording fixed | group_D, synthesis | D-04 | no |
| 6 | High confidence on abstract-only sources | Medium | group_E, synthesis | E-01 | confidence |
| 7 | Absence in a preprint treated as contradiction | Accepted manuscript read; Unsupported | group_E, ref_26, citations.json, synthesis | E-02 | yes |
| 8 | Quotation of C-001 did not match the OpenAlex string | Shorter exact quotation | citations.json | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Ref. [38]); only the paper's own statement about SiO2 conductivity, which D-05 reports as not shown. The published version of Ref. [26] was not opened (E-02, Medium). The Si-wire raw data were not read.
