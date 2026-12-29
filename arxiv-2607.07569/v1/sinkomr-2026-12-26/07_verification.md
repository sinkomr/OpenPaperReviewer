# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every `C-` id cited in phases 1 to 6 has an entry in `citations.json`; C-014 is an unused number. Record lookup: 14 of 17 matched. The other three were entry-text differences: C-003 (umlaut in the first author), C-005 and C-006 (authors missing).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Bletskan, arXiv:2511.00675 | full_text | error | other (author missing) | patched |
| C-006 | Cheng et al., arXiv:1904.01927 | full_text | error | other (authors, year missing) | patched |
| C-012 | Rau and Kannewurf 1966 [21] | metadata | could not open | | unverified; B-06 stays Cannot Evaluate |
| C-013 | Mishra et al. 2016 [19] | metadata | could not open | | unverified; no finding rests on it |
| C-016 | Tian et al. 2024 [46] | metadata | could not open | | unverified; no finding rests on it |

Re-read in this phase: C-001 (PMC page and arXiv version: 0.206 and 0.831 eV, mass "4 times smaller than MoS2"), C-004, C-005, C-006, C-007 (arXiv copies), C-002, C-003, C-009, C-010, C-011, C-017, C-018 (OpenAlex abstracts). Each supports the statement attached to it. C-010's quotation was extended to cover the 6.5 K value the review cites. C-008 and C-015 were checked by record and recorded quotation only.

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009, C-010, C-011, C-015, C-017, C-018 (12 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, I-1 | 10.5 and 9.2 Å3/atom | 10.5, 9.2 | 3.36²×5.56/6; 3.26²×5.20/6 | yes |
| E-03, I-1 | 1T 33.5 Å3/atom at 0.8 GPa | 33.5 | 0.866×4.22²×6.52/3 | yes |
| E-03 (added) | 1T 29 Å3/atom at 6.2 GPa | 29.3 | 0.866×4.02²×6.27/3 (read from Fig. S7) | yes |
| E-03 (added) | (101) near 12.6° | 12.64° | 1/d² = 1/3.30² + 1/5.40² | yes |
| E-04 | 38 to 35.5 Å3/atom | 38.4, 35.5 | 4.25³/2; 4.14³/2 | yes |
| E-04 | bcc a = 3.40 Å, 19.7 Å3/atom | 3.403, 19.7 | 0.6199/(2 sin 7.4°)×√2; a³/2 | yes |
| E-04 (added) | (200), (220) of a 4.17 Å cell | 17.1°, 24.3° | d = 2.085, 1.474 Å | yes |
| F-01, I-2 | Run2 widths 0.43-0.27 K above 20 GPa | 0.43, 0.34, 0.39, 0.35, 0.34, 0.27 | 5% to 90% on Fig. S4b, enlarged | yes, within 0.1 K |
| F-01, I-2 | Run1 about 1.0 K at 27.6 GPa | about 1.1 | Fig. 2d; Fig. 5b inset | yes |
| B-02 | A = 0.19 eV | 0.194 | 2k_B × ln(146.1/12.81)/(1/182 − 1/300) | yes |
| A-01 | Te (100), (102) at 9.37°, 15.25° | 9.37, 15.25 | a = 4.38, c = 5.926 Å, λ = 0.6199 Å | yes |
| A-04 | factor of about 1000 | 1080 | 3.2e-2/7e4 × 283.3 / 1.2e-7 | yes |
| D-01 | ξ = 6.88, 6.66 nm | 6.88, 6.67 | (Φ0/2πHc2)^½ | yes |
| C-03 | ratio at 3.1 GPa (added) | about 190 at 18 K | Fig. S4a: 6.5e4/350 Ω | new value |

## 3. Quotations

All 41 claim texts were matched against a plain text extraction: 40 exact, 1 (C-02) as words only; C-02 was checked by hand against §3.2 and is verbatim across a line break. Several claim texts are short fragments, cut where symbols follow. Quotations from the paper in the Major findings were compared by hand.

## 4. Consistency

Before this phase no difference was found between blocks and synthesis table; `claims.json` did not exist and was built from the registry and blocks. It was rebuilt after the corrections, with no problems reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | c = 6.737 Å and the P-3m1 fit match SiTe2; EDS excludes Si2Te3 | partly | answered with evidence (EDS against 40% and 35.8%; colour no longer used against SiTe2) | — |
| B-02 | SiTe2 is reported as an intrinsic semiconductor | yes | none | — |
| B-03 | The agreement is only an aside | no | severity Major → Minor | Abstract (p.1) rests on the transport behaviour, not the theory match; B-02 is judged without it, so no conclusion changes |
| C-03 | Any 10 K value would exceed the three orders claimed | partly | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. S4a (3.1 GPa reaches about 200 by 18 K) with Fig. 2c: the semiconductor-to-metal transition (§3.4) stands |
| C-09 | Fig. S5 separately rules out Te | yes, C-11 | none | — |
| C-10 | A second loading reproduces it | yes | none | — |
| C-11 | Te differs in Tc and Hc2 | yes | answered with evidence (paper's own Te Hc2 of 0.9 T added) | — |
| D-03 | The text also says "at least comparable" | yes | none; the ranking still has no values and the pairing inference remains | — |
| E-01 | Raw patterns change at three pressures | yes | none | — |
| E-02 | The pathway is offered as possible and needs refinement | yes | none; the phase diagram (§3.4) uses it as established | — |
| E-03 | Proposed pathway only; a disordered cell could work | partly | answered with evidence (disordered cell excluded); severity Critical → Major, headline flag removed | Abstract (p.1) and conclusion (p.12-13) claim transitions and a non-layered form, not I4/mmm; Fig. 4a changes survive |
| E-04 | Another filling of Pm-3m could work | partly | answered with evidence (face-centred filling excluded); severity Critical → Major, headline flag removed | Abstract and conclusion do not name Pm-3m; the cubic-indexable lines (Fig. S6d) keep a non-layered component |
| E-05 | A cubic pattern is non-layered | yes | none | — |
| E-06 | Patterns change whatever the cells | no | severity Major → Minor | Fig. 4a and 4b show the changes without any cell model, so the transition conclusion survives |
| F-01 | Run differences come from non-hydrostatic conditions (§3.4) | no | answered with evidence; severity Critical → Major | Abstract (p.1): onset and saturation of Tc do not depend on the width step; Fig. S4b reproduces them |
| F-03 | Worded "we may conclude" | yes | none | — |
| F-04 | Pressures agree within uncertainty | yes | none | — |
| F-05 | The abstract does not claim three regimes; §3.4 says "may also indicate" | no | severity Critical → Major, headline flag removed | Abstract (p.1) and §3.4 (p.10): superconductivity and its Tc trend survive as one; §4's firm statement remains unsupported |
| G-01 | The sample is nominal SiTe2 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03, E-04, F-05 marked headline though the title and abstract do not depend on them | headline no; severity Major | registry, group_E, group_F, synthesis, claims.json | E-03, E-04, F-05 | no |
| 2 | F-01 Critical with no headline claim falling | Major | group_F, synthesis | F-01 | no |
| 3 | B-03 and E-06 rated Major though no conclusion depends on them | Minor | group_B, group_E, synthesis | B-03, E-06 | no |
| 4 | C-03 called Contradicted; the data lack the values but do not conflict with them | Partially Supported, Minor | group_C, synthesis | C-03 | yes |
| 5 | C-05 said no 6.7 GPa Tc follows from the 90% criterion; it does if the normal state is taken at the onset | Partially Supported, Cosmetic | group_C, synthesis | C-05 | yes |
| 6 | Dark-red colour used to favour a Si2Te3-type phase; SiTe2 is also reported dark red; EDS counter-argument missing; "phase diagrams list Si2Te3" too broad | rewritten | group_A, synthesis | A-01 | no |
| 7 | Te Hc2 comparison omitted the paper's own 0.9 T | added | synthesis | C-11 | no |
| 8 | Incomplete entries C-005, C-006; C-003 spelling; C-010 quotation | patched | citations.json, synthesis | — | no |
| 9 | Possible alternative cell fillings not addressed | added | group_E, synthesis | E-03, E-04 | no |

Final sweep: no source is marked removed, and the patched entries are used as now written. Phases 1 and 5 still name the claims above without verdicts or severities that conflict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 ([21], B-06; the optical gaps in B-02 and I-5 are given as the paper's quotation of it), C-013 ([19], no finding), C-016 ([46], no finding).
