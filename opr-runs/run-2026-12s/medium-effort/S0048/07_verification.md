# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Budniak et al., Small 16 (2020) | abstract | could not open (paywalled, no open copy) | n/a | Abstract does not mention the absorption-edge slope change or S; kept unverified; D-02/E-03 do not rely on it |
| C-006 | Balkanski et al., PRB 28 (1983) | metadata | could not open | n/a | Record confirmed; named only as benchmark; stays unverified |
| C-007 | Granado et al., PRB 60 (1999) | metadata | could not open | n/a | As C-006 |
| C-009 | Huang and Rhys, Proc. R. Soc. A 204 (1950) | metadata | could not open; identifier added (doi:10.1098/rspa.1950.0184) | n/a | Record confirmed in Phase 7; unverified |
| C-010 | Pandey et al., ACS AMI 18 (2026) | metadata | could not open | n/a | Added; mode assignments of Table S1 stay unverified |
| C-011 | Klemens, Phys. Rev. 148 (1966) | metadata | could not open | n/a | Added; the Phase 1 DOI guess was wrong, correct record is doi:10.1103/PhysRev.148.845 |
| C-012 | Ghosh et al., PRB 103 (2021) | metadata | could not open | n/a | Added; unverified |
| C-013 | Lockwood and Cottam, J. Appl. Phys. 64 (1988) | none | could not open; the DOI guessed in Phase 1 resolves to a different work | n/a | Added with no identifier; unverified |
| C-014 | Jangra et al., ACS AMI 17 (2025) | none | could not open; no record found | n/a | Added; unverified |

Sources the Critical and Major findings rest on, all opened: C-001 (full text, arXiv), C-002 (full text of the arXiv preprint arXiv:2407.17912v1 of the same paper; the published version was not opened), C-008 (full text of the arXiv version, arXiv:2206.04194). C-002 and C-008 were abstract-level or metadata-level in the draft. C-002: the b-parameter minimum is at 140 K in the preprint, against "~130 K" in the paper (not an error of the review, which had marked it unchecked); the source also states that Raman shifts above TN "are primarily of structural origin" and that the cell volume has a minimum at 38 K, which strengthens B-03 and F-06. C-008: the quotation supports the 2E to 4A2 assignment and a phosphorescence-to-fluorescence switch at 100-150 K; it assigns the ~32 meV spacing to a 256.6 cm-1 mode.

Valid: C-001, C-002, C-004 (abstract; "below T N = 38 K" found in the Crossref abstract), C-005 (abstract; the arXiv record title differs from the title the paper prints for [60]), C-008 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-6 | 29 meV = 233.9 cm-1 | 233.9 cm-1 | 29 x 8.0655 | yes |
| D-04 | spacing 31.9 +/- 3 meV from Fig. 5b (912, 934 nm) | 32.0 meV | 1239.84/912 - 1239.84/934 = 1.3595 - 1.3274 eV | yes; [31] also gives ~32 meV |
| D-04 | 120 K spacing "~29 meV" | 29.1, 29.3, 28.0 meV | peaks 913, 933, 954, 975 nm (Fig. 5c) | yes |
| D-02 | 87 +/- 10 meV between the 300 K components (915, 975-980 nm) | 86 meV; 3.0 x 29 meV | 1.3550 - 1.2690 eV | yes |
| D-04 | A4 215.3 cm-1 = 26.7 meV; B5 255 cm-1 = 31.6 meV | 26.7; 31.6 meV | cm-1 / 8.0655 | yes |
| D-02 | I(0-1)/I(0-0) ~0.77, S^2/2 = 0.30 | 0.296 | 0.77^2/2 | yes |
| F-06 | 1.5 nm / 96 nm ~ 1.6% | 1.56% | 1.5/96 | yes (assumed coupling range; penetration depth not stated) |
| C-02 | OFF-ON at 5 K 1.2e-5 A | 1.16e-5 | -1.4e-6 - (-1.3e-5) (Fig. S7c,d) | yes; Fig. 4b reads 1.2e-5 |
| C-02 | OFF-ON at 150 K 4.6e-5 A | 4.6e-5 | -2.25e-6 - (-4.8e-5) | yes; Fig. 4b reads 4.6e-5 |
| C-02 | OFF-ON at 300 K 3.7e-5 A | 3.7e-5 | -5.9e-6 - (-4.3e-5) | yes; Fig. 4b reads 3.7e-5 |
| C-02 | "ON current about 10 times OFF" | 9 (5 K), 21 (150 K), 7 (300 K) | 1.3e-5/1.4e-6; 4.8e-5/2.25e-6; 4.3e-5/5.9e-6 | no: corrected to 7-20 times |
| C-01 | 0.1 uA x 13.5 Mohm = 1.35 V | 1.35 V | product | yes |
| B-05 | lambda = -Delta omega(0)/S^2, S^2 = 2.25; B1 0.13, A3 -1.78 vs 0.105, -1.375 ("20-25% lower") | B1 0.133 (table/figure 0.79), A3 -1.78 (0.77); but B3 0.91, B4 0.75, A6 1.38, A8 0.90, A9 1.03, A11 0.79 | intercepts re-read at 400 dpi: B1 -0.30, B3 -0.62, A3 +4.0, B4 -0.18, A6 -0.80, A8 +0.65, A9 +0.70, A11 -2.15 cm-1, each divided by 2.25 | partly: "20-25% lower" holds for B1, A3, B4, A11 only; A6 is ~40% above; corrected |
| B-03, B-05 | Fig. S6 curves extend to "about 95 K for B1 and 70-90 K for other modes" | ~95-100 K for B1, B3, A3, B4, A6, A11; ~50 K for A8, A9 | read at 400 dpi | no: corrected (Phase 0 had already noted ~100 K) |
| F-05, I-2 | Fig. 8 linewidths: 90 cm-1 low-T ~2.0 (a) and ~1.7-2.5 (c); fit floors ~2.0 and ~1.2; 104 cm-1 ~1.1-1.2 in (b) and (d), fit floors ~1.15 and ~0.87 | same at 500 dpi | read from Fig. 8 | yes; I agree: low-T data coincide, only the fit floors differ |
| F-04 | heterostructure above isolated by ~+0.35 (low T) and ~+0.55-0.6 cm-1 (290 K), 90 cm-1 mode | 93.78 - 93.45 = 0.33; 90.15 - 89.55 = 0.60 | Fig. 7e against 7b | yes |
| D-02 | S ~0.87 at 40 K, 0.7-0.87 at 60-140 K, 0.23 at 170 K, 0.24 at 300 K | same | Fig. 5f | yes; some points do have small error bars (80 K, 300 K), others none |
| B-02 | B1 85.98 vs fit 85.90 cm-1 at 100 K | same; Delta omega(5 K) = -0.31 | Fig. 2a | yes |
| B-02 (Fig. S5) | A5, B6, A7, B7 follow the baseline within 0.05-0.1 cm-1 | A5, B6, A7 lie ~0.1-0.15 cm-1 below the baseline at 45-100 K; B7 within ~0.05; B5 (PS4) 0.1-0.25 below | zoomed crops at 800 dpi; 0.5 cm-1 axis division = 98-115 px | no: I do not agree with the Phase 4 reading; B-02 rewritten and lowered |

Fig. 7 (frequency departures ~0.1-0.2 cm-1 below the fit at 10-40 K in all three heterostructure modes, error bars ~0.05-0.1) and Fig. 5 (S values, step between 140 and 170 K, T* marker at ~140-150 K) agree with the review. Fig. 4a: plateau at ~8.6 Mohm between ~105 and ~135 K; the saturation at 13.5 Mohm sets in below ~45 K rather than ~35 K (not material).

## 3. Quotations

All 34 claim texts match the paper text exactly (`build_claims.py`: 34 exact, 0 not found). Every other double-quoted passage in the phase files was matched against the paper text mechanically; the ones not found are quotations of outside sources (checked by hand against the opened sources) or file text. Two paraphrases inside quotation marks in `01_checklist_and_references.md` were corrected to the paper's wording ("remain unaddressed"; "fluorescence behaviour dominates above 130 K"). The quotations of C-001, C-002 and C-008 used in the blocks were checked against the opened full texts; the quotation in the C-004 entry is in the Crossref abstract.

## 4. Consistency

After the repair, verdict, severity and confidence of all 34 claims agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (checked row by row by a script). Headline rule holds (headline Partially Supported = Major: B-03, B-04, C-02, D-02, E-01 to E-04, F-08; headline Unsupported = Critical: F-06, F-07). Every Critical or Major claim is in exactly one issue heading of section 3 of the synthesis. Before the repair there were no differences. Phase 4 noted B-02 and D-04 as Major although non-headline; see section 5.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-06, F-07 | The isolated In2Se3 region of the same flake, measured in the same run, is the control: it is smooth (Fig. 7a-c, 8a,b) and only the overlapped region departs, at TN, in three modes. | yes, F-03 and F-06; strengthened with evidence | none (kept Critical and Unsupported). I considered Major because a narrower observational form (small departures at TN) stands, but that form is F-04/F-08; the claims as written are causal attributions, which no passage of the paper establishes | Not lowered. Added: CrPS4 has lattice anomalies at TN (C-002 volume minimum at 38 K; C-001 Cr-Cr distance anomalies), so the TN coincidence does not separate magnetic proximity from strain |
| F-08 | Departures are consistent across three modes and the linewidth; the text calls the T* deviation "marginal". | yes, F-04, F-05, F-08 | none | n/a |
| F-05 | The heterostructure fit is to its own data; widths exceed it below T*. | yes | none; re-read at 500 dpi, agreed | Fig. 8, p. 14: 8b and 8d data coincide; only the fit floors differ |
| B-03 | The fit "matches well up to 130 K" (p. 5), so the baseline comes from above T*; departures are large (A3 3.8 cm-1) and mode-selective (A8, A9 clean, Fig. 2e,f); [29] concerns other lines. | partly; answered with evidence | none (Major kept); text revised to credit the large low-T departures, give the fit statement, and add C-002 full text: shifts above TN "primarily of structural origin", b minimum 140 K | Reply does not remove the lattice alternative; no thermal-expansion term in the paper |
| B-04 | The wording is hedged ("suggests"); the b-lattice anomaly is documented in [29] and the Raman and XAS changes agree. | yes (Strongest reading) | none; C-002 now read: lattice anomaly confirmed, local CrS6 distortion not | Abstract states "concomitant with local lattice distortion" without hedge |
| E-02 | The Discussion argues from the in-plane ferromagnetic exchange, [59] and [29]. | yes | none; [29] ascribes the b anomaly to magnetostriction, lattice dynamics and/or crystal field in the average structure | n/a |
| C-02 | The wording is "across T* and TN", not "at T*"; Fig. 4b shows a strong change spanning 60-150 K and flattening below TN. | yes ("no sharp feature at 120 K") | none; Major kept because the abstract says "change significantly at T*" and the headline rule applies | Fig. 4b: T* marker at 150 K, steepest change 70-100 K |
| D-02 | The 120 K decomposition is coherent, the abstract says "suggests", [31] itself reports a change near 130 K. | yes | none; answered further with C-008 full text: the resolved progression disappears by the known 2E to 4T2 channel switch (negligible above 150 K) | Fig. 5f and Intro p. 2, where the paper cites [31] for fluorescence above 130 K |
| E-01, E-04 | Five properties change in one window. | yes | none | n/a |
| E-03 | PL step plus formula S = K dQ^2 / 2 hbar omega. | yes | none; C-008 states the 0-0 energy is "hardly affected by ... electron-lattice interaction" | n/a |
| B-02 (was Major) | A5, B6, A7 also deviate; the split CrS6 versus PS4 holds for A8, A9; the statement is about which modes depart. | no: the review's reading that A5, B6, A7 follow the baseline was wrong | severity lowered to Minor; blocks and synthesis rewritten | Fig. S5, p. 21 (A5, B6, A7 lie ~0.1-0.15 cm-1 below baseline at 45-100 K) and Fig. 2, p. 7; the observation stands with small amplitudes, caveats only |
| B-05 (was Major) | The values are fit outputs; conclusions do not depend on them. | partly | severity lowered to Minor (a missing uncertainty and units after which every conclusion stands); the reproducibility finding is kept and corrected | Table 1, pp. 8-9: conclusions "coupling exists" and "A3 is the largest listed" survive |
| B-06 (was Major) | Unlisted modes show no anomaly; A3 is the largest in Fig. S6 too. | partly | severity lowered to Minor | Table 1 and Fig. S6: A3 is largest among listed and plotted modes; one sentence needs narrowing |
| D-04 (was Major) | 29 meV equals B4 (233.9 cm-1); spacing 29, 29, 28 meV at 120 K; B4 is a mode anomalous at T*. | yes | severity lowered to Minor; C-008 added (~32 meV assigned to 256.6 cm-1) | Conclusion p. 16: only the "confirming" sentence changes; E-03 does not rest on mode identity |
| F-02 (was Major) | Shifts are measured in one spectrum on one flake. | yes | severity lowered to Minor | Sec. 4A, p. 12: the sentence is isolated; F-06 to F-08 rest on the temperature series |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S5: A5, B6, A7, B7 said to follow the baseline; "baselines fitted over different ranges" | Re-read: A5, B6, A7 depart ~0.1-0.15 cm-1, B5 (PS4) departs too; all baselines are the same extrapolated curve; claim rewritten | group_B.md, 05_methods.md, 00_extraction.md, 06_synthesis.md | B-02 (Major to Minor), B-03 | no (B-02 stays Partially Supported) |
| 2 | Fig. S6 curve extent "70-95 K" | ~95-100 K (six modes), ~50 K (A8, A9) | group_B.md, 05_methods.md | B-03, B-05 | no |
| 3 | "Table 1 about 20-25% below Fig. S6" for all modes | Per-mode ratios 0.75-1.38; severity Minor | group_B.md, 05_methods.md, 06_synthesis.md | B-05 (Major to Minor), B-06 (Major to Minor) | no |
| 4 | C-002 abstract only; b minimum "unchecked" | Full text of the arXiv preprint opened: minimum at 140 K, shifts above TN primarily structural, volume minimum at TN | group_B.md, group_E.md, group_F.md, ref_29.md, citations.json, 06_synthesis.md | B-03, B-04, E-01, E-02, E-05 (confidence Low to Medium), F-06 | no |
| 5 | C-008 [31] recalled, not opened | Full text opened; supports assignment and channel switch; ~32 meV assigned to another mode | group_D.md, ref_31.md (new), citations.json | D-01 (confidence Low to High), D-02, D-04 (Major to Minor) | no |
| 6 | F-02 Major (static 0.3 cm-1 shifts) | Minor | group_F.md, 06_synthesis.md | F-02 (Major to Minor) | no |
| 7 | "one point between 100 and 150 K"; "ON about 10 times OFF"; "S step has no error bars" | "no point between"; "7-20 times"; "most points have no visible error bar" | group_C.md, 06_synthesis.md | C-02, D-03 | no |
| 8 | Sources named in the phase files without an entry; wrong DOI guesses | C-010 to C-014 added, C-009 given its identifier; Klemens DOI corrected; Lockwood DOI dropped | citations.json, 06_synthesis.md | n/a | no |
| 9 | Paraphrases in quotation marks in Phase 1 | Paper wording restored | 01_checklist_and_references.md | n/a | no |
| 10 | Synthesis: issue headings I-2 to I-8 included claims now Minor (F-02, B-02, B-05, B-06, D-04) | Issues renumbered I-1 to I-7; minor list extended; sections 2, 6, 8 and Appendices A to C updated | 06_synthesis.md | as above | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error; the statements marked as wrong above are the review's own readings, not sources).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (what [30] is cited for: absorption-edge slope change and "similar enhancement of S around T*"; no finding rests on it); C-006, C-007, C-012, C-013 (the anharmonic and spin-phonon methods; only benchmarks of checklist items); C-009 (Huang-Rhys; checklist); C-010, C-014 (Table S1 and In2Se3 mode assignments); C-011 (background). No Critical finding or Contradicted verdict rests on an unverified source: F-06 and F-07 rest on locations in the paper and on C-001 and C-002, both opened. C-002 and C-008 were read as arXiv preprint versions, not the published versions.
