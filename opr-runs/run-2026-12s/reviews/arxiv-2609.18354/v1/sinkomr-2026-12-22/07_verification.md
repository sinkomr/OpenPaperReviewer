# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Huai and Tran, Chem. Mater. 38, 2115 | metadata | could not open | none | stays unverified; no verdict or severity rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records of all nine match the lookup. Sources were the files opened earlier in this run; Phase 7 searched them for the supporting passages and viewed Fig. 2 of C-001. Journal DOIs added to C-004 and C-005 were read on their arXiv abstract pages. Reference strings of C-003 to C-005 lacked the preprint year (lookup mismatch); years added. Weak supporting quotations of C-004 to C-006 replaced by passages that bear on the statement.

The paper references listed only in the Phase 1 triage ([26], [27], [13], [19]) carry no statement of this review and are not in the citations table; their records were not rechecked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1: fixed VZZ 0 to −50 fits 4 K model | < 0.4 % rms | 0.00–0.38 % (ratio 1.34); up to 0.46 % (1.42) | script rerun, then Qe/Qg = 1.31, 1.34, 1.42 | yes, "about 0.4 %" |
| C-03: β = 90° with small VZZ | 0.3 %, VZZ +2.9 | 0.26–0.33 %, +2.9; β = 0° with −1.4 fits equally | same | yes |
| C-03: β over \|VZZ\| 10–50 | 49–57° | 49.0–56.6° | same | yes |
| C-03 (new): \|VZZ\| from paramagnetic model | 22–45 | width 1.30: 22; 1.21: 33; 1.06: 45 | fit of VZZ, shift and area at fixed width | added |
| C-02: VZZ = 0, width 1.35 mimics −33, 1.21 | 0.4 % | width 1.346, rms 0.38 % | script rerun | yes |
| C-03: quadrupole factor at 53° | 0.043 VZZ | 0.0433 | (3cos²53°−1)/2 | yes |
| C-03: sin²53° and Fig. 9(c) ratio | 0.64; 0.955 ac, 0.94 dc | 0.638; 14.9/15.6 = 0.955; 12.2/13.0 = 0.938; Fig. 10(c) dc 15.0/15.6 = 0.96 | figures viewed | yes |
| C-03: demagnetization-corrected ratio | 0.93 | ac 0.932, dc 0.915 (N = 0.95) | χv = χ/4.26×10⁻⁵; χi = χv/(1−Nχv) | yes, now "0.92–0.93" |
| B-02: Cmag peak (Contradicted) | about 21.4 | 21.37 | Table I at 11.7 K gives Cph = 1.33; 22.70 − 1.33; Fig. 4(b) viewed | yes |
| B-02: mean-field jump | 20.1 | 20.15 | 78.75/32.5 × 8.314 | yes |
| C-02: volume change and VZZ ratio | 0.9 %, 2.5 | 0.91 %, 2.5 | (142.8−141.5)/142.8; 33/13 | yes |
| D-02: splitting | 5 % | 5.2 % | (25.0−23.7)/25.0 | yes |
| D-06: µeff(⊥) without χ0 | about 7.6 µB | 7.59 | C = (3.145×10⁻⁷)(300−12.16) | yes |
| E-04: internal crossover along c | 2.4–2.5 T | 2.4–2.5 T | µ0M = 1.15 T at full moment; 3.5 − N × (6.65/7) × 1.15 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's plain-order text: 32 exact, 1 (A-04) as words only, 2 (D-02, D-03) not found. The three were checked by hand: each is verbatim and correctly located, split by symbols or figures.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` before the defence pass. After the changes, `claims.json` was rebuilt from the registry and blocks, and the synthesis table and group summaries were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 (Critical) | The resemblance meant is several metamagnetic transitions at low temperature and field; the geometry is stated and no skyrmions are claimed | no: the narrower form was not tested | verdict Unsupported → Partially Supported; severity Critical → Major | Sec. IV A, p.12 (what the resemblance consists of); Sec. IV B, p.14 (H⊥c; no direct evidence); Fig. 13(b,d). The narrower form stands because the steps are shown and C-004, C-005 report several in the hosts. The sequence match does not stand |
| C-03 (Major) | VZZ is fixed by the paramagnetic spectra, so β is determined | no | answered with evidence; verdict and severity kept | the reply needs an assumed width; χ∥c (Figs. 9, 10) and neutron work still disagree |
| C-04 (Major) | The sentence states only a tilt from c, with no angle | partly | verdict Partially Supported → Supported (severity none) | Sec. IV B, p.14 (no angle); Figs. 5–6 (large VZZ); Fig. 9(a,c) (moments mainly normal to c). The 53° value is judged in C-03 |
| C-06 (Major) | An oblique collinear structure is not a "simple" one | no | answered; kept | the oblique angle is not established (C-03), and the spectrum cannot separate collinear from helical |
| D-03 (Major) | A weak component is only "suggested" and matches prior work; it is not a conclusion of the paper | partly | severity Major → Minor; verdict kept | abstract and Sec. IV B state no ferromagnetic component; Sec. IV B uses the splitting only for non-collinearity (F-04); Sec. III D 2 states no spontaneous magnetization |
| F-03 (Major) | The claim is of magnetic regions from stated anomalies, not thermodynamic phases | no | verdict Partially Supported → Supported (severity none) | abstract ("distinct magnetic regions"); Fig. 14 caption and legend (method, guides to the eye); Fig. 13(b,d) (anomalies in dc and ac). Demagnetization and the status of AF1–AF4 remain as notes |
| F-04 (Major) | The wording is "suggests", and neutron work is called for | partly | answered; kept | the behaviour observed does not favour noncollinear over collinear, and the paper does not state that limit |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 rated Critical without testing the narrower form | narrower statement given; re-rated | group_F, 06 | F-05 | yes |
| 2 | F-03 judged against a stronger claim (distinct phases) than written | re-judged | group_F, 06 | F-03 | yes |
| 3 | C-04 lowered for an angle its wording does not state | re-judged | group_C, 06 | C-04 | yes |
| 4 | D-03 rated Major though no headline or stated conclusion rests on it | severity lowered | group_D, 06 | D-03 | no (severity) |
| 5 | C-03 did not address the paramagnetic constraint on VZZ; "β follows only if \|VZZ\| is assumed large" was incomplete | reply added and computed; independent along-c data from C-001 noted | group_C, 06, citations | C-03 | no |
| 6 | Citation strings and quotations (see 1) | updated | citations, 01 | — | no |
| 7 | Triage said the abstract "refers to" particular Gd hosts; it names none | "could refer to" | 01 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([31]). The review says only that it could not be opened; no verdict rests on its contents. The nuclear parameters of the Mössbauer simulation are from recall and are listed in the limits.
