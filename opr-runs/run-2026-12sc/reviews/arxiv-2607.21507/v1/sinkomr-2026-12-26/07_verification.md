# Verification log

Done in a fresh context: yes
Web access: yes

Numbers were recomputed with new code from the deposited arrays [C-006]. Record lookup (`verify_citations.py`): C-003 and C-005 match; C-001, C-002 and C-004 differ only in year (journal year against arXiv posting year); C-006, a DataCite DOI, was confirmed through the Zenodo record. The quotations for C-002, C-003 and C-004 were matched in the arXiv copies.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhu et al. 2021 | full_text | error | other (quotation not verbatim) | quotation replaced; statement unchanged |
| C-005 | Zhou et al. 2020 | metadata | could not open | — | stays unverified; Phase 4 search for an open copy stands |

Valid: C-002, C-003, C-004, C-006 (4 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Bragg weights, Fig. 2d / 2j / 2k (C-01, C-07, I-1, figure) | 1.09 0.97 0.93 / 2.36 0.30 0.33 / 1.84 0.49 0.67 | 0.85 1.25 0.90 / 2.19 0.50 0.31 / 1.71 0.66 0.62 | 5×5 sums, annulus median; one 90° peak had been sampled at a background pixel, not the antipode of its partner | no: corrected |
| CDW weights, all nine maps | Methods topic 2 | same, except 3d first pair 0.42 → 0.65 | 3d depends on window centre (0.42–0.65) | yes, except 3d |
| C/B along field, 100 mT, 0.6 / 0.5 mV | 0.64 / 0.37 | 0.75 / 0.47 | (C/B) over its mean | no: corrected; conclusion holds at these energies, neutral at 0.2 mV |
| "Bragg anisotropic by as much or more" | all field maps | more in 2j, 2k, 3b, 3f; less in 3a, 3d; similar in 2i, 3c, 3e | favoured/other pairs, 13 window and background variants | partly: wording corrected |
| Pairing of array angles with field | 30° along field (Fig. 2); ~17° offset (Fig. 3) | confirmed | rows plotted upward: Fig. 2 pairs match panels k, n; Fig. 3 pairs plus 17° match the panels and arrows (38°, 157°, 97°, 128°, 68°, 9°) | yes; offset applies to Fig. 3 only |
| 3e, 3f "by height" | renderings show height; no four peaks | renderings show four taller peaks; 1.5-pixel smoothed heights 1.06 1.14 0.80 and 1.21 0.67 1.12 | raw brightest pixel 0.78 1.32 0.90 and 0.97 1.04 0.99 | no: corrected |
| Measured parallel/perpendicular, 100 mT | 1.8–2.1 sum; 2.8–3.2 height | 1.78–2.09; 2.77–3.22 | along-field over mean of other two | yes |
| Simulated ratio | 1.11; 0.84 | 1.11; 0.84 | 67.27/60.65; 49.93/59.29 | yes |
| Gap minima, Fig. 4a,b | 0.23, 0.55; 0.21, 0.69 Δ | 0.228, 0.554; 0.209, 0.694 | smallest positive band energy | yes |
| Δ in the simulation | 18–20 meV | 18–19 meV | top of band 1.5–1.6 eV (Supp. Fig. 2b; 6t1+6t2 = 1.50 eV) / 82.8 | yes (inference) |
| Supp. Eq. S21 against Eq. (6) | phases inconsistent | confirmed on page image p. 29 | half bonds need (kx − φ)/2 | yes |
| "Much stronger Doppler shift than the measured gap edge implies" (E-05) | — | not supported | gap edge about 0.5 → 0.2 mV; simulated minima 0.21–0.23Δ | no: dropped |
| C-02 absolute growth | 19×, 10×, 8× | 19.3, 10.0, 8.4 | 5×5 sums, 2k/2d | yes |
| Coherence peaks, zero-bias values (B-01, B-04) | as stated | same | deposited spectra | yes |

## 3. Quotations

All 32 claim texts were matched by script against the paper: 30 exact; C-07 and F-03 are split by line-break hyphens and were checked by hand (verbatim, correctly located). Other quoted passages in the phase files were matched by script; the only unmatched strings are the review's own phrases.

## 4. Consistency

No disagreement found among blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Bragg anisotropy is expected from Bloch physics; CDW anisotropy vanishes above 0.6 mV | partly | answered with evidence (no consistent CDW/Bragg excess; Bragg anisotropy persists to 3 mV) | — |
| C-06 | Axis follows six field directions | yes | none; severity Major stands | — |
| D-02 | CDW anisotropy is confined to low energies at 100 mT, not only absent in topography | no | objection narrowed: Unsupported → Partially Supported; severity Major stands | Fig. 2l–n, p. 7: the narrow statement holds; an energy-dependent tip effect is still not excluded |
| D-03 | Wide-range spectra unchanged; effect only sub-gap | yes, extended | answered with evidence (Bragg pairs not confined) | — |
| D-04 | Doppler reshaping of contours changes k to k+G scattering | yes, extended | answered with evidence (3 mV Bragg anisotropy) | — |
| E-05 | Model is qualitative, gives ordering for both directions | partly | answered in the block; severity Major stands | — |
| E-06 | Agreement for two directions | yes | none | — |
| F-01 | p. 10 already states the vortex caveat | yes | none: the abstract still names the Meissner current, and CDW specificity is separate | — |
| F-02 | The abstract says only "suggest" | partly | answered in the block; Major stands (size and Bragg part not covered) | — |
| F-03 | Data and model together support a Doppler role | yes | none | — |
| F-04 | Field direction does control the spectroscopic pattern | yes | none: that is the narrower form | — |

E-02 (Cosmetic, outside this pass) was also re-read: see correction 5.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2 Bragg weights used a background pixel for one peak | recomputed; method and pixels stated; figure redrawn | 03 C, 05, 06, figure | C-01, C-07, D-04 | no |
| 2 | Bragg/CDW comparison overstated; 400 mT ratios not reported | per-map ratios given | 03 C, 05, 06 | C-01, I-1 | no |
| 3 | Added: Bragg anisotropy persists outside the gap at 100 mT | stated | 03 C, D; 05; 06 | C-07, D-03, D-04 | no |
| 4 | "Peak height" did not match what the renderings show | raw brightest pixel distinguished from smoothed height | 03 A, C; 05; 06 | A-02 (confidence High → Medium), C-05 | no |
| 5 | E-02 read Fig. 4c and 4d as one case | one mirror per panel, as Cs requires | 03 E, 05, 06 | E-02 | Contradicted (Cosmetic) → Supported |
| 6 | D-02 verdict ignored the energy dependence | narrowed statement recognised | 03 D, 06 | D-02 | Unsupported → Partially Supported |
| 7 | E-05 statement on relative Doppler strength unsupported | dropped; defence added | 03 E | E-05 | no |
| 8 | C-001 quotation not verbatim | replaced | citations.json, 04 ref_2, 06 | B-02 | no |
| 9 | 17° offset stated for all arrays | limited to Fig. 3 | 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than C-001 with its corrected quotation.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. [30]), F-06 only (Cannot Evaluate).

Also not verified: whether the simulation code follows Eq. (6) or Eq. S21; the processing from raw maps to the deposited FFTs; Supp. Figs. 10 and 12 beyond visual reading; the published journal version.
