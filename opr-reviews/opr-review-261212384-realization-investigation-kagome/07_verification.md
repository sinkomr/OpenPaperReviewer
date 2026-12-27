# Verification log

Done in a fresh context: no. This session had no sub-agent tool, so all phases, including this one, were run by a single agent in one context (continued once after the context was summarized). The checks below were done against the files and the downloaded sources, not from memory, but the checker is the same agent that wrote the review.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Wills et al., PRB 66, 144407 (2002) [ref 20] | metadata | could not open (not attempted beyond record) | — | kept as unverified; A-01 rests mainly on C-003 |
| C-015 | Chern & Tchernyshyov, Phil. Trans. A 370, 5718 (2012) [ref 23] | metadata | could not open (not attempted beyond record) | — | kept as unverified; A-03 rests on C-003's statement of the theory |
| C-016 | Zhang et al., Nature 500, 553 (2013) [ref 31] | metadata | could not open | — | kept as unverified; A-04 rests on C-009 |
| C-017 | Nisoli et al., RMP 85, 1473 (2013) [ref 32] | metadata | could not open | — | kept as unverified; A-04 rests on C-009 |
| C-018 | Li et al., PRB 112, 224426 (2025) [ref 49] | metadata | could not open | — | kept as unverified; checklist context only |
| C-019 | Han et al., PRB 113, 144105 (2026) [ref 101] | metadata | could not open (closed access) | — | kept as unverified; checklist context only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (13 sources). C-001, C-002, C-003, C-006, C-008, C-009, C-010 and C-012 were checked in full text: every quotation in citations.json was found verbatim (after normalising whitespace and typography) in the downloaded text. C-004, C-005, C-007, C-011 and C-013 were checked against their abstracts. The record for C-005 differs from the paper's reference [43] (garbled author names and article number); the review cites the correct record and reports the mismatch as a point about the paper.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, Topic 3, synthesis | MC/experiment T2 ratio 1.53 | 1.534 | 17.8 / 11.6 | yes |
| A-02 / B-07 context | kagome-ice entropy 0.231 per spin | 0.2310 | (1/3) ln 2 | yes |
| B-04 | R ln 17 = 23.55 J mol⁻¹ K⁻¹ | 23.56 | 8.314 × ln 17 = 8.314 × 2.833 | yes |
| B-07 | 10.38 J mol⁻¹ K⁻¹ = 1.249R | 1.2485 | 10.38 / 8.314 | yes (1.248 to 1.249 by rounding) |
| F-02 | ordered moment 7.65 μB | 7.65 | (9/2) × 1.7 | yes |
| D-06 | 0.342(5) is 1.3σ from 3D XY | 1.3 | (0.3485 − 0.342) / 0.005 | yes |
| D-06 | 0.321(3) is 9σ from 3D XY | 9.2 | (0.3485 − 0.321) / 0.003 | yes |
| Topic 2, synthesis 3.2 | windows differ by 0.021, 7× the smaller uncertainty | 7.0 | (0.342 − 0.321) / 0.003 | yes after correction 2 |
| D-04 | 125-fold change in volume, peak growth about 1.5 | 125; 1.5 | (30/6)³; 0.6 / 0.40 | yes |

## 3. Quotations

All 61 claim texts in claims.json were compared programmatically with the paper's extracted text (normalised for case, punctuation and typography): 60 match directly; E-02 matches except that the PDF text layer renders the superscript of χ(1)bbb on a separate line, which is a typographic artefact, not a wording difference. Locations were spot-checked against the PDF for the headline claims and for every non-Supported claim in groups D, F and G. Quotations of sources in the scrutiny files were checked for C-001, C-002 and C-003 (the sources most quoted).

## 4. Consistency

Appendix A of the synthesis and claims.json were generated from the verdict lines of the scrutiny blocks after the last edit, and re-checked: no claim differs in verdict, severity or confidence between the three. The synthesis Section 9 table matches the headline claims' verdicts (Supported → established; Partially Supported → established in part; Unsupported → not established).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-08 (Critical) | The residual hump follows the standard ρ_yx = R0B + RsM + ρ_T separation used in [43]; a topological Hall effect can also come from momentum-space Berry curvature of field-induced Weyl points, not only from scalar spin chirality. | Partly: the review notes that no mechanism is given and that [43]'s full text was not read. The reply does not remove the problem that Sec. 3.3 of the same paper shows the AHE is not a single function of M on the plateaus, so the residual is expected from the subtraction itself. | none; a "would settle it" names the refit with plateau-dependent coefficients |
| D-06 (Major) | [39] explains the window dependence by the dangerously irrelevant Z6 anisotropy, which makes the narrow window near T2 the correct one. | Yes, in D-06 and Topic 2: the explanation is plausible but was offered after the fact; the earlier reading as 3D Ising from the same data and the window spread mean β alone does not discriminate. | none |
| D-05 (Major) | The collapse in [39] used 3D XY exponents and worked. | Yes, in D-05: a collapse with imposed exponents is a consistency check, and the source itself calls it "reasonable ... close to T2". | none |
| D-07 / D-09 (Major) | The √3×√3 order parameter has a Z6 clock symmetry, and in 3D the Z6 model is in the 3D XY class; this is a symmetry argument independent of β. | Yes: the review accepts the symmetry argument as a reasonable basis (Partially Supported, not Unsupported) and objects only to "direct" and "quantitatively confirming". | none |
| G-02 (Major) | [38] proposes a small out-of-plane order that would make the 2/3 plateau doubly degenerate, consistent with the observed hysteresis. | Yes, in G-02: the source itself states that this awaits evidence. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-08 is a headline claim (it appears in the abstract) judged Unsupported, but its severity was set to Major on the reasoning that the paper's wider thesis survives. The rubric defines Critical as "A headline claim of the paper does not stand if this claim fails"; F-08 is itself such a headline claim, and its narrower form (an unexplained residual) is a separate claim, F-07. The validator flagged the mismatch; the change was made because the rubric's definition, applied to the claim on its merits, gives Critical. | Severity Major → Critical | 03_scrutiny/group_F.md, claims.json, 06_synthesis.md | F-08 | severity only |
| 2 | Topic 2 and synthesis 3.2 said the two β windows differ by "about 9" standard errors; (0.342 − 0.321)/0.003 = 7. The 9σ figure is the distance of 0.321(3) from 3D XY. | Wording corrected | 05_methods.md, 06_synthesis.md | D-06 | no |
| 3 | The C-004 quotation in 04_references/ref_41.md was a paraphrase of the abstract. | Replaced with a verbatim sentence from the abstract | 04_references/ref_41.md | F-09, F-10 | no |
| 4 | F-05 and F-11 were marked "Blocked by: F-04", but they fail on their own merits (non like-for-like comparison), not because F-04 could not be evaluated. | "Blocked by" lines removed | 03_scrutiny/group_F.md | F-05, F-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([20]; background to A-01), C-015 ([23]; background to A-03, which rests on C-003), C-016 and C-017 ([31], [32]; background to A-04, which rests on C-009), C-018 ([49]) and C-019 ([101]), which support no verdict. No Contradicted verdict and no Critical severity rests on an unverified source: E-02 and G-08 rest on the paper and C-003 / C-002; F-08 rests on the paper and C-001.

This run was not resumed from an earlier run's files; the session was continued once after its context was summarized, with all phase files kept on disk.
