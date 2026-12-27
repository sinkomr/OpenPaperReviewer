# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

How each was checked in this phase:

- Record lookup (`verify_citations.py`): 8 of 8 match. C-005 failed on the first run with HTTP 429 and matched on the second. For C-001 and C-008 the script could not compare titles (markup in the Crossref title); both were compared by hand and agree.
- C-001 (full text, saved copy of arXiv:2005.10861 opened): the recorded quotation, "two different magnetic phases coexist", "rarely observed", K2 = (0.25 0.25 0), the Lorentzian peak shape, and every moment the review takes from its Table 1 (4.952, 0.524, 5.856, 0.574, 1.042, 0.817, 4.127, 1.105, 4.920, 0.995 µB) are in the text; "TN1 ~ 50 K" appears four times; the Ru moment of "about 1.6 µB" used in `05_methods.md` and I-5 is on its p. 4.
- C-002 (full text, saved copy of arXiv:2609.17063v2 opened): the recorded quotation is present (split across a column break); its table lists Ba3GdRu2O9 with Gd = 7.94, Ru = 1.70, k1 = (0.5, 0, 0), fields 3247.90 and 5095.20 G and the comparison entry "Strong static Gd3+ dipolar field [58]"; 2234 and 2280 G (CoF2) and "symmetry-equivalent magnetic sub-orbits" are present.
- C-003 (full text, saved copy of arXiv:cond-mat/0207699 opened): the recorded quotation on the pulse width and the upper limit on precession frequencies is present; the Gaussian distribution "of width ∆/γµ" and the recovery "to a value of 1/3" are present.
- C-004, C-005, C-007, C-008 (abstracts, fetched again through the OpenAlex record): each recorded quotation is in the abstract and supports the statement attached to it. No Critical or Major finding and no Contradicted verdict rests on any of them.
- C-006 (was metadata, unverified): the abstract was fetched in this phase through the OpenAlex record. It confirms that the work is the zero-field relaxation study compared with Kubo-Toyabe theory, which is all the checklist names it for. Access is now abstract, status confirmed. The relation between a Gaussian rate and a field width stays attributed to C-003.

Every outside source named in phases 1 to 6 has an entry in `citations.json`. The paper's own references that were only record-checked in `01_checklist_and_references.md` are not used as evidence by the review.

## 2. Numbers

γµ = 2π × 0.013554 MHz/G = 0.08516 µs⁻¹/G throughout.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, D-07, I-1: zero-field rate from Eq. 4 and Table I | 691, 362, 107, 57, 47 µs⁻¹ | 690.7, 361.8, 107.5, 56.6, 46.9 | 2(γµHloc)²τc, e.g. 5 K: 2 × (0.08516 × 1488.2)² × 0.0215 = 2 × 126.74² × 0.0215 | yes |
| D-04: λ2 plateau read from Fig. 7 | 0.61, 0.84, 0.385, 0.31, 0.275 µs⁻¹ | 0.61, 0.84, 0.385–0.39, 0.31, 0.275 | re-read from a 300 dpi crop of p. 8: level of the fitted curve at the lowest fields in panels a to e | yes |
| D-04, D-07, summary: overshoot | 170 to 1100 times | 171 to 1132 | 46.9/0.275 = 171; 690.7/0.61 = 1132 | yes |
| D-04, I-1: Hloc needed for the plotted rates | 44, 68, 66, 62, 60 G | 44.2, 68.1, 66.0, 62.3, 59.8 | √(λ/(2τc))/γµ, e.g. 5 K: √(0.61/0.043)/0.08516 | yes |
| D-04: factor between tabulated and needed Hloc | 13 to 34 | 13.1 to 33.6 | 781.4/59.8; 1488.2/44.2 | yes |
| D-04, D-07, I-1: γµHlocτc | 2.72, 1.50, 0.57, 0.39, 0.35 | 2.72, 1.50, 0.57, 0.39, 0.35 | e.g. 0.08516 × 1488.2 × 0.0215 | yes |
| D-04 (extra check made here) | not stated | 22 µs⁻¹ at 5 K and 3000 G from Table I, against 0.05 plotted | 690.7/(1 + (0.08516 × 3000 × 0.0215)²) = 690.7/31.2 | mismatch holds at every field |
| D-04 (extra check made here): one unit slip | "not one constant factor" | if τc were in ns the rates would be 0.69, 0.36, 0.11, 0.057, 0.047 µs⁻¹ against 0.61, 0.84, 0.385, 0.31, 0.275, and the half-field would be 546 kG | division by 1000 | no single conversion reconciles table and figure |
| C-02, E-04, I-4: field width from σ | 1.2–3.1 G | 1.23, 1.53, 3.05 G | σ/γµ for 0.105, 0.13, 0.26 µs⁻¹ | yes |
| C-02, E-04: σ read from Fig. 3d | 0.105 (50 K), 0.26 (15 K), 0.13 (5 K) µs⁻¹ | 0.105, 0.26, 0.13 | re-read from a 300 dpi crop of p. 4 | yes |
| B-04, E-06, I-3: precession frequencies | 10.5–22.7 MHz | 10.53, 17.25, 19.62, 22.75 MHz | 0.013554 × 776.8, 1273, 1447.8, 1678.3 | yes |
| E-04, I-4: Gd frequencies | 44 and 69 MHz | 44.02, 69.06 MHz | 0.013554 × 3247.9, 5095.2 | yes |
| E-04: ratio of calculated field to Gaussian width | about 1000 to 4000 | 1064 to 4133 | 3247.9/3.05; 5095.2/1.23 | yes |
| E-05: calculated fields against fitted amplitude | 11 to 38 times | 11.4 to 38.1 | 776.8/68; 1678.3/44 | yes |
| B-03, I-3: Ho asymmetry loss | 73–79 %; A1 72 %, A2 81 % | 72–79 %; 72 %, 81 % | 1 − 5.3/19.2 = 0.724; 1 − 4.2/20.1 = 0.791; 1 − 2.6/9.3; 1 − 2.0/10.4. Amplitudes re-read from the p. 4 crop | yes (lower bound rounds to 72 or 73 depending on pairing) |
| C-02: Gd remaining fraction | 0.33–0.38 | 0.33–0.39 | 5.0/15.3 = 0.327; 5.3/13.7 = 0.387. Amplitudes re-read from the Fig. 3c crop | yes |
| D-03, E-05: powder longitudinal fraction at 3000 G | 0.81 (1678 G), 0.96 (777 G) | 0.805, 0.956 (also 0.852 for 1447.8 G, 0.884 for 1273 G) | average over the direction of the internal field of (r + c)²/(r² + 1 + 2rc), c uniform on [−1, 1], r = BL/Bint; done numerically and with the closed form 3/4 − 1/(4r²) + (r² − 1)²/(16r³) ln((r+1)/(r−1))² | yes |
| D-03: observed recovery at 5 K, 3000 G | 9.7/20.5 = 0.47 | 9.8/20.5 = 0.48 | A1 ≈ 6.75, A2 ≈ 3.05 re-read from Fig. 6a | yes, within reading error |
| B-07: scaled field at 30 K | 300–350 G, 4–5 MHz | 305–353 G, 4.1–4.8 MHz | 1447.8 and 1678.3 × 1.042/4.952; × 0.013554 | yes |
| B-07, I-5: excursion at 46 K | rates rise by 20–40 % | 19 % and 42 % | 0.285/0.24; 0.85/0.6 | yes |
| D-05 (random): half-fields | 546, 939, 1925, 2135, 2216 G | same | 1/(γµτc) | yes |
| D-05 (random): ν = 1/τc | 188.7 MHz at 60 K, "exactly" | 188.68; Table I prints 188.6 | 1/0.0053 | corrected wording (correction 5) |
| D-05 (random): A2 at 3000 G, 30–60 K | 6–7.5 % | 7.5, 7.1, 5.8 % | re-read from Fig. 6c–e | corrected to 5.8–7.5 (correction 5) |
| E-03 (random): Gd effective moment | 7.94 µB | 7.937 | 2√(3.5 × 4.5) | yes |
| E-07 (random): λ1/λ2 at 100 K | about 3 | 3.0 | 0.45/0.15 | yes |
| A-03 (random): Gd background share | 40 % | 39 % | 11/(11 + 16.9) at 50 K | yes |
| C-06: Ho A1/A2 values | 0.72 (2 K), 3.07 (10 K), 0.3–0.5 (25–40 K), 1.0–1.7 (50–100 K) | same | re-read from the Fig. 4 crop | values yes; one sentence about them was wrong (correction 4) |

## 3. Quotations

`build_claims.py` compared all 40 claim texts with the paper's text: 21 exact, 16 as words only, 3 not found.

Checked by hand against the reading-order text and the column-layout text, all belonging to Critical or Major findings:

- Not found by the script: B-04 (the sentence is interrupted by the caption of Fig. 2), B-07 ("quasi-static" is hyphenated across a line in the abstract), E-06 ("machine-learning-assisted" likewise). All three are verbatim and correctly located.
- Words only: C-02, C-05, C-06, D-03, E-03, F-01, F-03. All verbatim; the differences are the spacing of chemical formulae and subscripts (Ba3 HoRu2 O9, TN 2). E-03 marks an omission with an ellipsis. Also checked although matched exactly: D-07, F-02.
- Quotations inside the blocks of Critical and Major findings (the decoupling premise and the ISIS resolution sentence on pp. 3 and 5, "cannot be fitted reliably", "inconsistent with a homogeneous magnetic state", "or have multiple muon sites", the conclusion's "absence of coherent oscillation", the four quotations in F-04) were matched against the text: all verbatim.

Words only and not checked by hand (none belongs to a Critical or Major finding): A-01, A-02, B-01, B-03, B-05, B-06, B-08, F-05, F-06.

## 4. Consistency

None. Verdict, severity, confidence and tier agree for all 40 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by program after the rebuild). The counts in the summary (11 Supported, 14 Partially Supported, 12 Unsupported, 3 Contradicted; 2 Critical, 17 Major, 10 Minor) match. The seven headline claims obey the rubric's rule: the two judged Unsupported are Critical, the five judged Partially Supported are Major. All three Contradicted verdicts and both Critical severities have a basis in a location of the paper.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Critical) | Strong fields are shown independently by the lost asymmetry and by the incomplete recovery at 3 kG; "distributed timescales" means the two components and the change of τc with temperature. | yes, in the block: the claim is what the Redfield analysis demonstrates; one τc per temperature and one fitted component is not a distribution; fields plus dynamics occur in a uniform magnet and in the paramagnet rows of Table I | none | — |
| F-03 (Critical) | The Ho inhomogeneity is known from neutron diffraction [18], and the Gd compound has one transition and a Gaussian line shape, so the contrast stands. | yes, in the block and I-2: the claim is that "our results establish" the contrast and its mechanism; the Gaussian term exists at 50 K and is 1–3 G wide; no measurement tests the mechanism; two members only | none | — |
| D-04 | A different definition of Hloc or a unit convention may relate Table I to Fig. 7. | yes, and extended here: the factor is not constant (171 to 1132), a τc in ns does not reconcile them, and the mismatch holds at 3000 G as well as at zero field (Section 2) | answered with evidence | — |
| B-02 | The sentence only "suggests" heterogeneity and names multiple muon sites as an alternative. | yes: the conclusion lists the two components among the signs of a broad distribution of environments, so the stated alternative is set aside | none | — |
| B-04 | The resolution caveat is stated in the next sentence. | yes: Sec. IV repeats the inference without the caveat | none | — |
| B-07 | At 46 K, and only there, both rates rise above the trend by more than their error bars and the amplitudes change: that is the anomaly at TN1, and the source of the value 46 K. | partly. The block treated the point as a fit artefact but also said the value came "from earlier work", which no source supports. | answered with evidence; wording corrected (correction 2). One point at which two anti-correlated amplitudes swap, with no loss of total asymmetry, does not locate a transition; verdict unchanged | — |
| C-02 | The Gaussian fraction of the relaxing signal rises below 14.5 K (p. 4), as a static narrow distribution would give. | yes: the fraction rises because the exponential amplitude collapses; the Gaussian amplitude itself falls, σ falls on cooling, and the term is present at 50 K | none | — |
| C-05 | Exponential against Gaussian line shape is a standard indicator of broader against narrower distributions. | yes: both ordered-state distributions are in the lost asymmetry; an exponential points to dynamics [C-003] | none | — |
| C-06 | The sharpest feature of the ratio, 3.07, is at TN2, where [18] finds coexistence. | no. The block said the largest variation lay between 20 K and 46 K, which is wrong. | answered with evidence; sentence corrected (correction 4). At 10 K A2 has already dropped and A1 has not (Fig. 3a), so the peak marks the onset of order at two components, not a ratio of coexisting phases; the ratio is not 2 in the paramagnet either. Verdict unchanged | — |
| C-07 (Contradicted) | "1:2" means the one-third longitudinal and two-thirds transverse parts of a static powder, not site multiplicities. | yes: the whole residual signal is already about one third of the paramagnetic asymmetry (0.33–0.39), and the Gaussian term is 1–3 G wide against calculated fields of 3–5 kG; on the multiplicity reading both sites are 24l | none | — |
| D-03 | Incomplete decoupling at several kG shows that part of the sample is not static. | yes: 3000 G is only 1.8 to 3.9 times the calculated fields; static fields with fluctuations at every site give the same signal; no volume fraction is measured | none | — |
| D-06 | Hloc of about 800 G at 50–60 K is far above a nuclear or dilute-moment value. | yes: a fluctuating-field amplitude of that order is what uncorrelated Ho3+ moments give, and the values do not reproduce Fig. 7 | none | — |
| E-03 | The claim only reports what the model returns for the stated moments. | yes: a dipolar field is undefined without a magnetic structure, the paper states none for the Gd compound, and [C-002] shows the Ho vector was used. No passage of the paper supplies the structure, so nothing supports a lower verdict | none | — |
| E-04 (Contradicted) | "Aligns" is meant qualitatively: large, discrete fields go with a static, homogeneous state. | yes: fields of 3–5 kG give 44–69 MHz precession, not a 0.1–0.26 µs⁻¹ Gaussian decay, and the Gaussian term exists at 50 K | none | — |
| E-05 | Both numbers are of order 1 kG, which is agreement in scale. | yes: the fitted values do not reproduce the fits, the quantities differ in kind, and Table I gives similar values in the paramagnet | none | — |
| E-06 | The calculation shows several distinct fields, hence a distribution, consistent with the lost signal. | yes: the narrower statement is kept (Partially Supported); no measured distribution exists to confirm against | none | — |
| F-01 | Each listed characteristic is observed, and [18] shows coexisting phases. | yes: the block grants the observations and assigns the inhomogeneity to [18] | none | — |
| F-02 | Different fit functions and different numbers of transitions are a fundamental difference. | yes: kept as the narrower statement; LF data exist for one compound only (p. 2) | none | — |
| F-04 | The comparison with other Gd-containing families supports 4d–4f competition over anisotropy. | yes: argument by analogy, no test, and two attributions in Sec. IV | none | — |

Severity re-rated on the rubric's tests alone: no change. D-07 and F-03 are headline claims of which no narrower form asserting the same thing stands. Each Major finding either narrows a headline claim (B-07, C-02, E-06, F-01, F-02) or removes a step on which a headline claim or a conclusion in Sec. IV rests. B-02 and B-04 concern limitations the paper states, but its conclusions ignore them, so they are not reduced to Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 was unverified at metadata level | abstract opened; access abstract, status confirmed, quotation and URL recorded; citation verification set to all; the summary sentence, Appendix B, Appendix C and the checklist tag updated | `citations.json`, `06_synthesis.md`, `01_checklist_and_references.md`, `run.json` | none | no |
| 2 | B-07 said the 46 K value "is taken from earlier work", which no source read supports; the cited work gives about 50 K | replaced by: no source is stated, and the value coincides with the single 46 K point at which the fitted rates and amplitudes jump | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-5) | B-07 | no |
| 3 | B-08 summary said 46 K matched no "anomaly shown here"; it coincides with the single-point excursion in Fig. 3a,b | summary and literature line reworded | `03_scrutiny/group_B.md`, `claims.json` (rebuilt) | B-08 | no |
| 4 | C-06 said the largest variation of the Ho ratio lies between 20 K and 46 K; the largest value, 3.07, is at 10 K | sentence replaced, with the reason the 10 K peak does not show coexistence | `03_scrutiny/group_C.md` | C-06 | no |
| 5 | D-05 gave A2 at 3000 G as 6–7.5 % (60 K point is 5.8 %) and said ν recomputes "exactly" (188.68 against 188.6 printed) | 5.8–7.5 %; "to within rounding" | `03_scrutiny/group_D.md` | D-05 | no |

`claims.json` was rebuilt with `build_claims.py` after the corrections.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source is marked as an error, and no file still describes C-006 as unverified or unopened.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Five of the eight sources (C-004 to C-008) were read as abstracts only; no Critical or Major finding and no Contradicted verdict rests on them. The paper's reference [36], cited for Eq. 4, was not opened and is not cited by the review: the check of Table I against Fig. 7 uses the paper's own equation.
