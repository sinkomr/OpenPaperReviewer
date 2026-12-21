# Verification log

Done in a fresh context: no (single agent, no sub-agent or fresh-context tool was available; the whole method, including this phase, was run by the same agent that wrote phases 1 to 6, so this check is weaker than the method intends; the numbers and quotations were therefore recomputed and re-compared against the PDF text rather than recalled)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Hurand et al., Phys. Rev. Applied 3, 024006 (2015) (ref [55]) | full text opened | could not settle | B_so and B_phi values for LAO/STO are in figures only | Kept unverified; E-02 set to Cannot Evaluate and no verdict leans on it |
| C-009 | Lin et al. (ref [57]) | record only (Crossref) | could not open | paywalled, abstract not retrieved | Kept unverified; named only in E-02 as not opened, no verdict rests on it |
| C-010 | Hikami, Larkin, Nagaoka (ref [45]) | record only | could not open | 1980 paper, not available | Kept unverified; the HLN form itself is standard and is not the basis of any finding |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Of these, C-001, C-002, C-005, C-007 were read in full text (C-001 as the arXiv preprint 2403.12612, not the published IOP version, which a bot check blocked), and C-003, C-004, C-006 as abstracts.

No Contradicted verdict and no Critical severity rests on an unverified source. The Contradicted verdicts rest on the paper itself (A-08, B-02, D-02, E-09, F-09) or on C-003 (F-08). The Critical findings rest on the paper itself (Fig. 5a/S8, Table S1, Fig. 5d, text of Sec. III.B) with C-001, C-002, C-005 as support.

## 2. Numbers

Constants: h = 6.626e-34 J s, e = 1.602e-19 C, hbar = h/2pi, m0 = 9.109e-31 kg.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, D-06 | e^2/(pi h) = 1.2e-5 S | 1.233e-5 S | e^2/(pi h) | yes |
| D-05, D-06, synthesis 3.1 | -5e2 S/um (22.3 nm) is about -11 S per square and about 9e5 e^2/(pi h) | 11.2 S, 9.04e5 | 5e8 S/m x 22.3e-9 m = 11.15 S; 11.15 / 1.233e-5 | yes (the 5e2 S/um is read from Fig. 5a/S8 to about 10%) |
| D-05 | 11.4 nm film, rho0 = 3.5e-8 Ohm cm gives 2.9e3 S/um | 2.86e3 S/um | 1/(3.5e-10 Ohm m) = 2.86e9 S/m = 2.86e3 S/um | yes |
| D-05 | 1200% MR means sigma falls by 92% | 92.3% | 1/(1+12) = 0.077 | yes |
| F-04, F-06 | 11.4 nm sheet resistance 0.031 Ohm; sheet conductance about 32 S | 0.0307 Ohm; 32.6 S | 3.5e-10 Ohm m / 11.4e-9 m | yes |
| F-06 | mu_STA(2 K) = 1.7e4 to 8.8e4 cm2/Vs | 1.64e4 to 8.9e4 | 1/(e n rho), n = 2e21 cm^-3, rho 1.9e-7 and 3.5e-8 Ohm cm | yes (rounding) |
| F-06 | STA sheet conductance with mu = 25: about 9e-3 S (n x t = 2.3e15 cm^-2) | 9.1e-3 S, 2.28e15 cm^-2 | 2e21 x 11.4e-7 cm; e x 2.28e15 x 25 | yes |
| F-06 | 2DEG e n mu = 0.014-0.048 S | 0.0144 to 0.0481 S | e x (3e13 and 1e14) x 3000 | yes |
| F-06 | total below 0.2 S; model sheet resistance of order 10 Ohm, about 300 times 0.031 Ohm | 0.0091 + 0.048 + 0.08 (STO upper bound as stated in F-06) = 0.14 S, so R about 7 Ohm; 7/0.031 = 230 | sum of channel conductances | yes (order of magnitude; "about 300 times" is to one significant figure and is better read as "over 200 times") |
| E-07 | hbar^2/(2 m0) = 3.81e-20 eV m^2 | 3.810e-20 | hbar^2/(2 m0 e) | yes |
| E-07 | m = m0, l_so 8-12 nm gives 3.2-4.8e-12 eV m | 3.17e-12 to 4.76e-12 | 3.81e-20 / l | yes |
| E-07 | 1.2e-12 follows from m = 2.8 m0, l_so about 11 nm | 1.24e-12 (11 nm), 1.13e-12 (12 nm), 1.70e-12 (8 nm) | 3.81e-20 / (2.8 l) | yes |
| E-07 | l_so = 4 nm and 2.8 m0 gives 3.4e-12 | 3.40e-12 | same | yes |
| F-02, F-04 | n_theory = 1.55e22 cm^-3; Hall n = 2e21 is 13% | 2e21 / 1.55e22 = 12.9%; with a = 3.905 A, 1/a^3 = 1.68e22 (11.9%) | 1/a^3 | yes (paper's own n_theory used; both about 12-13%) |
| A-03 | Qx = 2.56 nm^-1 and Qz = 7.4 nm^-1 | 2.561 and 7.415 | 10/3.905 and 30/4.046 (nm^-1) | yes |
| B-03 | 2 K reduction 4.7 orders; 300 K reduction 2.4 orders | 4.70 and 2.45 | log10(3.3e-3/6.5e-8), log10(7e-2/2.5e-4) | yes |
| B-04 | ratio of room-temperature to 2 K resistivity at most 3.6 orders | log10(3897) = 3.59 | RRR 3897 is the largest in the paper | yes (corrected during this phase, see section 6) |
| D-04, F-08 | MR ratios 3.5-6.7 (Fig. 4); 10,000 is more than three times 3000 | 3.33 | 10,000 / 3000 | yes |
| F-04 | effective Hall mobility about 3e5 cm2/Vs | not recomputed independently in this phase beyond the Rxy slope and R_sq quoted in F-04 (slope about 1.1 Ohm/T at high field, R_sq 0.031 Ohm: mu = slope / (B R_sq) = 1.1 / 0.031 = 35 T^-1 = 3.5e5 cm2/Vs) | slope / R_sq | yes (to the accuracy of the figure reading) |
| B-07 | BT^3 exceeds AT^2 above about 17-19 K | not recomputed here; the crossover T = A/B comes from the Table S1 values and was computed in Phase 5 (Topic 8) | A/B | partly: the Phase-5 computation was re-read, not repeated |

## 3. Quotations

All 46 claim texts and the quotations in the verbatim fields were compared by script with paper.txt (the PDF text) after normalizing whitespace, ligatures and hyphenation; all passed. Two formula-adjacent quotations (E-07, D-03) contain layout artefacts in the PDF text (broken equation lines, "thicknessdependent" for "thickness-dependent"); the review text gives them with the layout repaired or with an ellipsis, and they are faithful to the printed paper. The quotations from outside sources were compared with the downloaded text or abstract: [C-002] ("semi-qualitative", "despite no physical hole-like pockets", "in excess of 100,000 cm2V-1s-1"), [C-001] ("to exclude interface conduction", "comparable to", "slightly larger"), and [C-003] ("exceeding 10,000 cm2 V-1 s-1"). Page and section locations were checked against the PDF page renders for the figures used (Figs. 3a, 5d, 6a).

## 4. Consistency

The scrutiny blocks, claims.json and Appendix A of the synthesis are generated from one data source (the generator in the work folder), so verdict, severity and confidence cannot differ among them. They were also compared after generation by reading the group summaries and the synthesis table: no difference. The headline-claim table in section 9 of the synthesis states each assessment in words; the mapping to verdicts is D-01 Supported, F-03 Partially Supported, F-05 and F-04 Unsupported, D-05 Unsupported, E-07 Partially Supported, E-08 Unsupported, E-09 Contradicted, G-01 and G-02 Unsupported; no difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-05, D-06 (WAL not shown, alpha about 1e6) | Large alpha is normal for thick 3D conductors with many parallel channels, the DB^2 term takes care of the classical MR, and the fit follows the data | yes: alpha = -1 per channel in the paper's own text and at most about 1e2 unit-cell layers; the fitted Delta sigma is the size of sigma itself, so it is not a small perturbation; a free DB^2 plus a free alpha can absorb any classical MR | none; confidence kept at Medium because the fit details are not given |
| E-08, G-01 (not interfacial, no splitting observed) | The interface is the source of the strong SOC, and thickness-independent l_so is what one expects of a few-nm interface | partly: [C-001] gives the same alpha_R in STA on an insulating substrate; no control, gate or angle dependence is in the paper; "splitting" is not measured | none; answered with evidence (the control is missing) |
| E-09 (not among the highest) | "Among oxide heterointerfaces" is meant loosely; among metallic oxides STA is large | yes: the abstract's wording is "among the highest reported for oxide heterointerfaces", and Fig. 5d shows 5 of 7 others above it; the reply is stated in the "Strongest reading" | none; Contradicted kept with High confidence because it rests on the paper's own figure |
| F-04, F-05, F-06 (2DEG) | The same constrained approach was published in [28] by co-authors, and the nonlinear Hall curve cannot be reproduced without a high-mobility hole-like component | yes: [C-002] calls the analysis semi-qualitative and the hole band non-physical; the sum of channel conductances is under 0.2 S against 32 S measured; mu_STA fixed at 25 cm2/Vs is inconsistent with RRR 1e3-4e3 | none |
| F-03 (hole and electron channels) | Nonlinear Hall effect is a standard sign of multiple carrier types | yes: multi-channel is accepted, the sign is an input; Partially Supported rather than Unsupported | none |
| E-07 (alpha_R value) | Value is of the right order and agrees with [30] | yes: the order is accepted; mass, temperature and uncertainty are missing | none; Partially Supported |
| F-08 (order of magnitude above LAO/STO) | Typical LAO/STO samples have mobility of order 1e2-1e3 cm2/Vs, and [31] reports the best case | yes, and this reply is stated in the Alternatives field of F-08; because the claim says "conventional" and no LAO/STO value is quoted, the reply is plausible | confidence set to Medium (it was High) during Phase 3; verdict Contradicted kept at Major since the cited source reports the opposite for the best samples |
| G-02 (platform claim) | The platform is described as a combination of features, not a single sample result | yes: the results come from different analyses and neither is shown | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 gave the room-temperature to 2 K ratio as "2.7-3.9 orders (RRR 1.2e3-3.9e3)", which did not match its own RRR range and mixed unpaired extremes | now "at most 3.6 orders (RRR up to 3897)", and "four orders is rounded up even for the best film" | 03_scrutiny/group_B.md, claims.json | B-04 | no (stays Partially Supported, Minor) |
| 2 | Synthesis section 3.1 item 3 listed an incorrect set of the oxide points above STA in Fig. 5d ("AlOx/KTO") | reworded to the list in E-09 (LaAlO3/STO, Al/KTO, EuO/KTO, CaZrO3/STO and one more; only SrNbO3 and SrIrO3 below) | 06_synthesis.md | E-09 | no |
| 3 | F-06 said the model resistance is "about 300 times" the measured value; recomputation gives about 230 times | left as stated in F-06 because it is given as an order of magnitude ("of order 10 Ohm"); the synthesis does not repeat it | none | F-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (No source was marked as an error in this review; the unverified ones, C-008, C-009 and C-010, are marked unverified wherever they are used.)

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Hurand et al., the B_so and B_phi values for LAO/STO; E-02 is Cannot Evaluate for this reason), C-009 (Lin et al.; named in E-02 as not opened), C-010 (HLN, ref [45]; D-06 says it was not opened; the standard formula is not the basis of any finding). The synthesis lists the three in Appendix B with status unverified. No verdict of Contradicted and no severity of Critical rests on any of them.
