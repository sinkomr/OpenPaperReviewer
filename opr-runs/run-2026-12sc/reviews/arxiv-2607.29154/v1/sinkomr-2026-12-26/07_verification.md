# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Champain et al., arXiv:2509.15823 | full_text | error | other | title updated to the arXiv record; paper cites an earlier title; statement unaffected |
| C-009 | Wu et al. 1999 | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-010, C-011 (9 sources). The record lookup matched 9 entries. C-009 flagged first_author: name form only (Yunhong Wu / Y. Wu). C-011 is a DataCite DOI, confirmed from the Zenodo record. C-001 Fig. 3 (page 4) was re-read from a rendered image; the values hold.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1 | steps at 5.72–8.55e9 and 1.16–1.22e11 cm⁻² | same | deposited ρ_eff table | yes |
| D-02, D-05 | depletion charge 6.5e9, 1.2e11 cm⁻² | same | (2εφN/q)^0.5, φ = 1.1 V | yes |
| E-04, I-2 | BOX participation 0.145 | 0.145; independent 0.15 | 1/(23000 × 3e-4); 2D finite-difference electrostatics, CPW 10/2 µm, 75 nm Si, 200 nm BOX | yes |
| E-04 | metal-interface loss about 10 % of trap-rich | 9–11 % | (1/2.5e5)/(1/2.25e4 to 1/2.66e4) | yes |
| E-06 | bulk Qi about 6e3 | 5.4e3–7.9e3 | log-log interpolation at 1.3e15 cm⁻³ (from 10 Ω·cm, hole mobility 450) | yes, range now given |
| E-06 | expected Qi in SOI, "less than a factor of a few" higher | 0.8–1.8e4 | bulk × 0.92/0.73 (no depletion) to × 0.92/0.42 (1.1 µm depleted); standard stack 88/145 nm | refined |
| D-03 | ρ average 3e20; conductivity average 0.30, 0.032 | >1e20 (4.6e21); 0.33, 0.036 | 0–1 µm, HR_T=20K_b.txt, log interpolation | wording changed |
| D-06 | ρ > 100 beyond 0.17 µm, > 1e7 by 0.4 µm | 0.13 and 0.33 µm | same file | yes (bounds hold) |
| B-07 | reduced χ² 1.56; β = 1: 1.74; HR 139 | same | reviewer's scripts rerun | yes |
| C-03 | 31200/25000, 45100/33900, 54900/35300; Qc device +70 % vs +11 % | same | scripts rerun; notebook function omits Qi,other (read) | yes |
| C-09 | 0 to +381 to −313 kHz | same | scripts rerun | yes |
| E-09 | HR SOI 950–2155; 1200 at <n> ≈ 1 | same | deposited CSV | yes |
| A-05 | Eq. 2 is twice the usual | same | n = 2Q²P/(ħω²Qc) | yes |
| C-02 | 37 times | 36.8 | 8.49e5/2.31e4 | yes |

## 3. Quotations

All 46 claim texts were matched against paper.txt: 42 exact, 2 as words only (C-01, E-09), 2 not found (A-03, D-02). The four were checked by hand against the text and page: all verbatim and correctly located (differences are line breaks, superscripts and the fraction in A-03). The boron, ρ_eff and Sec. V.C quotations were also read on the page images.

## 4. Consistency

No difference between blocks, synthesis and claims.json before corrections that the build script reported. claims.json was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | The simulated number matches thermal SiO2 with no free parameter, and HR bulk excludes the metal interfaces | in part | answered with evidence (participation estimate supports the number; other hosts remain); confidence High to Medium | — |
| E-05 | The discussion calls it tentative and possibly doping-related | yes: the introduction and conclusion state it outright | none | — |
| D-05 | The conclusion is labelled tentative and is supported by different power and temperature behaviour; similar charge densities below 1.2e11 would leave no PSC | partly | answered with evidence; "measurement does not determine densities" reworded, since a sharp step fixes them within the model; confidence High to Medium | — |
| E-06 | Participation in an SOI handle is below bulk and acceptors near the BOX are depleted; temperature dependence also excludes TLS | no | estimate added; verdict kept; severity Major to Minor | Sec. V.C, p18, "the Qi decay with temperature we observe does not match a TLS-like mechanism": the dismissal of a TLS-dominated mechanism survives without the magnitude statement, and boron loss is a doped-Si loss, so E-05 as worded is not weakened |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Boron estimate ignored SOI participation; synthesis called it "comparable" and counted it against the doped-Si conclusion | range 0.8–1.8e4 given; severity Minor; I-1 rewritten; removed from issue heading | group_E, ref_51, synthesis | E-05, E-06 | no (severity) |
| 2 | "The measurement does not determine the densities" overstated | reworded: match requires each wafer at its threshold and leaves other branch unexamined; second supporting argument addressed | group_D, synthesis, methods | D-05 | no (confidence) |
| 3 | E-04 participation unchecked | independent estimate added | group_E, synthesis | E-04 | no (confidence) |
| 4 | D-03 average quoted to a precision that depends on interpolation | "above 1e20 Ω·cm" | group_D | D-03 | no |
| 5 | E-02 called PSC removal "established" on one abstract about another material | narrowed to what the abstract reports | group_E | E-02 | no |
| 6 | C-006 title | updated; status corrected | citations, ref_50, synthesis | C-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than C-006 under its corrected record.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. [22]); only the statement that it could not be judged. The full text of [39] and [23] was not opened; the review states only what their abstracts say.
