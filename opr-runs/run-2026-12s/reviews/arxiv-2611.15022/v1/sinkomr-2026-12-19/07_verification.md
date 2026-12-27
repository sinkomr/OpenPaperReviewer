# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review output but not the reasoning that produced them)
Web access: yes (arXiv and Crossref reachable; publisher hosts returned HTTP 403 and were not retried)

Mechanical checks run first: `verify_citations.py` on `citations.json` (12 records, 12 match after the published DOI was given for each; the first run showed 4 "year" mismatches that were only arXiv-preprint years, and one wrong DOI, see Corrections), then `build_claims.py --paper paper_raw.txt --write` (28 claims, 27 exact text matches in the paper, 1 matched as words only (B-01, checked by hand), 0 not found, 0 problems).

## 1. Sources

`citations.json` holds all 12 sources. Phase 1 to 6 files named 7 (C-001 to C-007); Phase 7 added 5 that statements of the review rest on (C-008 to C-012: refs [20], [9], [22], [17], [43]). References named only in the triage list with no statement of the review attached ([18], [19], [35] and the background references) have no entry.

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Höppner et al., Nat. Commun. 4, 1646 (2013), ref. [20] | full_text (arXiv:1301.0729) | error | unsupported | patched in D-04 and C-07: the review described [20] from its record as showing surface-specific hybridization in Ce/Yb systems; the source studies EuRh2Si2 and reports "hybridization gaps as well as strong admixture of the 4f electron states to the Dirac fermions", similar at the surface and in the bulk. The statement now says that; C-07 gains support (a measured gap and admixture are the evidence in [20]) |
| C-004 | L. Chen et al., Innov. Mater. 1, 100011 (2023), ref. [23] | metadata | could not open | | The saved ScienceDirect copy is an error page. E-01 and E-02 rested on it alone; verdict changed to Cannot Evaluate |
| C-005 | Datta et al., APL 123, 201902 (2023), ref. [24] | metadata | could not open | | A-06 stays Cannot Evaluate. An arXiv preprint by the same first author on CeCuAs2 (arXiv:2304.03918, different title) exists; it is not shown to be this work and is not counted |
| C-006 | Datta et al., JPCS 2164, 012044 (2022), ref. [36] | metadata | could not open | | A-06 stays Cannot Evaluate |
| C-007 | Kim et al., PRB 90, 075131 (2014), ref. [16] | metadata | could not open | | used only as an unverified benchmark (P-26); no arXiv copy found |
| C-011 | Patil et al., Nat. Commun. 7, 11029 (2016), ref. [17] | metadata | could not open | | record only; used in C-03, C-07, D-04 as not opened |
| C-012 | Danzenbächer et al., PRL 107, 267601 (2011), ref. [43] | metadata | could not open | | record only; used in C-03 as not opened |

One statement without a source was also corrected: B-03 said "[24] reports ARPES on CeCuAs2"; nothing opened shows that, and the paper itself describes [24] as HAXPES (A-06). The text now says so.

Valid: C-001 (Hasan and Kane, full text, quotation checked: "If it is odd, then the surface states are topologically protected."), C-002 (Damascelli et al., full text, Sec. II.B Eq. 12 and Sec. II.D; supports the finite-resolution and Fermi-function points, and for B-02 supports in part: it defines EDCs and MDCs but does not prescribe fits through a Dirac crossing), C-003 (Q. Y. Chen et al., full text; the claims made about it in `04_references/ref_44.md` were re-checked against the text: Fermi-function division, a monotonic rise from 190 K with an extrapolated onset of 270 ± 30 K, resistivity T_coh just below 50 K, CEF satellites at about 7 and 28 meV matched to neutron scattering, 121 eV and 114 eV on/off-resonance), C-009 (Dzero et al. PRL, full text, supports in part), C-010 (Dzero et al. PRB, abstract, supports in part) (5 confirmed, and C-008 corrected). Every recorded quotation was matched mechanically, after whitespace normalisation, against the text of the source that I opened; all are verbatim.

## 2. Numbers

Method for the Fermi-edge ratio: for a flat spectral function, W(T) = ∫ f(E) dE over [lo, hi] = kT [ln(1+e^(−lo/kT)) − ln(1+e^(−hi/kT))], with kT = 0.8617 meV (10 K) and 15.51 meV (180 K); the ratio is W(10 K)/W(180 K). Script: `/root/opr-work/S0089/p7/fermi.py`.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 (1), ROI [−d, 0], d = 10, 20, 30, 50, 100 meV | 1.62, 1.49, 1.38, 1.24, 1.11 | 1.623, 1.490, 1.378, 1.240, 1.113 | the integral above | yes |
| D-03 (1), ROI [−d, +10 meV], d = 10, 20, 30, 50 | 1.00, 1.16, 1.17, 1.13 | 1.000, 1.161, 1.174, 1.135 | same | yes (1.135 rounds either way) |
| D-03 (1), f ROI as drawn | about 1.1–1.2× | 1.09 for [−44, +17] meV (my reading of Fig. 4a), 1.145 for [−45, +10] (the review's reading), 1.27 if the upper edge were at E_F | same | yes for the drawn box; the 1.27 case is now stated in D-03 |
| D-03 (1), share of the log-increase | ≈ 0.14 (ln 1.17 / ln 3.2) | 0.135; 0.20 with the upper edge at E_F; 0.07 for the box as drawn at +17 meV | ln 1.17 = 0.157, ln 3.2 = 1.163 | yes; text widened to 15–20% |
| D-03 (1), Dirac ROI below −0.05 eV unaffected | no edge effect | ratio 1.005 for [−210, −45] meV | same | yes |
| D-03 (2), tail leakage 1 + 2.2x | x = 0.1, 0.2, 0.27, 0.4 → 1.2, 1.4, 1.6, 1.9 | 1.22, 1.44, 1.594, 1.88; x for 1.60 is 0.273 | 1 + (3.20 − 1.00)·x | yes |
| D-02, slopes of the f ROI (Fig. 4d read ±0.05: 1.00 at 180 K, 1.55 at 110 K, 2.06 at 90 K, 2.45 at 70 K, 3.20 at 10 K) | 0.008 (180–110 K), 0.02 (110–70 K), 0.026 (110–90 K), 0.01 (70–10 K) | 0.0079, 0.0225, 0.0255, 0.0125 | (1.55−1.00)/70; (2.45−1.55)/40; (2.06−1.55)/20; (3.20−2.45)/60 | yes except the last: 0.0125, not 0.01; corrected to 0.012 and 0.022 in D-02 |
| D-01, read-off values in Fig. 4d (f ROI 1.55, 2.06, 3.20; Dirac 1.15, 1.30, 1.60; conduction 1.05, 1.08, 1.10 at 110, 90, 10 K) | as listed | I read f 1.55, 2.06, 3.20; Dirac 1.15, 1.30, 1.59; conduction 1.05, 1.08, 1.10 from `f4cd-5.png` (axis: 1 at y = 466 px, 3 at y = 148 px) | pixel to value | yes |
| D-01, ROI boundaries from Fig. 4a (f ROI +0.01 to −0.045 eV; Dirac ellipse −0.05 to −0.21 eV, |k| ≲ 0.08 Å⁻¹; control k ≈ 0.5–0.6 Å⁻¹, −0.06 to −0.16 eV) | as listed | on a 5× crop of `f4ab-5.png` (E_F at y = 172 px, −0.4 eV at 313 px, 1 Å⁻¹ = 171 px): f ROI +0.017 to −0.044 eV; Dirac −0.045 to −0.21 eV, half-width 0.09 Å⁻¹; control 0.50–0.63 Å⁻¹, −0.056 to −0.154 eV | pixel to value | yes within the stated ±0.01 eV and ±0.03 Å⁻¹ |
| A-02, "a 3 eV difference gives a modest k_z change" | modest | Δk_z = 0.512(√98.5 − √95.5) = 0.078 Å⁻¹ (normal emission, V0 = 15 eV from the paper's Fig. S2 note, work function 4.5 eV assumed) | k_z = 0.512·√(E_kin + V0) | yes; the number is now given in A-02 |
| A-03, Fig. 1 sizes (As1 measured pocket about 0.1 Å⁻¹; calculated As1 pocket about 0.25; CeAs2 ring radius 0.45 ± 0.05) | as listed | 126 px per Å⁻¹ on `hi-2.png`: measured pocket extent about ±0.1, calculated pocket about ±0.22, ring radius 0.40–0.45 | pixel to value | yes |
| D-02, error bars "about ±0.07, 3–6% of the signal" | as listed | ±0.06–0.08 on 1.0–3.2, that is 2–7% | bar height in px / 159 px per unit | roughly (range is a little wider) |
| D-04, photoelectron kinetic energy "about 117 eV" at 121 eV | 117 eV | 121 − 4.5 = 116.5 eV (work function assumed) | | yes |
| D-03 (2), Dirac ROI top edge "about 20 meV below the 4f peak" | 20 meV | −45 meV against −30 meV, that is 15–20 meV | | yes (text now says 15–20) |
| New, used in the Defence pass: (D−1)/(f−1) from Fig. 4d | none | 0.32 (140 K), then 0.27, 0.28, 0.28, 0.29, 0.29, 0.27, 0.26, 0.27 for 110 to 10 K (reading error about ±0.05 on each ratio's numerator) | Dirac 1.15, 1.30, 1.40, 1.48, 1.54, 1.54, 1.54, 1.59 and f 1.55, 2.06, 2.45, 2.63, 2.87, 3.03, 3.12, 3.20 | added to D-03 and I-3 |

Fig. 4(b) shows a stronger ΔI at about −0.25 eV than near E_F (checked on `f4ab-5.png`): agrees with the review.

## 3. Quotations

All 28 claim texts were matched against `paper_raw.txt` mechanically: 27 exact; B-01 matched as words only and was checked by hand against the paper text and Fig. 2(a), where the indices read (0, 0, 0; 1). Every double-quoted string of 12 or more characters in `00`, `01`, `02`, `03`, `04`, `05`, `06` (129 strings) was matched against the paper text after removing spaces and case. Strings that were not matched: in `00_extraction.md` ("7 pages, 4 figures", a description; "4f⁵/₂¹ features indicated" and "the 10 K data in Fig. 3(d) show enhanced near-E_F weight", symbol and subscript renderings), `02_claims_registry.md` (three coverage-table strings with elisions: "Here, we combine …", "The localized-4f calculations establish …", "Early studies… Subsequent experiments …"; text is present in the paper with different spacing of "4 f"), `03_scrutiny/group_C.md` ("4f⁵/₂¹ features", the paper's symbol "4 f 1 5/2"), and one fully elided quotation in `01_checklist_and_references.md` ("hierarchy … consistent with Kondo-derived 4f weight"), which was not verbatim (the paper says "This hierarchy is consistent with the buildup of Kondo-derived 4 f quasiparticle weight") and was corrected. None belongs to a Critical or Major block; every quotation in the blocks of A-03, B-03, C-07, D-03, D-04 and D-05 was found in the paper, including "self-consistent basis", "individual bands need not all be purely surface localized", "align the reference bands", "naturally contains a 4 f contribution", "connect this nontrivial bulk topology to the Dirac surface state". Locations of the quotations in the Major blocks were checked (pp. 2–5 as given).

## 4. Consistency

The check on the synthesis Appendix A table (28 rows) against `claims.json` (tier, verdict, severity, confidence) found 0 differences after the corrections; `claims.json` was rebuilt by `build_claims.py --write` from the registry and the blocks after the last edit to a block. Before Phase 7 there was no `citations.json`. Counts in the synthesis (8 Supported, 10 Partially Supported, 2 Unsupported, 0 Contradicted, 8 Cannot Evaluate) were updated for E-01 and E-02 and agree with `claims.json`. The `Blocked by` lines were also corrected (see Corrections, no. 3).

## 5. Defence pass

Each severity below was re-rated on the rubric's tests alone, as if the rating had not been given. A headline claim that survives only in a narrower form is Major by the rubric's rule (A-03, B-03, D-04, D-05); the non-headline findings were judged on whether a conclusion must be narrowed or only caveated.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 (Major) | The Ce 4f near-E_F weight appears only on the class labelled CeAs2, where Ce is the top layer (Fig. 3b against 3d), which independently supports the labels; the paper only claims a "self-consistent basis" | partly: the review said the contrast shows physically different classes, not which is which | answered with evidence; severity kept | p. 4: "On As1, resonance enhances the Ce-derived emission at higher binding energy", and the band near −0.25 eV is strong on both classes (Fig. 3b,d), so Ce is detected on both and the contrast is not a Ce-top against Ce-buried difference. Added to the A-03 block and to I-1. The conclusion that the labels are not independently established survives; the two surface classes survive as the narrower form |
| B-03 (Major) | The abstract says only "associated with the calculated nontrivial bulk topology"; Fig. 2(f) reproduces the Dirac point (same arrow); weak k_z dependence in Figs. S2–S3 supports a surface state; the index is the published one [23] | yes, in the block (no spin texture, no crossing count, no demonstration outside the bulk continuum, 4f in core, offsets free, S2–S3 not supplied; weak k_z does not separate a surface state from a quasi-2D bulk band) | none; severity kept | p. 5 conclusion: "a topological Dirac surface state coexists and couples", which drops the hedge of the abstract (now cited in the B-03 basis). A Dirac-like branch that resembles a calculated surface band survives |
| C-07 (Major) | "supports" is hedged; a Kondo-lattice hybridization gap can be below the resolution, so its absence is no evidence against; the model in [37] gives the mixing | yes (block: no gap, kink or renormalisation; resolution not stated, small gap neither resolved nor excluded; model not supplied) | none; severity kept (the conclusion "evidence for f–Dirac hybridization" must be narrowed to "overlap consistent with") | p. 4: Fig. 3(f) is described as "this spectral structure supports hybridization" and its inset is a schematic; [20] (C-008, opened) shows that the evidence for hybridization of Dirac bands with 4f states is a measured gap and admixture, which the paper does not show. Added to the C-07 block |
| D-03 (Major) | The Dirac ROI lies 15–20 meV below the 4f peak, so a 27% tail is implausible; the control ROI shows the change is not global; the paper hedges ("consistent with the buildup") | partly: the review gave the leakage fraction needed but no test of whether the tail is plausible | answered with evidence; severity kept | p. 5 and Fig. 4(d): the paper states no resolution or peak width (the plausibility of a 27% tail cannot be tested from it), and the plotted Dirac-ROI growth is a fixed fraction of the f-ROI growth ((D−1)/(f−1) = 0.26–0.29 from 110 to 10 K), which tail leakage and shared 4f character both predict. The Fermi-edge bound (1.09–1.27× against 3.2×) leaves the f-ROI growth intact, the narrower form that survives |
| D-04 (Major) | The abstract says "evidence for", not proof; the As1 surface has no Dirac branch and only weak 4f weight at 10 K (Fig. 3a,b), so the selectivity is shown by contrast at one temperature | yes (block: four parts judged separately; selectivity of the temperature evolution cannot be established from one series) | none; severity kept (headline, narrower form survives) | Fig. 3(a,b) and 4(d): the As1 surface has one temperature (10 K); p. 5 "termination-selective Kondo hybridization" is stated in the title without that hedge |
| D-05 (Major) | "Selecting the coupling" (p. 5) means that different cleaves give different couplings; no tuning is claimed | yes (block: two cleavage outcomes are compared, termination is observed, not controlled) | none; severity kept | Abstract: "controlling the interplay"; p. 5: "means of selecting the coupling"; both words go beyond a comparison of two cleaves |

Severity re-rating of the Minor findings (A-01, A-02, A-04, A-05, A-06, B-02, B-05, C-02, C-03, C-08, D-02, D-06, E-01, E-02): none rises to Major. D-02 is Minor because the paper's own caption calls 90 K "the approximate 90 K spectroscopic crossover scale"; no conclusion depends on it. No Critical was assigned and none is warranted: in every Major finding a narrower form of the headline claim stands (two surface classes, resonant identification of near-E_F 4f weight, growth of the f-ROI intensity on cooling). No verdict is Contradicted, so no verdict rests on an unverified source; no Major finding rests on one either (all Major blocks rest on the paper's own figures and on C-001, C-002, C-003, C-008, C-009, C-010, all opened).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 and E-02 were Supported at Low confidence on the title of an unopened source (and for E-02 a value, T_f ≈ 4.5 K, seen only in an unopened web summary) | Verdict Cannot Evaluate, Minor, Low, as for A-06 | `03_scrutiny/group_E.md`, `06_synthesis.md` (Appendix A, counts, header note, Appendix C), `04_references/ref_23.md` | E-01, E-02 | yes: Supported to Cannot Evaluate |
| 2 | [20] was described from its record as showing surface-specific hybridization in Ce/Yb systems; it is an EuRh2Si2 study with hybridization gaps and 4f admixture at the surface and in the bulk (C-008, error type unsupported, status corrected). "[24] reports ARPES on CeCuAs2" had no source | Statements rewritten; source ids added to the Basis lines (C-007 to C-012 where used) | `03_scrutiny/group_B.md`, `group_C.md`, `group_D.md`, `group_A.md`, `06_synthesis.md` (Section 6, Appendix B) | B-01, B-03, C-03, C-07, D-04, A-03 | no |
| 3 | `Blocked by` was set on A-03 (A-02), C-07 (B-03), D-03 (B-03), D-04 (A-03, B-03) and D-05 (D-04), but each of these also fails on grounds of its own (unstated offsets and no termination probe; no gap or kink; tail leakage; no As1 series; no tuning of the termination), and the rubric reserves the line for claims that fail only because a claim they depend on fails. The dependencies stay in `depends_on` | Removed the lines | `03_scrutiny/group_A.md`, `group_C.md`, `group_D.md`; `claims.json` rebuilt | A-03, C-07, D-03, D-04, D-05 | no |
| 4 | D-03: Fermi-edge bound given for one reading of the ROI edge only; share of log-increase "about 15%" | Added the sensitivity (1.09 to 1.27×; 15–20%); added the constant-ratio fact and the authors' reply with its answer | `group_D.md` (D-03), `06_synthesis.md` (I-3) | D-03, C-07 | no |
| 5 | D-02: slope 70–10 K given as 0.01 per K (0.0125 computed); A-02: k_z change not quantified | 0.012 and 0.022 per K; Δk_z ≈ 0.08 Å⁻¹ | `group_D.md`, `group_A.md` | D-02, A-02 | no |
| 6 | A-03: the authors' strongest reply (Ce 4f contrast supports the labels) was only partly answered | Answer added from p. 4; one sentence added to I-1 | `group_A.md`, `06_synthesis.md` | A-03 | no |
| 7 | Checklist file: a quotation of the paper that was not verbatim; the Damascelli section reference (Fermi function is in Sec. II.B Eq. 12, finite resolution in II.D) | Quotation corrected; "Secs. II.B and II.D" | `01_checklist_and_references.md` | none | no |
| 8 | Basis lines carried parentheses that `build_claims.py` read as location text | Basis lines written as plain ids | `group_A.md`, `group_B.md`, `group_C.md`, `group_E.md` | A-06, B-01, C-03, E-01, E-02 | no |
| 9 | No `citations.json`; the working file `refs_phase1.json` gave the wrong DOI for [20] (doi:10.1038/ncomms2646 belongs to another paper; the review's `01` file correctly used ncomms2654, which matches) | `citations.json` written with ncomms2654; no review file carried the wrong DOI | `citations.json` | none | no |
| 10 | run.json | `review.finished` 2026-12-19, `citation_verification` partial, `verification_context` separate; phase 7 model entry carries the effort value shown by the environment (`10 (numeric reasoning_effort)`); synthesis header states it | `run.json`, `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the "Ce/Yb" description of [20], the statement about [24] as an ARPES study, the DOI ncomms2646). The one remaining mention of the old [20] description is the correction note in the synthesis.

## 7. Outcome

Citation verification: partial.

Sources opened in this run and confirmed or corrected: C-001, C-002, C-003, C-009, C-010 (confirmed), C-008 (corrected). Sources still unverified (record only) and the statements that rest on them:

- C-004 ([23]): the TI-candidate classification, the global gap and indices, magnetoresistance and T_f ≈ 4.5 K (B-01 and B-03 background, E-01, E-02 Cannot Evaluate).
- C-005 ([24]) and C-006 ([36]): HAXPES sensitivity of the Ce-derived structure (A-06 Cannot Evaluate).
- C-007 ([16]): the termination-probe benchmark for A-03, P-26 (unverified judgement).
- C-011 ([17]) and C-012 ([43]): near-E_F 4f structure in other Ce/Yb heavy-fermion compounds, named in C-03, C-07 and D-04 as not opened.

No Critical severity and no Contradicted verdict exists, and none rests on an unverified source. All Major findings rest on the paper's own figures and text and on sources that were opened.
