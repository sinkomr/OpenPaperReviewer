# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper and the sources, and not the reasoning that produced the review. Scratch work (figure crops, digitised points, scripts) is outside the review folder. Sources were checked against the copies of the arXiv full texts and OpenAlex abstracts downloaded earlier in this run; two were fetched again in this phase (the OpenAlex abstract of C-005 and the arXiv record of C-014). Figure values were re-digitised independently from the images embedded in the PDF, with the axis ticks as calibration.

## 1. Sources

Collected: every `C-0nn` id used in the phase files (C-001 to C-013) has an entry in `citations.json`. One outside record was used without an id: the arXiv record of the paper's ref. [60], on which a Cosmetic point rests (a title printed differently). It was given the id C-014 and an entry. The other record checks of Phase 1 (62 references, "matches") attach no statement to a source beyond its bibliographic record and were not given entries.

Record lookup (`verify_citations.py`): 14 of 14 match. Two "title not found in the reference text" notes (C-005, C-008) are formatting of the title in the record (`<sub>` markup, a Greek letter) and were compared by hand: the titles agree.

No source ended as error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (14 sources).

What was checked for the sources behind Critical and Major findings and the Contradicted verdict (full text opened):

- **C-001 (Baral et al.).** The recorded quotation is in the text. "ξexp ≈ 0.07" at 100 K and TN = 37 K are in the text. The values 0.68 (just above TN) and 0.53 (50 K) for the nearest-neighbour correlation were re-read from its Fig. 2(d) and hold. "remain ferromagnetically correlated to 100 K", the anomalies of the Cr–Cr distances "at TN", and the abstract sentence quoted in B-13 are in the text. The source has data at 50, 100 and 200 K only, so "nothing structural at 100–140 K" is a correct description of what it reports.
- **C-002 (Fąs et al., preprint).** All three quotations are in the text (b-axis minimum at 140 K; "an interplay of magnetostriction, lattice dynamics and/or crystal electric field effects"; "primarily of structural origin"). The second is said of the anisotropic thermal expansion "manifested by, e.g., an anomalous-type variation of the b lattice parameter", which is how the review uses it. Lattice parameters at 300 K and θ = 40.0 ± 0.3 K above 60 K are as the review states.
- **C-003 (Kim et al., preprint).** All eight quotations used in D-01 to D-06, C-07 and the synthesis are in the text, including "dominant below 100 K", "P is negligible above 150 K", "The average spacing (~32 meV)", "the normal mode B7 at 256.6 cm-1" and the detector remark "below 1.3 eV". One (in the C-07 block) is split in the extracted text by a page number and was confirmed by reading the passage.
- **C-004 (Pei et al., preprint).** The quotation with its ellipsis, Ea "about 0.166 eV" for 175–300 K, the Curie constants 4.23 and 4.13 emu K/mol and the spin-only 3.87 μB are in the text.

The other sources (C-005 to C-013) were checked against their abstracts, or for C-008 its preprint text: each recorded quotation is present and supports the statement attached to it. C-005 was fetched again; its abstract does not mention a Huang–Rhys factor or a temperature dependence, as D-08 says. C-014 was fetched from the arXiv API: title "Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4", against "Ligand-mediated magnetoelectronic coupling ..." in the paper.

## 2. Numbers

Figure readings are mine unless marked "review". "Holds" means within the review's stated reading uncertainty.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, I-1: 104 cm⁻¹ width, heterostructure minus isolated, 8 temperatures 10–130 K | +0.05, s.d. 0.08 cm⁻¹ | +0.05, s.d. 0.07 | differences +0.06, −0.07, +0.04, +0.19, +0.04, +0.03, +0.08, +0.03 from re-digitised Fig. 8(b, d) | yes; s.d. updated |
| E-07: same mode, all 15 common temperatures 10–290 K (new) | not stated | +0.05, s.d. 0.07, largest 0.19 | 15 differences from Fig. 8(b, d) | added to the review |
| E-07, I-1: 90 cm⁻¹ width difference, 40–110 K | +0.13 ± 0.25 cm⁻¹ | +0.11 ± 0.23 | +0.42, −0.01, −0.12, +0.31, −0.02; the isolated 90 K point is 2.42, the review had read the merged 80/90 K marker as 2.38 | yes; values updated |
| E-07 Summary: widths "agree within their error bars at all temperatures" | all temperatures | not for the 90 cm⁻¹ mode above 150 K | heterostructure minus isolated: +0.24 (150 K), +0.30 (170 K), +1.96 (200 K), +0.59 (220 K), +1.33 (290 K) | **no**; corrected (#2) |
| E-07, I-1: control curve "has a minimum near 25 K" | minimum | none | curve traced column by column: 1.992 from 10 to 21 K, then 2.001, 2.009, 2.017 … rising | **no**; removed (#1) |
| E-07: fit curves at low temperature | 2.0, 1.13 (control); 1.2, 0.87 (heterostructure) | 1.99, 1.13; 1.22, 0.87 | read from Fig. 8 | yes |
| E-07: low-temperature points above the heterostructure curve | up to 0.8 and 0.3 cm⁻¹ | up to 0.94 (40 K) and 0.31 | 2.446 − 1.504; 1.18 − 0.866 | 0.8 changed to 0.9 |
| E-04: room-temperature shifts | +0.28, +0.61, +0.26 cm⁻¹ | +0.28, +0.59, +0.26 | 26.706 − 26.431; 90.144 − 89.550; 103.896 − 103.636 | yes |
| E-04: equivalent temperature offsets | 60, 44, 45 K | 59.6, 43.6, 44.8 K | 0.28/0.0047; 0.61/0.0140; 0.26/0.0058 | arithmetic yes; see next row |
| E-04, I-1: "all three shifts" are a temperature offset that "vanishes at low temperature" | three modes | two modes | 90 cm⁻¹ mode, heterostructure minus isolated: +0.3 (20 K), +0.28 (47 K), +0.42, +0.26, +0.32, +0.40, +0.28, +0.50, +0.47, +0.25, +0.21, +0.59 (290 K): a constant offset. Its isolated 290 K point is 0.40 below the isolated fit line | **no** for the third mode; corrected (#3) |
| E-06: heterostructure data minus curve below TN | −0.08; −0.08 to +0.02; −0.23 cm⁻¹ | −0.08; −0.08 to +0.02; −0.21 | Fig. 7(d–f) | yes |
| E-06: low-temperature frequencies of two modes agree "to within 0.05 cm⁻¹" | 0.05 | means 27.750 / 27.749 and 105.22 / 105.26; single points differ by up to 0.10 | Fig. 7(a, c, d, f), 10–30 K | holds for the means; wording made exact |
| E-05: isolated points within ±0.1 cm⁻¹ of the lines "at all temperatures" | ±0.1 | ±0.12 from 10 to 250 K; −0.40 at 290 K (90 cm⁻¹ mode) | Fig. 7(b): 89.550 against a line at 89.95 | **no** at one point; corrected (#4) |
| D-05, I-2: 300 K components | 914 and 977 nm; 1.356 and 1.269 eV; 87 ± 6 meV | 914.6 and 976 nm; 87.5 ± 5.9 meV; 3.0 × 29 meV | 1239.84/λ; error from ±3 nm on each | yes |
| D-05: 300 K band at 1000 nm | about 40% of maximum | 34–37% | trace height 106 of 289 px, zero taken at the axis | yes, within reading |
| D-05: S plotted | 0.72–0.88 (40–140 K); 0.23–0.38 (170–300 K) | same | Fig. 5(f) | yes |
| D-07, I-2: factor in ΔQ | √3.2 = 1.8 | 1.79 | √(0.8/0.25) | yes |
| D-07 (new): size in bond length | "a major structural event" | Δr from 0.019 to 0.035 Å | Δr = √(2Sħ/(6mω)), m = 32.06 u, ħω = 29 meV | wording replaced (#6) |
| C-03, C-05, I-5: factor from Ea = 0.166 eV, 270 → 175 K | 48; "sixteen times" | 48.1; 16.0 | exp(0.166/8.617×10⁻⁵ × (1/175 − 1/270)); 48.1/3.0 | yes |
| C-05: resistance | 13.6 MΩ below 45 K; 8.6 MΩ plateau; factor 3.0 (270 → 175 K); T* at 135 K | 13.6; 8.6; 2.9–3.0; 133 K | Fig. 4(a) | yes |
| B-06: departures of P–S modes | A4 217.48 against 217.67; A10 544.25 against 544.42; B5 0.2–0.3 | 0.17–0.19; 0.12–0.17; 0.20–0.27 | Fig. S5 at 300 dpi | yes |
| B-06, B-10, Sec. 2: A3 "much larger than the rest", "five times that of any other mode" | 5× | 1.7× the next | Fig. S6: A3 3.8; A11 2.0–2.5; A6 0.75; B3 0.61 | **no**; corrected (#5) |
| B-11: fraction of the 4 K departure at 40 K | 54–71% | 61%, 54%, 71% | 0.19/0.31; 0.33/0.61; 2.7/3.8 | yes |
| B-03: B1 frequency | 85.98 (100 K), 85.59 (4 K) | same; curve flat at 85.90 | Fig. 2(a) | yes |
| A-06 (random): μeff from C = 0.11 | 0.94 μB; 17 times below spin-only | 0.938; 17.0 | √(8 × 0.11); 1.875/0.11 | yes |
| A-03 (random): (00l) angles at 10 keV | 11.6°, 23.3°, 35.3° | 11.60°, 23.31°, 35.28° | 2·asin(nλ/2d), λ = 1.2398 Å, d = 6.137 Å | yes |
| B-04 (random): ω ≈ 1360 cm⁻¹ is sixteen times the B1 frequency | 16 | 15.8 | 1360/85.9 | yes |
| D-03 (random): spacings | 29, 29, 27 meV (120 K); mean 32 meV (40 K) | 29.1, 28.5, 26.7; 32.2 | 1239.84/λ for the wavelengths given | yes |
| D-04 (random): 29 meV in cm⁻¹ | 234 | 233.9 | 29 × 8.066 | yes |

Figures looked at again: Fig. 2(a), Fig. 4(a, b), Fig. 5(b, c, e, f), Fig. 7(a–f), Fig. 8(a–d), Fig. S5 (A4, B5, A10 and the other panels), Fig. S6, Fig. S8. Apart from the rows marked "no", the review's readings hold. The positions of T* drawn in the figures (120 K in Figs. 2 and S5, about 133 K in Fig. 4(a), about 150 K in Fig. 4(b), 110 K in Fig. 8, the step in S between 140 and 170 K) are as the review states.

## 3. Quotations

Claim texts: matched mechanically by `build_claims.py` against the paper's text: 50 of 52 exact. The two others both belong to Major findings and were checked by hand.

- D-05: verbatim. The ellipsis stands for ", i.e. S = I0−1/I0−0 at each temperature and presented it in Figure 5(f)."; the match fails on the formula and the unspaced "at~T*".
- D-09: verbatim. The paper breaks the line inside "L-edge" (p. 22).

Other quotations: all 142 quoted strings in the scrutiny, methods, reference and synthesis files were matched mechanically against the paper's text and the source texts. Those in Critical and Major blocks that did not match were read by hand:

- E-07 block: "deviation from T*" was in quotation marks but is not the paper's wording ("deviations from anharmonicity were observed from T*"). The sentence was rewritten without it (#2).
- C-07 block: "governed by activated reverse intersystem crossing from the low to high-spin states" is in C-003 (abstract; a page number interrupts it in the extracted text).
- B-11 block: "onset at 120 K" is the review's shorthand for the claim, not a quotation; left, since the claim is quoted in full above it.

Not matched and outside Critical and Major findings (not corrected): two phrases in the A-07 block that are the review's own paraphrases set in quotation marks ("correlations grow smoothly on cooling", "short-range order sets in at T*"); "remain ferromagnetically correlated to 100 K", "indistinguishable from zero by 200 K" and "deliberately simplified" (A-07, B-13, `ref_59.md`), which are in C-001 but broken across its two columns in the extracted text (confirmed on the page image or in the text); and the first sentence of the C-007 abstract in `ref_45.md`, which differs only by the record's markup of "q = 0".

## 4. Consistency

Compared by program after the repairs: all 52 claims have the same verdict, severity, confidence and tier in their scrutiny block, in Appendix A of the synthesis and in `claims.json`, which was rebuilt with `build_claims.py --write`. Each of the 18 Critical or Major claims appears in exactly one issue heading of section 3 (I-1 to I-5), and no other claim appears in a heading. The ten headline claims have rows in section 9 whose wording follows their verdicts. Every Contradicted verdict and Critical severity has a location in the paper as basis.

Differences found before the repairs: the header of the synthesis said citation verification "all" while `run.json` said "partial"; `run.json` now says "all", which is what the citations table gives. The group B summary line was updated for the changed verdict of B-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 (Critical, Contradicted) | The 90 cm⁻¹ mode is broader in the heterostructure above 150 K, so its anharmonic baseline is legitimately steeper and the low-temperature points lie above its extrapolation; the control is fitted by one curve at all temperatures. | Not as written: the block said the widths agree "at all temperatures", which is wrong for that mode, and it relied on a minimum in a control curve that is not there. | answered with evidence. The 104 cm⁻¹ data sets coincide at all 15 temperatures (+0.05 ± 0.07 cm⁻¹), yet panel (d) shows an anomaly and panel (b) none, and the curve of (d) misses its own 290 K point by twice the error bar. For the 90 cm⁻¹ mode the difference is above 150 K, with no onset at T*. Verdict and severity kept; text corrected (#1, #2). | — |
| E-06 (Critical) | Below 30 K the heterostructure points of all three modes lie below the curve, while the control points follow theirs; the paper itself calls the 90 cm⁻¹ deviation "marginal". | Yes: the departures (0–0.1 cm⁻¹, error bars ±0.05–0.09) recur at 90 and 130 K, and the low-temperature frequencies of two modes are the same in both regions. | none to the verdict. Added from Fig. 7: the regions differ smoothly (slope, offset) with no step at 40 K. | — |
| E-08 (Critical) | Anomalies appear at the two characteristic temperatures of CrPS4 and only on the overlap; the phonons on and off CrPS4 do differ in Figs. 7 and 8. | In part: the block said the two regions do not differ. They do, smoothly. | answered with evidence: the differences (constant offset of the 90 cm⁻¹ mode, smaller slope of the other two, broader 90 cm⁻¹ line above 150 K) have no feature at TN or T*. Wording corrected (#2, #3). No narrower form of a proximity effect of the magnetic anomalies stands, so Critical is kept. | — |
| E-04 (Major) | A frequency difference between the on- and off-CrPS4 parts of one flake is an effect of the layer beneath, which is what "coupling" means; the 90 cm⁻¹ mode is offset at every temperature. | In part: the block treated all three shifts as a temperature offset. | answered with evidence and corrected (#3): the two modes the paper quotes lose their shift on cooling; the third has a constant offset, from one pair of spots with no uncertainty and with thickness or strain variation not excluded. "Establishes" is still not met. Kept. | — |
| E-09 (Major) | Novelty stands if the interface effect stands. | Yes (blocked by E-08, B-08). | none | — |
| D-06 (Critical) | The claim is hedged ("suggests"); sub-peaks do set in below 150 K; S is 0.7–0.9 from 40 to 140 K; the Introduction already notes that fluorescence dominates above 130 K. | Yes: the block shows that the step compares different fit components, and that the paper cites the crossover in its Introduction (p. 2) but does not consider it in the PL analysis (pp. 10, 15), where the paper states a "sudden enhancement" of S without the hedge. | none. Re-rated on the rubric: the surviving statement (sub-peaks resolve below 150 K) is the observation D-02, not a narrower form of a strengthening of the coupling, so the headline claim does not stand: Critical. | — |
| D-05 (Major) | S is the ratio of the first two fitted components at every temperature, as stated. | Yes for 300 K. The block generalised to all temperatures above 150 K from the one fit shown. | wording made exact (#7); verdict kept. | — |
| D-07 (Major) | A factor 1.8 in ΔQ is a change of only about 0.015 Å in the Cr–S bond-length offset, not "a major structural event". | No: the block asserted that the mechanism fails a size check without giving a size. | answered with evidence: the size is now given (0.02 to 0.035 Å) and the unsupported phrases removed (#6). The verdict does not rest on them: no Δr is measured, and the step being explained is not established (D-06, B-08). Kept. | — |
| B-06 (Major, was Contradicted) | "Strong" changes are the large ones, and those are in CrS6 modes. | Not fully: the block considered only A3 and overlooked A11, A6 and B3. | **verdict lowered** to Partially Supported (#5). Severity kept: the selectivity argument for a CrS6 distortion must be narrowed to three modes. | Table 1 (p. 9) and Fig. S6 (p. 21): the largest departures setting in near T* are A3 (3.8 cm⁻¹, λ = −1.375), A11 (about 2.2, unassigned), A6 (0.75, λ = 0.49) and B3 (0.6, λ = 0.25); the P–S modes reach 0.17–0.3 cm⁻¹ (λ ≤ 0.11). The narrower statement "the largest changes near T* are in Cr-related modes" survives; "only" does not, because P–S modes change as much as B1, B2 and B4, and five Cr–S modes do not change. |
| B-08 (Major) | The paper says only "suggests", and gives three independent indications. | Yes: each of the three is examined; the Conclusion states the distortion as demonstrated. | none | — |
| B-11 (Major) | Subtracting an anharmonic baseline and fitting the remainder to a spin-correlation function is the field's standard way to show spin–phonon coupling; the neutron work confirms the correlations. | Yes: the block credits the neutron comparison and names the specific, documented alternative (the b-axis anomaly at 140 K in the paper's own ref. [29]), which makes the lattice subtraction more than an optional control. | none | — |
| B-16 (Major) | Magnetostriction is named in ref. [29] as an origin of the b-axis anomaly. | Yes: compatible, but an average-lattice result, and no distortion of the octahedra is measured. | none | — |
| D-09 (Major) | The main text itself lists other origins of the XAS change and calls it "subtle". | Yes: the supplement still says "confirms", and the block quotes the caveat. The limitation is stated but the conclusion ignores it, so it is not capped at Minor. | none | — |
| C-05 (Major) | The Introduction defines T* as "around 120-140 K" (p. 2); the resistance plateau (115–150 K) and the photocurrent fall below 150 K are both in that range. | In part: the review compared the marks (135 and 150 K) without the paper's own definition. | answered with evidence: the definition is now quoted (#8). The finding rests on the resistance not being shown intrinsic (factor 3.0 against 48, saturation, non-linear I–V) and on single devices, which the reply does not touch. Kept. | — |
| C-04, C-07 (Major) | The features occur where the lattice anomaly is. | Yes: no estimate or test; distortion not shown; a documented electronic alternative for the photoresponse. | none | — |
| F-01 (Major) | T* is a range by definition, and a spread of ±20–30 K between probes on 20–50 K grids is what a crossover gives. | In part, as for C-05. | answered with evidence (#8): three of the five marks lie outside even the defined band; no thermodynamic signature; the electronic leg fails. Kept. | — |
| F-02 (Major) | The chain is offered as what "the results indicate", not as proof. | Yes: no link is tested; the Discussion itself argues exchange modulation without a static distortion. The reference to a failed size check was replaced (#6). | none to the verdict | — |

Severities re-rated on the rubric's tests: no change. The four Critical findings are headline claims with no narrower form that stands. The fourteen Major findings either narrow a headline claim (B-08, B-11, C-05, F-01, F-02) or leave a stated conclusion of the paper without the evidence it needs (B-06, B-16, C-04, C-07, D-05, D-07, D-09, E-04, E-09); none is a caveat that the paper already states and respects.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The control linewidth curve of Fig. 8(a) was said to have a minimum near 25 K that Eq. 2 cannot produce, and from this that the two baselines "were not obtained in the same way". The curve is flat to 21 K and then rises. | Statement removed. Replaced by what the figure shows: the heterostructure curves lie below every point under 110 K, the control curves pass through them, and no fit range or parameter is reported. | `group_E.md`, `06_synthesis.md` (I-1, sec. 7), `05_methods.md` (Topic 6), `00_extraction.md` | E-07 | no |
| 2 | The widths were said to agree "at all temperatures" and the plotted linewidths "do not differ". The 90 cm⁻¹ mode is broader in the heterostructure above 150 K. A paraphrase stood in quotation marks. | Agreement stated for T ≤ 130 K (both modes) and for all temperatures (104 cm⁻¹ mode, 15 points); the high-temperature difference of the 90 cm⁻¹ mode stated; numbers updated (s.d. 0.07; +0.11 ± 0.23; gap up to 0.9 cm⁻¹); summary, plain-language summary and E-08 wording made consistent. | `group_E.md`, `06_synthesis.md` (sec. 1, I-1), `05_methods.md`, `00_extraction.md` | E-07, E-08 | no |
| 3 | All three room-temperature shifts were attributed to a 45–60 K temperature offset that "vanishes at low temperature". The 90 cm⁻¹ mode is offset by 0.2–0.6 cm⁻¹ at every temperature. | Statement limited to the two modes the paper quotes; the constant offset of the third stated, with the smooth slope difference of the other two. | `group_E.md` (E-04, E-06, E-08), `06_synthesis.md` (I-1), `05_methods.md` | E-04, E-06, E-08 | no |
| 4 | The isolated-flake frequencies were said to lie within ±0.1 cm⁻¹ of the fit "at all temperatures". The 290 K point of the 90 cm⁻¹ mode is 0.4 cm⁻¹ below it. | Range given as 10–250 K, exception named. | `group_E.md` (E-05), `06_synthesis.md` (sec. 2) | E-05 | no |
| 5 | A3 was called the one mode much larger than the rest, "five times" or "several times" any other; A11 (about 2.2 cm⁻¹), A6 and B3 were not weighed. On that basis B-06 was Contradicted. | A11, A6 and B3 added with their Table 1 values; B-06 lowered from Contradicted to Partially Supported with the narrower statement that stands; B-10 and section 2 corrected (A3 is 1.7 times A11). | `group_B.md` (B-06, B-10, summary), `06_synthesis.md` (sec. 2, I-4, Appendix A), `claims.json` | B-06, B-10 | B-06: Contradicted → Partially Supported |
| 6 | The PL mechanism was said to "fail" a size or order-of-magnitude check and to need "a major structural event", with no size computed. | The size is computed (0.02 to 0.035 Å) and the statement reduced to what is shown: no structural quantity is measured. | `group_D.md` (D-07), `group_F.md` (F-02), `06_synthesis.md` (I-2) | D-07, F-02 | no |
| 7 | S "above 150 K" was described from the single fit shown at 300 K. | Said so. | `group_D.md` (D-05), `06_synthesis.md` (I-2) | D-05 | no |
| 8 | The spread of T* was reported without the paper's own definition of T* as "around 120-140 K" (p. 2). | Definition quoted; three of five marks lie outside it. | `group_F.md` (F-01), `06_synthesis.md` (I-3) | F-01, C-05 | no |
| 9 | The arXiv record behind the remark on ref. [60] had no citation entry. | C-014 added, checked against the arXiv record. | `citations.json`, `01_checklist_and_references.md`, `06_synthesis.md` (sec. 4, sec. 6, Appendix B) | none | no |
| 10 | `run.json` gave citation verification as "partial"; the synthesis header and the citations table give "all". | `run.json` set to "all". | `run.json` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was), and no remaining instance of the statements corrected above.

## 7. Outcome

Citation verification: all.

Sources still unverified and the statements that rest on them: none. Nine sources were read as abstracts only (C-005, C-006, C-007 and C-009 to C-014); the review attaches to each only what its abstract says. What the paper attributes to ref. [30] (C-005) remains unchecked, and D-08 stays Cannot Evaluate.

Not checked in this phase: the journal versions of C-002, C-003, C-004 and C-008 (read as preprints); the mode assignments of Table S1 against ref. [28]; the Fig. S7 I–V values behind C-06; values in Minor findings other than the five sampled.
