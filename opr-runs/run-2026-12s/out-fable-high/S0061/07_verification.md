# Verification log

Done in a fresh context: yes
Web access: yes

Scope of this pass. Read in full: the synthesis, the citations table, the registry, and the scrutiny blocks of the seven Critical or Major claims (G-05, G-07, G-08, G-09, D-05, H-01, H-02). No claim is Contradicted. Everything else was reached by searching the files and the paper's text. `verify_citations.py` and `build_claims.py --paper … --write` were run before any reading.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Wolff et al., J. Magn. Magn. Mater. 223, 1 (2001) | metadata | could not open | — | stays unverified; the Crossref record matches and carries no abstract; the publisher's page is not reachable from this run. No statement rests on its content; A-08 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

How each was checked:

- Record lookup: all eight records match on first author, year and title (`verify_citations.py`: 8 matches). No correction or retraction notice on any of them.
- C-001, C-002, C-003 (the sources behind the Critical and Major findings of I-1) were fetched again from arXiv in this pass and read at the passages used. Every quotation attributed to them in the citations table, the G blocks and the synthesis was found verbatim: the three conditions ending in "(iii) the resistivity ρxx is larger than (ha/e2)(εSO/EF) ∼ 1-10 µΩ cm", "can be larger than e2/h in the superclean case", and the side-jump sentence (C-001); the good-metal regime σxx ∼ 10⁴–10⁶ (Ω cm)⁻¹, the high-conductivity regime σxx > 10⁶ (Ω cm)⁻¹, and the Mn5Ge3 passage with a(M), b(M), ρAH/(M(T)ρxx) and "For T < 0.8TC" (C-002); "fundamental flaws" of the standard plot and the role of phonons and residual resistivity (C-003).
- C-004 and C-005 were fetched again from arXiv; their quotations and the cuboid formula (Eq. 22 of C-005) were found as cited.
- C-007 was fetched again from PubMed Central; the quotation, the densities 4.12 and 4.08 g cm⁻³, "Ho–Ho—3.49 Å" and the 12k position were found.
- C-006: a second fetch from PubMed Central returned a browser check on three attempts. Its two quotations, and the statement that it supports its Weyl-point reading with DFT calculations, were confirmed against the full-text copy fetched earlier in this same run. Access stays full_text; the note in `citations.json` says how it was confirmed. G-09 does not rest on it (its basis is the paper and C-001).
- Every outside source named in phases 1 to 6 has an entry. The paper's other references appear only in the Phase 1 record audit and are not cited by the review for any statement.

## 2. Numbers

Fig. 8(g), (h), (i) and Fig. 4(d) were cropped again from the PDF at 400 dpi and read independently.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G head, I-1: points of Fig. 8(h) | (34.40, −0.01305) … (38.03, −0.00565) | (34.42, −0.01306), (34.47, −0.0129), (34.55, −0.01274), (34.86, −0.01245), (35.63, −0.01078), (36.19, −0.0095), (38.03, −0.00564) | pixel positions against the axis ticks of a fresh 400 dpi crop | yes, within 0.02 μΩ cm and 0.00002 |
| G head: refit of Fig. 8(h) | A = −0.0833, B = 2039 S cm⁻¹ | A = −0.0833, B = 2039 (review's points); A = −0.0838, B = 2053 (my points) | least-squares line; slope per μΩ cm × 10⁶ = S cm⁻¹ | yes; reproduces the printed −0.083 and 2036 |
| G-05, I-1: B with highest points left out | 1950, 1790, 1230 S cm⁻¹ (A = −0.055 for the last) | 1952, 1794, 1232 (A = −0.0554); 1970, 1830, 1275 with my points | same fit on the lowest 6, 5 and 4 points | yes |
| G-05, I-1: which points carry the slope | the three at 15–25 K | 25 K ↔ 38.0, 20 K ↔ 36.2, 15 K ↔ 35.6, 10 K ↔ 34.9 μΩ cm | skew curve of Fig. 8(i) is \|A\|/ρxx: 2180, 2290, 2330, 2380 S cm⁻¹ at 25, 20, 15, 10 K give ρxx = 0.083/σ | yes |
| G-04, I-1: AHC implied by Fig. 8(h) | 379 and 149 S cm⁻¹ | 379.4 and 148.6 | 0.01305/(34.40 × 10⁻⁶ Ω cm); 0.00565/(38.03 × 10⁻⁶) | yes |
| G-04, I-1: Fig. 8(g) | 497 at 2 K, 65 at 25 K | 498 and 65; 360 at 15 K, 222 at 20 K | fresh crop, 0.99 px per S cm⁻¹ | yes |
| G-04, G-08: disagreement between panels | 24 % at 2 K, factor 2.3 at 25 K | 23.7 %; 2.29 | (497 − 379)/497; 149/65 | yes |
| G-07, I-1: fitted terms | 2413 and −2036, sum 377 S cm⁻¹ | 2412.8; 376.8 | 0.083/(34.4 × 10⁻⁶); minus 2036 | yes |
| G head, G-06: e²/ha | 351 S cm⁻¹; side jump 3.5 | 351.2; 3.51 | (3.874 × 10⁻⁵ S)/(11.03 × 10⁻⁸ cm); × 10⁻² | yes |
| G-07, G-08, I-1: in units of e²/ha | total 1.1–1.5; terms "6–7"; skew "7" | 1.08–1.48; 6.9 and 5.8 | 380/351, 520/351; 2413/351, 2036/351 | yes (5.8 is the lower of the two terms) |
| G-07: σxx and distance from the skew regime | 2.9 × 10⁴ S cm⁻¹; 30 times below | 2.91 × 10⁴; 34 | 1/(34.4 μΩ cm); 10⁶/2.9 × 10⁴ | yes |
| I-1: extrapolation | 10 % window; ten times the window | 10.6 %; 9.5 | (38.03 − 34.40)/34.40; 34.40/3.63 | yes |
| D-05, I-2: tilt | sin δ = 0.15–0.19, δ ≈ 9–11°, 5.7–9.5 T | 0.148–0.185; 8.5–10.7°; 5.67–9.45 T | 8/54, 10/54; 1.05/0.185, 1.4/0.148 | yes |
| D-05, I-2: Fig. 4(d) at 2 K | step 8–10 μB/f.u.; up 5.5–6.5 T, down ≈ 3 T; 25–27 at 7 T | step ≈ 8–9; up 5.3–6.6 T, down 2.9–3.4 T; 25–27 | fresh crop; height above the linear background | yes |
| Others (sample of six) | | | | |
| D head: μ0M_s | 932 Å³ per f.u.; 0.675 T | 932.4 Å³; 0.675 T | (√3/2)a²c/2; μ0 × 54 μB/V | yes |
| D head, H-03: demagnetization | N = 0.40, 0.57, 0.73; 0.27–0.49 T; −0.47 to −0.69 T | 0.400, 0.571, 0.727; 0.27–0.49; −0.47 to −0.69 | 4ab/(4ab + 3c(a + b)); N × 0.675; −0.2 − N × 0.675 | yes |
| C-01: Dulong–Petit | 1322 J mol⁻¹ K⁻¹; 89 % | 1322.0; 89.3 % | 3 × 53 × 8.3145; 1180/1322 | yes |
| A-03: density and angles | 4.11 g cm⁻³; (200) 18.6°, (006) 30.3°, (0012) 63.0° | 4.105; 18.56°, 30.27°, 62.96° | 2 × 2305.2/(N_A × 1864.9 Å³); Bragg, Cu Kα | yes |
| G-03: carrier density | 2.8 × 10²¹ cm⁻³ | 2.84 × 10²¹ | 1/(e × 0.22 μΩ cm T⁻¹) | yes |
| E-04: refits | zν, τ0 = 7.9, 9 × 10⁻¹³; 5.3, 5 × 10⁻¹⁰; 4.55, 4 × 10⁻⁹; 2.7, 1.4 × 10⁻⁶ | 7.88, 9.3 × 10⁻¹³; 5.33, 4.9 × 10⁻¹⁰; 4.55, 4.2 × 10⁻⁹; 2.67, 1.4 × 10⁻⁶ | line of log τ against log(T/Tg − 1), τ = 1/f, f = 1, 3, 7, 13, 29 Hz | yes |

One statement was imprecise about which numbers belong to which temperatures; see correction 1.

## 3. Quotations

All 53 claim texts were matched against the paper's text by `build_claims.py`: 41 exact, 7 as words only, 5 not found. All 12 unmatched texts were then compared by hand and are verbatim. The causes are line-end hyphens removed in the extraction ("field-induced", "second-order", "skew-scattering": C-02, G-01, G-07), a figure caption falling inside the sentence (F-02), spaced symbols such as "3N R" and "S cm−1 ," (C-01, C-03, G-04, G-05, G-06, A-02, B-05, E-01). G-05 and G-07, the two that belong to Major findings, were read against p. 10 word by word.

Every other quotation in the phase files was matched mechanically against the paper, the supplement and the opened sources. Result:

- Not verbatim: the synthesis, section 4, quoted the paper as "enhanced disorder"; the paper has "enhanced magnetic disorder" (p. 8). Corrected (correction 5).
- A paraphrase in quotation marks in the G-08 block ("observed intrinsic contribution"). Marks removed (correction 5).
- Not matched and not checked further, none in a Critical or Major finding: labels printed inside figures and quoted in `00_extraction.md` ("Tg = 17.26 ± 0.01 K", "τ0 = 4.82 x 10−9 s", "σAyx (saturation)", "Contacts Broken"); two record titles in `01_checklist_and_references.md` (they are Crossref titles, not paper text); quotations shortened with an ellipsis in `ref_9.md`, `ref_40.md` and the registry's coverage table; the reviewer's own contrast phrases in the F-03 block. "A = −0.083 ± 0.001" and "B = 2036.32 ± 40.59 S cm−1" were confirmed on the fresh crop of Fig. 8(h). "at approximately 19 K" is from the arXiv listing and was confirmed there.

Locations checked for the quotations in section 3 of the synthesis: abstract (three quotations), p. 10 ("a net anomalous Hall conductivity of approximately 500 S cm−1", "The topological band structure"), supplement p. 2 ("highly difficult"). All correct.

## 4. Consistency

None. Verdict, severity, confidence and tier agree between the 53 scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by program). Section 9 of the synthesis agrees with the verdicts of the ten headline claims. Each of the seven Critical or Major claims is in exactly one issue heading of section 3. The summary of G-04 was one word over the limit when counted by whitespace and was shortened (correction 4).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-08 (I-1) | Eq. (7) is the standard relation of [38–40]; the line is straight with small printed errors; the side-jump estimate shows the quadratic term is intrinsic; and σxx ≈ 3 × 10⁴ S cm⁻¹ is where [9] finds scattering-independent behaviour. | yes: I-1 bullets 1–4 and the G-05, G-08 blocks; the last point is conceded in "What survives" as plausible but not shown | none. Re-rated Critical: the fit is the paper's only evidence on mechanism, and the intrinsic term it returns has the opposite sign to the measured total, so the statement that survives (an AHC of 380–520 S cm⁻¹) is a different claim (F-01, G-04), not a narrower form of an observed intrinsic contribution | — |
| G-09 (I-1) | The wording is cautious ("consistent with", "suggesting"); kagome lattices are known to host Dirac and flat bands; HoAgGe [21] is a precedent. | yes: the G-09 block. The abstract is not cautious ("highlighting the Berry curvature effects arising from the system's momentum-space topology"), no calculation or spectroscopy is shown, and the precedent has DFT where this paper has none [C-006] | none. Re-rated Critical | — |
| G-05 (I-1) | The fit uses all temperatures and has B ± 40.59; at high field the moments are polarized, so M is roughly constant. | yes: the paper's own Fig. 8(g) shows the "saturation" AHC falling from 497 to 65 S cm⁻¹ across the fitted range, and the refits move B from 2040 to 1230 | none. Major: not a headline claim; the headline consequence is carried by G-08 | — |
| G-07 (I-1) | 2500 − 2000 = 500, as Fig. 8(g) shows; the values are rounded. | yes: the printed A and B give 2413 − 2036 = 377, and the "Total" curve of Fig. 8(i) reads ≈ 380 | none. The statement that a skew Hall angle of 8 % is outside the usual range is limited in the review to the paper's own references [9] and [40]; whether other literature reports such angles at this conductivity was not checked in this run, and the finding does not depend on it | — |
| D-05 (I-2) | The crystal was "firmly clamped"; the 2 K loop of Fig. 4(d) closes near 3 T and shows no remanence at H = 0, unlike the c-axis loop, so this is not the c-axis transition seen through a tilt; and the body text only says "spin-flop–like". | in part before this pass: the block said the down-sweep field does not fit a projection, but not that Fig. 4(d) has no remanence, nor that the body text carries the qualifier | answered with evidence (correction 3). Verdict and severity kept: with the tilt alternative weakened, still nothing identifies the step as a spin flop, and a spin flop is not the expected response for a field along the hard direction. The qualifier on p. 5 does not make this Minor, because the abstract ("a spin-flop transition is observed"), p. 6 ("leading to spin-flop transitions") and the Conclusion drop it. The claim stands in the narrower form "a field-induced transition for H ⊥ c is observed", which is Major for a headline claim | — |
| H-01 (I-3) | The crystal's reorientation (Fig. S1) is a mechanical response to the magnetic state, and the anisotropy itself ties the moments to the lattice. | yes for the first: rigid rotation is a torque on the whole crystal (H-01 block). For the second: a static crystal-field anisotropy is not a lattice degree of freedom that any measurement in the paper follows | none. Major by the headline rule: the spin–charge part stands | — |
| H-02 (I-3) | "Promising platform" looks forward, and the Conclusion says only "a fertile platform for exploring"; electrical readout is shown. | yes: the H-02 block grants the readout (at 2–5 K, near 1 T) and shows the other two named functions have no result behind them | none. Major by the headline rule | — |

No verdict or severity was lowered, so no passage is named in the last column.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1, second bullet, gave "Fig. 8(g): 497 → 65 S cm⁻¹" for the points at 15–25 K; 497 is the 2 K value | now "497 S cm⁻¹ at 2 K, about 360 at 15 K, 65 at 25 K" (read from a fresh crop) | 06_synthesis.md | G-05, G-08 | no |
| 2 | The G-08 block said [C-001] and [C-002] give e²/ha ∼ 10²–10³ S cm⁻¹; both give ∼ 10³ Ω⁻¹ cm⁻¹, for a ≈ 4 Å | sentence rewritten to say so, with 351 S cm⁻¹ for a = 11.03 Å stated as the reviewer's value | 03_scrutiny/group_G.md | G-08 | no |
| 3 | D-05 and I-2 left out two things in the authors' favour: the body text says "spin-flop–like transitions" (p. 5), and Fig. 4(d) shows no remanence at H = 0. I-2 also said the tilt alternative "fits the numbers", where it fits the step size and the up-sweep field only | both facts added to the block and to I-2; "fits the numbers" replaced by "fits the step size and the up-sweep field" | 03_scrutiny/group_D.md, 06_synthesis.md | D-05 | no |
| 4 | Summary of G-04 over the 40-word limit by a whitespace count | "the paper's own" removed | 03_scrutiny/group_G.md, claims.json | G-04 | no |
| 5 | A non-verbatim quotation of the paper ("enhanced disorder") in section 4 of the synthesis; a paraphrase in quotation marks in the G-08 block | quotation made verbatim; marks removed | 06_synthesis.md, 03_scrutiny/group_G.md | F-03, G-08 | no |
| 6 | `citations.json`: C-005 did not list D-02 and D-03, whose blocks use its formula; notes did not say how each source was confirmed in Phase 7 | used_for and notes completed | citations.json | D-02, D-03 | no |

`claims.json` was rebuilt with `build_claims.py --write` after the block edits. The registry, the reference files and the methods file needed no change.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-008 (Wolff et al. 2001, the paper's reference [22]). No verdict rests on its content. It is the reason A-08 is Cannot Evaluate, and the reason the review cannot say what earlier work reported for Tb6Ti4Al43 (noted in A-02, A-03, B-01, D-01 and in Appendix C of the synthesis). Neither Critical finding rests on an unverified source: G-08 and G-09 have locations in the paper and C-001, C-002, C-003, all read in full in this pass.

Not checked in this pass: values read from figures other than Fig. 8(g)–(i) and Fig. 4(d); the minor findings beyond the sample in section 2; and the record-level audit of the paper's reference list in Phase 1.
