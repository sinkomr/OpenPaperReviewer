# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the method, but not the reasoning that produced Phases 1–6)
Web access: yes

## 1. Sources

Collection: a search of every phase file for citation ids, author–year citations, DOIs and arXiv links found eleven outside sources that the review relies on, all in the citations table (C-001–C-011). The paper's own references that were only record-checked in Phase 1 (01_checklist_and_references.md) are not sources the review relies on. [18] and [19], which the B-03 and G-01 blocks had described as reporting polarity control without opening them, are now attributed to the paper's own citations (see correction 5), so the review no longer relies on them. `verify_citations.py` on `citations.json`: 11 matches. The four "title not found" notes (C-003, C-007, C-009, C-011) come from MathML in the Crossref titles; compared by hand, the titles agree.

Opened again in this phase, because a Critical or Major finding or a Contradicted verdict rests on them: C-002, C-003, C-004, C-005, C-006, C-011 (local copies of the arXiv full texts or abstracts; every recorded quotation was found verbatim). C-010 was reread at Crossref and its quotation found. C-001, C-007 and C-008: the recorded quotations were found in the sources (C-001 and C-007 in the local copies; C-008 as recorded in Phase 4) and support the statements they are attached to. C-009 had only a record; its arXiv abstract was found (arXiv:2210.07668) and read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Wang et al., Nat. Nanotechnol. 14, 819 (2019) | full_text | error | unsupported | patch in place: F-06 said single-layer torques arise "whenever" the two surfaces differ. The source says symmetry makes the total vanish for symmetric surfaces and that it "is likely broken" with different interfaces, and its own Py controls with asymmetric interfaces gave a total SOT of at most 4% of one surface's torque. F-06 now says a net torque is allowed, not established, and the checklist and ref_wang2019.md are worded to match. The alternative stays open, so no verdict changes. |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009 (after Phase 7 access), C-010, C-011 (10 sources).

## 2. Numbers

Strain-profile values were recomputed from Eqs. (3)–(5) of the paper, with c read off Fig. 1(f) (image looked at again: 6.06, 6.16, 6.21, 6.18–6.19, 6.13 Å, as the review read them). Script: /root/opr-work/S0179-opus55-high/verify/strain.py.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group F table; I-1: c0, c∞ at ts = 1.61, tr = 41.4 nm | 0.66 Å, 5.72 Å, residuals ≤ 0.015 Å | 0.656 Å, 5.722 Å, max residual 0.0151 Å | linear least squares of Eq. (4) in (c0, c∞) | yes |
| F-02, F-04: distortion maximum | z* ≈ 5.3 nm | 5.29 nm | z* = ts ln((tr+ts)/ts) = 1.61 × ln(43.01/1.61) | yes |
| F-03, I-1: ∂c/∂z at z = t, 3/6/10/20/40 nm | +0.046, −0.005, −0.012, −0.010, −0.006 Å/nm | +0.0464, −0.0049, −0.0118, −0.0098, −0.0060 | Eq. (5) | yes |
| F-04, I-1: c(t) − c(0) | +0.52, +0.55, +0.51, +0.41, +0.25 Å | +0.516, +0.554, +0.514, +0.405, +0.250 | c0(1 − e^(−t/ts)) e^(−t/tr) | yes |
| F-04, I-1: mean of top half minus bottom half | +0.24, +0.20, +0.12, −0.02, −0.15 Å | +0.238, +0.204, +0.117, −0.024, −0.149 | midpoint integration of Eq. (3) over each half | yes |
| F-04, I-1: top half heavier at 3, 6, 10 nm for every acceptable fit | every pair | 833 of 833 pairs on a grid ts 0.05–20 nm, tr 1–600 nm, RSS ≤ best + 5 × (0.005 Å)² | as stated | yes |
| F-02: acceptable ranges | ts ≈ 0.5–2.6 nm, tr ≈ 30–150 nm | the same with c∞ ≥ 5 Å (ts 0.6–2.55, tr 30–148); without that bound the valley runs on to ts ≈ 0.15 nm, tr ≈ 600 nm (the grid edge), with c∞ down to 1.5 Å | grid as above | in part: the range was bounded by the grid. Corrected (correction 3). |
| F-03: 6-nm gradient positive / 3-nm gradient negative | ≈ 10% / ≈ 0.5% of pairs | 44 of 425 (10%) / 0 of 425 with c∞ ≥ 5 Å; 3-nm negative in 380 of 833 if unphysical c∞ < 5 Å is allowed | sign of Eq. (5) at z = t | yes within c∞ ≥ 5 Å; the condition is now stated |
| C-04: ξDL at 20 nm from Eq. (2) | ≈ 0.33 | 0.331 | (2e/ħ) Ms t χDL = 3.038×10¹⁵ × 2.99×10⁵ A/m × 2.0×10⁻⁸ m × 1.823×10⁻¹⁴ T·m²/A | yes |
| C-04: ξDL/t × t at 20 nm and 3 nm | 0.331; −0.040 | 0.3314; −0.0402 | 0.01657 × 20; −0.01339 × 3 | yes |
| C-07, I-4: resistivity needed for ξDL ≈ 0.33 | ρ ≥ 500 µΩ·cm | 250 µΩ·cm with θSH = (2e/ħ)σSH ρ and σSH in (ħ/e) Ω⁻¹cm⁻¹; 500 µΩ·cm only if the SHC is in charge-equivalent units | 0.33 / (2 × 655 Ω⁻¹cm⁻¹) = 2.5×10⁻⁴ Ω·cm | no, by a factor of 2 for the usual convention. Corrected (correction 2); the argument (no resistivity, so the bound cannot be checked) is unchanged. |
| C-03, I-4: cap shunting factors (random check) | ≈ 6 at 3 nm, ≈ 1.8 at 20 nm | 6.0 and 1.75 | Al 1.5 nm / 15 µΩ·cm = 0.10; MCG 3/150 = 0.02 and 20/150 = 0.133; factor = total/MCG conductance | yes |
| C-03: PHE shift (random check) | ≈ 8% (ξ = 0.1), ≈ 70% (ξ = 0.3) | 8.1%, 74% | (1 + 2ξ × 0.19)/(1 − 4ξ²) | yes |
| E-04: KU ratios (random check) | factor 2 at 3 nm, 1.7 at 40 nm | 2.05, 1.71 | 2.17/1.06; 3.08/1.80 | yes |
| C-06: 1/t expectation (random check) | χDL should fall to 6/20 | 0.30 | t₆/t₂₀ | yes |

## 3. Quotations

All 57 claim texts were matched by `build_claims.py` against the paper's text: 55 exact. The other two were checked by hand: C-01 (p. 7; the subscripts "x(y)" are split across the line in pdftotext) and E-05 (Abstract; the paper text reads "Firstprinciples" across a line break). Both are verbatim. The quotations from the paper in the blocks of the Critical and Major findings (F-02–F-09, G-01, A-06, A-13, C-07, D-08, E-08) were compared with paper_raw.txt pp. 4, 7, 8, 10–11, 12 and are verbatim and correctly located. No claim text or quotation was found to be non-verbatim or mislocated.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks with `build_claims.py --write` (0 problems). A script compared the synthesis Appendix A table with claims.json for all 57 claims (tier, verdict, severity, confidence): 0 differences after the A-13 change was made in both. Headline claims: 8, the same in the registry, the blocks, the synthesis Section 9 and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-06 (Critical) | The SHC never changes sign (Fig. 4b), and DMI, σz and composition gradients are excluded (S3–S5), so a structural symmetry change is what remains; the polarity reverses as the distortion profile changes with thickness. | yes, in F-06 and I-1: the paper's own Eq. (3) keeps the film top-heavy at 3, 6 and 10 nm (recomputed; it held for every acceptable fit), and interface, extrinsic-SHE and orientation alternatives are untested. The interface alternative is less certain than written (Wang et al.'s asymmetric controls gave a small net torque, correction 1), but the Critical rests on the paper's own model and on the thickness confound, not on C-004. | none | — |
| G-01 (Critical) | Thickness changes the lattice distortion, and the SOT polarity follows it, so strain-controlled structural symmetry is shown to be a control parameter. | yes, in G-01 and F-09: strain is neither measured nor varied apart from thickness, and the symmetry mechanism (F-06) is not established. A thickness control is a different control parameter, not a narrower form of a symmetry control, so no form of the claim as written stands. | none | — |
| F-04 (Major, Contradicted) | The gradient in Eq. (5) is meant at the top surface, where it decides which region dominates. | yes, in F-04: the claim the paper itself writes is that a negative gradient means "the larger lattice distortion shifts toward the substrate interface", and Eq. (3) gives c(0) = c∞, the smallest value, at every thickness. Recomputed; holds exactly for any c0 > 0. | none | — |
| F-05 (Major) | It is a qualitative picture ("provide a physical picture", p. 11). | yes: the sentence states a consequence ("Consequently … leading to a reversal") that rests on F-04 and on no calculation. | none | — |
| F-07, F-08, G-02 (Major) | They restate the mechanism and its significance. | yes: each rests on F-04–F-06 (F-08's first half is credited). | none | — |
| F-02 (Major) | The profile is called "phenomenological" (p. 11), and its qualitative meaning, fast build-up and slow relaxation, holds over the fit's uncertainty. | yes, in part: the paper states the caveat, but pp. 11–12 then treat the profile as the real depth distribution of spin-current generation, so the rubric's exception for a caveat the conclusions ignore applies. The ranges stated in F-02 hold only with c∞ ≥ 5 Å (correction 3); with that, ts ≤ 2.6 nm and tr ≥ 30 nm everywhere, so the qualitative reading survives, as the block's strongest reading says. | none | — |
| F-09 (Major) | The c-axis changes with thickness, so changing the thickness changes the strain. | yes: thickness also changes the interface fraction, the current partition, heating and disorder, and the reversed film is the least distorted. | none | — |
| F-01, E-08 (Major) | The SHC is positive across the whole measured range of c, so a sign change of the SHC cannot explain the reversal; the claim is explicitly about the computed intrinsic SHC. | yes, in E-08 and F-01: the component and the magnetization direction are not stated, and EF sits at band features that move through EF in this range of c. By the rubric, the claim needs evidence it lacks (SHC(E) for σ^y_zx), and the headline F-01 survives only in narrower form. | none | — |
| C-07 (Major) | ξDL/t grows with thickness, which interface injection cannot give, and there is no heavy metal. | yes: credited in C-07; thermoelectric, PHE and cap-shunting corrections and an interface term of opposite sign are not separated. The resistivity bound was corrected from 500 to 250 µΩ·cm (correction 2); the argument is unchanged. | none | — |
| D-08 (Major) | The paper only says the results "suggest" a relation. | yes: the hedged relation is the bridge on which F-06 is built, and the SOT is not a single-valued function of c (6.13 Å at 40 nm lies between the reversed and the normal films). | none | — |
| A-06 (Major) | The c-axis increases relative to cubic Co2MnGa (5.77 Å) on GaAs (5.65 Å), so in-plane compression and c elongation are expected; "strain accumulation" is ordinary usage. | yes, in A-05 and A-06: a is not measured, the trend is opposite to [C-003], and intermixing or disorder alternatives remain. "Strain-controlled" (F-09) must still be narrowed if A-06 is right, so Major stands. | none | — |
| A-13 (Major, Contradicted) | "Strongly strained" refers to the build-up regime of Eq. (3), where the gradient is steepest, and nothing in the conclusions depends on the size of c at 3 nm. | in part: the Contradicted verdict stands on p. 4 ("progressive strain accumulation" from 3 to 10 nm). But re-rated on the rubric alone, correcting the descriptor leaves every conclusion as written. | severity lowered, Major → Minor | p. 11, Eqs. (3)–(5) and "The calculated gradient is positive for the 3 nm film…": the mechanism uses the gradient's sign, not the strain magnitude at 3 nm. What weighs against strain control is carried by F-09 and D-08, which keep their severities. |
| C-04 (Contradicted, Minor) | 0.303 is a typo; the figure is right. | yes: the verdict concerns the text value, which disagrees with Fig. 3(d), Eq. (2) and the paper's own ξDL/t (recomputed 0.331). Minor already. | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-06 said single-layer torques arise "whenever" the surfaces differ [C-004]; the source says a net torque is then allowed, and found it small (≤ 4%) in its own asymmetric Py controls | wording patched; C-004 status corrected (unsupported) | 03_scrutiny/group_F.md, 01_checklist_and_references.md, 04_references/ref_wang2019.md, 06_synthesis.md (Appendix B), citations.json | F-06 (also C-07, P-27 context) | no |
| 2 | The resistivity bound for ξDL ≈ 0.33 was given as 500 µΩ·cm; with the usual θSH = (2e/ħ)σSH ρ it is 250 µΩ·cm | both values given, with the convention | 03_scrutiny/group_C.md, 06_synthesis.md (I-4) | C-07 | no |
| 3 | The acceptable (ts, tr) ranges in F-02 were bounded by the grid searched; acceptable fits continue to smaller ts and larger tr, but only with c∞ < 5 Å, and there the 3-nm gradient sign can also flip | the c∞ ≥ 5 Å condition is now stated in F-02, F-03 and Appendix C | 03_scrutiny/group_F.md, 06_synthesis.md (Appendix C) | F-02, F-03 | no |
| 4 | A-13 rated Major; by the rubric's test alone it is Minor (see the defence pass) | severity Major → Minor, with a severity note in the block; moved from I-2 to Section 4 | 03_scrutiny/group_A.md, 06_synthesis.md (I-2, Section 4, Appendix A), claims.json | A-13 | no (verdict Contradicted kept; severity lowered) |
| 5 | B-03 and G-01 described what [18] and [19] report without having opened them | reworded as what the paper itself cites ([18]–[20], p. 2) | 03_scrutiny/group_B.md, 03_scrutiny/group_G.md | B-03, G-01 | no |
| 6 | C-009 ([28]) was unverified (record only) | arXiv abstract (2210.07668) found and read; status confirmed; ref_28 citation verdict now "Does not support" | citations.json, 04_references/ref_28.md, 03_scrutiny/group_E.md (E-14 basis), 06_synthesis.md (Sections 6, Appendix B, C) | E-14 | no |
| 7 | Citation verification "partial" | "all": every source the review relies on is now confirmed or corrected | 06_synthesis.md header, run.json | — | — |

Final sweep: after the corrections, a search of every phase file found no remaining use of the "whenever the two surfaces differ" wording (C-004 is still used, in its corrected form, for the statements the source supports), no remaining "500 µΩ·cm" figure without the convention, and no remaining statement about [18] or [19] beyond what the paper itself says.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five sources were read as abstracts only (C-005 [23], C-007 [26], C-008 [27], C-009 [28], C-010 [33]); the statements resting on them are limited to what their abstracts say.
