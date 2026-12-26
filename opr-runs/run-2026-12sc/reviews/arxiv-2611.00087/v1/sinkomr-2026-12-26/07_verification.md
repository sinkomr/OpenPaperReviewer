# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open; `citations.json` holds them all.

Valid: C-001 to C-008 (8 sources). Each recorded statement was matched against the text of the source.

- C-001: Phase 4 had only the preprint. The publisher's open-access PDF (iopscience.iop.org, doi:10.1088/1367-2630/ae1251) was opened. Its Table 1 gives 12.2 µΩ; 10.3 mΩ is not in the main text, but Fig. 3b shows 1/Q ≈ 3e-5 above Tc (about 10 mΩ with G = 342 Ω). Status changed from unverified to confirmed.
- Record lookup: C-003, C-005, C-006, C-008 differ from the arXiv record by year only (preprint year against published year). C-006 and C-008 published records confirmed by DOI.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | 14.85 / 16.78 mΩ | 14.85 / 16.78 | 10.3×(2.08)^0.5; 10.3×(2.08)^(2/3) | yes |
| C-03 | pure Al anomalous 2.5 mΩ at 2.5 GHz | 2.46 | 4.01×(2.5/5.2)^(2/3) | yes |
| D-07, I-1 | 11 mΩ | 11.09 | 237×(1/18900 − 1/163000) | yes |
| D-07 | 2.68 mΩ (paper) | 2.68 | 327×(1/12260 − 0.0168/237 − 0.00338/1355) | yes |
| I-1 | 10.6 ± 1.9 mΩ, 3.1×Cu | 10.56, 3.12 | 327×(8.157e-5 − 4.678e-5 − 2.49e-6) | yes |
| I-1 | 1.2 mΩ, 0.35×Cu | 1.19, 0.35 | 327×(5.291e-5 − 4.678e-5 − 2.49e-6) | yes |
| E-09 | 7.88; 10.6; 15.8 mΩ, 4.7×Cu | 7.88; 10.57; 15.76, 4.66 | 327×(1/10260 − R_Al/237 − 2.49e-6) | yes |
| D-08 | R_Al ≤ 11.9 mΩ | 11.95 (14.1 at G = 279) | G×(1/18900 − 2.49e-6) | yes |
| D-05 | gains 2.8 to 3.2; normal TE110 5,600 | 2.78 to 3.17; 5,636 | Table II with 46.7, 16.8, 3.38 mΩ, all five modes | yes |
| D-05 | Al-step R 11, 57, 29, 20, 42 mΩ | same | G_cav×(1/Q_SC-Nb − 1/Q_all-SC) | yes |
| C-04 | 57.3 mΩ | 57.3 | sqrt(π·5.2e9·µ0·1.6e-7) | yes |
| C-05 | 55.7 mΩ | 55.70 (46.69 for ν^2/3) | 94.6×sqrt(5.2/15) | yes |
| C-11 | 13% | 12.8% | 1/Q 2.546e-6 → 2.919e-6 | yes |
| D-13 | 1.86±0.024; 24.7±0.7 | 0.024; 0.68 | quadrature, Table V | yes |
| C-13 | 36,900 | 36,900 | 3.38 mΩ × Σ1/G | yes |

## 3. Quotations

All 52 claim texts were matched by script: 50 exact, 1 as words only (A-02), 1 not found (A-01). Both were checked by hand against the layout text and are verbatim apart from line breaks and symbols.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for C-03, C-09 and F-02. No other difference was reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Eq. 10 also reads µωδ/2; with the anomalous δ of Eq. 13 the law is ν^2/3, as used for Cu and Al. The 10.3 mΩ input is supported by ref. 61 | no | answered with evidence (alloy is four times the anomalous value; Al transition gives 11 mΩ); confidence High → Medium; wording corrected. Verdict and severity kept | p. 7, Eqs. 10-13 answer only the wording; they do not remove the conflict with Table V |
| C-09 | The errors are only an error estimate; no conclusion is computed from them | no | severity Major → Minor; C-006 comparison added | Table III caption and Sec. V A p. 11: rod resistance uses central G values only. Measured Q ratios (Table V) use no G, and in state differences the cavity G cancels; even ±18% on rod G leaves each comparison with copper on the same side |
| D-05 | A qualitative side remark; p. 11 already says defects make geometric factors hard to quantify | partly | none. The paper's conclusions (79%, 2.33×) use the model without that caveat, and the mismatch leaves it unvalidated | — |
| D-07 | The estimate is stated as approximate and rests on a measured 6061 value | yes (I-1: the measured step fixes R_Al/G_cav whatever G is) | none | — |
| D-08 | 18,900 is within about 2σ of 13,600 ± 2,400 | yes, after edit: it needs a cavity G above its +1σ value (limit 15,900 at G = 279) and the paper itself calls the residual negative | none | — |
| E-09 | Aluminium magnetoresistance at 6 T could raise the Al term | partly | answered with an estimate (would need about +80%) | — |
| F-02 | "May still improve" is hedged, warns about imperfections, states the rod was worse than copper at 6 T, and rests also on cited in-field work | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium; issue I-4 removed | Sec. VI p. 16 (hedge and caveat), p. 15 (2.33×Cu "does not bode well"), Sec. I B (refs. 30, Nb3Sn feasibility). Posen et al. [C-005] gives 3.4× below copper at 6 T |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 61 published version recorded as not reachable; input values as unverified | Publisher copy opened; record, quote and limits updated | ref_61.md, group_C.md, 06_synthesis.md, citations.json | C-03, C-06 | no |
| 2 | C-03 did not meet the anomalous-δ reading of Eq. 10; synthesis called Eq. 10 simply a square-root law | Reply stated and answered | group_C.md, 06_synthesis.md | C-03, C-05 | no (C-03 confidence) |
| 3 | C-09 rated Major | Minor; issue I-3 moved to section 4 | group_C.md, 06_synthesis.md | C-09 | severity |
| 4 | F-02 rated Partially Supported, Major | Supported; issue I-4 removed | group_F.md, ref_30.md, 06_synthesis.md | F-02 | yes |
| 5 | Lower-state resistance said "good to a factor of two" | "Factor of three; at most about 2 mΩ" | 05_methods.md, 06_synthesis.md | D-07 | no |
| 6 | "First two items" no longer the set resolving Major findings | "Items 1 and 3" | 06_synthesis.md | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not opened and not relied on as citations: refs. 25, 35, 64 and the supplementary file of ref. 61.
