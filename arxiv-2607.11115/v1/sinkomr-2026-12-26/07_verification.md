# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

Checks made: all seven records matched by identifier lookup (`verify_citations.py`; C-004 carries a publisher correction, not read, already noted). Recorded quotations were found verbatim in the saved copies of C-001, C-002, C-004, C-005, C-006 and C-007 (C-004 and C-005 in an unlayouted text extraction) and in the Crossref abstract for C-003. The statements attached to C-001, C-002 and C-005 were also checked in their text. C-002 determines Tc by a 50%-resistance criterion, which the review had not said; its note was extended.

## 2. Numbers

Data points were re-read from the vector paths of Figs. 2b and 4, and the ac-χ traces from Fig. 1, with the review's extraction scripts on freshly converted pages (pages 2 and 3 identical to the saved ones). The model fits were re-run.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-1 | χ² 11.4, 12.0, 12.5; variants 8.3–9.0 and 13.0–14.6 | the same | re-run of the fits, 13 points | yes |
| D-07, I-3 | single gap χ² 59–79 | 59.1, 78.9, 73.3 | re-run | yes |
| D-08 | slopes 2.5 and 3.8 | 2.47, 3.77 | ln of rate ratio / ln of T ratio | yes (the second is uncertain by about ±0.6) |
| D-06, I-3 | 0.072 ± 0.057 (1.3σ); constant fit 0.593, χ² 2.5; 13% below normal | 0.072, 0.057; 0.593, 2.53; 12.9% | from the figure values | yes |
| D-09, E-02 | printed curve χ² 33; 3.4σ and 3.9σ | 33.2; 3.4, 3.9 | curve read from Fig. 4 | yes |
| E-02 | "about 5%" agreement; printed parameters give 34 | rms log deviation 0.057 or more; χ² 18–62 across broadening conventions | `model.py`, `run_fit.py` | no: corrected |
| 05, E-02 | χ² 10.9, 13.8, 18.3 at gap ratios 6, 7.95, 4.28 | the same | re-run | yes |
| B-02 | onset +0.47 K, midpoint 2.28→2.39 K, 90% 1.99→2.06 K; −0.46% 2.19 K, +0.49% 2.37 K | the same | re-read of Fig. 1 | yes |
| B-03 | width 0.55→0.73 K | 0.55, 0.73 | 2.54−1.99; 2.79−2.06 | yes |
| C-05 | T_CDW 89.8 K at +0.9% | 89.77 K | 94.5 − 4.72×0.9 − 0.60×0.81 | yes |
| E-03 | Δd up about 7.6-fold | 7.57 | (7.95×3.6)/(1.26×3.0); assumes 3.0 K at zero strain | yes, assumption now stated |
| F-02 | 30% fall | 29.8% | (4.0−2.81)/4.0 | yes |
| D-01, D-03 | ratios 1.18, 1.13 | 1.18, 1.13 | 0.839/0.713; 0.817/0.725 | yes |

## 3. Quotations

All 42 claim texts were run through the mechanical match: 28 exact, 7 matching as words only, 7 not found. The 14 that were not exact (A-02, A-04, B-01, B-03, B-06, C-03, D-01, D-05, D-06, E-02, E-03, E-05, F-05, F-08) were compared by eye with the layout text and are verbatim; the misses come from symbols, subscripts, hyphenation and page or figure breaks. One quotation in the synthesis, "The s-wave state is insensitive to strain", was not the paper's wording and was replaced by a paraphrase. Other quotations from the paper behind Critical and Major findings were verbatim.

## 4. Consistency

Before the changes below, `build_claims.py` reported no problem. After them, `claims.json` was rebuilt from the registry and blocks, and the synthesis table was edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 (Critical) | No coherence peak and a power-law-like fall (p. 4); s + d fit after Ref. [19]; a nodal part exists at ambient pressure [19, 27]; the nodeless fits need a coherence bump that the data do not show | partly | answered with evidence; Critical kept: the bump is about 4% between data points, the ambient result does not fix the new upper gap, and p. 4 itself allows a nodeless anisotropic gap; no narrower form remains nodal | — |
| F-01 (Critical) | Two gaps with one Tc at ambient pressure [19] and two temperature scales at +0.90% amount to a splitting (p. 5) | yes | none: two gaps in one multiband superconductor are not degenerate states of different symmetry, symmetry rests on D-08, and inhomogeneity is open | — |
| A-02 | Sb(1) narrowing (p. 7) and the drastic change of 1/T1 (p. 3) show transfer | partly | answered with evidence: they show a response, not its size or uniformity | — |
| B-02 | Onset is what the paper quotes (p. 2); 1/T1T falls from 3.6 K at +0.90%; resistivity agrees, and Ref. [35] uses a 50% criterion | no | verdict raised to Supported; midpoint point kept as a minor caveat | p. 4 and Fig. 2b, 3e (1/T1T 23% below normal by 3.0 K); p. 2 (agreement with resistivity). Tension raises Tc; only the bulk size at +0.90% is less well fixed |
| F-10 | As for B-02; "high tunability" is carried by onset, T1 and prior work | no | verdict raised to Supported (same reason) | as B-02 |
| C-04, C-05, C-06 | Frequencies and 1/T1T unchanged, Sb(1) sensitive to CDW order (pp. 3, SM); earlier T_CDW shift may be scattering (p. 3) | yes | none | — |
| D-06 | p. 4 refers to the bump in 1/T1T; 1/T1 stays level where the upper state alone would fall | partly | confidence lowered to Medium; verdict kept, since 1/T1 has no maximum and the printed model's peak is not in the data | — |
| D-07 | Single-scale fits fail | yes | none | — |
| D-09 | The zero-strain coherence peak and Ref. [19] show a nodeless gap | yes | summary reworded | — |
| E-02 | Fit details are in SM Sec. 4; parameters are a best fit | partly | answered with evidence: 7.95 is not excluded when the rest is refitted; verdict kept | — |
| E-03, E-04 | Ambient values are from the same kind of analysis [19]; normal-state DOS unchanged | yes | none | — |
| E-05 | Multi-gap with nodal part is established [19, 27] | yes | none: the d-wave symmetry and this paper's own evidence remain lacking | — |
| F-02 | Coherence-peak transition stays at 2.9–3.0 K under compression and zero strain; feature at 3.0 K under tension | no | verdict lowered to Partially Supported (Major, Medium) | Fig. 1c, Fig. 3a,b, Fig. 5. Insensitivity holds under compression; under tension it rests on one assigned value |
| F-04 | Lines follow the onset data; labelled "possibly d-wave" | partly | wording corrected (the Tc2 line also follows compression onsets); verdict kept | — |
| F-05 | A chiral state predicts a rise under compression, which is not seen | yes | none | — |
| F-08 | The V–V inference is the authors' own; Ref. [42] is cited for electron-phonon context | no | verdict lowered from Contradicted to Unsupported (Major kept): no opened source tests V–V modulation | p. 5 ("While Ritz et al. [42] discussed this in the context of electron-phonon coupling"). The mechanism is possible but not shown |

Changes of severity: B-02 Major → none and F-10 Major → none, for the reasons and passages above. No Critical rating changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 and F-10 omitted the T1 evidence at +0.90% and the 50% criterion of Ref. [35]; "typical transition temperature" changes by 0.1 K was stronger than an ac-χ midpoint at +0.68% shows | blocks rewritten; issue removed from main problems, kept as a minor point; summary, strengths and headline table updated | group_B, group_F, 06, ref_35, citations.json | B-02, F-10 | yes, Partially Supported → Supported |
| 2 | F-02 did not weigh the compression-side data | block and I-2 rewritten | group_F, 06 | F-02 | yes, Unsupported → Partially Supported |
| 3 | F-08 rated Contradicted on a source that studies a different strain | verdict, block, issue (now I-8) and ref_42 rewritten | group_F, 06, ref_42 | F-08 | yes, Contradicted → Unsupported |
| 4 | Nodeless fits' small peak near 3.55 K and the nodeless-anisotropic minimum gap not reported | added; figure caption corrected | group_D, 05, 06 | D-08 | no |
| 5 | Printed-parameter χ² and agreement with the printed curve stated too narrowly; "much lower χ² at other values" without saying 7.95 remains acceptable | corrected | group_E, 05, 06 | E-02 | no |
| 6 | "Tc2 line runs through one point" | it has one point under tension and follows compression onsets | group_F, 06 | F-04 | no |
| 7 | Paraphrase shown as a quotation | replaced | 06 | F-02 | no |
| 8 | D-06 confidence High for a judgement that depends on what counts as a peak | Medium | group_D, 06 | D-06 | confidence only |
| 9 | A-02 did not state the authors' own transfer argument; E-03 did not state the assumed zero-strain Tc; D-09 summary | added or reworded | group_A, group_E, group_D | A-02, E-03, D-09 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-004, C-005 and C-007 were read as arXiv versions and C-003 as an abstract, as noted in the citations table.
