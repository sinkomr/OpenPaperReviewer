# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes (arXiv and api.crossref.org; publisher sites not tried again)

## 1. Sources

Collection: every outside source cited in phases 1 to 6 was found by searching the files for citation ids, DOIs, arXiv identifiers and URLs. C-001 to C-007 were already listed in the synthesis. One more source is named in `01_checklist_and_references.md` ("Relevant work not cited"): the 1974 Skocpol–Beasley–Tinkham hotspot treatment. Phase 1 named it from recollection and did not cite it, because the DOI it tried did not resolve. It is entered as C-008 with status removed. It supports no statement anywhere in the review. The paper's own references that Phase 1 only checked as records (all 37, via `verify_citations.py`) get no entries. The review's remarks about them (numbering of [15]/[27], missing years of [2] and [7], the 2009/2010 date of [16]) can be checked against the paper's own reference list (pp. 11–13), so they do not depend on an outside source.

`verify_citations.py` on `citations.json`: 7 of 7 identifiers match (C-001 to C-007). C-008 has no identifier.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Gurevich & Mints, Rev. Mod. Phys. 59, 941 (1987) (paper's [32]) | metadata | could not open | — | stays unverified. No verdict rests on it; the mechanism it is cited for rests on C-003 and C-002, both read in full |
| C-007 | Ando et al., Nature 584, 373 (2020) (paper's [13]) | metadata | could not open (Crossref has no abstract; no arXiv copy found by title search) | — | stays unverified. It is used only for C-01, which also rests on C-001 |
| C-008 | Skocpol, Beasley & Tinkham, J. Appl. Phys. (1974) | none | could not open (no record found) | — | removed. It was never used as a basis |

Valid: C-001, C-002, C-003, C-005, C-006 (5 sources).
- C-001, C-002 and C-003 carry the Critical and Major findings, so all three were re-opened from the local copies of their arXiv full texts. Each recorded quotation is verbatim; the pdftotext "6=" is ≠.
- C-001 also defines η in its Eq. 7 from jc+ and |jc−|, and treats Ir± as a separate effect (Fig. 1 caption).
- The C-002 quotation is on PDF page 4 (the page labelled "Page 3 of 27"). The review cites it as p. 4, which is correct for the PDF.
- C-005 was reached only as a record in Phase 4. Its Crossref abstract was read in this phase and confirms the statement it is used for: the source concerns MoO₂ nanosheets as SERS substrates. Access was raised to abstract.
- C-006: the abstract was re-read and supports its use.

## 2. Numbers

All the recomputations below rest on readings re-taken in this phase from 300 dpi renders of pp. 4 and 7: Fig. 1b, Fig. 1c (axis ticks located by pixel), Fig. 4b, Fig. 4c and Fig. 4d.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, C-04, I-1: Mo CCR switching currents | +12.1 / −12.2 mA | ≈ +11.9 / −11.9 mA | Fig. 1b crop: 0 → ±20 mA spans ≈ 210 px (10.5 px/mA); the forward trace leaves V = 0 at ≈ +125 px, the backward trace at ≈ −125 px | yes, within the 1 mA step |
| B-02, I-1: diode efficiency from Ic± | 0.00 ± 0.06 | −0.004 ± 0.058 | (12.1 − 12.2)/24.3; √2 × 1 mA / 24.3 mA | yes |
| C-04, C-05: Eq. 1, Mo CCR | 0.71 | 0.714 | (12 − 2)/(12 + 2) | yes |
| C-07, C-09: Eq. 1, NbN CCR | 0.85 (paper 0.84) | 0.846 | (12 − 1)/(12 + 1); Fig. 4c shows switching at ≈ ±12 mA and retrapping at ≈ ±1 mA, symmetric about zero | yes |
| B-04, I-1: Fig. 1c switching currents | ≈ ±17 mA (0 T), ≈ ±12.5 mA (0.5 T), equal in magnitude | +17.4 / −17.3 mA (0 T); ≈ +12.6 / −12.5 mA (0.5 T) | tick marks at x = 157, 320, 483 px for −0.02, 0, 0.02 A (8.15 px/mA); black edges at 462 and 179 px | yes |
| C-03, D-07, I-2: equivalent temperature of the 14 T run | ≈ 5.1–5.6 K | 5.12–5.64 K (central 5.3 K) | dIsw/dT = (12 − 17.4)/0.5 K ≈ −10.8 mA/K (review: −10 ± 3); T = 4.5 K + (12 − 4) mA / (7 to 13 mA/K) | yes |
| C-02, I-2: Mo 14 T switching current and resistive branch | ≈ 3.5–5 mA; ≈ 2.8 Ω | plateau ≈ −3.8 to +3.1 mA (red) and ≈ −3 to +3.8 mA (blue), on the branch by ≈ ±4.6 mA; slope (0.055 − 0.013) V / 15 mA = 2.8 Ω | Fig. 4b crop, 11.2 px/mA | yes |
| D (estimates), I-2: dissipation at retrapping | ≈ 29 µW CCR, ≈ 34 µW 14 T | 28.8 µW; 34.3 µW; ranges 7.2–64.8 and 17.5–56.7 µW | (2 mA)² × 7.2 Ω; (3.5 mA)² × 2.8 Ω; ± 1 mA | yes |
| D (estimates), B-06, I-2: dissipation after switching | ≈ 1.0 mW CCR; ≈ 45–70 µW 14 T | 1.04 mW; 44.8–70 µW | (12 mA)² × 7.2 Ω; (4–5 mA)² × 2.8 Ω | yes |
| C-08, C-10, I-3: NbN maximum dissipation | ≈ 26 mW vs ≈ 0.24 mW (≈ 100×) | 26 mW; 0.24 mW; ratio 108 | 1.3 V × 20 mA; 0.06 V × 4 mA (endpoints of Fig. 4c and 4d) | yes |
| E (estimate), E-03, I-4: Si heat capacity at 4 K | ≈ 0.017 J kg⁻¹ K⁻¹; ratio ≈ 2 × 10⁻⁵ | 0.0165 J kg⁻¹ K⁻¹; 2.36 × 10⁻⁵ | (12π⁴/5) × 8.314 = 1943.7 J mol⁻¹ K⁻¹ × (4/645)³ = 4.64 × 10⁻⁴; ÷ 0.0281 kg mol⁻¹; ÷ 700 J kg⁻¹ K⁻¹ (paper p. 9). θ_D is still the unchecked textbook value | yes |
| Random 1: C-06 | 77.5 %, 4.4-fold | 77.5 %, 4.44 | (0.71 − 0.16)/0.71; 0.71/0.16 | yes |
| Random 2: C-05 uncertainty | CCR 0.57–0.86; 14 T 0–0.25 | 0.571–0.857; 14 T with Isw 3.5–5 and Ir 3.5 ± 1: 0 to 0.33 at the extreme corner (Isw 5, Ir 2.5) | (11 − 3)/14, (13 − 1)/14; (5 − 2.5)/7.5 | the upper 14 T bound is slightly larger at the extreme corner (0.33 vs ≈ 0.25). It does not matter: the drop from ≈ 0.7 is still far outside it |
| Random 3: C-03 alternative (iv) | 0.5 T lowers Isw by ≈ 25 % | 28 % | (17.4 − 12.5)/17.4 | yes |

No disagreement affects any verdict.

## 3. Quotations

- **Claim texts.** All 47 were checked with `build_claims.py --paper`: 41 exact, 3 matched as words only and 3 not found.
  - Words only: C-05, C-06 and C-09. pdftotext drops η. Checked by hand against the p. 8 render: verbatim.
  - Not found: D-04, D-07 and D-08. Each is broken by a line-break hyphen ("polarity-/dependent", "heat-/removal", "weak-/link"). Checked by hand against paper.txt lines 26–27, 435–436 and 571–573: verbatim.
- **Other quotations.** The quotations of the paper in the synthesis and in the Critical and Major blocks were matched against the text after normalisation.
  - All matched, except one elided quotation of the Eq. 1 definitions in C-04 (group C) and in I-1 (synthesis): "the transition from the normal state to the superconducting state … during a negative to positive current sweep".
  - In the paper, "during a negative to positive current sweep" closes the clause that defines IC+. The ellipsis attaches it to IC−, which the paper does not clearly do.
  - Both places now quote the definitions in full. The argument does not depend on the attachment: IC− is a normal-to-superconducting transition (a retrapping current, ≈ 2 mA) in either sweep, so Eq. 1 still compares a switching current with a retrapping current. Correction 1.
- **Source quotations.** C-001, C-002 and C-003 were checked against the local full texts, the C-001 quotation used in B-04 among them. C-005 and C-006 were checked against their Crossref abstracts. All verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write`, and rebuilt after the block edits. For every claim, the verdict, severity, confidence and tier in Appendix A of the synthesis agree with `claims.json`, compared by script. The synthesis counts agree too: 13 Supported, 16 Partially Supported, 9 Unsupported, 9 Contradicted, 0 Cannot Evaluate. No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | "Current-direction asymmetry" means the separation of the I+ (forward) and I− (backward) branches, which Fig. 1b plainly shows. The paper never claims an intrinsic Ic difference (p. 8). | yes, in F-05, D-05 and I-1. In a paper whose first sentence defines the SDE by "direction-dependent critical currents" (Abstract), and where B-03 says "the switching currents differ between the two current polarities", the claim means polarity. Read as sweep-branch separation, it is the hysteresis of B-01, not a narrower form of B-02. | none | — |
| B-03 (Critical) | The switching currents differ within a sweep, at +12 vs ≈ −2 mA. | yes (B-03 "Strongest reading"). That is switching against retrapping. The polarity comparison (+12.1 vs −12.2 mA, re-measured as ±11.9 mA) is reciprocal. | none | — |
| C-04 (Critical) | Eq. 1 is defined explicitly, and the paper calls it a measure of a "diode-like shift", not of an intrinsic SDE. | yes (C-04, D-05). Critical because B-02, F-05 and the reading of C-05/C-09 as diode measures rest on it. The elided quotation was repaired (Correction 1); the conclusion is unchanged. | none (quotation repaired) | — |
| F-05 (Critical) | Joule heating can produce the asymmetry as the paper defines it with Eq. 1. | yes (F-05). Hysteresis is a different statement, not a narrower form; no Ic+ ≠ \|Ic−\| exists in any loop. | none | — |
| B-04 (Major) | The field data were meant to show persistence of the hysteresis loop. | yes. The sentence and caption claim "current-direction asymmetry" and a "field-dependent nonreciprocal transport response", and Fig. 1c shows ±17.4/17.3 mA. Major rather than Critical, since it is part of I-1. | none | — |
| C-02, C-03, D-07, D-01, F-01 (Major) | Better cooling stops the film from going fully normal: a partly resistive state at ≈ 0.37 Rn in the 14 T system is what improved thermalization should give, and it explains the smaller hysteresis. | in part. The review treated the sub-Rn branch as a sign of a change in the sample. It did not answer the lower switching current, which better cooling cannot produce at R = 0. | answered with evidence: D-07 and I-2 now say that better cooling could explain the sub-Rn branch but not the ≈ 3× lower switching current (Fig. 4a vs 4b, p. 7; Fig. 1b/1c gives ≈ 5.1–5.6 K equivalent). Severity re-rated on the rubric: the headline C-03/D-01/F-01 survive only in the narrower form, so Major stands | — |
| C-07 (Major) | The caption describes the visible difference between forward and reverse branches. | yes (same as B-02). Fig. 4c is reciprocal at ≈ ±12 mA. | none | — |
| C-08, C-09, C-11, D-09 (Major) | The 12 K NbN measurement still shows no hysteresis, as expected with better cooling. | yes (C-08 Alternatives). The 2 K change and the 5× smaller current range lower Isw and the dissipation by themselves; no backward trace is shown. The NbN conclusion must be narrowed, so Major stands. | none | — |
| C-10 (Major) | "Identical electrical conditions" means the same instruments, probe arrangement and step. | in part ("Strongest reading"). The sweep range (±20 vs ±4 mA) and the directions shown are electrical conditions and do differ (Fig. 4c, 4d), so Contradicted stands. Major, because it undercuts the NbN comparison behind headline C-11. | none | — |
| D-04, D-05, F-03 (Major) | The paper itself says the effect is not an intrinsic Ic difference, and calls it "apparent" and "diode-like". | yes. The review grants the negative half. "Diode-like" and "thermalization-controlled" in the title still need a polarity window and a shown cooling effect, neither of which is present. | none | — |
| E-03 (Major) | §3.2.5 calls the model qualitative and says it does not model helium flow (p. 10). | yes (E-03). The concluding sentence (p. 11) says the simulations "reproduce" the dynamics, ignoring that stated limit, so the rubric's Minor cap does not apply. | none | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The elided quotation of the Eq. 1 definitions attached "during a negative to positive current sweep" to IC−. In the paper the phrase closes the IC+ clause. | Definitions quoted in full; the reasoning now holds for either sweep (IC− = retrapping, ≈ 2 mA) | 03_scrutiny/group_C.md (C-04); 06_synthesis.md (I-1) | C-04, and through it B-02, B-03, F-05 | no |
| 2 | D-07 and I-2 did not address the authors' strongest reply on the sub-Rn resistive branch. | Added that better cooling could explain that branch but not the lower switching current | 03_scrutiny/group_D.md (D-07); 06_synthesis.md (I-2) | D-07, C-03, D-01, F-01 | no |
| 3 | C-005 was described as record only, content not read. | Abstract read via Crossref; access set to abstract and status to confirmed; text updated | 03_scrutiny/group_A.md (A-06); 06_synthesis.md (§4, §6, Appendix B, Appendix C); citations.json | A-06 | no (confidence stays Low: whether [31] reports MoO₃ modes is still unchecked) |
| 4 | Appendix B statuses were "to be set in Phase 7", and the dropped source C-008 was not listed. | Final statuses set; C-008 added as removed; verification line added | 06_synthesis.md; citations.json | — | no |
| 5 | The run record was incomplete. | review.finished, citation_verification and verification_context set; a phase 7 model entry added (effort shown by the tool differs from the phase 0–6 entry); synthesis model row updated | run.json; 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none is in use. C-008 (removed) appears only in `01_checklist_and_references.md`, where it is already marked "not cited in this review", and in the citations tables. C-004 and C-007 (unverified) are the basis of no verdict (C-01 rests on C-001 and the paper; D-01 on C-002, C-003 and the paper).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 (Gurevich & Mints, the paper's [32]): the remark that the paper's electrothermal citation was confirmed only as a record (D-01 Literature; synthesis §6). No verdict depends on it.
- C-007 (Ando et al., the paper's [13]): the remark that the paper's citation for the SDE definition was confirmed only as a record (C-01). C-01's Supported verdict rests on C-001.
