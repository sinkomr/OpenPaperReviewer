# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning that produced the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Wang et al., Nat. Commun. 6, 8831 (2015) | abstract (arXiv:1510.02166) | error | unsupported (one statement) | F-02 / synthesis I-5 / ref_7 said the abstract notes a speed/quantum-efficiency trade-off; it does not. Rewritten as the reviewer's inference; status corrected. The 3 ps result (A-04) is confirmed. |
| C-004 | Sung et al. (record for ref. [21]) | metadata | could not open beyond record | – | stays unverified; D-01, D-03 marked as resting on it |
| C-005, C-006, C-009 | records for refs [25], [22], [24] | metadata | could not open beyond record | – | stay unverified; no Critical/Contradicted verdict rests on them |
| C-007, C-008 | refs [14], [28] as printed | none | could not open (re-searched in Crossref: no matching record) | – | stay unverified; D-01, D-03, E-04, E-05 marked accordingly |

Valid: C-002 (abstract re-read at arXiv; record DOI 10.1038/nnano.2015.227 now recorded, which resolves the year "mismatch" of the lookup: printed 2016, arXiv 2015), C-003 (abstract re-read on nature.com; quotation matches). 2 sources.
Also corrected without a status change: the review described [20] as showing that deposited/evaporated contacts are pinned; its abstract says only "typical metal–semiconductor interfaces" and does not discuss evaporation. Wording softened in A-02, B-04, ref_20 and Methods Topic 2 (A-02 stays Unsupported: the paper offers no I–V data).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. 4a readings (E-02, I-1) | ΔR/R0 at 100 ps 0.37, 0.19, 0.05; at 150 ps 0.28, 0.13, 0.03 | same (crop g4-10.png) | read ±0.03 | yes |
| E-02 | exp(−100/65) = 0.21 left at 100 ps | 0.215 | e^(−1.538) | yes |
| E-02 | effective times ≈100 and ≈33 ps from 100 ps values | 100/ln(1/0.37) = 101; 100/ln(1/0.05) = 33 | | yes |
| E-02 | slow tails ≈150, ≈130, ≈70 ps | ≈180, ≈132, ≈98 ps | 50/ln(0.37/0.28)… (100→150 ps) | no: corrected to ≈180, ≈130, ≈100 (still falling with thickness) |
| Fig. 4c (E-02) | τPTE 29, 45, 70; τph-ph 32, 45, 65 | same | read from crop | yes |
| B-02 | single exponential f(0.707) = 3.3 and 11.2 GHz; f(0.5) = 5.7 and 19.4 GHz | 3.28, 11.21; 5.68, 19.41 | 1/(2πτ), √3/(2πτ) | yes |
| B-02 | 7.5 GHz is 1.5–2.6 times below | 11.21/7.5 = 1.49; 19.41/7.5 = 2.59 | | yes |
| B-02 | ratios 1.7 and 3.4 | 1.70, 3.42 | 7.5/4.4; 48.5/14.2 | yes |
| B-02 | dotted line at 0.50, crossings 4.4/7.5 GHz | same (crop g1-05.png) | | yes. The stated cause of the low 7.5 GHz ("the noisy tail sets the roll-off") was not shown by any calculation; reworded as likely contributors (rise time, noise), untested |
| Topic 6 | pulse energy 12.5 pJ, spot area 2.2 µm², 0.57 mJ/cm², 2e15 photons/cm² | 12.5 pJ; π(0.83 µm)² = 2.16 µm²; 0.58 mJ/cm²; 2.0e15 | 1 mW/80 MHz; 0.61·680 nm/0.5; E/(A·1.82 eV) | yes; absorbed 1e14–1e15 follows from 10–30 % (assumption, as stated) |
| D-01 | D ≈ 500 cm²/s, cold 1.3 cm²/s, ratio ≈400 | 500; 1.30; 385 | (1.5e-4)²/4.5e-11; 50·0.0259 | yes (flagged speculative in the block; no Critical/Major verdict rests on it) |
| F-02 | responsivity ≈1e-7 A/W | 2e-7 A/W | 0.2 nA / 1 mW | yes (order of magnitude; flagged as estimate) |
| C-02 | Fig. 2d: ≈100 pA at −4 µm, ≈15 pA at +4 µm, 68 at −3 µm | same (hi-07.png) | | yes |
| C-04 | Fig. 3: fast ≈128 pA (3c) vs ≈157 pA (3e); slow ≈90 (3a) vs ≈145 (3f) | ≈29 and ≈55 pA differences | | yes (≈25 stated; within reading error) |

## 3. Quotations

All 25 claim texts were compared with the paper text; 23 matched exactly and E-05 and F-02, which the script could not find, match once the line-break hyphenation ("super-\ndiffusion", "self-\npowered") is joined. All other quotations in phases 0–6 were matched mechanically; one was not verbatim: group_E (E-02) quoted the Methods as "were fitted using a bi-exponential relaxation function"; the paper reads "fitted using a bi-exponential relaxation function". Corrected. The remaining unmatched strings are paraphrases, titles of records, table headings or ellipsis fragments, not quotations of the paper.

## 4. Consistency

Verdict, severity and confidence were compared between the scrutiny blocks, Appendix A of the synthesis and the rebuilt claims.json: all agree after the change in section 6. Headline rule: the eight headline claims are Critical (E-02, E-03, F-01) or Major with a narrower form stated (A-01, B-02, C-04, D-01, D-02); consistent.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | Fig. 4c plots the τph-ph from the bi-exponential fits of Fig. 4a, and the markers lie inside the τPTE error bars | yes, Fig. 4a does not reproduce a rising trend with any single component (1/e times ≈100→33 ps; tails ≈180→100 ps) and the Methods (p. 12) do not define the component | none | Fig. 4a vs 4c; Methods p. 12 |
| E-03 (Critical) | Three-point agreement plus the Klemens/hot-phonon literature [23,24,27] identifies the rate limiter | yes, blocked by E-02; no phonon-specific measurement | none | p. 9 and Fig. 4c |
| F-01 (Critical) | Thickness and MoS2/MoSe2 comparison are the engineering of the phonon spectrum | yes, no phonon property is varied independently and the MoSe2 device differs in metal | none | p. 10; Fig. 1b |
| A-01 (Major) | The LT-GaAs gate (<2 ps) removes RC limits and "Deconvolution" gives the intrinsic lifetime | yes, gate lifetime stated not measured; no instrument response; Au-side signal with the same lifetime | none | p. 4, Methods p. 12; Fig. 2c inset, 2d |
| B-02 (Major) | Half-amplitude is the standard optical 3-dB convention for a photocurrent | yes, convention noted, the paper does not state it; ratio mismatch remains | none | Fig. 1c, p. 4 |
| C-04 (Major) | Fig. 3e shows amplitude constant and the lifetime is visible in the fits of 3a, 3c | yes, lifetime vs bias is not plotted (caption/axis mismatch) | none | Fig. 3e caption |
| D-01 (Major) | Bias-independent, position-independent, zero-bias response is the signature of non-drift hot-carrier transport | yes, equally fits PTE (paper's own label, Fig. 3e), Au-side signal | none | Fig. 3e, Fig. 2d |
| D-02 (Major) | Fig. 3e shows no bias dependence of the fast part | yes, built-in-field drift at zero bias not excluded (A-02) | none | Fig. 3e, p. 4 |
| C-02 (Major) | Position-independent lifetime means no transit | yes, the narrower form is accepted; a circuit or thermal constant fits equally | none | Fig. 2c inset |
| A-02, B-04 (Major) | Evaporated contacts are called Ohmic and [12,16] are cited; WSe2/Au is a Schottky comparison | yes, no I–V; different material | none | p. 4, p. 12; Fig. 2b |
| D-03 (Major) | Higher diffusivity of hot carriers is textbook and cited to [14,21] | yes, no measurement in the paper; sources not found or mismatched. The verdict rests on the absence of evidence in the paper, not on a disproof of the sources | none | p. 6 |
| E-04, E-05 (Major) | MoSe2 narrower gap; hot phonons re-absorbed (Fig. 4b) | yes, single device with another metal; cartoon with no calculation | none | p. 10; Fig. 4b |
| F-02 (Major) | "Blueprint" is prospective | yes; ≈2e-7 A/W is not a figure of merit for a self-powered device; kept Major as the sentence ends the abstract's conclusion | none | Abstract 6; Discussion p. 11 |

No verdict or severity was lowered. One confidence was lowered: A-04, High → Medium, because the outside source was read at abstract level only (rubric: High needs the full text of outside sources).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Slow-tail times in Fig. 4a (≈150, ≈130, ≈70 ps) not reproducible | ≈180, ≈130, ≈100 ps | group_E.md | E-02 | no |
| 2 | Quotation of Methods not verbatim | "fitted using a bi-exponential relaxation function" | group_E.md | E-02 | no |
| 3 | A speed/efficiency trade-off attributed to [7] (C-001) that its abstract does not state | Reworded as reviewer's inference; C-001 status corrected (unsupported) | group_F.md, ref_7.md, 06_synthesis.md, citations.json | F-02 | no |
| 4 | [20] said to show that evaporated/deposited contacts are pinned | Reworded to "typical interfaces; evaporation not discussed" | group_A.md, group_B.md, ref_20.md, 05_methods.md | A-02, B-04 | no |
| 5 | Cause of the 7.5 GHz roll-off asserted | Reworded as untested likely contributors | group_B.md | B-02 | no |
| 6 | [15] called an "all-electrical scheme" | "time-resolved photocurrent scheme" | group_A.md | A-01 | no |
| 7 | A-04 confidence High on abstract-level source | Medium | group_A.md, 06_synthesis.md, claims.json | A-04 | no (confidence only) |
| 8 | C-002 identifier lookup mismatched on year (arXiv 2015 vs printed 2016) | identifier set to the journal DOI (record year 2016 print) | citations.json | F-03, A-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it was wrong about (the trade-off wording and the "deposited metals are pinned" wording).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 ([21]; D-01, D-03), C-005 ([25]; E-03), C-006 ([22]), C-007 ([14]; D-01, D-03, E-05), C-008 ([28]; E-04), C-009 ([24]; E-03). No Critical or Contradicted verdict rests on any of them; the three Critical findings rest on the paper's own Fig. 4a, 4c and Methods p. 12.
