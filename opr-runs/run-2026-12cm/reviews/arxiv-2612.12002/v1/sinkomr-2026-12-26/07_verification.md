# Verification log

Done in a fresh context: yes (a separate agent with the review folder, the paper and the phase files; not the reasoning of Phases 0-6)
Web access: yes

## 1. Sources

No source had the result error or could not open. Valid: C-001 to C-011 (11 sources).

All 11 records matched `verify_citations.py` (first author, year, title). Supporting quotations were re-read in the source for the findings that rest on them: C-005 and C-008 (local preprint copies, arXiv:1610.09200v1 and arXiv:1310.0666v1), C-004 (arXiv:1703.08263v1), C-002 and C-003 (abstracts, OpenAlex and publisher page). The others were not reopened; their recorded quotation and URL from Phase 4 match the statement attached. C-008 treats interfacial DMI; the review now says that applying its threshold to the paper's bulk DMI is an assumption of the review. Ref. 26 and the Table S1 database entries remain unopened and no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, I-2: Tb L-alpha / Co K-alpha, x = 0.65 | 0.71 height, 0.68 area | 0.76, 0.72 | pixel trace of the embedded Fig. 1 image, local baseline | within ±0.1; updated |
| A-02, I-2: same, x = 0.22 | 0.68 height, 0.75 area | 0.70, 0.61 | as above | area outside ±0.1; updated |
| A-02: label ratios | 1.86, 0.28, factor 6.6 | 1.857, 0.282, 6.6 | 0.65/0.35; 0.22/0.78 | yes |
| C-02, I-1: in-plane Mr/Ms, x = 0.22 / 0.28 | 0.73 / 0.62 | 0.69 / 0.65 | 135/195; 91/141 (uemu, Fig. 5a) | within ±0.05; updated |
| C-02, I-1: out-of-plane Mr/Ms | 0.10 / 0.07 | 0.08 / 0.06 | 14/170; 12/193 (Fig. 5b) | yes; updated |
| C-01: in-plane Mr/Ms, x = 0 / 0.65 | 0.6-0.7 | 0.55 / 0.68 | 146/266; 163/238 | no for x = 0; corrected |
| C-02, C-03: out-of-plane Hc | about 1480, 500, 420, 1250 Oe | 1475, 490, 420, 1240 Oe | Fig. 5c right axis | yes |
| C-06: moments at 27 % Tb | 154 uemu (57 % of Co), 182 uemu | 154, 182, 0.57 | Fig. 5d; 154/271 | yes |
| C-07: -3.33 uB | from per-atom values | -3.34 | 2 x 4.09 - 7 x 1.645 | yes |
| C-07: measured ratios | 0.78, 0.73, 0.57; table 0.22 | 0.78, 0.73, 0.57; 0.21-0.22 | 154/197; 197/271; (3.33/9)/1.7 | yes |
| F-05: moment per atom | 0.89, 1.19 uB; per Co 1.14, 1.59 | 0.89, 1.19; 1.14, 1.59 | 8.01/9; 4.77/4; 8.01/7; 4.77/3 | yes |
| F-05: DFT totals | 8.01, 4.77 | 8.01, 4.77 | 2x7.46 - 7x1.17 + 1.28; 7.47 - 3x1.10 + 0.60 | yes |
| E-02: thickness, pure Co | 38 nm | 37.6 nm | 31 mC / 2F = 1.6e-7 mol; 9.5 ug; /8.9 g/cm3; /0.283 cm2 | yes |
| E-02: thickness, Tb-Co bound | 40-70 nm | about 50-70 nm | 30-35 mC, 3 e per Tb, 19.3 and 6.7 cm3/mol, 100 % efficiency, dense metal | yes (dense-metal qualifier added) |
| E-01: Ms | 69.6, 54.4 kA/m | 69.6, 54.4 | 197 (154) uemu / (0.283 cm2 x 100 nm) | yes |
| E-01: demagnetizing energy, anisotropy field | 3.1, 1.9 kJ/m3; 8.5, 5.9 kOe | same | mu0 Ms^2/2; 2Ku/(mu0 Ms) | yes |
| E-01, I-5: DMI | Dc 0.66 mJ/m2, ratio 4.6, period 42 nm | 0.66, 4.55, 41.9 nm | 4 sqrt(1e-11 x 2.67e4)/pi; 4 pi A / D | yes |
| C-08: Co magnetization | 96 kA/m | 95.8 | 271 uemu / 2.83e-6 cm3 | yes |

## 3. Quotations

All 36 claim texts were matched against the text extraction with `build_claims.py`. Line-break hyphens ("ro- bust" and similar) were removed from the registry, the blocks and `claims.json`. Four are not matched by the program and were checked by hand: A-04 ("co-deposition" broken across a line), D-03 (split across a page break), F-05 ("low-temperature" broken across a line), F-06 (symbols and a page break). Page numbers were corrected for A-04 (p.2), B-01 and B-02 (p.3), B-05 and C-06 (p.8), and E-03 (p.7). Claim blocks without a quotation line were not separately re-quoted.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for C-06, E-05 and F-02; group summaries for C and F were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Critical) | Spectra are only "representative"; Fig. 1c holds the quantification; Tb does appear only at negative potentials | partly | answered with evidence | — |
| C-02 (Critical) | Stripe-domain PMA films can have low remanence; MFM domains are rounder | partly | answered with evidence (saturation fields, Fig. 5a,b) | — |
| C-03 (Major) | Coercivity rises again above 28 % Tb | yes: the sentence names x = 0.22 and 0.28, the minima | none | — |
| C-06 (Critical) | In plane, moment is lowest and coercivity highest at 27 % Tb | no | verdict lowered, Contradicted to Unsupported; severity stays Critical | Fig. 5c,d, in-plane points (p.5): the paper's data are mixed, so they do not refute proximity to compensation; they still do not show it |
| D-04 (Critical) | r up to 0.5 and simulated junctions at mound tops | partly | answered with evidence | — |
| E-05 (Critical) | The sentence concerns size and shape only; low r is from a shift | partly | answered with Fig. 8; confidence High to Medium | — |
| F-02 (Critical) | Sec. IV states the indirect 4f-5d-3d mechanism | mentioned, not weighed | verdict Contradicted to Partially Supported; severity Critical to Major | Sec. IV, last paragraphs (pp.8-9, Fig. 10c,d) and Conclusions: the mechanism of ordering survives as indirect exchange through Tb 5d |
| F-06 (Critical) | The exchange bridge is shown and Tb single-ion anisotropy is textbook | partly | answered; severity kept: no narrower form of the anisotropy result exists | — |
| F-05 (Major) | DFT is meant to capture sublattice competition, not magnitudes | no | answered with evidence | — |
| A-04 (Major) | Refs. 30, 31 report aqueous codeposition | yes: they show it can happen, not the state of Tb here | none | — |
| B-04 (Major) | Fringes and FFT spots are shown | yes: imaged film and statistics are missing | none | — |
| B-05, C-05, C-07, D-01, D-02, D-03, E-01, E-02, E-03, E-04, G-01 (Major) | Checked against the text; no passage found that removes the finding | yes | none (C-07 wording on the semi-empirical derivation corrected) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 rated Contradicted/Critical although a narrower form stands in the paper | Partially Supported, Major; moved to the Major list | group_F, synthesis, claims.json | F-02 | yes |
| 2 | C-06 rated Contradicted although the in-plane data point toward compensation | Unsupported; in-plane evidence stated | group_C, synthesis, claims.json | C-06 | yes |
| 3 | E-05 did not address the reply that the claim is about shape | Fig. 8 morphology added; confidence Medium | group_E, synthesis, claims.json | E-05 | no |
| 4 | Fig. 1d and Fig. 5 readings | values replaced by re-measured ones | group_A, group_C, synthesis | A-02, C-01, C-02 | no |
| 5 | Review figure of Fig. 5a,b included parts of panels c and d | recropped | figures/fig5ab_loops.png | C-02 | no |
| 6 | DMI threshold source is for interfacial DMI; thickness bound assumes dense metal | qualifiers added | group_E | E-01, E-02 | no |
| 7 | One abstract generalised to "published aqueous baths use complexing agents" | narrowed to the one study | 05_methods | A-04 | no |
| 8 | Line-break hyphens in claim texts; page numbers | cleaned and corrected | registry, blocks, claims.json | several | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. C-007 is confirmed only for its abstract's description of the system, not for any simulation parameter.
