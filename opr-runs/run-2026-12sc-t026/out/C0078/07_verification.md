# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Chen et al., Opt. Express 26 (2018) 14859 | abstract | could not open (full text) | — | kept as unverified; no verdict or severity rests on it |

Valid: C-001, C-002, C-003, C-004, C-006 (5 sources). Their supporting quotations were found again in the downloaded arXiv texts. Records were confirmed by DOI (C-001 to C-006). The arXiv copy of C-003 carries a different title from the published article (same authors); this is noted in the citations table. NCBI E-utilities was tried once for C-005 and refused by the network proxy.

The background references listed in the Phase 1 triage are record checks of the paper's own bibliography; the review does not cite them and they have no entry.

## 2. Numbers

Fig. 8 marker positions and error bars were read again from the PDF's vector graphics (axis: 125.27 units for 0.40); Fig. 9 was looked at as a rendered page.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: 0.41 µm plateau | 19.3 ± 0.4 %, χ² 9.7/7 | 19.3 ± 0.4 %, χ² 9.4/7 | inverse-variance mean, points from 11 µA | χ² corrected |
| D-01: 1 µm above 33 µA | χ² 35/15 | 38/15 | same, 16 points | corrected |
| D-04: 1 µm upper-range mean | 14.7 % (difference to 0.72 µm: 1.4) | 14.9 % (1.2) | same; 0.72 µm at 27–36 µA gives 16.1 ± 0.3 % | corrected |
| D-01: 0.72 µm above 27 µA | rises, no plateau | 16.3 ± 0.3 %, χ² 11.8/9 without the two low points; 27–30 µA 15.9 ± 0.3, 33–40 µA 18.7 ± 1.0 (2.6 σ) | same | wording corrected |
| D-03: highest 1 µm point | 17.35 ± 0.64 % | 17.0 ± 0.6 % | pixel 8, 48.4 µA | corrected |
| D-03: highest 0.41, 0.72 µm points | 22.4, 20.8 % | 22.4, 20.8 % | direct read | yes |
| D-05: 10 nm points | 22.2–23.2 % at 34.7–34.8 µA; 25.4, 25.1 % at 35.8, 36.1 µA | same | direct read; none is 24.4 ± 0.6 % | yes |
| D-05: dark-count rise, pixel 5 | eightfold in the last µA | about 5×10² to 4×10³ Hz | Fig. 9 | yes |
| D-04: quoted 19.9 vs 16.2 % | not stated | 2.4 σ | 3.7 / √(1.4² + 0.6²) | added |
| C-04: two 1 µm pixels | 3.6 σ | 3.5 σ | 3.08 / √(0.64² + 0.59²) | corrected |
| C-06: 5 nm range | 13.9–18.5 % | same | nine pixels at Table 2 currents | yes |
| C-02: accidental probability | 4×10⁻⁵ | 3.9×10⁻⁵ | 5.1×10³ Hz × 7.7 ns | yes |
| C-03: margin | 2.2 σ | 2.2 σ | (62.5 − 30) / 14.5 | yes |
| A-05: fill factors | 25 %, 40 % | same | 18.8/75, 24/60 | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 31 exactly, one (D-05) only as words because of the power of ten and symbols; D-05 was compared with the abstract by hand and agrees. The source quotations in the reference notes were matched against the downloaded texts.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was brought into line for D-01 (confidence), D-03 (severity) and E-03 (verdict and severity). Blocked-by was removed from E-01 (it fails for lack of a test, not only because of D-04) and from E-03 (the claim it named, D-06, is Supported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The two low 0.72 µm points are rate effects; the rest are flat within errors | partly | answered with evidence (χ² and the 2.6 σ step added); confidence lowered to Medium; verdict and severity kept | — |
| D-02 | "Consistent with" is a weak statement and holds where the plateau holds | yes | none; it still depends on D-01 for 0.72 µm | — |
| D-03 | The ordering of the maxima does not depend on their definition | no | severity lowered Major to Minor | §4.2 p. 11 and Fig. 8: the highest plotted points (22.4, 20.8, 17.0 %) keep the same order, so the conclusion that narrower wires read higher is unchanged by a correction |
| D-04 | The quoted 19.9 and 16.2 % differ by 2.4 σ | no | answered with evidence; kept (estimator undefined, pixel spread, one chip per width) | — |
| D-05 | 24.4 % may be a combination or fit, taken below 10^4 Hz | yes | none; no such estimator or rate is given | — |
| E-01 | Lower thresholds in narrow wires are expected, and §5 says "consistent with" | yes | kept; "conflicts" softened to "sits uneasily" | — |
| E-03 | It is offered as one possible interpretation under a stated assumption; a higher threshold in the thick film would offset a larger deposit probability | no | verdict raised from Unsupported to Partially Supported; severity lowered Major to Minor; removed from the main problems | §4.2 p. 11 ("One possible interpretation, assuming the detected signal arises predominantly from energy deposited directly in the microwire") and §5 p. 14 ("may indicate"): the limitation is stated and the conclusions keep it hedged |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 argument expected efficiency proportional to thickness, ignoring the threshold in the same interpretation; a stated assumption was rated Major | block rewritten; main problem I-4 replaced by a minor point | group_E.md, 06_synthesis.md | E-03 | yes, and severity |
| 2 | A collision-probability estimate from memory was used | removed | group_E.md, 06_synthesis.md | E-03 | with 1 |
| 3 | D-03 rated Major although its correction leaves conclusions standing | Minor | group_D.md, 06_synthesis.md | D-03 | severity only |
| 4 | 0.72 µm description omitted that pixel 1 reads 16 % at 35 µA and that the data without the low points fit a constant; dark-count coincidence shown for pixel 4 only | rewritten | group_D.md, 06_synthesis.md | D-01 | confidence only |
| 5 | Numbers in section 2 marked corrected | replaced | group_C.md, group_D.md, 06_synthesis.md | C-04, D-01, D-03, D-04 | no |
| 6 | Threshold argument stated as a conflict | softened | group_E.md, 06_synthesis.md | E-01 | no |
| 7 | Blocked-by entries | removed | group_E.md | E-01, E-03 | no |

Final sweep: no source is marked as an error; no phase file relies on C-005 for a verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([36]), read only as an abstract; the statement that rests on it is that the abstract does not address bias plateaus.
