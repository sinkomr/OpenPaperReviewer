# Verification log

Done in a fresh context: yes. This phase was done by a separate agent that had the output files of Phases 0 to 6, the paper and the skill, but not the reasoning that produced the review. `review.verification_context` is `separate`.
Web access: yes, through an allowlist. arxiv.org, export.arxiv.org, api.crossref.org, doi.org and www.nature.com were reached. zenodo.org and github.com were not allowed; no source in the citations table is hosted there (they hold the paper's own code and data deposits, which stay unopened, as Appendix C of the synthesis says).

Order followed: the record lookup on `citations.json` and the claim check that builds `claims.json` were run first, before any reading. Record lookup: 15 of 15 records match (C-006 timed out on the first run and matched on the second). Claim check: 41 claim texts, 41 exact matches in the paper's text.

## 1. Sources

Fifteen outside sources are cited anywhere in Phases 1 to 6 (found by searching every file for citation ids, DOIs, arXiv numbers and URLs); each has an entry in the citations table. None gave an error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (15 sources).

What was done for each, in this phase:

- **Records.** Authors, title, venue, volume, pages or article number and year were confirmed at Crossref for C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-011, C-012 and C-013, and for the journal version of C-010 (IEEE Trans. CAD 25, 1000–1010 (2006), which the draft table had marked as not checked). Authors, title and version were confirmed from the arXiv record for C-006, C-009, C-010, C-014 and C-015.
- **Sources behind Major findings, opened again by this agent.** C-010 (F-02): arXiv v5 full text fetched; the 2^(n+1) − 2n bound, "a factor of four away from the theoretical lower bound" and the nearest-neighbour statement were read in it. C-004 (F-03, F-04): the article page at nature.com fetched; the timing sentence, "less than 2% difference in Rwp", the 9027 patterns of the Rietveld comparison and the ensemble uncertainty maps were read in it. C-011 (F-03) and C-009 (F-06): abstracts fetched from the arXiv record; both quotations are in them. C-002 and C-003 (cited in F-02 through A-04): arXiv full texts fetched and searched; neither contains pre-training, fine-tuning or a neural network, as the review says.
- **The other sources.** Every recorded quotation was matched against text fetched in this phase: full text for C-001, C-005 and C-006, the Crossref abstract for C-007 and C-008, the arXiv abstract for C-012 to C-015. All 15 quotations were found; the only difference is the superscript in C-010 and C-005, which the notes already state. Each quotation supports the statement the review attaches to it. For C-001 the full text was also searched for the thing the review says is absent (a circuit coupled to a classical MLP): "perceptron" and "hybrid" occur only in its reference list.
- **Access levels.** Full-text sources were fetched in full and searched for the statements attributed to them; they were not read end to end in this phase. C-009 is recorded as `abstract` although its PDF was fetched, because only the abstract was read.
- **Reference-list statements checked on the way.** The DOI the paper gives for its ref. [9] returns 404 at doi.org and has no Crossref record, as the review says. The Crossref record for ref. [27] showed an error the review had missed (correction 6).

## 2. Numbers

Figure values behind Major findings were read again from the extracted images with a new script written for this phase, which shares no code with the earlier scripts (panel bounds from the dark panel area; the colour bar of each panel as look-up table; one sample at the centre of each data pixel on the exact grid, which is 4 image pixels in Figs. 8 and 9 and 876/147 in Fig. 7; pixels inside the inset disc, off the colour bar or with a Rietveld value below 2% of the scale excluded). Figs. 9 and 6 and the battery panel of Fig. 4 were also viewed.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-05, F-04: Fig. 9 ΣHQNN/ΣRietveld | 0.85, 0.73, 0.53, 0.94 (LCO, graphite, Al, Cu) | 0.848, 0.727, 0.530, 0.944 | sums over pixels where the phase is present, re-read as above | yes |
| I-1, E-05, E-06, F-04: Fig. 9 median relative error | 0.15, 0.20, 0.67, 0.07 | 0.149, 0.195, 0.670, 0.071 | medians of the bottom-row panels | yes |
| E-05, E-06: Fig. 9 shares | graphite 42% above 0.25 and 27% above 0.5; Al 77% above 0.25 and 65% above 0.5; bulk LCO 15% below 0.10 | 41%, 27%; 77%, 65%; 17% | shares of the same pixels; bulk taken as Rietveld above half its 90th percentile | yes, within the stated reading uncertainty |
| E-06, by eye | Al error panel 0.6–0.8 along the whole foil; HQNN Al panel dark where Rietveld is orange | seen in the image; median Rietveld 0.61 against median HQNN 0.22 on Al pixels | Fig. 9 viewed; medians from the re-reading | yes |
| 00_extraction: bottom rows equal \|HQNN − Rietveld\|/Rietveld | within 0.007 (Figs. 8, 9) | mean absolute difference 0.003–0.008 | recomputed from the two upper rows, compared with the bottom row | yes |
| F-04, I-1: Fig. 7 medians | LSM 0.105, YSZ 0.059, NiO 0.041 | 0.110, 0.060, 0.039 | as above, 147 × 147 grid | yes |
| F-04, I-1: Fig. 8 medians | LCO 0.032, graphite 0.039, Al 0.28, Cu 0.165 | 0.032, 0.034, 0.278, 0.165 | as above | yes |
| I-1: bulk LCO and graphite pixels above 10% | about a quarter | 22% and 27% | 1 − 0.78; 1 − 0.73 | yes |
| Section 2: weight-fraction totals | within 2% except Al (0.87) | 1.01, 1.02, 0.99 (Fig. 7); 0.99, 1.01, 0.87, 1.02 (Fig. 8) | ΣHQNN/ΣRietveld | yes |
| B-05: target SD implied by R² = 0.943 and RMSE = 0.001 | 0.004 | 0.0042 | 0.001/√(1 − 0.943) | yes |
| B-05: stated RMSE too small by | 50 to 200 times | 50 to 200 | 0.05/0.001; 0.2/0.001 | yes |
| B-05: residual RMS in Fig. 6 | about 0.10, 0.20, 0.15 (±30%), Cu about 0.05 | 0.106, 0.209, 0.160, 0.074 | own estimate: root-mean-square of (y − x) over marker pixels, unweighted, which overstates slightly; Fig. 6 viewed, four identical titles confirmed | yes; far above 0.001 on any reading |
| F-02: CNOT bound for six qubits | 116 | 116 | 2⁷ − 2·6 | yes |
| F-02: probability of no two-qubit error | 0.94, 0.53, 0.81 | 0.942, 0.526, 0.814 | 0.995¹²; 0.995¹²⁸ (12 + 116); 0.995⁴¹ (12 + 116/4) | yes |
| F-03: experimental patterns | 26,222 | 26,222 | 7,879 + 18,343 | yes |
| F-03, C-03: time per pattern | 0.100 s and 0.102 s on the processor; 0.56 s compilation; 0.66 s in all | 0.1001, 0.1016, 0.563, 0.663 | 3840/38,343; 2833/27,879; 21,600/38,343; sum | yes |
| F-03: cost of one feature; shot noise | about 4 × 10³ multiplications; 0.02–0.04 | 4096; 0.022–0.039 | 64²; 1/√2016, 1/√672 | yes |
| F-06: weights in a tower | several tens of thousands | 36,675 (SOFC), 47,108 and 47,172 (battery) | shared layers 18→64→64 (5,376) plus 10,433 per phase branch 64→64→64→32→1 | yes |
| Random: B-03 implied variance | 2649, 1201, 522; 2587 with favourable rounding | 2649, 1201, 522; 2587 | RMSE²/(1 − R²) | yes |
| Random: C-03 comparison | 0.5 ms; about 1,300 times slower; 1.75 s; about 2.6 times faster | 0.5 ms; 1,320; 1.755 s; 2.66 | 10/20,000; 0.66/0.0005; 15,840/9,027; 1.755/0.66 | yes |
| Random: F-08 | 10⁶ patterns in under ten minutes | 8.3 min | 10⁶ × 0.5 ms | yes |
| Random: E-03 bin width | about 0.045° | 0.0455° | (4.698 − 1.785)/64 | yes |
| Random: E-02 root-mean-square difference | 7.5 wt.% (LCO), 10.2 wt.% (graphite), stated after the bulk statistics | 7.5 and 10.2 over all pixels where the phase is present; 7.1 and 8.6 over bulk pixels | √mean((HQNN − Rietveld)²) | value right, label wrong: correction 2 |

One point of method, with no effect on any value: the earlier scripts sampled Figs. 8 and 9 on a 220 × 220 grid, but the panels as printed show data pixels of exactly 4 image pixels, 219 across the detected panel, so one column was read twice. The re-reading on the exact grid reproduced the three tables of `00_extraction.md` to within 0.005 for every median and every ratio and 0.04 for every share (largest differences: NiO share below 0.05, 0.51 against 0.55; Cu scale-factor share below 0.10, 0.65 against 0.68). A note was added to the extraction (correction 7). Fig. 4, battery panel, viewed: one reflection marker each for Al and Cu, as I-1 says.

## 3. Quotations

- **Claim texts.** All 41 were compared mechanically with the paper's text: 41 exact.
- **Other quotations.** Every double-quoted string in the files of Phases 0 to 6 was compared mechanically with the paper's text: 235 strings, 186 exact. Of the 49 not matched, 9 are fragments between two quotations that the pattern picked up, 20 are quotations or titles from outside sources (all found in the sources fetched in this phase, section 1), and 20 are from the paper: text inside figure graphics and panel titles, which the text layer does not hold, or strings broken across lines.
- **Checked by hand, because they belong to Major findings.** "R2=0.943, RMSE=0.1%" (B-05, I-1): text inside Fig. 6, absent from the text layer; confirmed on the image, identical above all four panels. In F-06 the one-word quotation "confirms" was attached to the Fig. 5 sentence, which reads "These results confirm that…"; made exact (correction 4). The other quotations in I-1, I-2, B-05, E-05, E-06, E-07, F-02, F-03, F-04 and F-06, including those of one to three words, were found verbatim in the paper's text, and their locations were checked against it.
- **Not matched mechanically, and matched by hand.** "cross-backend calibration subset" and the Table 2 row label "Real-QPU feature acquisition (20k simulated + experimental)": both are broken across lines in the text layer and are verbatim.
- **Not matched and not checked by hand (they belong to Minor findings).** Text inside the Fig. 2 graphic: "2,048 effective shots per circuit evaluation", "2,048 effective shots", "Same IBM QPU circuit" (A-03, C-04). The Fig. 5 panel titles "LCO R2=0.963, RMSE=9.9%", "YSZ R2=0.968, RMSE=6.2%", "NiO R2=0.895, RMSE=7.4%" (B-03; the six numbers are in the paper's text, the panel label "LCO" is only in the image).

## 4. Consistency

Verdict, severity, confidence and tier agree for all 41 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json`, which was built by the method's script from the registry and the blocks. All eight Major claims stand in the heading of an issue in section 3; the counts line and section 9 agree with `claims.json`.

One defect of form: the Basis lines of D-03, E-02, E-05 and E-06 held a semicolon inside a parenthesis, which the script reads as a separator, so `claims.json` carried broken basis entries such as "paper: Al and graphite visible by eye)". Fixed (correction 1).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The pair R² = 0.943, RMSE = 0.1% is one statistic pooled over the four outputs and repeated above each panel, and the text says "uniform" for that reason; the RMSE may be in other units. | Yes, in the block under Alternatives: the caption calls the values "phase-wise", and residuals of 0.05–0.2 on a 0–1 axis fit no reading of 0.1%. | none | — |
| E-05 | The sentence is about spatial distributions, and the review agrees every phase is placed where Rietveld places it; one-sided offsets could come from normalising the two sets of maps differently. | Yes, in the block under Alternatives and in I-1: the paper plots both on one 0–1 scale and takes their relative error, so it treats them as comparable; the HQNN Al map is also broken and spotty where the Rietveld band is continuous. | none | — |
| E-06 | The large errors are on the Al foil, which is one of the "thin metallic current collector boundaries" the sentence names; relative errors are inflated where the Rietveld value is small. | Yes: a median of 0.67 along the entire foil is not a "slight edge deviation", and on Al pixels the Rietveld value is not small (median 0.61 against 0.22 for HQNN, re-read in this phase). Graphite, a bulk active material, has 27% of pixels above 0.5. | none | — |
| E-07 | The decoder does return scale-factor maps of the right shape for all four phases from 19 inputs, and Cu and LCO are close. | Yes, in the block: the claim says "accurately"; three phases of four are low by 15–47% and the synthetic test scatters widely for graphite and Al. | none | — |
| F-02 | Heads fitted to hardware features reach the Fig. 5 accuracy and give the maps of Figs. 7–9, and the SOFC maps come from a processor other than the one used for the main calibration; that is stability in practice. The paper never claims an ablation. | Yes, in the block: the claim is causal ("ensuring"), nothing removes either ingredient, head retraining alone may absorb the distortion, and the paper does not say how the SOFC calibration carried over. | none | — |
| F-03 | The paper says itself that it claims no advantage in speed or accuracy (Introduction, p. 2; Conclusions, p. 11), so "practical utility" means practical feasibility; a limitation the paper states is at most Minor. | In part. The block noted the paper's own framing but not why the stated limitation does not settle it. | answered with evidence: the paper goes on to assert utility despite the limitation, in the abstract, in Sec. 3.3 ("demonstrates the practical utility of parametrised quantum circuits") and in the Conclusions ("provides evidence towards the utility of physical quantum processors"); the sentences were added to the block (correction 5). Verdict and severity unchanged. | — |
| F-04 | The weight-fraction maps agree closely for the main phases; the paper itself points to larger errors at interfaces and foils; and it does give numbers ("typically below 5–10%", "well below 5%"). | In part. The review tests both bounds (D-03, E-02) but said the paper "gives no number". | answered with evidence: the wording was corrected in F-04 and I-1 (correction 3). The finding stands: the paper gives no figure of any kind for the scale factors, which the re-reading in section 2 confirms are low for three phases of four. | — |
| F-06 | The weight-fraction tower receives nothing but the 18 hardware features, so the features must encode the composition; the paper does not claim the circuit beats a classical reduction. | Yes, in the block: sufficiency is granted in the strongest reading; what is not shown is the circuit's part in it, and for scale factors recovery is inaccurate and absolute intensity enters through a classical input. | none | — |

Severity re-rated on the rubric's tests alone:

- **F-02, F-03, F-04, F-06** are headline claims judged Partially Supported; the rubric makes a headline claim that stands only in a narrower form Major. Whether each is really a headline claim was considered: F-02, F-03 and F-04 are sentences of the abstract, and F-06 is the Conclusions' statement of what the quantum circuit contributes, which is the paper's central interpretive claim. All four stay headline, and Major.
- **F-03 and the rule on stated limitations.** The paper states that the hardware is slower and not more accurate, which would cap a finding at Minor unless the conclusions go on to ignore it. They do: utility is asserted in the abstract, Sec. 3.3 and the Conclusions. Major stands.
- **B-05, E-05, E-06, E-07** are not headline claims. If these findings are right, a substantial conclusion, that the framework recovers scale factors accurately (one of the two outputs named in the abstract and the Conclusions), must be narrowed to shape only, and for Cu to value. That is the test for Major, not Minor: after the correction the conclusion does not stand as written. Major stands for all four.
- **Contradicted (B-05, E-06).** Both rest on locations in the paper that anyone can check (Fig. 6 and its titles; Fig. 9, bottom row), and on no outside source. Both figures were viewed in this phase.

No verdict, severity or confidence was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Basis lines with a semicolon inside a parenthesis were split into broken basis entries in `claims.json` | Semicolons inside the parentheses replaced by commas; `claims.json` rebuilt | `03_scrutiny/group_D.md`, `03_scrutiny/group_E.md`, `claims.json` | D-03, E-02, E-05, E-06 | no |
| 2 | E-02 gave root-mean-square differences of 7.5 and 10.2 wt.% directly after the bulk statistics; they are for all pixels where the phase is present | Sentence now says so and adds the bulk values (about 7 and 9 wt.%) | `03_scrutiny/group_E.md` | E-02 | no |
| 3 | "The paper gives no number for this agreement": it gives two verbal bounds for the weight fractions | Reworded to "no statistic", naming the two bounds and noting that the scale factors have none | `03_scrutiny/group_F.md`, `06_synthesis.md` | F-04 | no |
| 4 | One-word quotation "confirms" attached to a sentence that reads "confirm" | Made exact | `03_scrutiny/group_F.md` | F-06 | no |
| 5 | F-03 did not answer the reply that the paper states the limitation itself | Three sentences added, with the two passages where the paper asserts utility all the same | `03_scrutiny/group_F.md` | F-03 | no |
| 6 | Ref. [27]: the review recorded a wrong volume and article number but missed that the author names are wrong too ("Lorenzo Agliardi, Antonio Mastroianni" against Gabriele Agliardi, Giorgio Cortiana in the Crossref record of the cited DOI) | Added to the reference triage and to sections 4 and 6 of the synthesis | `01_checklist_and_references.md`, `06_synthesis.md` | none (cosmetic) | no |
| 7 | The extraction described the sampling of Figs. 8 and 9 as 220 × 220 data pixels; the printed panels show 219 data pixels of 4 image pixels, so one column was read twice | Note added with the result of the independent re-reading; Appendix C of the synthesis says the tables were reproduced | `00_extraction.md`, `03_scrutiny/group_E.md`, `06_synthesis.md` | none | no |
| 8 | Draft citations table: journal details of C-010 marked as not checked; entries unchecked | Every entry checked as section 1 describes; notes updated; all statuses set to confirmed | `citations.json` | none | no |
| 9 | Dates: the review ended on 2026-12-21 (system clock, `date -u +%F`), the header and `run.json` said 2026-12-20 | `review.finished` set to 2026-12-21; the Review line of the synthesis header set to the same date | `run.json`, `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not sources of the review, and still unopened: the paper's code repository and its two data deposits (hosts not reachable in this run), and the paper's ref. [16], a book; the synthesis lists these in Appendix C.
