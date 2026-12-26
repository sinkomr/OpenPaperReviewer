# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Ueda et al., Opt. Mater. 2018 (ref 7) | metadata | could not open (as logged in Phase 4; not retried) | none | stays unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources).

- Records: `verify_citations.py` matched all 10 entries of `citations.json`, and all 35 entries of the paper's reference list.
- C-001, C-002, C-003: the recorded quotations were found in the fetched preprint text (C-001 by eye, because the two-column layout splits the sentence). C-009: found in the fetched full-text XML.
- C-004, C-005: the abstracts were opened again through OpenAlex. Both report the sensitivity quoted (4.21 %/K at 453 K; 5.26 %/K maximum) for a Cr3+/Ni2+ intensity ratio.
- C-006, C-007, C-008: the recorded abstract quotations support the statements attached to them; not reopened, as no Major finding or Contradicted verdict rests on them.
- C-009 was attached to sentences about "usual" reporting practice that go beyond what was quoted from it; those sentences were reworded (correction 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 (Fig. 3d) | ZnAl2O4 1.37, ZnGa2O4 1.22 at 373 K; ZnAlGaO4 0.83 | about 1.38, 1.22, 0.83 | 600 dpi crop | yes |
| C-04 (Fig. 3d) | MgGa2O4 0.26 at 573 K | 0.255 | 0.4 - (822 - 738 px)/580 px per unit | yes |
| D-05 (Fig. 3c) | Ni signal below 0.1 at 353 K; a few percent at 440 K; minimum -0.04 | about 0.07; 0.02; -0.045 | 600 dpi crop | yes |
| D-05 (Fig. 4f) | ZnAl2O4 curve ends near 353 K at 2.0, rising; ZnAlGaO4 1.87 near 440 K | same | 600 dpi crop | yes |
| D-06 (Fig. 4d, 4g) | first point 133 K, 2.5; next 1.93, 1.62; ratio a few hundredths | 2.50, 1.94, 1.61; about 0.02-0.03 | 600 dpi crop | yes |
| D-06 | trend gives about 2.3 %/K at 133 K | 2.3-2.4 | SR*T^2 = 43,650 (150 K), 44,900 (167 K), 47,060 (184 K), 49,200 (200 K), extended to 133 K and divided by 133^2 | yes; point is not an outlier |
| D-01 (Fig. 4a, 4b) | (new) Eq. 4 ratio for ZnAlGaO4 rises 0.65 to 2.3 | 0.65, 2.29; reciprocals 1.55, 0.44 against plotted 1.3, 0.4 | column-by-column trace of the 93 K and 473 K curves in both windows | Eq. 4 is also inverted |
| E-02 (Fig. 5c, e, f) | slope about 0.016 ms/K; panel f axis "% K-1" | 0.015-0.016; axis confirmed | reading of 350 dpi page | yes |
| F-02 | 4.21, 5.26, 2.09 %/K | same | source text | yes |
| A-03, F-03 | 0.052 and 0.010 Å; 53 nm | 0.052, 0.010; 53.3 | subtraction | yes |
| B-03 | 1297 nm | 1296.6 | 1256.65 x (8.329/8.277)^5 | yes |
| B-08 | spread 1.4-fold; 1.7-fold from ref 12 | 1.40; 1.68 | 2.29/1.63; 2.29/1.36 | yes |
| D-02 | mean 0.72 %/K | 0.72 | ln(18.8/1.21)/380 K | yes |

## 3. Quotations

All 39 claim texts were compared with the paper. `build_claims.py` found 37 in the layout text (32 exact, 5 ignoring numbers and symbols) and did not find A-01 and F-04. All 7 of these were then found verbatim in a plain-text extraction with page-number lines removed. No claim text was changed.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. No verdict or severity changed in this phase. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | The curves are smooth, ZnAlGaO4 has an interior maximum near 440 K, and the abstract says only "approximately 2%" | no | answered with evidence; verdict and severity kept. Smoothness does not exclude a constant offset, Fig. 3c shows one of a few percent, and no baseline procedure is stated (pp. 16, 19). ZnGa2O4 near 1.7 %/K is noted as less exposed | — |
| D-06 | The point follows the trend of its neighbours, p. 21 says Ni2+ sensitivity is highest at low temperature, and values below 133 K would be higher still | no | answered with evidence; verdict and severity kept (confidence Medium). The review's wording that implied an outlier was removed; the finding rests on the weak window and the absent baseline and uncertainty. Experts could weigh this as Minor, since it is partly a missing uncertainty; it stays Major because the abstract's number depends on a signal of a few hundredths of the reference window | — |
| F-02 | p. 24 gives a composition rule (Mg raises SRmax in every pair) and pp. 23-24 another (Zn-only hosts move SAmax to 368-383 K); "rational design" means informed choice | no | answered with evidence; verdict and severity kept. The trends are now stated in the block and the synthesis. They concern lifetimes only, have no uncertainty and are untested on a new composition | — |

Contradicted verdicts (all Minor), checked against the figures: C-03 and C-04 hold on Fig. 3d; D-01 holds and is wider than stated (correction 1); E-02 holds on Eq. 8 and Fig. 5.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Only Eqs. 5 and 6 were reported as inverted; Eq. 4 (LIR2) is inverted too | extended D-01, the synthesis, methods Topic 3, registry location and extraction question to Eqs. 4-6 | 00, 02, 03/group_D, 05, 06, claims.json | D-01 | no (SR unaffected) |
| 2 | D-02 named 735-755 nm as the weak window at 93 K, following Eq. 4 as printed | it is 660-690 nm | 03/group_D | D-02 | no |
| 3 | D-06 presented the first step (1.8 times the next) as a sign of an anomaly; MgGa2O4 has the same shape and the point is near the trend | removed; stated that it is not an outlier | 03/group_D, 06 | D-06 | no |
| 4 | "Usual practice" sentences cited C-009 for more than it was quoted for | reworded | 03/group_D, 03/group_F | D-05, D-06, F-02 | no |
| 5 | F-02 said no rule predicts the best host and did not mention the paper's lifetime trends | trends added and answered | 03/group_F, 06 | F-02 | no |
| 6 | Replies to the Major findings and ZnGa2O4 values were missing | added | 03/group_D, 06 | D-05, D-06 | no |
| 7 | ref_12.md said 2.09 %/K "at high temperature"; the source says room temperature | fixed | 04/ref_12 | none | no |
| 8 | The Fig. 3c,d image sat under F-02 although it concerns D-05 and C-03 | moved under I-1 | 06 | none | no |

Final sweep: no source was marked as an error, so none remains in use. A search of the phase files found no remaining statement that only Eqs. 5 and 6 are inverted.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref 7). It is listed as unread in the D-02 block, Appendix B and the limits; no verdict rests on it.
