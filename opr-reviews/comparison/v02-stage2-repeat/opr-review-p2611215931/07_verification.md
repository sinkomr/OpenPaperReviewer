# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the skill folder, but not the reasoning behind the review)
Web access: yes

## 1. Sources

No source was found to be misattributed, unsupported, nonexistent or impossible to open. Records were checked with `scripts/verify_citations.py` on `citations.json` (13 of 13 match on first author, year and title) and against the arXiv API (versions, journal references). Each quotation in `citations.json` and each statement the review attaches to a source was compared with the source text (the arXiv PDF text for C-001 to C-008 and the searched passages for C-009 to C-013, plus the arXiv abstract for all).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-013 (13 sources). Notes that change nothing: C-007 has an erratum on its record (doi:10.1126/sciadv.adk3281, "Erratum for the Research Article"), whose content was not opened; C-003's arXiv record now lists Phys. Rev. B 114, 305305 (2026), the same work as the preprint cited; C-009 to C-013 were read at abstract level plus searched passages, so they stay `abstract` in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 flux period | 4.5 um^2 | 4.50 um^2 | 2.068e-15 Wb / 4.6e-4 T | yes |
| B-10, Topic 1, M-1: tilt | 1.4 mT, 3.0 flux quanta, about 6 pi, 2.3-2.9 times the excursion | 1.396 mT, 3.03 flux quanta, 6.07 pi, 2.3-2.9 | sin 1 degree x 80 mT; / 0.46 mT; x 2 pi; / (2.1 to 2.6 pi) | yes |
| B-10: 0.1 degree | 0.6 pi | 0.61 pi | 0.1396 mT / 0.46 mT x 2 pi | yes |
| 00 Q-1: tilt equal to the whole excursion | 0.3 degree | 0.4 degree | 2.4 pi = 1.2 flux quanta = 0.55 mT; 0.55 / 80 = 6.9e-3 rad | no, corrected to 0.4 degree |
| B-05: hysteretic offset for the branch gap | about 10 mT at 1 degree | 10.5 mT at 1 degree; 211 mT at 0.05 degree | 0.8 pi = 0.4 flux quantum = 0.184 mT; / sin(angle) | yes (the 0.05 degree case is new, from item 6.2) |
| New: residual tilt allowed by the Fig. 2(c) plateaus | about 0.05 degree, about 0.35 pi | slope 0.0048 pi/mT (-65 to -40 mT) and 0.0037 pi/mT (40 to 70 mT, red); mean 0.0043 | angle = slope x 0.46 mT / 2 = 9.9e-4 rad = 0.057 degree; x 80 mT = 0.34 pi | new statement, consistent |
| Fig. 2(c) delta-phi_0 | about 2.4 pi (red), 2.6 pi (blue) | 2.45 pi, 2.65 pi | 1.26 + 1.19; 1.14 + 1.51 (pixel read at 400 dpi) | yes |
| Fig. 2(c) zero-field branch gap | about 0.8 pi | 0.77 pi | 0.39 + 0.385 | yes |
| Fig. 3: values quoted | 0.52 pi at -7.5 V ... 2.1 pi at 10 V; 2.34 to 2.1 pi in 3(b) | 0.53, 0.71, 1.14, 1.59, 1.84, 2.04, 2.10, 2.15 pi; 2.34 to 2.13 pi | read from the 130 dpi page | yes (within 0.05 pi) |
| C-03: plunger-gate rise | about 0.2 pi, about 10 percent | 0.21 pi, 9.9 percent | 2.34 - 2.13; / 2.13 | yes |
| B-07, B-08, F-02, synthesis: Fig. 5(b) | up to 0.43 pi; 0.28 pi at 10 mT; 0.37 pi at 20 mT; error +-0.04 pi | plateau 0.38-0.42 pi; 0.20 pi at 10 mT; 0.31 pi at 20 mT; error +-0.03 pi; first point at 1 mT | scale 0 at y = 780, pi/2 at y = 70 on a 400 dpi render | no, corrected to about 0.4 pi and the new values |
| D-01: eta | -23 percent from 5 and 8 nA; about -21 percent from histograms | -23.1 percent; about -20.5 to -21.9 percent | (5 - 8)/13; (5.0 - 7.8)/12.8; histogram bars read as 5.2 and 7.9 nA | yes |
| A-03: MAR | n = 2: 110 uV; n = 5: 44 uV | 110 uV; 44 uV | 2 Delta/(e n) with Delta = 110 ueV | yes |
| A-03: gap against the paper's own Al value (new) | 0.48 | 0.478 | 110 / 230 ueV (SM Table I) | yes |
| E-04, M-2: simulated alpha changes | +20 percent per gate | +19.7 percent, +21.2 percent | 8.5/7.1; 10.3/8.5 | yes |
| E-04: toy-model exponent and the factor 2 | alpha^3-4; factor about 2 | exponent 3.5; 1.2^3.5 = 1.9 | ln(0.1/3.7e-4)/ln 5 | yes |
| E-04, M-2: measured gate changes | about +300 and +10 percent | +304 and +10 percent | 2.15/0.53 - 1; 0.21/2.13 | yes |
| E-05, M-2, Topic 6: toy-model phi_0 at the Fig. 4 alpha | 0.002-0.005 pi (E-05); 0.003-0.01 pi (M-2, Topic 6); 1e-3 to 1e-2 pi (00) | 0.001 pi at 7.1, 0.0016 pi at 8.5, 0.0035 pi at 10.3 meV nm (W = 100 nm) | log-axis read, 204 px per decade, 3.7e-4 at alpha = 5 | no, the four statements disagreed; all set to about 0.001-0.004 pi |
| E-05: gap to the measured size | two to three orders of magnitude | 0.5 pi / 0.0035 pi = 140; 2.1 pi / 0.001 pi = 2100 | | yes |
| C-06, F-02, M-3: device 2 back-gate effect | "an order of magnitude", "a tenth" of device 1; about 0.2 pi | 0.23 pi against 1.62 pi, a seventh | 1.13 - 0.90; 2.15 - 0.53 (Fig. S2b, Fig. 3a) | no, corrected to about a seventh |
| C-06: Fig. S2(c) values | 0.8 pi to 1.0 pi | 0.74 pi to 0.98 pi | read from the 300 dpi crop | no, corrected |
| C-01 | total current changes by about a factor 7 | 40/6 = 6.7 | Fig. 3 inset scales | yes |
| B-02 | about three periods across +-0.7 mT | 1.4/0.46 = 3.0 | | yes |
| B-03: number of points and step | 35 points per direction at 2.5 mT; steps at most 0.3 pi | 28 points at 5 mT; largest step about 0.45 pi (blue, -15 to -10 mT) | counted and read at 400 dpi | no, corrected; still far below pi, so continuity stands |

## 3. Quotations

All 38 claim texts were compared with the paper's text mechanically (`build_claims.py --paper`): 34 match exactly. The other four (B-03, C-01, C-07, D-02) failed only because of column breaks, a hyphenation or an equation in the extraction; each was checked by hand on rendered pages 2, 3 and 10 and is verbatim (C-01 and B-01 use an ellipsis for an inline formula). Quotations from the paper inside the scrutiny blocks and in 05, 06 were matched against a whitespace-normalised text: "approximately 1 degree out-of-plane misalignment", "optimized to minimize the impact on the EuS layer", "not only on carrier density", "stronger interfacial electric fields enhance alpha, despite the increased proximity to the Al shell", "not intended to match experiment quantitatively", "expected to redistribute electronic states toward the upper-left Al-covered region", "opposite to the measured trend", "following the procedure described in Ref. [44]" all found and correctly located. Quotations from sources were matched against the source texts (item 1). No claim text or quotation was mislocated.

## 4. Consistency

`claims.json` was built from the registry and the blocks. Verdict, severity, confidence and tier of every claim in Appendix A of the synthesis agree with `claims.json` (38 rows compared by program). The assessment table of section 9 agrees with the verdicts of its 12 headline claims. Before the changes below, no claim differed. After them: E-04 was changed in its block, in `claims.json`, in Appendix A and in the section 9 table together, and the Group E count line was updated (7 Supported, 3 Partially Supported).

## 5. Defence pass

Re-rating used the rubric's tests on the finding as written, and the rule that a limitation the paper states is at most Minor unless its conclusions go on to ignore it. For every claim that was lowered or kept, the passage that answers the objection (or the absence of one) is named.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-06 (Partially Supported, Major) | The back-gate dependence at fixed field, magnet and geometry (Fig. 3a) cannot come from the magnet or a flux; the cross-talk is corrected (SM p. 9) and the Fig. 2(c) plateaus are flat, so little tilt can remain; the hysteresis is tied to the EuS (Fig. 1b,c) and repeats in device 2 (Fig. S2a); the isolated-junction diode (Fig. 6) shows symmetry breaking in the junction itself | Partly. The gate dependence, EuS link and device 2 were used; the plateau argument was not, and the review claimed "a residual 0.4 degree gives 2.4 pi", which the plateaus exclude | Answered with evidence: Fig. 2(c) read gives a plateau drift of 0.004 pi/mT, so at most about 0.05 degree and 0.35 pi remain (B-05, B-06, B-10, M-1, Topic 1 rewritten). Severity kept at Major: no passage of the paper excludes the reference junction (also gated, p. 1), the single-polarity fit with a nonreciprocal junction (Fig. 6), loop inductance or stray flux, and a headline attribution that lacks a control has to be narrowed to a hysteretic, EuS-linked, gate-tunable shift of the interference pattern |
| C-05 (Partially Supported, Major) | p. 3 says the contrasting gate responses "suggest" a dependence on the spatial distribution of states, a hedge; Fig. 7(c) and Fig. 4 support it; device 2's different plunger response is explained by shell orientation (SM p. 10) | Yes (block C-05, C-07) | None. Kept Major: the abstract and the conclusion say "revealing" without the hedge, so the conclusions go on past the hedge on p. 3, and the claim needs narrowing |
| E-04 (Partially Supported, Major) | p. 4: "the calculated gate-voltage scales are not intended to match experiment quantitatively"; SM p. 12: "intended to capture qualitative trends rather than reproduce the experimental gate-voltage scales quantitatively"; the Fig. 4 caption confines the calculation to "the main device" | No: the review quoted the first sentence in passing and argued from magnitudes (20 percent per gate over windows a tenth of the measured ones), which depends on an unknown voltage mapping the paper says is not meant to match | Verdict lowered to Supported (severity none). The objection that the review actually has, that sign agreement of two monotone trends cannot isolate alpha, belongs to E-05 and is kept there. Answering passages: p. 4 sentence above; SM p. 12 sentence above; Fig. 4 caption. Logged in item 6, change 5 |
| E-05 (Partially Supported, Major) | "suggesting" is a hedge; the paper states the h_ex trend is opposite (SM p. 12) and that the transverse exchange component "could arise" from noncollinearity (End Matter C); alpha changes with both gates in the right direction | Yes, except that the model's Zeeman energy (0.1 meV) is comparable with the simulated h_ex (0.08-0.1 meV), so the magnitude gap is not an artefact of a small exchange field; added to the block | None to the rating. Kept Major: the paper states the h_ex mismatch and the unmeasured component, then concludes "central role" and "establish", which ignores them; no passage of the paper mentions the 1e-3 pi against 0.5-2.1 pi magnitude gap (Fig. 7 caption and End Matter C give phi_0 only at alpha = 25 meV nm) |
| F-01 (Partially Supported, Major) | Fig. 2(c) shows a continuous evolution, which [41] did not; the attribution is supported by the gate dependence and the diode | Yes (F-01, B-03, B-04, B-06) | None. Kept Major, as B-06, from which it is blocked |
| F-02 (Partially Supported, Major) | Programmability (Fig. 5) and gate tuning (Fig. 3) are both shown, and device 2 shows the same type of hysteresis and gate dependence (Fig. S2) | Yes (F-02, B-08, C-06, C-07) | None. Kept Major: "establish a platform" rests on one full device and a second with two points per gate, a seventh of the back-gate effect and an opposite plunger trend, without retention (p. 4 conclusion) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 5(b) readings too high (0.43 pi plateau; 0.28 pi and 0.37 pi at 10 and 20 mT; first point labelled 0 mT) | Plateau about 0.4 pi; 0.20 and 0.31 pi at 10 and 20 mT; first point at 1 mT; error bars +-0.03 pi; "monotone" qualified | 00, 02, 03/group_B, 03/group_F, 05, 06 | B-07, B-08, F-02 | no |
| 2 | Toy-model phi_0 at the Fig. 4 alpha stated four ways (1e-3 to 1e-2; 0.002-0.005; 0.003-0.01 pi) | One reading, about 0.001-0.004 pi (W = 100 nm, log axis) | 00, 03/group_E, 05, 06 | E-05, E-07 | no |
| 3 | Cross-talk alternative overstated: "a residual 0.4 degree gives 2.4 pi" ignores that a linear ramp cannot make the plateaus of Fig. 2(c); the same overstated tilt was used for magnet hysteresis in B-05 | Plateau slope 0.004 pi/mT bounds the residual to about 0.05 degree, about 0.35 pi; B-05, B-06, B-10, M-1, Topic 1 and the summary rewritten; the 1 degree arithmetic kept for the uncorrected size | 03/group_B, 05, 06 | B-05, B-06, B-10, F-01 | no |
| 4 | Q-1 said 2.4 pi corresponds to 0.3 degree | 0.4 degree | 00 | none | no |
| 5 | E-04 rated Partially Supported/Major on a magnitude argument that depends on a voltage mapping the paper says is not meant to match, while the claim, read with p. 4 and SM p. 12, is directional | Block rewritten; verdict Supported, severity none, confidence Medium; M-2, the summary, section 2 bullet, section 4 bullet, section 9 row and Appendix A updated; E-05 keeps the substantive objections | 03/group_E, 06, 05 | E-04 (and its mentions in E-05, M-2) | yes: Partially Supported/Major to Supported/none (headline rule: a headline claim that stands in the form written carries no severity) |
| 6 | Device 2 back-gate effect called an order of magnitude and a tenth of device 1; Fig. S2(c) values 0.8 to 1.0 pi | About a seventh (0.23 pi against 1.6 pi); 0.74 to 0.98 pi | 00, 03/group_C, 03/group_F, 06 | C-06, F-02 | no |
| 7 | B-03: 35 points at 2.5 mT, steps at most 0.3 pi; B-09: zero crossings near -5 mT, plateau excursion about 1 pi | 28 points at 5 mT, steps at most about 0.45 pi; near -8 mT, about 1.1 pi | 03/group_B | B-03, B-09 | no |
| 8 | A-03 relied on an unchecked recalled value for the bulk Al gap | SM Table I (p. 12) gives 0.23 meV for the Al shell; 110/230 = 0.48; no bulk value is cited by the paper | 03/group_A, 06 | A-03 | no |
| 9 | E-05 lacked the note that the toy model's Zeeman energy is comparable with the simulated h_ex | Added | 03/group_E | E-05 | no |
| 10 | Phase 7 not yet done in the synthesis header, Appendix B and Appendix C; ref. 44 record | Citation-verification line, statuses, limits and the ref. 44 note updated | 06, 04/ref_44 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there are none), and no remaining "0.43 pi", "0.3 degree" or the retired toy-model ranges except in the notes in `00_extraction.md` that record the correction.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not opened: the content of the erratum on C-007's record (it concerns an article cited only for a general orbital mechanism in E-10) and the supplementary field simulation of C-008; C-009 to C-013 were read at abstract level plus searched passages.

Verdicts after this pass: 26 Supported, 11 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severities: 5 Major (B-06, C-05, E-05, F-01, F-02), 7 Minor, 0 Critical. One verdict changed (E-04).
