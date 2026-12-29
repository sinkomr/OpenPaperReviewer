# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). DOI records matched (`verify_citations.py`), and each recorded quotation was found in the preprint text. All six were read as arXiv preprints.

## 2. Numbers

`reviewer_model.py.txt` was checked against eq. (6), Table II, the g tensor, the sign of τ = −∂F/∂θ, the mean-field free energy and T_N = 3Jz/4k_B = 11.26 K. A separate solver (Newton iteration from random starts) gave the same finite-temperature states. Sections were re-run.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | peaks 6.48, 2.67, 4.50 | same | `torque` | yes |
| D-02 | g_xz peaks 6.49, 2.66, 4.49; jumps within 7% | same | `gstagger` | yes |
| D-02 | equivalence shown at T = 0 only | also holds at 0.98 T_N, 1 and 4 T, within 3% | `gfinite` | strengthened |
| D-03 | ratio 4.5 at D = 0.05; D ≈ 0.11 restores 2.47 | 4.49; 2.53 at 0.10, 2.35 at 0.11 | `finiteT` | corrected to 0.10 |
| Methods table | 4.52, 2.61/2.18, 0.36/0.42 | 4.49, 2.53/2.08, 0.38/0.45 | `finiteT` | no, corrected |
| D-06 | 24.2, 59.8, 63.0, 56.6 T | same | `spinflop` | yes |
| E-02 | 24, 33, 23 T at 0, 0.66–0.81, 0.91 T_N | 24.2, 33.4/33.2, 24.7 T | `spinflop`; the old threshold on m_x was too high near T_N | 0.91 value corrected |
| E-02 | dip over 9 T wide against 1 T | the model's sharp feature is a derivative maximum, a few T wide at 33–36 T; the old width counted a broad minimum | derivative of both signs | no, removed |
| D-04 | g_rms 0.995; moment 0.39 µB; A2 ratio 0.30 vs 0.35 | 0.995; 0.385; 0.29 vs 0.345 | [(2×1.09²+0.77²)/3]^½; 0.77/2; Curie–Weiss with θ = 9.2, 11.3 K | yes |
| C-01/D-02 | g_xz moment | 0.0115 µB against 0.0114 for DM | (0.023+0.023)/4; 1.09×sin 1.22°/2 | yes |

The data's sweep-direction behaviour was read again from Fig. 11(c) at 600 dpi.

## 3. Quotations

All 27 claim texts were compared with the paper with `build_claims.py --paper`: 24 exact. B-06, D-01 and E-04 did not match only because the extraction drops the hyphen at a line break ("zerofield", "easyaxis", "spinflop"); they were checked by hand and are verbatim and correctly located. Quotations behind D-02 and E-02 were read on pages 9, 13 and 14 of the PDF.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdicts, severities and confidences agree with the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | DM is only "proposed", is symmetry-allowed and gives the canting; unequal g is a subleading term (p. 15) | yes, Topic 3 and I-1 | answered with evidence; Major kept, since p. 15 treats unequal g only as a correction on top of DM | — |
| E-02 | Only "proximity" is claimed; a spin-flop erases domain memory and so gives the loop; the model turns over smoothly at a few degrees of tilt; mean field is crude near T_N | partly | evidence rewritten; Partially Supported and Major kept, not Critical, because the wording is a proposal that the finding does not refute | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Model width (over 9 T) compared with the 1 T data step used the wrong derivative extremum | comparison removed; position and metastable-branch results reported instead | 06, group E, script | E-02 | no |
| 2 | Comparison used only the equilibrium state, while the step is on zero-field-cooled upsweeps | metastable-domain calculation added, including the smooth turnover that favours the authors | 06, group E, script | E-02 | no |
| 3 | Step called weak on downsweeps; domain reversal only listed in passing | it is absent on downsweeps at 3.7 K; domain reversal set out as an untested alternative | 06, group E, 00 | E-02 | no |
| 4 | Model said not to give the fall with temperature | stated as positions: 33, 33, 25 T against 17.5, 14, 12 T (the model also falls above 0.81 T_N) | 06, group E | E-02 | no |
| 5 | D values and Methods table | corrected | 05, 06, group D | D-03 | no |
| 6 | D-02 equivalence shown for peaks at T = 0 only | full curves and data temperature added | 06, group D, script | D-02 | no |
| 7 | Verification line partial with all sources confirmed | set to all; F-02 noted as general knowledge, Low confidence | 06, run.json | F-02 | no |
| 8 | Figure crop included stray panel letters | cropped | figures | E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. F-02 rests on general crystallography rather than on a source; it is marked Low confidence.
