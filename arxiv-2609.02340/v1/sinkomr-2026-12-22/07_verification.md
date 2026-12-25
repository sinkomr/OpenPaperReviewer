# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-016 (16 sources). Record lookup: 16 of 16 matched; C-016 was added here (correction notice to ref. 31, cited without an entry) and opened. C-002, C-003, C-004, C-006, C-008 and C-011 quotations were matched mechanically in the downloaded full texts; the other quotations were compared with downloaded abstracts or re-read. C-009's recorded quotation showed the narrowing but not the mechanism; the abstract at osti.gov states the mechanism, and the quotation and URL were updated. C-014's abstract says high pressure, not diamond-anvil cell; the F-03 wording was adjusted. The downloaded file `r24.pdf` is an unrelated paper and was not used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-01, I-4: widths 0 % (meV) | 33, 38, 38, 38, 38, 35 | 33.0, 37.7, 37.8, 37.7, 37.5, 42.3 | Gaussian fit to each vector curve of Fig. 4e, scale 37.8 meV for X3; residual about 0.002 plot units | No (X6) |
| G-01, I-4: widths 0.54 % | 32, 27, 27, 38, 38, 24 | 33.1, 26.5, 27.4, 37.8, 37.7, 40.0 | same | No (X1, X6; both clipped curves) |
| E-02, I-3: level spacings (meV) | 23, 28, 10, 9, 19 | 20, 28, 10, 9, 19 | bar and line positions in the Fig. 3 raster, 15.67 px/meV | No (first) |
| E-02: fitted energies | 0.935 … 1.097 eV | agree within 0.003 | read from Fig. 1e | Yes |
| B-02: shoulder | about 1.02 eV | about 1.022 eV | bottom trace of the Fig. 1c raster, about 22 meV above the maximum | Yes |
| G-04 | 0.50, 0.11, 0.02 | 0.50, 0.105, 0.022 | exp(−18, −58, −98 / 25.85) | Yes |
| F-05 | 1274, 1297 nm | 1273.9, 1296.9 | 1239.84 / 0.9733, / 0.9560 | Yes |
| F-06 | about 54 meV; 19 and 2 meV per 0.1 % | 53; 18 and 2.5 | 9.8 × 5.4; 17.9 / 1.0; 3.0 / 1.2 | Yes (rounding) |
| A-02 | 8.6 nm | 8.64 nm | 0.316 × 0.328 / 0.012 | Yes |
| D-04 | 2.10, 3.4 | 2.10, 3.37 | P/(1 + P/S), 0.133 to 0.67 mW | Yes |
| D-05 / Topic 3 | about 10^5 W/cm² | 1.0 × 10^5 | 670 µW / area of 0.9 µm spot | Yes |

## 3. Quotations

All 42 claim texts were matched against the plain-text extraction: 40 exact. A-03 and B-01 were checked by hand against the layout extraction and are verbatim across line-break hyphens (p. 3). Neither belongs to a Major finding.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No disagreement between blocks, synthesis table and `claims.json` was found before the changes below; the five changes were applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | A shoulder is not "resolvable sub-structure"; the R-type unstrained band is featureless | yes; the shoulder is plain in the H-type trace the sentence refers to | none | — |
| B-03, C-05 | Contrast rises clearly with indentation | yes, I-1 | none | — |
| C-01 | Moiré multiplets are known in this system | yes, block and I-2 | none | — |
| D-06 | Saturation is the accepted sign of localized states, as in ref. 20 | no | verdict lowered to Partially Supported; stays Major | p. 4, Fig. 2b, c: X1–X4 saturate, levels fill across sites; this supports compatibility, not discrimination |
| D-07 | "Same level" means across different moiré sites, so no conflict with single occupancy per cell | no; the review asserted a conflict | conflict removed; severity Major to Minor | p. 4, "gradual filling of each level with IXs across different moiré sites"; the interpretation is hedged and no conclusion needs more than a caveat |
| D-09 | Power dependence shows how populations redistribute | yes | none | — |
| E-02 | Compare after the stated offset; higher resonances may be higher levels | partly | verdict Contradicted to Partially Supported; stays Major | p. 5 (offset) and Fig. 3c, f (more than six levels): no inconsistency is forced, but X4–X6 have no stated assignment |
| E-03 | The cut-off is in Supplementary Section VIII | yes (not supplied) | none | — |
| E-04 | Overall shape agrees | yes | none | — |
| E-05 | Saturation follows from finite occupancy, not from Eq. 3 alone | no | verdict Contradicted to Unsupported; stays Major | p. 6, "finite effective occupancy of the quantized moiré levels": the account is verbal, so not shown rather than contradicted |
| F-03 | The claim is hedged; compression does blueshift in Fig. 4c | yes, via C-004 ratio | none | — |
| F-05 | Tuning to about 1.3 µm is shown as written | yes; holds for one R-type series, so a narrower form stands | none | — |
| F-06 | Only the overall trend is claimed | yes; switch point set by hand | none | — |
| G-01 | "All" refers to the visible peaks | yes; numbers corrected | evidence strengthened | — |
| G-03 | In Fig. 4e the X2 shoulder appears as X2 and X3 narrow | partly | verdict Unsupported to Partially Supported; stays Major | Fig. 4e and p. 7: shown for R-type only |
| G-04 | Compression dominates below 0.3 % | no | answered in the block | — |
| H-02 | Reversible modulation is shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | X1 and X6 widths in Fig. 4e mis-measured on clipped curves | 33/42 meV unstrained, 33/40 meV strained | 00, group_G, 06 | G-01 | No |
| 2 | First level spacing 23 meV; level energies slightly off | 20 meV; levels re-read | 00, group_E, 06 | E-02 | with #3 |
| 3 | E-02 Contradicted although other assignments are possible | Partially Supported, narrower statement given; confidence Medium | group_E, 05, 06 | E-02, E-04 | Yes |
| 4 | E-05 Contradicted although p. 6 offers a non-equation account | Unsupported | group_E, 06 | E-05 | Yes |
| 5 | D-06 reply not weighed | Partially Supported | group_D, 06 | D-06 | Yes |
| 6 | D-07 alleged conflict not forced by the text | conflict removed; Minor | group_D, 06 | D-07 | Severity only |
| 7 | G-03 narrower established form ignored | Partially Supported | group_G, 06 | G-03 | Yes |
| 8 | C-009 quotation, C-014 wording, missing entry C-016 | fixed | citations, group_F, group_G, 06 | F-03, G-04 | No |
| 9 | Qualifier missing on ref. 20 peaks (appear with pump power) | added | group_B | B-02 | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among cited sources. Several were read as abstracts only (see `citations.json`). Lattice constants and the general remarks on level degeneracy and oscillator strength (A-02, C-04) are recalled, not sourced. The other references of the paper were checked for their record only.
