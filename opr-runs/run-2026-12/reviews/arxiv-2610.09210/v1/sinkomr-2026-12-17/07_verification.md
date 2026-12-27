# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review, not the reasoning that produced them)
Web access: yes

## 1. Sources

Every source was opened again in this phase (arXiv PDFs downloaded fresh into the work folder; the Nature correction notice fetched from nature.com) and the record was looked up with `scripts/verify_citations.py` on `citations.json` (16 records match). Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Achkar et al., Phys. Rev. B 83, 081106 (2011) | full_text (arXiv:1104.0259) | error | misattributed | The review gave the arXiv title ("Determination of total x-ray absorption coefficient using non-resonant x-ray emission") with the published venue; the published title is "Bulk sensitive x-ray absorption spectroscopy free of self-absorption effects". Reference corrected in `citations.json` and Appendix B; the statement it supports (saturation or self-absorption in fluorescence yield of concentrated species) is in the source. Status corrected. |
| C-013 | Chen et al., Nat. Commun. 15, 9597 (2024) (paper Ref. 5) | metadata | could not open beyond the record | none | Added to the table as unverified: the paper cites it for the bilayer interlayer scale that F-03 and F-05 lean on, and the review did not read its values. Record matches; a correction notice exists (C-012, adds a funding sentence). |
| C-014 | Xie et al., Sci. Bull. 69, 3221 (2024) (paper Ref. 46) | metadata | could not open beyond the record | none | Added as unverified, same reason (F-03, F-05). |
| C-015 | LaBollita et al., Phys. Rev. B 109, 195151 (2024) (paper Ref. 13) | metadata | could not open beyond the record | none | Added as unverified (B-05, C-07). |
| C-016 | Fabbris et al., Sci. Data 10, 174 (2023) (paper Ref. 57) | metadata | could not open beyond the record | none | Added as unverified (C-05). |

Valid: C-001 to C-010 and C-012 (11 sources). For each, the quoted passage was found verbatim in the text I extracted and the statement the review attaches to it holds: C-001 (J1 = 16(1), J3 = 5.0(5), Jc' = 22(1) meV; Jc = 52.6(6) meV; the L-periodicity sentence; equal twin populations tested for LNO-1313 in the (H,-H,L) plane; "similar populations" stated for all three materials), C-002 (SJz = 22.3 +/- 5.5 meV, measured at 20 K; the source also gives Jz as about 30% of that of La3Ni2O7, which supports the paper's 50-70 meV scale), C-003 (SJ1 = 12, SJ2 = 8, SJ_perp = 20 meV; polarimetry covers the 100 and 200 meV modes), C-004 (26 K, irreversible change of the Ni SDW, node on the middle layer with an upper bound of about 60%, peak at Q = (0, -0.617, 9.5)), C-005 (two orthogonal domains, 15 x 15 um2 spot, no populations), C-006 (v1: SJc = 39.86 +/- 0.85 meV; the v2 supplement shows double-stripe models with SJc = 55.89 and 60.89 meV that do not reproduce the data), C-007 (J = 69(4) meV; interlayer coupling anticipated, not measured), C-008, C-009, C-010, C-012. The review's wording of the published title of C-010 matches the record (the arXiv v1 title differs, and the citation note says so).

The Phase 1 record checks of the paper's own reference list were not repeated here, apart from the sources used above; the one spot check I made (the DOI list in the work folder after the Phase 1 fixes) showed no mismatch left.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | sigma purely in plane; pi 93% along c, 7% in plane | 93.3% and 6.7% | cos^2(15 deg) = 0.933; sin^2(15 deg) = 0.067 (grazing incidence stated in S2) | yes |
| B-02 | 529.43 and 529.67 eV, shift 0.24 eV | 0.24 eV | read from Fig. 2b at 300-500 dpi | yes |
| B-03 | main peaks 856.0 and 856.3 eV, shift 0.3 eV | 0.3 eV | Fig. 2a, S2a,d at 400-500 dpi | yes (the second component does not shift: see section 6) |
| D-01 | 4SJ1 = 63 meV | 62.8 meV | 4 x 15.7 | yes |
| D-01, D-03 | fitted energies 48 meV (H = -0.05), 83 meV (H = -0.17), 65 meV (-0.23); two branches near -0.31 | same within 3 meV | Fig. 4a at 300 dpi | yes |
| D-03, synthesis | near-elastic weight rises about eightfold | 0.102 / 0.012 = 8.5 | Fig. S12a at 300 dpi: baseline 0.011-0.014 at H = -0.14 to -0.20, maximum 0.102 at H = -0.31 | yes (the block's "about 0.01 to about 0.10" reads as tenfold; the baseline is 0.011-0.014) |
| D-04 | 0.617 in the 5.4 A cell is 0.309 | 0.3085 | 0.617 / 2 | yes |
| D-05 | MIR step varies "by a factor of about 1.5 along (H,0)" | 1.13 along (H,0); 1.25 along (H,H) | Fig. S13: (R0-L0)/Idd = 0.126 to 0.143 along (H,0); 0.127 to 0.158 along (H,H) | no: corrected in the block |
| E-02 | J3 = 0.67912 J1 - 0.5 J2 = 9.81 meV | 0.67912 and 9.812 | -1/(4 cos(2 pi 0.31)) = 0.67912; 0.67912 x 15.7 - 0.85 = 9.81 | yes |
| E-02 | classical minimum at (0.31, 0.31), J = -50.8 meV | (0.31, 0.31), -50.81 meV | grid minimum of Eq. (S9) at 0.0005 r.l.u. steps | yes |
| E-02, synthesis | J3 for J2 = 0 printed 10.189; others follow from 10.187 | 10.187 | 0.67912 x 15 = 10.187; Fig. S19: 10.187 + 5 = 15.187 and 10.187 - 5 = 5.187 | yes |
| E-03 | independent errors would give about 0.25 meV on J3 | 0.25 | sqrt((0.679 x 0.3)^2 + (0.5 x 0.3)^2) = 0.253 | yes |
| E-05 | J1 16-19, J3 4.5-10, Jz 15-21 meV | 15.7-19.1; 4.5-9.8; 14.8-21.4 | values of Eq. S12 and S21-S23 | yes |
| E-06 | Jz - J1 = 0.1 +/- 0.7 meV | 0.1 +/- 0.67 | sqrt(0.6^2 + 0.3^2) | yes |
| F-02 | 6.5 meV, 1.2 times the La error, about 30% | 6.5; 1.18; 29% | 22.3 - 15.8; 6.5 / 5.5; 6.5 / 22.3 | yes |
| F-05 | bilayer scale two to three times the trilayer | 1.8 to 4.7 over the extreme pairs; 2.4-2.5 for the like-for-like values | 40 / 22, 70 / 15; 52.6 / 22, 39.9 / 16 | yes, as a rounded statement |

## 3. Quotations

All 44 claim texts were matched mechanically against `paper.txt` by `build_claims.py` (44 exact). Every quotation of 25 characters or more in files 03, 04, 05 and 06 was matched against the paper text and the source texts, after removing spacing and symbols. Not verbatim, corrected: Ref. 34 quotation ("about 22 meV" is "∼ 22 meV" in the source), Ref. 35 quotations (symbols written out), the B-04 alternative (iii) quotation (the words "Ni–O" were left out), the C-05 quotation ("orbital" and a comma left out), and two paraphrases inside quotation marks in B-06. All the other quotations matched, including those of S5, S6, S8, S20 and S22. Locations were spot-checked for the ones used in the Major finding and the headline claims; no mislocation found. The extraction file (00) also holds some quotations with the same symbol differences; they are not used in a verdict.

## 4. Consistency

Verdict, severity and confidence of the 44 claims were compared between the scrutiny blocks (through `claims.json`, built from the blocks by `build_claims.py --write`) and the synthesis table (Appendix A): no differences after the correction in section 6. Group summary counts were re-counted (group B changed). The Phase 6 counts of 27, 16 and 1 are now 26 Supported, 17 Partially Supported, 1 Unsupported, with 17 Minor and 1 Major. Headline claims: 7. The registry holds the 44 claims and the claim ids of `depends_on` are copied from it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 (Major, headline) | "A key control knob" is hedged and says "rather than rare-earth substitution alone"; the conclusion states its basis (the weak La-Pr dependence against the pronounced variation across layer numbers); the bilayer values come from four independent works, with RIXS and neutron data and different models, and all are well above the trilayer values (40-70 meV against 15-22 meV); the paper says on p. 6 that the fitted exchange parameters are effective scales; and the Introduction says that the number of layers also changes the nominal filling and the dimensionality, so "architecture" covers these changes. | yes, in I-1 and in the F-05 block (confounders, the companion paper's filling-matched pair, what stands) | none | The paper's text does not answer it: p. 6 ("The contrast between this weak La-Pr dependence and the pronounced variation of the interaction scales across different layer numbers identifies the multilayer architecture as a primary control parameter") builds the causal conclusion on a comparison of one measured compound with other groups' values, and measures no other layer number or rare earth. Severity re-rated on the rubric's tests alone: the headline claim must be narrowed (to the La and Pr trilayers against the La bilayer, with other variables uncontrolled) and survives in that form, which is Major; it is not Minor, because the narrowing changes the conclusion and is not a caveat after which it stands as written; it is not Critical, because the narrower form stands. |

Other headline claims (A-04, B-06, D-01, D-03, E-05, F-04) are Supported and were not defended; I re-read their evidence (Figs. 2, 4, S12, Eq. S12, S20-S24) and found no reason to lower them. F-04 is the closest call: "robust against rare-earth substitution" is tested for one pair (La, Pr) with La values from other studies; the block says so, and I left Supported as worded for that pair, as the block's strongest reading states.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 was judged Supported on the peak shift alone. The claim says the "two broad spectral components" are "displaced together by approximately 0.2 eV to lower energy"; in Fig. 2a and Fig. S2a,d (500 dpi) only the main peak and leading edge move, and the shoulder near 857 eV and the high-energy side coincide for sigma and pi | B-03 re-judged Partially Supported, Minor, Medium confidence (basis: paper, Fig. 2a, S2a,d); the narrower statement that stands is a 0.2-0.3 eV shift of the main Ni L3 peak in TEY and TFY. B-04 and B-06 notes added (the coincidence also weakens an instrumental-offset explanation); synthesis table, Minor list and the polarization bullet changed; Topic 2 of the methods file amended | 03_scrutiny/group_B.md, 06_synthesis.md, 05_methods.md | B-03; B-04 and B-06 not changed | yes: Supported to Partially Supported; severity none to Minor |
| 2 | D-05 stated that the MIR step varies "by a factor of about 1.5 along (H,0)"; Fig. S13 shows about 1.1 along (H,0) and 1.25 along (H,H) | Numbers corrected; the verdict (Supported: weak momentum dependence) is, if anything, firmer | 03_scrutiny/group_D.md | D-05 | no |
| 3 | The companion paper's trilayer value Jc' = 22(1) meV is a fit with La4Ni3O10 as the representative case; the F-05 text and I-1 presented it as a result for LNO-1313 | Wording made exact | 03_scrutiny/group_F.md, 06_synthesis.md | F-05 | no |
| 4 | C-011 carried the arXiv title with the published venue (misattributed) | Reference corrected; status corrected | citations.json, 06_synthesis.md | B-04 (alternative) | no |
| 5 | Sources cited by the paper on which statements of the review lean were not in the citations table (Refs. 5, 46, 13, 57) | Added as C-013 to C-016, unverified; marked in blocks of B-05, C-05, C-07, F-03; the verification line stays partial | citations.json, 03_scrutiny/group_B.md, group_C.md, group_F.md, 06_synthesis.md | B-05, C-05, C-07, F-03, F-05 | no |
| 6 | Quotations that were not verbatim (section 3) | Made verbatim | 03_scrutiny/group_B.md, group_C.md, 04_references/ref_34.md, ref_35.md | B-04, B-06, C-05 | no |
| 7 | Synthesis header and Appendix B/C described Phase 7 as not done and the citation status as provisional | Updated; Appendix B rebuilt from `citations.json` | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the former C-011 title is gone from all files), and no remaining statement in the review's own voice that the two Ni L3 components move together.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (paper Ref. 5) and C-014 (Ref. 46), for the bilayer scale in F-03 and F-05 (the figure of 50-70 meV is supported in part by C-001, C-002 and C-006, and C-006 gives about 40 meV); C-015 (Ref. 13), for the molecular-orbital reading in B-05 and C-07 (both Partially Supported, Minor, Low); C-016 (Ref. 57), for the origin of the 3-6 eV feature in C-05 (Partially Supported, Minor, Low). No Contradicted verdict and no Critical severity exists, so none rests on an unverified source.
