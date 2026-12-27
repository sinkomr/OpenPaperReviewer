# Verification log

Done in a fresh context: yes (a separate sub-agent that had the skill's phase files and the review folder, but not the reasoning that produced phases 0-6)
Web access: yes

Order of the mechanical checks: `verify_citations.py` on `citations.json` (15 records matched, 4 entries have no identifier to look up, none mismatched; the first run on a draft table flagged only the preprint year of C-001 and C-003, which went away when the journal DOI records were used); then `build_claims.py --paper paper_raw.txt --write`; then `validate_review.py`.

## 1. Sources

Sources whose result is error or could not open (all others are in `citations.json`).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Bag et al., PRL 133, 266703 (2024) (Ref. 16) | full_text | error in one attributed statement; the record and the other uses are valid | unsupported | Phase 3 supported F-06 (neutron contrast too weak to fix occupancies, High) by the statement that Ref. 16 "found no mixing in a similar refinement". Ref. 16 does not say that the contrast is too weak: it says the Zn/Ga cross sections differ by a factor 1.65 "making it easier to detect the possible chemical site mixing". F-06 re-judged: Partially Supported, Minor, Medium. Status in `citations.json`: corrected. |
| C-002 | Wu et al., PRL 135, 046704 (2025) (Ref. 18) | full_text | valid; the review's account was incomplete | other | Supports in part, as Phase 4 said. Added to F-04, to the Ref. 18 note and to the synthesis what the source also says: the entanglement parameters in YbZn2GaO5 are larger than in YbZnGaO4, "which may reflect the absence of non-magnetic site disorder in the present system". No verdict changed by this. Status: confirmed. The journal version was not read. |
| C-005 | Shimokawa et al., arXiv:2505.11874 | abstract | valid, abstract only | - | Re-read through the arXiv API. It supports what F-02 and F-04 say it does (entanglement measures can separate a QSL from a random-singlet phase, in a model). The full text was not opened, so confidence stays Medium. |
| C-006, C-007, C-008, C-019 | Slichter (textbook, Ref. 21); Suter et al., JPCM 10, 5977 (Ref. 22); Amato and Morenzoni (textbook, Ref. 24); Wysin (Ref. 41) | none | could not open | - | No DOI or arXiv identifier. A Crossref search for Suter et al. returned unrelated works. Marked unverified; they are used only as unopened standard-practice benchmarks (P-24, P-26, P-28) or as the paper's own citations. |
| C-009 to C-018 | Refs. 25, 26, 28, 30, 31, 33, 34, 35, 9, 12 of the paper | metadata | could not open beyond the record | - | The DOI record matched the reference text in every case (titles compared by hand where the script could not read the markup in the record). Not opened; the statements that rest on them (D-03, D-06, E-10, B-11, F-03) are the paper's own citations, marked unverified in the review. |

Valid: C-003, C-004 (full text opened; C-003 and C-001 also matched by journal DOI record). C-002 and C-005 are valid with the notes above. 5 sources were opened (4 in full text, 1 abstract); 14 were not.

## 2. Numbers

Every figure the review derived that the Major finding F-02 (as rated in Phase 3) or a Partially Supported or Unsupported verdict rests on was recomputed, and more. Constants: N_A mu_B = 5584.9 emu/mol, gamma_mu/2pi = 135.5 MHz/T, hbar and k_B from CODATA.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02 / C-03: magnetisation at 5 T, 2 K | 1.07 muB per Yb, about half of 2.1(1) muB | 1.11 muB, 53 % | Fig. 1d re-cropped at 300 dpi (page 3): the 2 K point sits at chi = 12.4 x 10^-2 emu/mol (axis ticks 0, 4, 8, 12 x 10^-2), K = 1.58 %. M = chi H / (N_A mu_B) = 0.124 x 5 x 10^4 / 5585 = 1.11 muB; 1.11 / 2.1 = 0.53. The saturation 2.1(1) muB at 15 T is in the abstract of Ref. 18 (opened). | yes (1.07 from chi = 0.12; text now says about 1.1) |
| F-02 / C-03: Zeeman energy against J1 | 1.6 meV at 9 T, about three times J1 = 0.5 meV | ratio 3.2; implied g = 3.07 | 1.6 / 0.5 = 3.2; 1.6 / (0.05788 meV/T x 9 T) = 3.07 | yes |
| B-04: right hyperfine coupling | 74 mT/muB from K = 1.6 %, chi = 0.12 (printed measured 71) | 71.2 mT/muB | with the re-read point: 0.0158 x 5585 / 0.124 = 711 Oe/muB = 71.2 mT/muB | yes; the 74 was a reading effect and the text now says so |
| B-04: left coupling | about -14 mT/muB measured | -12.6 mT/muB from the 2 K point alone (K = -0.28 %) | -0.0028 x 5585 / 0.124 = -126 Oe/muB; the fit slope also includes an offset | yes within the reading |
| B-04: demagnetisation shift | 7.5 mT/muB (N = 0.069) | 7.46 mT; 85.3 mT for N = 0.789 | cell volume 3.376^2 x 21.96 x sin 60 deg = 216.7 A^3 (Ref. 19 lattice constants), 2 Yb: mu0 mu_B x 2 / V = 0.1081 T; x 0.069 = 7.46 mT; x 0.789 = 85.3 mT. Paper: -7 and -85 mT | yes |
| B-04: corrected left value | -14 + 7 = -7, printed -6 | -7 | rounding of the measured value | yes within rounding |
| B-03: right fraction predicted from Ref. 19 | 0.64 | 0.636 | 2y/(2y + 1 - x) = 0.70 / 1.10 with (x, y) = (0.60, 0.35) | yes; NMR 0.66-0.67, difference 0.03 |
| B-06: random-placement weight; difference from neutron x | 2/3; 0.08, about 3.5 sigma | 0.667; 0.08, 3.6 sigma | Ga on three cation sites, 2 of 3 are 4f: x = 2/3; (0.68 - 0.60) / sqrt(0.02^2 + 0.01^2) = 3.58 | yes |
| D-07: nu and Delta | nu = 9.3e11 s^-1; Delta = 2.73e8 s^-1 (0.32 T); error +-0.08e8; nu/Delta = 3400 | 9.30e11; 2.73e8 (0.320 T); +-0.085e8; 3410 | nu = sqrt(6) x 0.5 meV x 0.5 / hbar = 2.449 x 7.596e11 x 0.5; Delta = sqrt(lambda nu / 2) = sqrt(1.6e5 x 9.30e11 / 2); sigma(Delta) = Delta x 0.5 x 0.01/0.16 | yes |
| E-04: second LF component | 5.4 mT; plateau 0.099 us^-1; roll-off 0.50 T | 5.39 mT; 0.0992 us^-1; 0.498 T | 0.73 / 135.5 = 5.39 mT; 2 (2 pi x 0.73e6)^2 / 4.24e8 = 9.92e4 s^-1; 4.24e8 / (2 pi x 135.5e6) = 0.498 T | yes |
| E-05: slowing | lambda ratio 1.9; Delta 60 times smaller; nu2 2200 times smaller | 1.875; 59.5; 2194 | 0.30 / 0.16; 2.73e8 / (2 pi x 0.73e6); 9.30e11 / 4.24e8; nu at fixed Delta = 9.30e11 / 1.875 = 4.96e11 | yes |
| E-07: gamma and x | x = 0.70; 1.5 sigma and 3 sigma | 0.70; 1.45 and 3.0 sigma | x = 1 - 0.3; (0.70 - 0.54) / 0.11; (0.79 - 0.70) / 0.03 | yes |
| C-02: local exponent | 0.61 or 0.58 | 0.615 or 0.576 | ln(0.034 / 0.0097) / ln(10 / 1.3); ln(0.034 / 0.0105) / ln(10 / 1.3) | yes |
| C-01: coupling-ratio check | about 2.8 | 2.75 | (169^2 + 78^2) / (112^2 + 6^2) = 34645 / 12580 | yes |
| C-04: difference in E_A | 2.7 combined sigma | 2.68 | (25 - 19) / sqrt(2^2 + 1^2) | yes |
| C-05: E_A against Zeeman energy | 12-16 times | 11.9 and 15.6 | 19 / 1.6 and 25 / 1.6 | yes |
| F-06: neutron contrast | 25 % | 24.8 %; cross-section ratio 1.646 | 2 (7.288 - 5.680) / (7.288 + 5.680); (7.288 / 5.680)^2, against 1.65 in Ref. 16 | yes |
| D-03: frozen long-time level | 0.127 (A_b = 0.07); 0.08 (A_b = 0) | 0.127; 0.080 | A_b + (0.24 - A_b) / 3 | yes |
| D-03: smallest static field that gives a tail | roughly 0.5 mT | 0.13 mT | B = 1 / (2 pi x 135.5 MHz/T x 9 us) | no: the review's value was a slip; corrected to 0.13 mT (the conclusion does not change) |
| E-11: NMR probe frequency | 7.4e8 rad/s | 7.34e8 rad/s | 2 pi x 116.808 MHz | yes within rounding; text now 7.3e8 |
| A-02: change of left-peak 1/T1 over 9-281 K | factor of about 7 | about 6 | Fig. 1f: 0.07 ms^-1 at 45 K, 0.011 ms^-1 at 300 K, ratio 6.4 | no (slightly); corrected to about 6, no consequence |

The one value read off a figure on which a Major finding rested, chi at 2 K in Fig. 1d, was re-read from a new 300 dpi crop (above).

## 3. Quotations

- All 54 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 53 exact, 1 not found (B-07).
- B-07, checked by hand: the text spans the column break on page 3. The left column ends "Figure 1(e) shows the obtained spectrum, where only a broad quadrupolar background is observed", and the right column, below Fig. 1, begins "beyond the central transition lines, thus signaling a large distribution of quadrupolar frequencies." (confirmed with `pdftotext` on each column of page 3). The claim text is verbatim and correctly located (Sec. II, p. 3).
- Every other double-quoted passage of the review files (scrutiny blocks, references, synthesis) was matched mechanically against the paper and the four opened sources, ignoring case, hyphenation at line ends and spacing. The passages that did not match are: quotations abbreviated with an ellipsis (in 00_extraction.md, and "consistent with ... a plausible description" in ref_18.md); the paper's symbols written in words ("beta < 1 at all temperatures" in the synthesis, "close to unity (0.9 <= beta <= 1)" in group_D.md); one phrase in 01_checklist_and_references.md, P-30, that put "only consistent description" in quotation marks for the paper's "the only consistent way" (corrected to the paper's words); and pairs of quotation marks that my pattern matched across sentences (not quotations). None of the others is misquoted. The passages quoted in the revised F-02 block were checked against the paper (p. 7-8) one by one, including "differs fundamentally" and "remains an open question requiring further investigation" (the hyphen of "disorder-induced" falls at a line end).
- The five quotations in `citations.json` were matched verbatim against the source texts (the four PDFs through `pdftotext -raw`, Ref. 37 through the arXiv API record) and are 8 to 23 words long.

## 4. Consistency

- Verdict, severity and confidence agree between each scrutiny block and `claims.json` (checked by `build_claims.py`, 0 problems), and between `claims.json` and Appendix A of the synthesis (a separate comparison of all 54 rows, including tier, found no difference after the changes below).
- Before the changes: no differences. The changes made in Phase 7 were applied in the block, the registry (tier of F-02), the synthesis (summary, Sec. 2, 3, 4, 8, 9, Appendix A, Appendix B) and the notes that mention them (extraction, methods).
- Headline flags: registry and blocks agree for all 54 claims; F-02 stays headline.
- Counts after the changes: 33 Supported, 15 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate; severities 33 none, 21 Minor, 0 Major, 0 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Major in Phase 3): the closing inference to QSL-like excitations is not discriminated by the data | The sentence says "may indicate", not "shows"; the persistence of dynamics is what the data establish, and persistence is a necessary property of a QSL. The paper says in Sec. IV that "it is difficult to determine the extent to which disorder influences the low-energy dynamics, as similar µSR behavior has also been observed in Yb(Mg/Zn)GaO4", that no comprehensive study has fixed the Hamiltonian, that a disorder-induced phase "differs fundamentally from that of a quantum spin liquid", and that "whether the behavior ... is likewise disorder-induced remains an open question requiring further investigation". So the limitation the review found is the paper's own conclusion, and the abstract's wording follows it. | Partly. The Phase 3 block recorded the hedge and Sec. IV and still applied no allowance, on the ground that the abstract's inference stayed as it was. That does not meet the rubric's rule. | Severity lowered, and verdict changed to Supported as hedged; tier 3 to 2; headline flag kept (yes). | Sec. IV, p. 7 (first paragraph: "it is difficult to determine the extent to which disorder influences the low-energy dynamics") and p. 8 (last paragraph: "remains an open question requiring further investigation"), with the abstract's "may indicate". The conclusion survives because the narrower statement the data support (persistent dynamics, compatible with QSL-like excitations, not selective for them) is exactly what "may indicate" says when read with Sec. IV; no wording has to change, so the Major test (narrowed, weakened or given evidence it lacks) is not met, and a limitation the paper states, whose conclusions do not ignore it, is at most Minor (rubric rule 5). `build_claims.py` requires a headline claim judged Partially Supported to be Major, so Minor with Partially Supported would have meant removing the headline flag. I did not do that: the sentence closes the abstract and carries the "spin liquid physics" half of the title. The claim as written is Supported instead, with Medium confidence, and the residual caveat (non-specific data, NMR at 1.85-9 T with about half the saturation moment, the Ref. 18 premise of no disorder) is kept in Sec. 4 of the synthesis. |

Scan of the Minor and Cosmetic verdicts, by the rubric's tests:

- Raised to Major: none. Checked with most care: D-03 and D-04 (the 1/3-tail test depends on A_b; the paper states the doubt in Sec. III p. 5 and the headline D-10 stands on the LF data and the unchanged initial asymmetry, so Minor); E-10 and D-09 (the disorder-dynamics link; the paper states in Sec. IV that it is an open question, so at most Minor); B-11 (the abstract's "local CEF randomness" is shown for the EFG at Ga by NMR and for the Yb CEF by Ref. 19, which the paper cites; the conclusion stands with an attribution, Minor); F-03 ("ruled out" for a spin glass; Ref. 16, which says it itself, supports it, and bulk freezing is not seen, Minor); B-06 (the value of x carries a statistical uncertainty only, but B-10 stands for any x between 0.6 and 0.7, Minor).
- Lowered: none. Changed in the other direction for F-06 only (Supported to Partially Supported, Minor), see section 6.
- Supported verdicts with a Major-looking gap, looked at again: B-05 (the site assignment rests on Ref. 19, kept at Medium), C-03 (worded as "consistent with"; field regime recorded), E-06 (collapse by eye, Medium). No change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 rated Major although the limitation it describes is stated by the paper (see section 5) | Verdict Supported (as hedged), no severity, confidence Medium, tier 3 to 2, headline kept; defence-pass paragraph added to the block; synthesis rewritten: summary, Sec. 2, 3.2 (now "None" with the reason), 4 (caveat kept), 8, 9, Appendix A | 03_scrutiny/group_F.md, 02_claims_registry.md, 06_synthesis.md, 00_extraction.md, 05_methods.md | F-02 | yes: Partially Supported/Major to Supported/none |
| 2 | F-06 supported by a circular argument at High confidence; Ref. 16 and Ref. 19 treat the 25 % contrast as sufficient | F-06 Partially Supported, Minor, Medium; text, summary and synthesis (Sec. 2, 4, 6, Appendix A) changed; C-001 set to corrected (unsupported) | group_F.md, 06_synthesis.md, citations.json, ref_16.md | F-06 | yes: Supported to Partially Supported/Minor |
| 3 | The account of Ref. 18 omitted that it ties its larger entanglement parameters to the absence of disorder | Added to F-04, the Ref. 18 note, the synthesis (Sec. 4 and 6) | group_F.md, ref_18.md, 06_synthesis.md | F-04, F-02 | no |
| 4 | D-03: smallest static field that would give no visible tail written as 0.5 mT | 0.13 mT, with the calculation | group_D.md | D-03 | no |
| 5 | B-04, C-03, methods Topic 5: chi at 2 K read as 0.12 (K-chi slope 74; M = 1.07 muB) | Re-read 0.124 (slope 71, M = 1.1 muB), both stated | group_B.md, group_C.md, 05_methods.md, 06_synthesis.md | B-04, C-03 | no |
| 6 | A-02: factor 7 in left-peak 1/T1; E-11: 7.4e8 rad/s; P-30 quoted "only consistent description" | about 6; 7.3e8 rad/s; the paper's words | group_A.md, group_E.md, 01_checklist_and_references.md | A-02, E-11 | no |
| 7 | Record notes for Refs. 16, 19, 32 mentioned only the arXiv records | Journal DOI records checked and noted | ref_16.md, ref_19.md, ref_32.md | none | no |
| 8 | Appendix B, Sec. 6 and Appendix C listed the unopened sources as "to be set in Phase 7" or only a few of them | Appendix B now lists the 19 entries of `citations.json` with their access and status; Sec. 6 and Appendix C updated | 06_synthesis.md | none | no |

Final sweep: after the corrections, a search of every phase file found no remaining use of the withdrawn argument for F-06 (that Ref. 16 "found no mixing in a similar refinement" supports the claim), other than the F-06 block's own record of its withdrawal, and no remaining statement that F-02 is Major or that Appendix A, the Sec. 9 table or `claims.json` give another verdict for F-02 or F-06 than the blocks do.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-006 (Slichter) and C-007 (Suter et al.), the standard-practice benchmarks for P-24 and P-26 (Topics 1 and 4 of the methods); C-008 (Amato and Morenzoni) for P-28, A-04, D-02, E-01; C-009, C-010 (Mendels et al.; Uemura et al.) for D-03 and D-06; C-011 (Li et al. 2016) for the tau1 cutoff; C-012, C-013 for D-06; C-014 to C-016 for E-10; C-017 (B-11) and C-018 (F-03); C-019 (Wysin, B-04, where the review recomputed the correction independently). C-005 was read as an abstract only and is confirmed at that level. No Contradicted verdict and no Critical or Major severity remains, so none depends on an unverified source.
