# Verification log

Done in a fresh context: yes (a separate agent that was given the phase files, the output folder and the paper's text, and not the reasoning that produced the review)
Web access: yes (arXiv, export.arxiv.org and Crossref reachable; publisher sites were not tried beyond what the review's Phase 4 reported, and were not needed)

Choices made without asking anyone (the run is automated): the arXiv preprints of Kim [31], Gu [27], Baral [59] and Buccoliero [60] are the versions opened, not the journal versions; abstracts of ACS/Wiley/RSC/AIP papers were read from the Crossref record; a source whose abstract does not contain the practice it is named for stays `unverified` even though the abstract was read; Fig. 5f, 7d-f, 8c,d and S5 panels were re-read at 300-400 dpi in `/root/opr-work/S0048/verify/` (page renders at 400 dpi, panel crops, and a marker-and-curve reading of Fig. 7e).

## 1. Sources

Fourteen sources are cited anywhere in the review (C-001 to C-014); a search of every file found no other outside source and no id used but not listed. Source-level results other than a clean confirmation:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kim et al. (ACS Nano 2022), arXiv:2206.04194 | full_text | error (statement incomplete) | other | The review said the source finds the 4A2 and 2E equilibrium coordinates "very close"; the source says so for the breathing coordinate and adds that a vibrational progression would need a displacement of the 2Eg minimum along another normal coordinate (associated with a mode at 256.6 cm⁻¹). D-05, D-07 and I-5 reworded (status `corrected`). The P/F crossover and the P-band assignment, on which D-03, D-05 and C-05 rest, are confirmed. |
| C-009 | Pandey et al. (ACS AMI 2026) | metadata | could not open | n/a | Record confirmed; no abstract, no preprint. B-10 stays Cannot Evaluate; B-01 and B-05 rest on the paper's Table S1, not on it. |
| C-010 | Balkanski et al. (PRB 1983) | metadata | could not open | n/a | Record confirmed. Benchmark only (B-11, methods); stays marked unverified. |
| C-011 | Granado et al. (PRB 1999) | metadata | could not open | n/a | Record confirmed; no abstract or preprint. Methods Topic 3 only; unverified. |
| C-012 | Lockwood and Cottam (JAP 1988) | abstract | abstract does not carry the stated details | n/a | Abstract supports only that a theory of spin-dependent phonon shifts in antiferromagnets exists; the details in 05_methods stay unverified (wording updated). |
| C-013 | Mugiraneza and Hallas (Commun. Phys. 2022), arXiv:2205.07107 | abstract | abstract does not carry the practice named | n/a | Benchmark for A-04 and methods Topic 4; stays unverified, wording updated to "abstract only". |
| C-014 | Zhang (J. Semicond. 2019) | abstract | abstract does not carry the practice named | n/a | Methods Topic 5 only; unverified. |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources; C-004 to C-007 at abstract level, each confirmed only for what the abstract says, with the review's statement about what the abstract does not say also correct). No source was misattributed in authors, title, venue, year or identifier (`verify_citations.py`: 14 of 14 record matches after the Gu entry was given the preprint's year; the first run flagged C-003 because the preprint is 2019 and the journal volume 2020). No source was nonexistent. Sources at abstract level or metadata only appear in no Critical or Major finding and in no Contradicted verdict as the basis of the verdict: B-05 (Contradicted) and E-07 (Critical) rest on locations in the paper (and, for E-07's alternatives, on C-002, full text). B-06 and B-07 (Major) cite C-004 (abstract) only for the statement that its abstract links anomalous Raman shifts to lattice parameters, and the review words the b-axis statement as unverified.

## 2. Numbers

All recomputed with a script (constants: 1 meV = 8.0655 cm⁻¹, hc = 1239.84 eV nm).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06 | 29 meV = 233.9 cm⁻¹; 29 ± 3 meV = 234 ± 25 cm⁻¹ | 233.9; 210-258 cm⁻¹ | 29 × 8.0655 = 233.9; 26 × 8.0655 = 209.7; 32 × 8.0655 = 258.1 | yes |
| D-06 | A5 (266.5 cm⁻¹) = 33 meV and lies in the 29 ± 3 meV range | 33.04 meV, outside (limit 32 meV) | 266.5 / 8.0655 | no: A5 is outside; fixed. A4 215 → 26.7 meV, B4 231 → 28.6, B5 255 → 31.6 are inside |
| D-06 | Kim: 32 meV ↔ 256.6 cm⁻¹ | 258.1 cm⁻¹ for 32 meV; 31.8 meV for 256.6 | | yes |
| D-03 / D-04 | components 35 nm FWHM ≈ 50 meV; 29 meV ≈ 20 nm; 915 and 978 nm are 87 meV apart; 100 nm FWHM ≈ 150 meV | 50.2 meV; 19.8-20.7 nm at 920-940 nm; 87.3 meV; 130-148 meV (at 978 and 915 nm) | ΔE = 1239.84 Δλ / λ² | yes except "≈ 150 meV", now "≈ 130-150 meV" |
| D-07 | Δr = 0.035 Å (S = 0.8), 0.019 Å (S = 0.23); change ≈ 0.016 Å | 0.0347 Å, 0.0186 Å, 0.0161 Å | Δr = sqrt(2ħS/(6mω)), ħω = 29 meV → ω = 4.406×10¹³ s⁻¹, m = 32 amu | yes. The review's "about 1-1.5% of a 2.4 Å bond" is 0.78-1.45%: now "0.8-1.5%" |
| D-07 | 0.1-0.15% lattice change ≈ 0.004 Å, 4-5 times smaller | 0.0036 Å; 0.016/0.0036 = 4.4; 0.019/0.0036 = 5.3 | | yes |
| D-07 note | printed S = K(ΔQ)²/2ħω with ΔQ = √(6m)Δr is not dimensionless as printed | the review's S = 6mωΔr²/2ħ is the dimensionally consistent form | | yes, the estimate uses the consistent form (assumption stated) |
| E-07 | 2 nm next to the interface = 0.04-1.5% of the In2Se3 Raman signal (1.5, 0.7, 0.04% at α = 3×10⁴, 10⁵, 3×10⁵ cm⁻¹) | 1.55%, 0.70%, 0.040% | fraction = [e^(-2α(L-2)) - e^(-2αL)] / [1 - e^(-2αL)], L = 96 nm, α in nm⁻¹ | yes. Added: a 0.2 cm⁻¹ line shift from that layer would need an interface shift of 13, 29 and 496 cm⁻¹ |
| E-04 / E-07 | departures "0.1-0.2%" of the frequency | 0.13/27.8 = 0.47%; 0.2/93.7 = 0.21%; 0.1/105 = 0.10% | | no: 0.1-0.5%; fixed |
| B-06 | Δω = γG ω ΔV/V, γG = 1-3, ΔV/V = 3×10⁻⁴-3×10⁻³: 0.03-0.8 cm⁻¹ for ω = 86-183 and 0.2-5 for ω = 410-607; observed shifts "lie in this range for every mode" | 0.026-1.65 and 0.12-5.5. By mode: B1 0.03-0.76 (obs. 0.31), B3 0.05-1.40 (0.6), A8 0.12-3.7 (0.62), A9 0.16-4.7 (0.65), A11 0.18-5.5 (2.0) inside; A3 0.05-1.6 (3.9) outside by 2.4 times | ω from Table 1 / S1 (84.8, 155, 177.4, 407, 519, 607.6 cm⁻¹) | no: ranges and the A3 statement corrected. All departures above TN (≤ 0.3 cm⁻¹) are inside; the A3 low-temperature shift is not, which points to a direct spin-phonon term below TN and does not bear on persistence to T*. B-06 verdict unchanged |
| C-02 | 0.1 µA × 13.6 MΩ | 1.36 V | | yes |
| C-01 (random) | R from 2.5 MΩ (270 K) to 13.6 MΩ (45 K), "about a factor of 5" | 5.4 | | yes |
| C-03 (random) | photocurrent falls by a factor of 3 between 150 and 50 K | 4.6×10⁻⁵ / 1.45×10⁻⁵ = 3.2 | | yes |
| G-07 (random) | 100 K is 2.7 TN (TN = 37 K); T* = 3 TN in the summary | 2.70; 120/38 = 3.2 | | yes |
| D-04 (random) | S step 0.81 → 0.23 between 140 and 170 K | step 0.58, no point between | read from the 300 dpi crop of Fig. 5f | yes |

Figure values re-read at 300-400 dpi (crops in `/root/opr-work/S0048/verify/`):

- Fig. S5 (B-01, B-05): A5, B6, A7, B7 follow their curves to ≈ 40-60 K (offsets ≤ 0.05 cm⁻¹). A4 (217.45-217.5 vs a flat curve at 217.68, from ≈ 100-120 K, ≈ 0.2 at 40-60 K), A10 (544.2-544.3 vs 544.42) and B5 (259.1-259.25 vs 259.42, a third P-S mode "In-plane P-S symmetric motion", which the review had not listed) all depart by ≈ 0.15-0.2 cm⁻¹. The review's "depart at ≈ 120 K by ≈ 0.2" overstated the onset (the 120 K points are on the curves; the departures are resolved from ≈ 100 K); reworded. Agrees in substance; B5 added.
- Fig. 5f: S = 0.81 at 140 K and 0.23 at 170 K, no point between; the 40 K sub-peaks at 912, 935, 960 and 983 nm are 22-25 nm apart (30-35 meV); at 120 K 0-0 and 0-1 are 20 nm apart (29 meV). Agrees.
- Fig. 7d-f (E-04, E-05, E-07): pixel-level reading of 7e: data are 0.21-0.26 cm⁻¹ below the curve at 20-90 K (error bars ≈ 0.03-0.05) and 0.08-0.17 below it at 130-290 K. For 7d the offset is 0.07-0.14 (± 0.05-0.1), for 7f ≈ 0.1. The review's "0.1-0.2 below ≈ 40 K" fits 7d and 7f; for 7e the offset reaches to ≈ 90 K and the high-temperature points sit 0.1 below the curve too, so the review's reading of E-05 ("within the scatter") understated the 40-90 K offset. E-05 changed from Unsupported to Partially Supported (Minor); no effect on E-07.
- Fig. 8c,d (E-06, E-08): FWHM excess of 0.5-0.8 cm⁻¹ at 10-30 K and 0.2-0.9 at 40-90 K for the 90 cm⁻¹ mode (errors ± 0.15-0.3), and 0.1-0.4 for the 104 cm⁻¹ mode (± 0.1); the T* line is at 110 K. Agrees with E-06.

## 3. Quotations

`build_claims.py --paper` matched 55 of 57 claim texts exactly and one (F-05) when numbers and symbols are ignored; one (C-09) was not found. By hand: F-05 reads "we establish robust multifunctional correlations in the van der Waals antiferromagnet CrPS₄ in the form of spin–lattice–electron coupling that persists far above the Néel ordering temperature" (p. 15; subscript and dash differences only); C-09 is on p. 22 as "This modification at the Cr L- edge with temperature confirms local structural distortion in the CrS6 octahedra in CrPS4." (the extraction splits "L-edge"; verbatim). Both correct and located.

All 188 quoted strings of three or more words in the registry, scrutiny blocks, reference files, methods and synthesis were also compared with the paper's text and the saved texts of [31], [27], [59] and [60]: the 47 that the plain match could not find were checked by hand. Most were artefacts (quote marks paired across a sentence, two-column interleaving in the source PDFs, symbols, line-break hyphens) or abstracts read from Crossref (C-004 to C-007), which were re-read in this run and match. Real defects, all fixed: (1) ref_29 quoted "takes as input" where the abstract says "take as input the lattice parameters determined from temperature-dependent X-ray diffraction measurements"; (2) ref_30 put in quotation marks a paraphrase of the paper ("change in slope of the absorption edge around 120-140 K"; the paper says the absorption edge "exhibits a change in the slope of its temperature dependence around 120-140 K"); (3) the heading of I-3 in the synthesis quoted "Only CrS6 modes respond at T*", which is not the paper's wording (the paper: "only phonon modes involving CrS6 octahedral vibration showed strong changes at T*"). No claim text was mislocated. Quotations from outside sources that were not matchable mechanically (Crossref abstracts of C-004 to C-007, C-012 to C-014) were read from the records fetched in this run.

## 4. Consistency

After the repairs, verdict, severity, confidence and tier of every one of the 57 claims are identical in the scrutiny blocks, Appendix A of the synthesis and `claims.json` (checked by a script comparing the table rows with `claims.json`; `build_claims.py` reports 0 problems). Differences found before the repairs: none between files; the changes below were made in all three places. The group E summary line (verdict counts) was updated for E-05. Headline claims (10) obey the headline rule: E-07 Unsupported/Critical; B-06, B-07, C-05, D-05, E-08, F-01, F-03, F-05 Partially Supported/Major; C-04 Supported. The §9 table of headline assessments is unchanged.

## 5. Defence pass

The rubric's tests were applied to each finding again, without the first rating.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 (Critical) | The isolated In2Se3 flake, measured in the same run, follows its curves; only the stack departs, so the only difference is CrPS4; a strain route is itself an influence of CrPS4 | partly (strain listed as an alternative; no explicit reply) | answered with evidence (reply added to the E-07 block, I-1 sharpened) | p. 12 states the mechanism as a "proximity effect induced by CrPS4 magnetic anomalies" and "spin correlation of a magnetic layer via interlayer coupling", which a strain route is not; Fig. 6a and Fig. 7a-f: isolated and overlap regions differ in substrate; one stack (p. 11-12). Severity stays Critical: the evidence supports only "one stack differs from one isolated flake by 0.1-0.3 cm⁻¹ and 0.2-1 cm⁻¹ in width", which is not a demonstration of influence. |
| B-01 (Major) | The text names only B1, B3, B4, A3 as Cr-S and A8, A9 as P-S; those behave as stated | yes (B-01 block) | none | p. 5 and Table S1 give A4, B5, A10 as P-S and A5, B6 as Cr-S octahedra; the selectivity the paper draws (distortion "in CrS6 octahedra") rests on the whole assignment. Major kept: the selectivity conclusion must be narrowed. |
| B-05 (Major, Contradicted) | "Strong" refers to A3 and the Cr-S modes; the P-S modes move only 0.2 cm⁻¹ | partly | answered with evidence (reply added); confidence lowered High → Medium because "strong" is not quantified and the offsets are read off plots to ± 0.05 cm⁻¹ | Fig. S5: A4, B5, A10 depart by 0.15-0.2 cm⁻¹ while B1, B3, B4 depart by 0.1-0.3 at T* (Fig. S6), A5 and B6 not at all. Verdict stays Contradicted (basis: location in the paper), severity Major. |
| B-06 (Major, headline, Partially Supported) | 9 of 15 modes depart; the scatter is 0.05 cm⁻¹; an independent PDF study finds correlations to 100 K | yes | none; the lattice-shift estimate was corrected (A3 outside the range) without changing the verdict | p. 5-6, Fig. 2, S5, S6: departures resolved from ≈ 100 K, no volume term in Eq. 1-2; the narrower statement that stands is in the block. |
| B-07 (Major, headline) | XAS at low T, the b-axis anomaly of [29] and the Raman departures together indicate a distortion | yes | none | p. 5, 14, 22: XAS at two temperatures with "~100 K" expected, b-axis statement unverified (C-004 abstract), no diffraction or EXAFS in the paper. |
| C-05 (Major, headline) | In Fig. 4b the T* marker is at ≈ 148 K and the photocurrent peaks at 150-200 K then falls: a change at T* | yes | none | Fig. 4b, S7: 12 points, none between 100 and 150 K, two-probe, non-linear I-V; the T* markers differ between panels. |
| C-09 (Major) | The L-edge differs between RT and low T; the paper calls it subtle and cites [60, 61] for the causes | yes | none | p. 15 (list of causes of line-shape change), p. 22 (the temperature is "expected"), Fig. S8: two curves; C-008 supports only the general statement. Major kept: it is the only local structural probe behind B-07. |
| D-03 (Major) | S = I(0-1)/I(0-0) is the usual estimate; the fits are shown | yes | none | Fig. 5c,e,f: 87 meV between the 300 K components against 29 meV at 120 K; Kim [C-001]: P negligible above 150 K. |
| D-05 (Major, headline) | The progression sets in below T*, as the abstract says | yes | none (the literature statement reworded, see C-001) | Fig. 5b,c, S11 and [C-001] (P/F crossover 100-150 K, progression an assumption). |
| D-06 (Major) | B4 at 231 cm⁻¹ (28.6 meV) is the mode nearest the 120 K spacing | no | answered with evidence (reply added); range corrected (A5 is outside 29 ± 3 meV) | Fig. 5b,c: 40 K spacing 30-35 meV; Table S1: A4, B5 within ± 3 meV; p. 15: formula is for a breathing coordinate; B4 is shear, B symmetry. Major kept: "confirming" is not met. |
| D-07 (Major) | The formula S = K(ΔQ)²/2ħω links S to Δr, and S rises below T* | yes | wording corrected (the source [31] places the displacement along a non-breathing coordinate if the progression is real); verdict unchanged | p. 15: no value of Δr, no structural measurement; the implied 0.02-0.035 Å is an order-of-magnitude estimate with stated assumptions. |
| E-08 (Major, headline) | The linewidth excess of 0.2-1 cm⁻¹ below ≈ 100 K is 2-5 times its error bars and absent in the isolated flake | yes | none | Fig. 8c,d; one stack; the T* line is at 110 K; the frequency departure is at TN (p. 12: "marginal" at T*). |
| E-09 (Major) | Follows from the results of the heterostructure | yes (blocked by E-07) | none; severity re-tested: if the finding is right, the Conclusion sentence (p. 16) must be weakened, which is the Major test, though it adds no gap beyond E-07 and B-07 | p. 16; E-07, B-07. |
| F-01 (Major, headline) | Five probes change in the same 100-170 K window | yes | none | Figs 1f, 2-5: markers 110-148 K and a step at 140-170 K; independent support for a magnetic scale to ≈ 100 K [C-002]. |
| F-02 (Major) | The text says "suggest", and [59] supports correlations | yes | none | p. 15 ("unequivocally suggest"); B-05, B-07, C-09. |
| F-03 (Major, headline) | The chain is stated as "indicate", not "prove" | yes | none | Abstract and Sec. 5: no structural, field-dependent or control measurement. |
| F-05 (Major, headline) | "Establish ... robust" is the summary of Secs 3-5 | yes | none | Secs 3-5, Conclusion p. 15: single crystals, one stack, T* by eye. |

No severity was lowered and no verdict was raised in the defence pass. One verdict changed for a measurement reason (E-05), one confidence changed (B-05).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 lattice-shift ranges (0.03-0.8 and 0.2-5 cm⁻¹) mis-computed; "lie in this range for every mode" is false for A3 | Ranges 0.03-1.7 and 0.12-5.5 cm⁻¹, mode-by-mode table, A3 (3.9 vs 1.6 cm⁻¹) stated as outside; above-TN departures all inside | 03_scrutiny/group_B.md, 06_synthesis.md (I-2) | B-06 | no |
| 2 | B5 (a third P-S mode) departs like A4 and A10 and was not listed; onset "at ≈ 120 K" overstated | B5 added; onset "from ≈ 100-120 K, ≈ 0.15-0.2 cm⁻¹ at 40-90 K"; 8 → 9 of 15 modes | group_B.md, 06_synthesis.md (I-3), ref_28.md | B-01, B-05, B-06 | no |
| 3 | B-05 confidence "High" although "strong" is unquantified and the offsets are read off plots | Confidence Medium; reply added | group_B.md, 06_synthesis.md (App. A), claims.json | B-05 | confidence only |
| 4 | Kim et al. [31] described as stating near-equal equilibrium coordinates, without the qualifier and the source's own displaced-coordinate inference | Reworded; C-001 `corrected` | group_D.md (D-05, D-06, D-07), 06_synthesis.md (I-5, §6), ref_31 unchanged (it already had the qualifier), citations.json | D-05, D-06, D-07 | no |
| 5 | D-06: A5 (33 meV) listed inside 29 ± 3 meV; "assign" for Kim's "associate"; no reply to the B4 match | Range stated as 210-258 cm⁻¹ (A4, B4, B5), A5 matches the 40 K spacing; wording and reply added | group_D.md | D-06 | no |
| 6 | D-07 "1-1.5%" of the bond; D-03 "≈ 150 meV" | "0.8-1.5%"; "≈ 130-150 meV" | group_D.md | D-03, D-07 | no |
| 7 | Departures "0.1-0.2 cm⁻¹ / 0.1-0.2%" in the heterostructure; 94 cm⁻¹ offset thought confined to below 40 K | 0.1-0.3 cm⁻¹ and 0.1-0.5%; offset to ≈ 90 K for the 94 cm⁻¹ mode; interface-shift requirement added; reply added | group_E.md, 06_synthesis.md (summary, I-1) | E-04, E-07, E-08 | no |
| 8 | E-05 judged "within the scatter" | Partially Supported (Minor): offset begins near 90-110 K | group_E.md, 06_synthesis.md (App. A), claims.json | E-05 | yes (Unsupported → Partially Supported) |
| 9 | C-008 recorded as metadata, "not read in full"; C-012, C-013, C-014 recorded as metadata though their abstracts can be read | Access raised to abstract; statements limited to what the abstracts carry | ref_60.md, group_C.md (C-08), 05_methods.md, group_A.md (A-04), citations.json | C-08, A-04 | no |
| 10 | Quotation defects (see §3) | Fixed | ref_29.md, ref_30.md, 06_synthesis.md (I-3 heading) | G-01, G-04, B-05 | no |
| 11 | Appendix B listed C-004 to C-008 and C-012 to C-014 with statuses not matching the sources actually opened; Appendix C and §6 out of date | Rewritten | 06_synthesis.md (§6, App. B, App. C) | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded statements (the "A4 and A10 only" wording, "0.03-0.8 cm⁻¹", "0.1-0.2%", "nearly equal equilibrium coordinates", "A5 inside 29 ± 3 meV", "8 of 15"), other than the quoted first-draft values recorded inside B-06 and B-01 for the audit trail and `00_extraction.md`, which is the Phase 0 record and was left as written. No source marked as an error (C-001 before correction) is still used in its earlier wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (B-10 and the Table S1 assignments it would check; the verdicts of B-01 and B-05 do not rest on it); C-010 (B-11 and methods Topic 2); C-011 and C-012 (methods Topic 3); C-013 (A-04 benchmark, methods Topic 4); C-014 (methods Topic 5). That is seven statements in the review (three claim blocks and four methods passages) phrased as unverified. Separately, four claims about what the paper's references [29] and [30] contain (G-01, G-04, G-05, G-06) are Cannot Evaluate, because only the abstracts of C-004 and C-005 could be read.

Final verdict counts (57 claims): Supported 13, Partially Supported 27, Unsupported 11, Contradicted 1, Cannot Evaluate 5. Severity: Critical 1, Major 16, Minor 27, none 13.

Files for the run owner: `run.json` was not touched; its `review.finished` is 2026-12-18 while this phase ran on 2026-12-19, and `review.citation_verification` is `partial`, which agrees with the synthesis and `citations.json`.
