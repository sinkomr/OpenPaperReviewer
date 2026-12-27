# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | - | - | - | - | - |

Valid: C-001 to C-008 (8 sources). The record lookup matched first author, year and title for C-002 to C-008. C-001 is a code repository with no identifier; its quoted line, commit f2f183b and date (21 October 2026) were checked in the clone.

The quotations of C-002 to C-008 were found in the downloaded texts by a match that ignores spacing and punctuation. These statements were then checked in the sources:

- **C-001:** `sample_mixture` draws from the whole valid library; the mixtures are split afterwards; the 20,000 hardware patterns come from split 0. The test metrics of the pre-training script average R2 over phases and pool RMSE over phases. No script writes the maps or applies a phase mask. The repository's two map images show the same battery maps as Figs. 8 and 9 and also have no unmasked output.
- **C-002:** 20 measured patterns, IonQ Aria; the cosine kernel did best.
- **C-004, C-005:** the words "neural network", "pre-train" and "fine-tun" do not occur in either text.
- **C-006:** "ca. 20,000 diffraction patterns" and "orders of magnitude faster" are both there.
- **C-007:** a perceptron appears only in the title of one of its references.

## 2. Numbers

Figs. 7-9 were read again with a new script. It finds the panels from the image itself, detects the red marks by colour, takes the centre of each map pixel and matches it to the inferno colours. A second variant, the median over each map-pixel block, was also run. It rejects about a third of the battery pixels, because the blocks are only 4 image pixels wide, so its battery values are used only to check for mismatched zeros.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: identical zeros, Figs. 7, 8 | no mismatch in 36,201 phase pixels | no mismatch in 36,155 (LSM 1,034, YSZ 6,587, NiO 6,096, LCO 7,230, graphite 8,343, Al 2,895, Cu 3,970) | colour index above 0 in one map only; the same at index above 1 and 2; the same with the block-median variant | yes; the totals differ by the width of the margin around the red marks |
| D-01: Fig. 9 | outlines identical | no mismatch in 22,425 phase pixels; same outlines as in Fig. 8 | as above; one graphite pixel differs if the cut is moved to index above 2 | yes |
| D-01, I-1: one-phase pixels | 7,593 of 15,017 (51%), 100 wt% in both | 7,578 of 15,003 (50.5%), exactly 100 in both | count of phases per pixel | yes |
| D-01: R2, battery mixed pixels | 0.57, 0.53, 0.16, 0.34 | 0.56, 0.53, 0.15, 0.34 | 1 - SSE/SST | yes |
| D-01: R2, SOFC | 0.90, 0.48, 0.84 | 0.90, 0.48, 0.84 | same | yes |
| D-03, I-3: YSZ near the edge | 52.0 against 42.7 (Rietveld); 44.3 against 44.8 (HQNN) | 50.9-52.6 against 42.8; 44.5-45.7 against 44.9 | mean over pixels 2-4 from the outer edge, by Euclidean distance; bulk deeper than 8 | yes |
| D-03, I-3: ring without LSM | rise 8.4 and 3.1 wt%, n = 390 | 7.9 and 2.9, n = 394 | 3-5 pixels from the edge. For other depth ranges the HQNN keeps 33-38% of the Rietveld rise | yes |
| D-05, I-1: LCO with graphite | 1,492 pixels, 10% | 1,487 of 15,003, 9.9%; the same pixels in both maps; 65 of 654 in the small marked circle | both above zero | yes |
| D-06, I-2: mixed pixels | median 9% and 21%; 26% and 11% below 5% | 9.0% and 20.9%; 26% and 11% | abs(H - R)/R; printed error maps give 9.0% and 20.8% | yes |
| D-06: shares | 60%, 54% mixed; 45%, 49% above 5% | 60%, 54%; 45%, 49% | 4,372/7,230; 4,540/8,343 | yes |
| D-07, I-2: Al | median 67%, mean 0.30 against 0.57 | 67.5%, 0.300 against 0.565; error map 67.1% | as above | yes |
| D-07, I-2: graphite with Cu | median 51%, 0.32 against 0.55 | 51.3%, 0.317 against 0.549 | as above | yes |
| D-07: one-phase pixels, and Cu | about 15% low; Cu 7% | 15.8% (LCO), 15.0% (graphite); Cu 7.5% | as above | yes |
| D-08: r and R2 | r 0.98, 0.99, 0.81, 0.75; R2 0.80, 0.96, 0.23, -2.6 | r 0.98, 0.99, 0.80, 0.75; R2 0.80, 0.96, 0.23, -2.6 | LCO, Cu, graphite, Al | yes |
| C-01 | SD 51.5 wt%; 50.9 with rounding | 51.5; 50.9 | 9.9/sqrt(1 - 0.963); 9.85/sqrt(1 - 0.9625) | yes |
| C-02, I-4: scatter | 0.11, 0.21, 0.16, 0.07 | 0.105, 0.208, 0.158, 0.070 over inked pixels; 0.14, 0.24, 0.18, 0.10 over separate blobs | RMS of predicted - target; both rough because points overlap | yes |
| C-02: implied SD | 0.004 | 0.0042 | 0.001/sqrt(0.057) | yes |
| C-02: pooled RMSE | about 10% of full scale | 5-15% | "0.1" rounded to one decimal | reworded |
| B-04: CNOT counts | 12; at least about 29 | 12; 28.5 | 6 x 2; (63 - 6)/2 | yes |
| D-07: reflections | Al 111 at 4.14, LCO 006 at 4.10, LCO 101 at 4.03 degrees; one and two bins | 4.140, 4.100, 4.031; bins 51, 50, 49 | Bragg's law, 73.3 keV, mid-range cells of Table 1, bin 0.0455 degrees | yes |
| E-01, I-5: head weights | about 94,000 | 94,280 | 47,108 + 47,172 for four phases | yes |
| B-01 (other) | 298 and 302 us | 298.1 and 302.4 us | 3,840 s/(38,343 x 336); 2,833 s/(27,879 x 336) | yes |
| B-06 (other) | 0.66 s, 0.10 s, 3.4 h | 0.663 s, 0.100 s, 3.38 h | (21,600 + 3,840)/38,343 | yes |
| A-04 (other) | 4.55 g/cm3 | 4.55 | 96.086 x 1.6605/35.05 | yes |
| D-02 (other) | 5.7% and 4.3%; constant 2.7% | 5.7% and 4.4%; constant 2.9% | depends slightly on how depth is defined | now "about 2.8%" |
| B-03 (other) | 21% and 8% below | 21.2% and 8.3% | 7,879/10,000; 18,343/20,000 | yes |

Fig. 6 was looked at directly. All four panels carry the same label; graphite and Al have many points far below the diagonal and Cu does not. The Al panel also shows fewer points.

## 3. Quotations

All 33 claim texts and all quotations in double quotes in phases 0 to 6 were matched mechanically with the paper's text. Thirty-one claim texts are exact. D-03 and D-08 were not found because a page break interrupts them (pp. 8-9 and 10-11); read by hand, both are verbatim. The label "R2=0.943, RMSE=0.1%" is inside Fig. 6 and was read there. The other unmatched quotations are from outside sources and were found in those.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. The group summary counts are right (9 Supported, 15 Partially Supported, 5 Unsupported, 4 Contradicted). `claims.json` was rebuilt after the corrections.

## 5. Defence pass

Severity was rated again on the rubric's tests for each finding. No rating changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | A trained softmax can give values so small that they are drawn as zero, so the match may be genuine; the text also mentions "masked experimental pixels" (p. 6). | in part: the review said a softmax never returns zero, but not that small values look like zero | answered with evidence: a network with 6-10 wt% errors would miss in some of 36,000 pixels, and the scale factors, from linear outputs, have the same zeros; the mask on p. 6 selects sample pixels, not phases | - |
| D-03 | A rim of high YSZ is visible in the HQNN map, and an electrolyte of about 5 um is thinner than a pixel. | yes, in D-03: the reference shows the ring at the same pixel size, and the HQNN keeps about a third of the rise | none | - |
| D-05 | "Without spatial overlap" describes the magnified inset, not every pixel. | no | answered with evidence: about 10% of the pixels in the marked circle also hold both phases, in both maps | - |
| D-06 | "Bulk electrode layers" means the interior of the layers, and p. 9 names larger errors at foils and interfaces. | yes, in D-06: one-phase pixels are fixed at 100 wt%, and 60% and 54% of the pixels are mixed | none | - |
| D-07 | The text admits deviations along the foils, and Al has one weak reflection. | yes, in D-07: the text calls them slight, and the median is 67% | wording made exact ("most of the foil") | - |
| D-08 | The maps look alike, and r is at least 0.75 for all phases. | yes, in D-08: R2 is 0.23 and -2.6 for graphite and Al, and the outlines are shared | none | - |
| C-02 | A misprint: pooled scores were printed on each panel. | yes, in C-02 and I-4 | none; "exceptional linear fidelity" for all four phases (p. 7) must still be narrowed for graphite and Al | - |
| B-04 | The synthetic test ran on real hardware and scored well, so the scheme works under noise. | yes, in B-04: retraining the heads can absorb a fixed distortion, and no step was removed or repeated | none | - |
| E-01 | The paper claims no superiority over classical methods (pp. 2, 11), so no baseline is owed. | yes, in Topic 5: the open point is what the circuit contributes, which the conclusions credit | none | - |
| E-02 | Two devices and two backends were used. | yes, in E-02 and B-04: no backend comparison is reported and no scan was repeated | none | - |
| E-03 | The introduction calls the work a proof of concept. | yes, in E-03: the abstract and Sec. 3.3 go beyond that statement, so the stated limit does not make this Minor | none | - |
| E-05 | The sentence before it says "hybrid", and p. 2 leaves regression to classical heads. | yes, in E-05: what remains is that "quantitative" holds for some phases only | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The masking argument rested on "a softmax never returns zero", which leaves out small values drawn as black. | Argument restated, with the scale-factor maps as further evidence | 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md, claims.json | D-01 | no |
| 2 | The overlap was not checked in the region the sentence refers to. | Share in the marked circle added | 03_scrutiny/group_D.md | D-05 | no |
| 3 | "Entire foil" was too strong: 65% of Al pixels are off by more than half and 12% by less than 10%. | Wording changed | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-07 | no |
| 4 | A difference between paper and code was missed: Al is selected with probability 0.12 against 0.29, while p. 4 says all phases were equal. | Added as a possible cause, with C-001 as a basis | 03_scrutiny/group_D.md, 06_synthesis.md, citations.json, claims.json | D-07 | no |
| 5 | The pooled RMSE was given more exactly than the rounded label allows. | "Between 5% and 15%" | 03_scrutiny/group_C.md | C-02 | no |
| 6 | The median error of a constant value was 2.7%; it is 2.8-2.9%. | "About 2.8%" | 03_scrutiny/group_D.md | D-02 | no |
| 7 | Unread area given as roughly a fifth. | 16-18%, from 6,616/7,879 and 15,017/18,343 | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was so marked.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
