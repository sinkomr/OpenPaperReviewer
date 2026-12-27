# Verification log

Done in a fresh context: no. The whole method was run by one agent with no sub-agents, so Phase 7 was done by the same agent that wrote Phases 0 to 6 (in the same long session, continued after a context summary). The checks below were run with scripts that compare the review files with the paper text and the saved source texts rather than with memory, to offset this.
Web access: yes

Interruption: the run was stopped by a usage limit during Phase 0 and resumed after the limit reset. On resuming, the output and work folders were re-read to see what was done, and the same brief and isolation rules were kept. Nothing from before the interruption was taken on trust: the Phase 0 extraction and the later phases were checked again below.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Klotz et al., J. Phys. D 42, 075413 (2009), the paper's ref. [44] | abstract | could not open (full text: the publisher page blocks automated access) | not applicable | A-04 stays Unsupported (Minor) and does not rest on [44] being wrong: its basis is C-016 and C-017 and the absence of any pressure-spread measurement in the paper. The sentence that the abstract lists Daphne 7474 and not 7373 is marked as abstract-level and unverified in A-04, `ref_44.md` and the synthesis. Status unverified. |
| C-022 | Nambu et al., Phys. Rev. B 92, 054520 (2015), the paper's ref. [18] | none | could not open: no record under that volume, page, title or DOI in Crossref or OpenAlex | not applicable (may be a citation error in the paper or an unindexed record) | H-09 stays Supported on C-010, C-018 and C-019; C-022 was taken out of H-09's `basis` in `claims.json` because the verdict does not rest on it (see section 6). Status unverified. |
| C-023 | Amigo et al., Phys. Rev. Materials 5, 094801 (2021), the paper's ref. [37] | metadata | could not open beyond the bibliographic record | not applicable | Used only in the Phase 1 reference table to confirm the reference exists and matches; no claim verdict rests on it. Status unverified. |

Not errors of the review, but findings about the paper's own reference list that are reported in the claim blocks and not counted as source errors here: ref. [16] as cited (title "Magnetic order in the iron-based spin-ladder compound BaFe2S3", PRB 85, 180405(R)) resolves at that volume and page to the Ba1-xKxFe2Se3 paper [C-009] (H-01); the 24 K figure belongs to [11], not [9] (H-02); ref. [22] used non-resonant XES, not RIXS (H-05).

How the other sources were checked. Every source with a DOI or arXiv identifier was passed through `scripts/verify_citations.py` (output saved in the work folder): 24 records matched on first author and year; C-022 was not found (the case above); C-006 failed once with HTTP 429 and matched when re-run for that identifier alone. The "title not found in the reference text" notes for MathML titles (C-005, C-006, C-007, C-009, C-010, C-018, C-020, C-021, C-023, C-026) were compared by hand and agree; C-021's Crossref record lists no authors, and the OpenAlex record lists the authors given. Each quotation in `citations.json` was also searched in the saved text of its source: all 23 confirmed quotations occur there (those from journal abstracts differ from the saved text only in markup, for example the saved text has LaTeX for Greek letters and subscripts, and the two-column arXiv layout of C-002 and C-008 interleaves lines).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-016, C-017, C-018, C-019, C-020, C-021, C-024, C-025, C-026 (23 sources; 5 read in full text, 18 at abstract level). The statement each one is cited for was compared with the abstract or text and found to be supported in the sense recorded in `citations.json` and in `04_references/`; abstract-level sources carry the lower confidence noted in the claim blocks.

## 2. Numbers

Inputs are the values in Tables S1 and S2 and the readings from Figs. 2, 3b and 4b (read on the page images, both in Phase 3 and again in this phase; readings agree within the reading error of about 0.03 on the S/S0 axis, 0.02 x 10^-3 ohm cm on Fig. 4b and 0.03 in relative peak height on Fig. 2). Scripts are in the work folder.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Counts in Summary, Appendix A and group summaries | 43 claims: 11 Supported, 23 Partially Supported, 5 Unsupported, 1 Contradicted, 3 Cannot Evaluate; 11 Major, 19 Minor, 2 Cosmetic, 11 none | same | counted from `claims.json`; per-group counts compared with each group summary (A 6, B 5, C 5, D 5, E 6, F 3, G 4, H 9 = 43) | yes |
| Appendix B, Appendix C, section 6 | 26 sources: 23 confirmed, 3 unverified; 5 full text, 19 abstract, 1 metadata, 1 none | same | counted from `citations.json` | yes |
| B-03 | Volume equals a x b x c in Table S1 at all six pressures | agrees at all six (521.58, 495.16, 450.99, 431.09, 414.29, 403.90 A^3) | product of the tabulated axes | yes |
| B-03 | V(0.3 GPa) = 521.58(3) implies about 1.2 A^3 from the axis errors; V(10 GPa) = 431.09(13) implies about 0.8 | 1.22 and 0.81 | sqrt((bc*da)^2 + (ac*db)^2 + (ab*dc)^2) from the quoted axis errors | yes |
| B-03 | b axis shrinks 0.112 A/GPa (10-12.5 GPa) against 0.051 (5.5-10) and 0.047 (12.5-16.5); volume drops 6.7, 4.4, 2.6 A^3/GPa | -0.1120, -0.0513, -0.0465 A/GPa; -6.72, -4.42, -2.60 A^3/GPa | differences of Table S1 values divided by pressure steps | yes (0.0465 stated as 0.047) |
| B-03 | gaps between pressures 2.5-4.5 GPa | 4.0, 4.5, 2.5, 4.0 GPa | steps between 1.5, 5.5, 10, 12.5, 16.5 GPa | yes |
| A-03, Synthesis 3.2.1 | neutron volumes at nominal 5.5 and 7.7 GPa match XRD volumes at about 3.9 and 6.2 GPa | 3.93 and 6.21 GPa (also 1.66 at 2 GPa and 10.19 at 9.9 GPa) | linear interpolation of V(P) from Table S1 at the Table S2 volumes 468.3 and 447.8 A^3 (493.3 and 429.8 for the other two) | yes |
| A-03 | about 1.5 GPa lower than nominal | 1.57 and 1.49 GPa | 5.5 - 3.93 and 7.7 - 6.21 | yes |
| A-03 (sensitivity) | none stated | 3.71 and 6.30 GPa from a third-order Birch-Murnaghan fit (V0 = 530.1 A^3, K0 = 14.7 GPa, K' = 13.1; residuals up to 0.76 GPa) | least-squares fit of the six Table S1 points | consistent: the offset of about 1.5 GPa at 5.5 GPa and 1.4 GPa at 7.7 GPa survives the choice of interpolation |
| A-03 | c axis of the neutron cell 1.6% larger than the XRD c at 10 GPa | 5.1176 / 5.0366 = 1.0161 | Table S2 c at 9.9 GPa over Table S1 c at 10 GPa | yes |
| A-02, A-03 | ruby accuracy 5% is about 0.3 GPa at 5.5 GPa and 0.5 GPa at 10 GPa | 0.28, 0.39, 0.50 GPa at 5.5, 7.7, 10 GPa | 0.05 x P | yes |
| F-01, F-02, Synthesis 3.2.1 | "6.5 +/- 1" and "9.0 +/- 0.8 GPa" are midpoints and half-spacings of the transport pressures | (5.5+7.5)/2 = 6.5, (7.5-5.5)/2 = 1.0; (8.2+9.8)/2 = 9.0, (9.8-8.2)/2 = 0.8 | arithmetic | yes |
| F-01, Synthesis 3.2.1 | nominal-scale overlap 7.5-7.7 GPa; on the XRD-equivalent scale the highest pressure with order (about 6.2 GPa) is below the lowest drop (7.5 GPa) | 0.2 GPa overlap; 6.21 < 7.5 | 7.7 - 7.5; equivalent pressure from the row above | yes |
| E-02, Synthesis 3.2.2 | 3.5% fall at 7.5 GPa | 3.5% | (2.28 - 2.20)/2.28 from Fig. 4b readings; the reading error of the two heights is comparable to the difference, so this is a size of "a few percent" | yes (approximate, as stated) |
| E-03, Synthesis 3.2.2 | 58% fall at 8.2 GPa | 57.6% | (1.58 - 0.67)/1.58 from Fig. 4b readings | yes |
| E-03, E-04, Methods Topic 6, Synthesis 3.2.2 | drops lie 2-4 GPa below other studies | 1.4 to 3.5 GPa (8.2 vs 9.6 GPa gives 1.4; 7.5 vs 11 GPa gives 3.5; 8.2 vs 11 GPa gives 2.8) | pressure of the drops minus the lowest pressure of superconductivity in [C-008] 9.6, [C-005] 10 and [C-001] 11 GPa | no, "2-4" was too wide; changed to "1.4-3.5" (E-03 summary "1.4-2.8" for the 8.2 GPa point), see section 6 |
| E-03 Literature | 8.2 GPa is 1-2 GPa below the insulator-metal transition of those studies | 1.4-2.8 GPa below their superconducting pressures | as above | no, reworded in section 6 |
| ref_11 (Yamauchi) | superconductivity 2-3 GPa higher than here | 1.8 and 2.5 GPa (above 10 GPa against 8.2 and 7.5 GPa) | subtraction | no, changed to "about 2 GPa" in section 6 |
| D-05, G-01, Synthesis 3.2.3 | S/S0 reductions of 76-86% at 12-20 GPa | S/S0 = 0.24, 0.20, 0.135, 0.144 at 12, 14.1, 17.7, 20.1 GPa gives 76%, 80%, 86%, 86% (74-85% if S0 is taken as the 0.93 point at 0 GPa) | 1 - S/S0 | yes |
| D-05, Synthesis 3.2.3 | for S0 = 2 an 80% fall in S is a 69% fall in the moment | 69% (S0 = 2), 68% (S0 = 1.5), 65% (S0 = 1) | moment ratio sqrt(S(S+1))/sqrt(S0(S0+1)) with S = 0.2 S0 | yes |
| G-01, D-05 | where order persists S/S0 = 0.30-0.53, a 47-70% fall | 0.54 and 0.30 re-read at 5.3 and 7.1 GPa; 46% and 70% (43% and 68% against 0.93) | 1 - S/S0 | yes (0.53 in the text is the first reading; the second reading gives 0.54) |
| G-01, Synthesis 3.2.3 | on the paper's axis alignment (S/S0 = 1 at 4 muB) the local moment at 7.1 GPa is about 1.2 muB | 1.2 muB (2.1 at 0.53; 0.8 at 0.2) | 4 muB x 0.30; the alignment is read from the two axes of Fig. 3b (0-4 muB against 0-1.0) | yes |
| C-03 | hyperfine field falls by about 20% between 1.4 and 9.1 GPa [C-006] | 20.2% | (12.9 - 10.3)/12.9 | yes |
| C-05 | 1.4 +/- 0.2 differs from 1.043(30) [C-002] by 1.8 combined standard deviations | 1.78 | (1.4 - 1.04)/sqrt(0.2^2 + 0.03^2) | yes |
| C-01 | magnetic (1/2,1/2,1) height relative to (110) about 0.23, 0.38, 0.30 at 2, 5.5, 7.7 GPa | 0.22, 0.37, 0.27-0.30 on the second reading of Fig. 2 | peak heights above each baseline | yes within the reading error |
| E-05, Synthesis section 4 | T^2 term 3.5-5.6% of rho0 at 40 K | 3.5% (A = 9.29e-6, rho0 = 0.421) and 5.6% (A = 1.27e-5, rho0 = 0.363); 0.9% and 1.4% at 20 K | A x 40^2 / rho0 with Fig. S3 legend values | yes |
| E-05 | A at 9.8 and 12 GPa reproduces from Fig. S3 | 9.29e-6 and 1.27e-5 mohm cm K^-2 against 9.3 and 12.7 in the text | comparison of legend and text | yes |
| A-03 | Pb equation of state used outside its range | stated range 80-298 K and up to 8.9 GPa [C-014]; the paper has 10 K and 9.9 GPa | comparison with the abstract of C-014 | yes |

## 3. Quotations

Every claim text (all 43) was compared with the extracted paper text (whitespace and hyphenation normalised) by a script, and every stated page was compared with the page breaks of the extracted text.

- 28 claim texts match the paper exactly.
- 15 differ only by extraction artefacts: (a) superscript reference numbers that the claim text leaves out (A-01 after "STEM/EDX)", A-02, A-04, C-04, D-03, F-03 and H-06; the numbers are listed under "References cited for it" in the registry and the cited reference is named in the claim block); (b) spacing around subscripts, primes and superscripts introduced by the PDF extraction ("BaFe2 S3", "K-beta ′", "T 2", "mu ord"), in C-02, E-05, F-02, G-04, H-02, H-05, H-08 and H-09. None differs in a word.
- No claim text exceeds 60 words; elisions in claim texts are marked with an ellipsis and each segment was matched separately.
- Locations: all 43 stated pages agree with the paper (main text p. 1-9; SI claims C-05 and A-05 cite the SI's own numbering, where the SI p. 3 holds Note 2 and the statement "statistically indistinguishable from the ambient-pressure value"). Figure panels cited (Fig. 1, 2, 3b, 4a, 4b, S2, S3) were read on the page images in Phase 3; Figs. 2, 3b and 4b were read again in this phase (section 2).
- Quotations from outside sources (citations.json): all 23 confirmed quotations were found in the saved source text, as stated in section 1. The three unverified sources carry a quotation only for C-015, which is in the abstract; C-022 and C-023 have none.

## 4. Consistency

For every claim the verdict, severity, confidence and blocked-by list were compared between its scrutiny block (`03_scrutiny/`), the synthesis Appendix A table and `claims.json`. Result: no differences remain for all 43 claims. During drafting, differences were found between the first claim data and the scrutiny blocks for the blocked-by lines of C-03 and the D claims ("none" written in the block against a list in the data); the block lines were corrected to match the data after the judgment was re-read (no verdict affected). The headline flags (C-01, D-05, F-02, G-01, G-02) match between the registry, the synthesis section 9 and `claims.json`, and every headline claim that is Partially Supported is rated Major, as the method requires.

## 5. Defence pass

No claim is Critical; the eleven Major findings were each answered with the strongest reply the authors could make from the paper itself.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-03 | The Pb scale is the standard for Paris-Edinburgh cells, its stated precision is better than 0.3 GPa, and the volumes of different cells need not agree exactly. | yes, in the A-03 block and Methods Topic 1: precision is not disputed, agreement between the Pb scale and the ruby scale is what is not shown; it is not a simple offset (at the nominal 7.7 GPa the a and b axes match 7.2 and 8.2 GPa on the XRD scale and c matches 3.6 GPa; the neutron c at 9.9 GPa is 1.6% above the XRD c at 10 GPa), which points to the powder in the frozen alcohol medium or to the gauge and cannot be settled from the paper. | answered with evidence |
| D-02 | The Kbeta-prime satellite is the established probe of the 3d spin moment, and its use for itinerant and localized contributions is stated in the paper. | yes, in D-02: the weight is a measure of local 3d spin, and the paper's own Discussion states that the XES is also sensitive to covalency; the claim that it tracks the total moment in this metallic ladder rests on no calibration [C-011, C-012, C-013, C-025]. | answered with evidence |
| D-05 | The 80% fall is plotted with error bars and the S/S0 normalisation is stated in the Fig. 3 caption. | yes, in D-05: the 80% is S/S0 at 12-20 GPa, the window and the S0 value are not given, the SI has no XES note, and a fall in S is not a fall in the moment (69% for S0 = 2). The review keeps the narrower form (a fall in the signal) as established. | answered with evidence |
| E-02 | Zero resistance is not reachable in a solid-medium DAC, and an onset at the resistivity maximum is the convention. | yes, in E-02 and Methods Topic 6: the review says so itself [C-001] and does not fault the absence of zero resistance; the point is that the field and current tests used by [C-001] in the same situation are absent and that a 3.5% fall near a maximum is compatible with non-superconducting causes. | answered with evidence |
| E-03 | A 58% fall with an onset at 22 K and a clean normal state is clearly a superconducting transition. | yes, in E-03: it is "suggestive"; the same absences apply, and the pressure is 1.4-2.8 GPa below where other studies find superconductivity. The authors' own caption calls the arrows "the onset of superconductivity". | answered with evidence |
| E-04 | The pattern 7.5 and 8.2 GPa on, 5.5 and 9.8 GPa off is consistent with a narrow superconducting window, and sample and medium dependence are known. | yes, in E-04: one cell and one sample per pressure with no number of runs; the offset to other studies and the absence of superconductivity at 12 GPa are not discussed, and the pressure-scale offset in the transport cell is not checked. | answered with evidence |
| F-01 | The windows overlap by the paper's own definition: midpoints between neighbouring pressures. | yes, in F-01 and Synthesis 3.2.1: the numbers are half-spacings and not uncertainties; the nominal-scale overlap is 0.2 GPa wide, and on the XRD-equivalent scale of the neutron cell there is none. | answered with evidence |
| F-02 | Coexistence over a pressure range is the usual way to argue it from separate measurements on a pressure-tuned system, and the authors say that the two phases coexist, not that they were seen on one crystal. | yes, in F-02: the verdict is Partially Supported, not Unsupported, because the overlap on the nominal scale is real and is compatible with coexistence; it is not shown on one sample, one scale or one cell. Severity is Major, not Critical, because the narrower form (compatible, not shown) stands. | none (verdict already reflects the reply) |
| F-03 | The sentence says the framework "can reconcile", which is a statement about what a model allows, not a test of phase separation. | yes, in F-03: that is what the review says; "without the need to invoke" is an inference that no measurement here supports (no volume-sensitive probe), and phase separation remains open. Severity Major because the sentence disposes of the main alternative to the headline coexistence claim. | answered with evidence |
| G-01 | The authors plot the two quantities on one pressure axis with separate scales, and the ordered moment is constant while the XES signal falls over the same range. | yes, in G-01: the fall to 0.30-0.53 at 5-7 GPa is real (47-70%), but with the paper's own axis alignment the local moment at 7.1 GPa (about 1.2 muB) equals the ordered 1.3(2) muB, and the 80% is at 12-20 GPa where no order is seen; the quantities are also at 300 K and 10-20 K. | answered with evidence |
| G-02 | The paper says "points to" and "supports a scenario" and states that none of the probes is orbital-resolved. | yes, in G-02: the review credits the hedging (section 2, "Done well") and rates the claim Partially Supported for that reason; the headline rule makes it Major because the claim that the dichotomy points to orbital selectivity is the title's conclusion and is compatible with, but not distinguished from, spin-state or covalency effects. | none (verdict already reflects the reply) |

## 6. Corrections made

Corrections found while re-checking the review files in Phases 6 and 7 and their effect. All were made in every file where the item appears.

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "2-4 GPa below other studies" was wider than the recomputed 1.4-3.5 GPa (and 1.4-2.8 GPa for the 8.2 GPa point); "1-2 GPa below the insulator-metal transition" in E-03 compared with the wrong quantity; ref_11 said "2-3 GPa higher" (1.8-2.5) | Replaced with the recomputed ranges and the quantity compared (pressure at which superconductivity is found) | `03_scrutiny/group_E.md`, `05_methods.md`, `04_references/ref_11.md`, `06_synthesis.md` (3.2.2), `claims.json` (E-03 summary) | E-03, E-04 | no |
| 2 | C-022 (reference not found) was listed in the `basis` of H-09, which suggests the verdict rests on it | Removed from the basis; the H-09 block and `ref_18.md` already say the verdict stands on C-010, C-018, C-019 and that the contribution of [18] is unverified | `claims.json` | H-09 | no |
| 3 | A sentence in F-02 attributed to the authors a statement that is not in the paper | Removed; the block quotes only the paper's own words | `03_scrutiny/group_F.md` | F-02 | no |
| 4 | H-07 stated the pressure reached in the earlier neutron work in [C-002] without a check against its text | Checked in the saved full texts and given as 1.93 GPa in [C-002] and 2.6 GPa in [C-003] | `03_scrutiny/group_H.md`, claim data, `claims.json` | H-07 | no |
| 5 | The D-04 literature line did not point to a checked source | Now cites [C-004], read in full text: for BaFe2Se3 the local moment falls to about 8 GPa and is roughly constant above | `03_scrutiny/group_D.md` | D-04 | no |
| 6 | The B-01 alternative sentence and some wording in the E-01, E-03 and E-06 blocks went beyond what the figures and tables show | Reworded to the values read from the figures and tables | `03_scrutiny/group_B.md`, `group_E.md` | B-01, E-01, E-03, E-06 | no |
| 7 | `ref_uncited_zheng2018.md` explained the disagreement between [C-003] and [C-002] without evidence | Now states the disagreement and that its cause is not established | `04_references/ref_uncited_zheng2018.md` | B-04 | no |
| 8 | Block text over the word limit (A-03, D-02, F-01); "Blocked by: none" lines in the C-03 and some D blocks, where the data list is empty | Trimmed; lines removed | `03_scrutiny/group_A.md`, `group_D.md`, `group_F.md`, `group_C.md` | A-03, D-02, F-01, C-03 | no |
| 9 | Synthesis counts: number of reference files, checklist close-out counts (3 comply, 25 depart, 1 insufficient detail), source counts in Appendix C | Recomputed and corrected | `06_synthesis.md`, `05_methods.md` | none | no |
| 10 | Between the first-pass claim data and the final claim set, three ratings were revised on the merits and five claims were added: B-02 raised from Partially Supported (Minor) to Supported (the XRD pair brackets a symmetry change and "near 1 GPa" is a bracket centre, not a located value); A-04 lowered from Major to Minor (the shear evidence is of a supporting detail and no conclusion depends on it); H-05 from Cosmetic to Minor (a mislabelled technique that bears on the comparison with the selenide); the added claims are A-06, E-06, H-07, H-08, H-09 | Recorded in the registry, the blocks, `claims.json` and the synthesis | all review files | B-02, A-04, H-05 | yes, on the merits and before the validator was run; no change was made to satisfy the validator |

Final sweep: after the corrections, a search of every phase file for C-015, C-022 and C-023 and for the sentences that rest on them found them only where they are marked as unverified (A-04 literature line, `ref_44.md`, `ref_18.md`, `ref_23.md`, Phase 1 reference table, synthesis section 6 and Appendix B and C). No source marked as an error is in use as support: the three unverified sources carry no verdict, and no Contradicted or Critical verdict rests on an unverified source (H-06, the only Contradicted claim, rests on C-004, read in full text, and on the paper's own sentence at Discussion p. 6; no claim is Critical).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-015 (ref. [44], Klotz et al. 2009): full text not opened. Rests on it: only the A-04 observation that the abstract lists Daphne 7474 and not 7373 (marked unverified in the block); the A-04 verdict does not depend on it.
- C-022 (ref. [18], Nambu et al.): no record found. Rests on it: the contribution of [18] to H-09; the verdict (Supported) stands on C-010, C-018 and C-019.
- C-023 (ref. [37], Amigo et al. 2021): bibliographic record only. Rests on it: nothing in a claim verdict; used in the Phase 1 reference table.

Limits that do not change the line above: nineteen of the confirmed sources were read at abstract level only, so statements that rest on them carry Medium or Low confidence in the claim blocks; the CCDC and ILL deposits could not be opened (A-05 is Cannot Evaluate); the supplementary information has no XES note.

Validator: `scripts/validate_review.py` on the finished folder reports "OK: review folder is valid" with one warning, the standing reminder that `method.modified` is true and `prompt.md` must hold the full modified instructions; `prompt.md` holds the two changed passages in full and the removal of the technique and claim cards.
