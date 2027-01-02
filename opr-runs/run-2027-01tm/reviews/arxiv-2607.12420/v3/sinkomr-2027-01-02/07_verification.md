# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Wang et al., arXiv:2603.14640 (paper's ref. [34]) | metadata | could not open (not opened; record only) | none | added to the table as unverified; no finding rests on it |

Valid: C-001 to C-010 (10 sources). Each recorded quotation was matched mechanically in the saved arXiv text. The passages behind the 4β0 finding (C-001, C-002, C-003, C-004, C-007, C-008, C-010) were re-read.

Notes on the 4β0 finding:
- C-010 sets E_F at the fourfold point by electron doping. The paper's E_F is above the node. The plateau charge is the same at photon energies above the Pauli edge, so the comparison holds.
- C-007 and C-010 share authors and are not independent.
- C-008's supplement does give +2 for Rh1−xNixSi (E_F 250 meV above native RhSi). It does not discuss spin, and the study quotes chiral charges C = (2, 2), so per-spin counting is likely. The review reports it as the opposing source.

Record check: five entries first mismatched on year only (arXiv year against publication year). The published DOIs were confirmed by lookup and used as identifiers (C-002, C-004, C-005, C-008, C-009). The text read stays the arXiv version, as the url and note say. Second run: 11 of 11 match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, ED Fig. 2a fit of Eq. (1) | sin 2φ −0.03, sin 4φ 1.28, cos 4φ 0.05, offset 0.08 | −0.033, 1.28, 0.032, 0.081 (rms 0.145) | new digitization of the embedded image, 541 columns | yes |
| C-02, panel b against panel a | only A1 and A0 compared | all four match 2× a fit with sin 4φ, sin 8φ, cos 8φ, constant | solid curve: 1.272, −0.183, 0.026, 0.076 (rms 0.004); doubled: 2.54, −0.37, 0.05, 0.15; bars 2.55, −0.37, 0.04, 0.16 | incomplete before; now complete |
| D-03, mean of 16 points | 2.40 | 2.40 | arithmetic mean of values read from Fig. 3 | yes |
| D-03, weighted mean and excess | 2.33 ± 0.04, 8σ | 2.34 ± 0.04, 7.9σ | inverse variance; (2.335 − 2)/0.042 | yes |
| D-04, χ² | 13.0 | 12.4 | same points and bars | yes, within reading error |
| D-03, fraction of 4 | 60% | 60% | 2.39/4 | yes |
| C-05, cutoff bracket | 207–234 meV | 206.7–234.0 meV | 1240/6000, 1240/5300 | yes |
| F-02, 1800 nm curve | 1.8 | about 1.7 (1.3–2.1 within ±29 nm) | embedded Fig. 3; steep | corrected |
| F-02, 1900 and 6000 nm | 2.27; 0.9–1.0 | 2.27; 0.95 | embedded Fig. 3 | yes |
| F-02, 1900 nm discrepancy | 7σ | 6.8σ | (2.27 − 1.52)/0.11; curve taken without error | yes; σ dropped from the synthesis |
| F-02, effect of a 0.24 eV node | removes most of the 6000 nm gap | curve still about 0.5 at 6000 nm | ED Fig. 3 half-height moves about 250–350 nm per 10 meV; about 5800 nm at 240 meV | no, corrected |
| B-02, Fig. 1e offset | 0.4 eV | 0.4 eV | right-axis 0.0 level with left-axis +0.4; E_F lines 0.4 eV apart | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 29 exact. F-05 was not matched because of a line-end hyphen ("mid-infrared"); checked by hand, Results p. 6, verbatim. The quotation of the τ sentence and the source quotations used in E-01 were compared and are verbatim. The favourable reading of the τ sentence (that the calculation only cross-checks an independent τ) is excluded by the sentence before it, which says the measurement does not separate the two factors.

## 4. Consistency

Blocks, synthesis table and `claims.json` agreed for all claims before the changes below. `claims.json` was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | τ is one number; flatness and edges do not depend on it | yes, D-04 and I-1 | none | — |
| D-03 | 2.39 agrees with an independent calculation (2.17) | yes, F-03: τ is chosen to match | none | — |
| E-01 | C = ±2 is the per-spin node charge and β is quoted per spin | yes, E-01 and I-2 | none; β0 = πe³/h² for a physical current and the paper's +4 sentence stand against it | — |
| E-02 | the flat window between two edges is the signature, whatever the scale | yes | none | — |
| G-01 | the analogy concerns the concept, not interaction protection | yes; G-01 rests mainly on E-02 | none | — |
| C-02 | Fig. 2a's axis is mislabelled; panel b and Fig. 2b show CPGE | only as a possibility | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor), confidence High to Medium | ED Fig. 2b (four bars reproduce the plotted curve with the angle doubled) and Fig. 2b (opposite RCP and LCP traces). After an axis correction every conclusion stands. This rests on an inference about which panel is wrong |
| C-05 | the window contrasts with undoped RhSi's sign reversal (ED Fig. 3) | yes | none | — |
| D-04 | constant τ is the usual assumption | yes | none | — |
| E-03 | edges and helicity already exclude most mechanisms | yes; the "magnitude" leg still fails | none | — |
| E-04 | nothing in the conclusions depends on the mechanism of the excess | no | severity lowered (Major to Minor) | Abstract and Conclusion (p. 7) invoke no spin-orbit mechanism for the excess; the Conclusion says only that the magnitude "approaches the monopole charge". A caveat on the Results p. 5 sentence leaves every conclusion standing |
| E-05 | the cutoff alone ties the window to the node | yes | none | — |
| F-02 | edge offsets are within smearing; positions agree | partly | verdict lowered (Contradicted to Partially Supported), confidence High to Medium; severity stays Major | verdict only: Fig. 3 (plateau spans agree; onset within about 100 nm; cutoff lies between the 5300 and 6000 nm points) |
| F-03 | the calculation is on the same per-spin scale | yes | none | — |
| G-02 | the method works given an independent τ | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ED Fig. 2 read as unresolvable conflict; bar A2 not compared | axis factor-of-two explanation established from the fit curve; moved from Major problems to Minor points | group_C.md, group_E.md, 05_methods.md, 06_synthesis.md | C-02 (C-01, E-03 wording) | yes: C-02 |
| 2 | F-02 judged Contradicted although part of the claim holds | Partially Supported; onset offset and smearing stated | group_F.md, 06_synthesis.md | F-02 | yes: F-02 |
| 3 | "a 0.24 eV node would remove most of the 6000 nm discrepancy" | about 0.5 would remain (estimate from ED Fig. 3) | group_F.md, 06_synthesis.md | F-02 | no |
| 4 | Curve at 1800 nm given as 1.8 | about 1.7 | group_F.md, 06_synthesis.md | F-02 | no |
| 5 | E-04 rated Major | Minor | group_E.md, 06_synthesis.md | E-04 | no |
| 6 | Le–Sun review and ab initio study presented as separate support | same group noted; C-008's per-spin counting noted as likely | group_E.md, 06_synthesis.md, citations.json | E-01 | no |
| 7 | arXiv:2603.14640 cited without a table entry | C-011 added, unverified | citations.json, 06_synthesis.md | none | no |
| 8 | Year mismatches in five records | published DOIs confirmed and used | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (only the statement that an arXiv record with the title of ref. [34] exists). The paper's refs. [28], [37] and its background references were not read; no verdict rests on them.
