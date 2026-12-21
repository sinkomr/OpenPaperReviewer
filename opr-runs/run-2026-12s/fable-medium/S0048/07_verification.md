# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, and not the reasoning that produced the review)
Web access: yes (through a proxy; arXiv, Crossref and Semantic Scholar were reachable, the publisher pages of the American Physical Society, PLOS and the BIPM were not)

Mechanical checks, run first: `verify_citations.py` reported 14 of 14 records as matching (15 of 15 after C-015 was added); `build_claims.py` matched 37 of 39 claim texts exactly and reported B-04 and C-04 as not found. Both were checked by hand and are verbatim: each is broken across a line at a hyphen in the paper's text ("Temperature-/dependent", p. 1; "T-/independent", p. 15).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Balkanski et al., Phys. Rev. B 28, 1928 (1983) | metadata | could not open (publisher page 403; no abstract in Crossref or Semantic Scholar) | — | stays unverified; B-02 does not rest on it (the meaning of ω is taken from Eq. 1 as the paper prints it) |
| C-009 | Granado et al., Phys. Rev. B 60, 11879 (1999) | metadata | could not open (publisher page 403; no abstract in the indexed records) | — | stays unverified; used only as the named source of a standard formula in B-05 (Minor) |
| C-010 | JCGM 100:2008 | metadata | could not open (host not reachable from this session) | — | stays unverified; checklist benchmark only |
| C-013 | Ioannidis, PLoS Med. 2, e124 (2005) | metadata | could not open (host not reachable from this session) | — | stays unverified; checklist benchmark only |
| C-015 | Kim et al., J. Phys. Chem. C 125, 2691 (2021), the paper's [41] | metadata | record confirmed; text not opened | — | added to the table in this phase because Phase 1 names its record check; nothing rests on it |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-012, C-014 (10 sources).

What was opened in this phase, and what it showed:

- C-004 ([29], Fąs et al.): full text of the arXiv version 2407.17912v1. It reports that b decreases on warming, "reaching a minimum at 140 K", and attributes the anisotropic expansion to "an interplay of magnetostriction, lattice dynamics and/or crystal electric field effects". The review had recorded the b-axis anomaly as unverified; it is now confirmed, at 140 K where the paper says about 130 K. The source does not describe a distortion of the CrS6 octahedra. The quotation the review used ("This allows the impact of spin ordering … some of them") is in the abstract of the published version (Semantic Scholar record); the arXiv version words that sentence slightly differently.
- C-003 ([31], Kim et al.): full text of the arXiv version 2206.04194. The recorded quotation is in the published abstract. The full text adds that on cooling to 100 K "the broad PL band (denoted as F) at 1.13 eV almost disappeared, and a multi-peak band (denoted as P) emerged at ~1.3 eV", that phosphorescence is "negligible above 150 K", and that the progression (spacing about 32 meV) is associated with B7 at 256.6 cm⁻¹. This supports the alternative the review raises under D-02 and D-03 more strongly than the abstract did. The figure of 130 K that the paper attributes to this source was not found in the text.
- C-002 ([52], Pei et al.): full text of the arXiv version 1602.08174. The recorded quotation is in the published abstract (Crossref). The activation energy of 0.166 eV was fitted between 175 and 300 K, which overlaps the 150-270 K interval the review uses for the comparison.
- C-005 ([59], Baral et al.): full text of the arXiv PDF. The recorded quotation is in the abstract; the text adds that the chain neighbours "remain ferromagnetically correlated to 100 K".
- C-007 ([28], Pandey et al.): abstract (Semantic Scholar record); raised from unverified to confirmed for the statement that it reports phonon anomalies tied to magnetic ordering. The mode assignments of Table S1 were not checked.
- C-011, C-012: abstracts (Crossref records); raised from unverified to confirmed as checklist benchmarks.
- C-006, C-008, C-014: recorded quotations found in the abstracts (Crossref, Semantic Scholar, arXiv API).

The arXiv versions of C-002, C-003 and C-004 can differ from the published versions; this is stated in Appendix C of the synthesis.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-1: mean linewidth difference, 104 cm⁻¹ | +0.04 cm⁻¹ | +0.043 | (0.06 − 0.01 − 0.07 + 0.03 + 0.19 + 0.04 + 0.03 + 0.07)/8 = 0.34/8 | yes |
| E-05, I-1: mean linewidth difference, 90 cm⁻¹ | +0.05 cm⁻¹ | +0.051 | (−0.15 + 0.09 − 0.14 + 0.41 + 0.02 − 0.12 + 0.32 − 0.02)/8 = 0.41/8 | yes |
| E-05: Eq. 2 ratio Γ(290 K)/Γ(5 K) for a 104 cm⁻¹ mode | 8.0 | 7.8 | ħω/2k = 104/(2 × 0.695) = 74.8 K; 1 + 2/(e^(74.8/290) − 1) = 1 + 2/0.294 = 7.79 | no; corrected to 7.8 (the argument is unchanged: the drawn curves give 2.3 and 3.1) |
| E-03: thermal factors for 104 cm⁻¹ | 0.36 at 40 K, 6.8 at 290 K | 0.364, 6.79 | 2/(e^(74.8/40) − 1) = 2/5.49; 2/(e^(0.258) − 1) = 2/0.294 | yes |
| E-04: shift between 290 and 10 K, 27 cm⁻¹ mode | 1.05 against 1.33 cm⁻¹ | 1.00 against 1.32 | 27.71 − 26.71; 27.75 − 26.43 (the review's own readings) | no; corrected |
| E-04, E-06, E-02, I-1: 27 and 104 cm⁻¹ frequencies agree "within ± 0.07" at 10-40 K | ± 0.07 cm⁻¹ | −0.07 to +0.09 | from the review's own list in `00_extraction.md`: 104 cm⁻¹ mode 105.21 − 105.28, 105.27 − 105.23, 105.25 − 105.16, 105.23 − 105.14 | no; corrected to "about ± 0.1" (see the defence pass for what this changes) |
| E-07: share of signal from the interfacial layers | 1-2% | 1.0-2.1% | 1/96, 2/96 | yes |
| B-02: thermal factor for B1 (84.8 cm⁻¹) | 3.02 at 120 K, 8.54 at 290 K | 3.02, 8.54 | 84.8/(2 × 0.695) = 61.0 K; 2/(e^(61.0/120) − 1) = 2/0.6625; 2/(e^(61.0/290) − 1) = 2/0.2341 | yes |
| B-02: A and the rise Eq. 1 requires below 120 K | 0.054 cm⁻¹; 0.16 cm⁻¹ | 0.0542; 0.164 | 0.299/(8.54 − 3.02); 0.0542 × 3.02 | yes |
| B-02: Eq. 2 ratios | 9.5 (B1), 2.15 (A8), 1.76 (A9) | 9.54, 2.15, 1.76 | 1 + 8.54; 407/1.39 = 292.8 K, 1 + 2/(e^(1.010) − 1); 519/1.39 = 373.4 K, 1 + 2/(e^(1.288) − 1) | yes |
| B-02: free frequency needed for the B1 curve | about 1360 cm⁻¹ | about 1400 (1300-1500) | drops of the drawn curve from 5 K: 0.059 at 200 K and 0.301 at 290 K (my readings); (e^(x/200) − 1)/(e^(x/290) − 1) = 5.1 gives x ≈ 1030 K, ω = 2 × 0.695 × 1030 | yes, within the reading uncertainty |
| C-04, I-5: effective activation energy | 0.036 eV | 0.0356 eV | 8.617 × 10⁻⁵ × ln(3.4)/(1/150 − 1/270) = 8.617 × 10⁻⁵ × 1.224/0.002963 | yes; the synthesis attached it to the 270-40 K interval, corrected to 150-270 K |
| C-04: factor for 0.166 eV between 270 and 150 K | about 300 | 301 | exp(1926 K × 0.002963 K⁻¹) = e^5.71 | yes |
| C-01 (random): Curie constant and moment | 5.2 × 10⁻⁴ emu K/(g Oe); 0.11 emu K/mol; 0.94 μB | 5.22 × 10⁻⁴; 0.110; 0.94 | 235/(4.5 × 10⁵); × 211.2; √(8 × 0.110) | yes |
| D-04 (random): 29 meV in wavenumbers | 234 cm⁻¹ | 233.9 | 29 × 8.0655 | yes |
| B-05 (random): −λS² for A3, A11, A6 | 3.09, 1.69, 1.10 cm⁻¹ | 3.09, 1.69, 1.10 | 1.375, 0.75, 0.49 × 2.25 | yes |
| C-04 (random): rise of R between 270 and 40 K | 5.4 | 5.4 | 13.5/2.5 | yes |

Figure readings re-taken on 300 dpi crops (calibrated on two axis ticks per panel; my reading uncertainty is about 0.02 cm⁻¹):

| Figure | Quantity | Review's value | My reading | Agrees? |
|---|---|---|---|---|
| Fig. 8b (isolated, 104 cm⁻¹ width) | 10, 20, 30, 40, 50, 70, 90, 110, 290 K | 1.12, 1.18, 1.17, 1.20, 1.08, 1.31, 1.33, 1.41, 2.59 | 1.12, 1.18, 1.17, 1.20, 1.08, 1.31, 1.33, 1.41, 2.60 | yes |
| Fig. 8d (heterostructure, 104 cm⁻¹ width) | 10, 15, 20, 25, 30, 40, 50, 70, 90, 110 K; curve at 5 K | 1.18, 0.98, 1.17, 0.92, 1.10, 1.23, 1.27, 1.35, 1.36, 1.48; 0.87 | 1.19, 0.98, 1.18, 0.92, 1.10, 1.23, 1.28, 1.35, 1.36, 1.47; 0.86 | yes |
| Fig. 8b, d above 110 K | not tabulated in the review | — | heterostructure against isolated: 1.65/1.62 (130 K), 1.65/1.56 (150 K), 1.82/1.78 (170 K), 1.93/1.84 (200 K), 2.20/2.07 (220 K), 2.46/2.33 (250 K), 2.50/2.60 (290 K) | new: the 104 cm⁻¹ widths agree within 0.15 cm⁻¹ at all temperatures; added to E-05 and I-1 |
| Fig. 7c (isolated, 104 cm⁻¹) | 10, 20, 30, 40, 290 K | 105.28, 105.23, 105.16, 105.14, 103.63 | 105.28, 105.23, 105.16, 105.15, 103.64 | yes |
| Fig. 7f (heterostructure, 104 cm⁻¹) | 10, 15, 20, 25, 30, 40, 290 K; curve at 5 K | 105.21, 105.22, 105.27, 105.32, 105.25, 105.23, 103.90; 105.34 | 105.22, 105.22, 105.27, 105.32, 105.26, 105.24, 103.90; 105.34 | yes |
| Fig. 7a (isolated, 27 cm⁻¹) | 10, 20, 30, 290 K | 27.75, 27.77, 27.72, 26.43 | 27.75, 27.77, 27.72, 26.43 (and 27.68 at 40 K) | yes |
| Fig. 7d (heterostructure, 27 cm⁻¹) | 10 to 40 K; 290 K; curve at 5 K | 27.71, 27.73, 27.78, 27.74, 27.79, 27.74; 26.71; 27.86 | 27.71, 27.73, 27.78, 27.73, 27.79, 27.73; 26.71; 27.86 | yes |
| Fig. 7b, e (90 cm⁻¹) | 10, 20, 290 K isolated; 10, 30, 40, 290 K heterostructure | 93.43, 93.46, 89.55; 93.78, 93.79, 93.53, 90.15 | 93.43, 93.46, 89.55; 93.78, 93.79, 93.53, 90.15; difference 0.24 to 0.60 at all temperatures | yes |
| Fig. 2a (B1 curve) | 120 K, 290 K, 5 K | 85.898, 85.599, rise of 0.002 below 120 K | 85.90, 85.60, flat below 120 K | yes |
| Fig. 3a (B1 width curve) | 5 K, 290 K | 0.57, 1.43 | 0.57, 1.44 | yes |
| Fig. S5 (A4, A5, A10), looked at at 110 dpi only | A4 and A10 below their curves under about 100 K; A5 on its curve | — | the same: A4 about 0.2 cm⁻¹ and A10 about 0.15-0.2 cm⁻¹ below flat curves; A5 follows its curve | yes |
| Fig. 4a, b and Fig. 5f, looked at at 90 dpi only | T* lines at about 133 and 150 K; no photocurrent point between 100 and 150 K; S of 0.72-0.88 up to 140 K and 0.23-0.38 from 170 K | — | the same | yes |

## 3. Quotations

All 39 claim texts were matched mechanically against `paper_plain.txt` (37 exact; B-04 and C-04 verbatim by hand, see above). Every quoted string in the blocks of the Critical and Major claims (E-04 to E-07, B-01, B-02, B-04, B-09, C-05, D-02, D-03, F-01, F-02) and in sections 1 to 3 of the synthesis was matched against the paper's text after normalising sub- and superscripts and line breaks. Not verbatim, and corrected:

- F-01 block: "Driven by short-range spin correlation" was a rearrangement of the paper's words; replaced by "short-range spin correlation-driven".
- Synthesis I-3: "phonon anomalies set in near 110 K" and "spin-phonon coupling persists to T*" were the review's paraphrases set in quotation marks; the first now stands without quotation marks and the second reads "spin-phonon coupling persisting up to T*" (abstract, p. 1).

Not matched and left as they are: "any underlayer" in E-06 (the review's own phrase, not a quotation from the paper), and the quotations from outside sources, each of which was found in the source's abstract or full text (section 1). Quotations in the other blocks were not checked beyond the claim texts.

## 4. Consistency

After the repairs, a script compared the verdict, severity and confidence of all 39 claims in their scrutiny blocks, in Appendix A of the synthesis and in `claims.json`: no differences. Each of the 13 Critical or Major claims appears in exactly one issue heading of section 3 (I-1: E-04, E-05, E-06, E-07; I-2: B-01, B-02; I-3: B-04, B-09, F-01, F-02; I-4: D-02, D-03; I-5: C-05). Before the repairs the three tables agreed with one another; the three changes of this phase (B-09 verdict, F-03 and F-06 confidence) were made in the blocks and in Appendix A, and `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | The same procedure was applied to both samples (caption of Fig. 7: the fit holds "over the whole temperature range" for the isolated flake); the heterostructure points leave their curve at TN and T*; and in Fig. 7c, f the 104 cm⁻¹ mode keeps hardening down to 10 K on SiO2 but turns over below 25 K on CrPS4. | In part. The direct comparison of the data answers the first two points and my readings confirm it (linewidths of both modes agree below 110 K, those of the 104 cm⁻¹ mode at all temperatures; the 27 and 90 cm⁻¹ frequencies flatten alike). The third point was not answered: the review said the frequencies agree "within ± 0.07" and that no quantity differs by more than the error bars, which its own readings do not bear out for the 104 cm⁻¹ mode (difference from +0.09 at 30-40 K to −0.07 at 10 K, error bars about 0.03). | answered with evidence; statement corrected in E-04, E-06, E-02 and I-1. Verdict and severity unchanged: the residual is 0.15 cm⁻¹ in one of three modes in one run, of the size of the scatter between neighbouring points (the heterostructure point at 90 K lies 0.1 cm⁻¹ off its neighbours), it is not shared by the other modes or by either linewidth, the paper does not offer it as evidence, and the half of the claim about T* (linewidths) has nothing left. Re-rated on the rubric: a headline claim with no narrower form that its evidence supports is Critical. Basis: Figs. 7 and 8 of the paper. | — |
| E-07 (Critical) | An interfacial strain or magnetoelastic effect can act on the whole flake; the room-temperature shift shows the layers are coupled. | yes: blocked by E-06; no control separates magnetism from the substrate; the 0.3 cm⁻¹ shift is absent at low temperature (E-02); thickness estimate. | none. Re-rated: Critical (headline, premise not shown). | — |
| E-04 (Major) | The claim is literally true: the points do fall below the drawn curves below 30-40 K. | yes: that narrower statement is the stated strongest reading, and the comparison with the control is the objection. Two errors in the block were found: the heterostructure curves were said to have a steeper high-temperature slope (they are shallower: 1.00 against 1.32 cm⁻¹ total shift for the 27 cm⁻¹ mode), and "both data sets flatten in the same way" does not hold for the 104 cm⁻¹ mode. | answered with evidence; block corrected. Verdict Partially Supported and severity Major unchanged. | — |
| E-05 (Major) | Equally literal: the heterostructure widths lie above the green curves below 110 K. | yes: the table shows the two samples have the same widths; the claim is the contrast with the isolated flake, and no narrower form of that contrast survives (unlike E-04, where one mode keeps a residual). My readings add that the 104 cm⁻¹ widths agree at all temperatures. One number corrected (8.0 to 7.8). | none to verdict (Unsupported) or severity (Major). | — |
| B-01 (Major) | The sentence names A8 and A9 only, and Sec. 5 says only that CrS6 modes showed "strong" changes; the P-S deviations in Fig. S5 are small. | yes: A4 and A10 deviate by about 0.2 cm⁻¹ from about 100 K, which is the size of the B4 anomaly that the paper counts, and A5 (Cr-S breathing) shows nothing; I confirmed this on Fig. S5. | none. Re-rated: Major, because the conclusion that only CrS6 modes respond at T* (Sec. 5, p. 14) has to be narrowed to a tendency. | — |
| B-02 (Major) | ω and A are fit parameters, as is usual for an empirical anharmonic baseline, and the large anomalies do not depend on it. | yes for the second point. For the first, the review's free-frequency fit already allows it; I add that even then the two curves of one mode are inconsistent: the B1 width curve (ratio 2.5) needs ω = 2 × 0.695 × 290 × ln(1 + 2/1.5) = 341 cm⁻¹, the B1 frequency curve about 1400 cm⁻¹. | answered with evidence (this log); verdict and severity unchanged. Major because the linewidth anomalies, the Table 1 constants of the small modes and the whole heterostructure analysis are measured from these undisclosed curves. | — |
| B-04 (Major, headline) | Phonon anomalies at T* in a magnet with short-range correlations up to about 100 K [59] and a magnetoelastic b-axis anomaly at 140 K [29] are spin-phonon coupling by the usual reading. | In part. The review's objection (nothing in the paper separates a spin from a lattice origin; no distortion measured) stands, but it had both sources only as abstracts and called the lattice anomaly unverified. Both full texts were opened: they support the plausibility of the paper's reading more than the draft allowed. | answered with evidence; Literature paragraph and I-3 rewritten to say so. Verdict Partially Supported, severity Major (headline rule: a narrower form stands) unchanged. | — |
| B-09 (Major) | Raman is a local probe; mode-selective anomalies at the temperature of the b-axis minimum with no new modes are what an isostructural change gives, so the Raman study does confirm it. | In part: the review answers "confirmed" (a frequency change does not say which bond changes) but rated the claim Unsupported while recording the premise as unverified and giving as its strongest reading that the data are "compatible with a symmetry-preserving change". | verdict lowered from Unsupported to Partially Supported; severity Major unchanged (the distortion of the octahedra, on which F-02 builds, is still not shown). | Sec. 5, p. 14: "Temperature-dependent Raman measurements further confirm the absence of any new Raman modes in the whole temperature window" (Fig. S4; B-08, Supported), with the anomalies of Figs. 2 and S5 at 110 ± 15 K; and the b-axis minimum, which the full text of [29] gives at 140 K [C-004]. The isostructural half of the claim and the coincidence with a measured lattice anomaly therefore stand; the identification of a CrS6 distortion does not. |
| C-05 (Major, headline) | T* of about 120 K lies inside both features: the resistance plateau and the photocurrent drop between 150 and 100 K. | yes: no photocurrent point between 100 and 150 K, single runs, T* lines at 133 and 150 K, and a resistance that is not bulk-like, so a channel crossover is not excluded. | none. Re-rated: Partially Supported on a headline claim is Major. | — |
| D-02 (Major) | S is defined once (p. 10) as the ratio of the first replica to the zero-phonon line and Fig. 5f plots it; the step is abrupt. | yes, and more strongly after this phase: the full text of [31] puts the replacement of the fluorescence band by the multi-peak phosphorescence band between room temperature and about 100 K, where the step in S lies. | answered with evidence (added to the block). Unchanged. | — |
| D-03 (Major, headline) | The claim is hedged ("suggests"). | yes: the hedge is noted; the fifth sentence of the abstract and the conclusion then treat the enhancement as a result. | none. | — |
| F-01 (Major, headline) | Four probes change near one temperature, where [59] finds short-range correlations. | yes: co-occurrence within 100-170 K is what is established; [59], now read in full, shows correlations up to 100 K. | none to verdict or severity; Literature updated. | — |
| F-02 (Major, headline) | [29] and [59] supply the two ends of the chain. | yes: no link is measured in this paper; [29] attributes the average lattice anomaly to magnetoelastic coupling but reports no local distortion. | none to verdict or severity; Literature updated. | — |

No severity was changed. One verdict was changed (B-09).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In2Se3 frequencies said to agree "within ± 0.07 cm⁻¹" and to flatten "in the same way"; "no quantity" said to differ by more than the error bars. The review's own readings give −0.07 to +0.09 for the 104 cm⁻¹ mode, whose trend below 30 K differs between the samples. | Statements corrected to "about ± 0.1"; the residual in the 104 cm⁻¹ mode is described and weighed. | `03_scrutiny/group_E.md`, `06_synthesis.md` (sections 1, 3.1), `05_methods.md` (Topic 7) | E-02, E-04, E-06 | no |
| 2 | E-04 gave the heterostructure curves a steeper high-temperature slope and a shift of "1.05 against 1.33". | Explanation replaced (curves follow the points above 40 K and are extrapolated; the isolated-flake lines pass through all points); numbers corrected to 1.00 against 1.32. | `03_scrutiny/group_E.md` | E-04 | no |
| 3 | Eq. 2 ratio for a 104 cm⁻¹ mode given as 8.0. | 7.8. | `03_scrutiny/group_E.md` | E-05 | no |
| 4 | The linewidth comparison above 110 K was stated for the 90 cm⁻¹ mode only, as if general. | Added: the 104 cm⁻¹ widths agree within 0.15 cm⁻¹ at all temperatures. | `03_scrutiny/group_E.md`, `06_synthesis.md` | E-05 | no |
| 5 | B-09 rated Unsupported with its premise recorded as unverified. | Premise verified in the full text of [29]; verdict Partially Supported; block, issue I-3, Appendix A, counts and group summary updated. | `03_scrutiny/group_B.md`, `06_synthesis.md`, `04_references/ref_29.md`, `claims.json` | B-09 | yes: Unsupported to Partially Supported |
| 6 | Sources [29], [31], [52], [59] described as read in abstract only; [29] given the citation verdict "Could not access". | Full texts opened; access levels, quotations, reference files, the Literature paragraphs and section 6 of the synthesis updated; [29] is now "Supports in part". | `citations.json`, `04_references/ref_29.md`, `ref_31.md`, `ref_52.md`, `ref_59.md`, `03_scrutiny/group_B.md`, `group_C.md`, `group_D.md`, `group_F.md`, `05_methods.md`, `01_checklist_and_references.md`, `06_synthesis.md` | B-01, B-03, B-04, B-09, C-01, C-04, D-02, D-03, D-04, F-01, F-02, F-03, F-06 | no (confidence: F-03 Medium to High, F-06 Low to Medium) |
| 7 | Synthesis I-5 attached the 0.036 eV to the 270-40 K interval; Topic 5 of the methods compared it with a factor of 10¹⁷. | Interval stated as 150-270 K; comparison made over that interval (3.4 against about 300); the 10¹⁷ in C-04 is marked as an extrapolation. | `06_synthesis.md`, `05_methods.md`, `03_scrutiny/group_C.md` | C-04, C-05 | no |
| 8 | Three strings in quotation marks were not verbatim. | See section 3. | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-01, B-04 | no |
| 9 | [41], whose record Phase 1 checked, had no entry in the citations table; C-007, C-011, C-012 were unverified although their abstracts are open. | C-015 added (unverified, metadata); C-007, C-011, C-012 raised to confirmed at abstract level with quotations. Appendix B rebuilt from `citations.json`; Appendix C rewritten. | `citations.json`, `06_synthesis.md`, `01_checklist_and_references.md` | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error), no remaining "± 0.07", and no remaining statement that [29], [31], [52] or [59] were read in abstract only.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-001 (Balkanski et al.): the attribution of Eq. 1 and Eq. 2 to this work in B-02 and Topic 1 of the methods. The finding rests on the equations as the paper prints them, not on the source.
- C-009 (Granado et al.): named in B-05 as the standard source of Δω = λ⟨Si·Sj⟩. No verdict rests on it.
- C-010, C-013: benchmarks named by checklist cards. No verdict rests on them.
- C-015: record check only. Nothing rests on it.

No Contradicted verdict was given. The two Critical findings (E-06, E-07) rest on Figs. 7 and 8 of the paper, whose values were re-read in this phase.

Final counts: 10 Supported, 20 Partially Supported, 8 Unsupported, 0 Contradicted, 1 Cannot Evaluate; severities 2 Critical, 11 Major, 16 Minor, 10 none.
