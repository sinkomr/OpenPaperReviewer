# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002 (2 sources). Records matched by identifier lookup (`verify_citations.py`, 2 matches). C-001 was checked against the arXiv:2602.13608v1 text (supporting quotation, 23.5 kHz linewidth, threshold, pump-power tuning in Fig. 1g, pump-frequency and field tuning ranges); the published version was not opened. C-002 quotation found in arXiv:2008.07265v1. The paper's other references appear only in the Phase 1 record checks; no finding rests on them, so they have no entry in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-04: mode / transmitted pump | 20% | 20% | 10^((−45.9+38.9)/10) = 0.200 | yes |
| I-1, D-07: mode / input pump | 0.11% | 0.11% | 10^((−45.9+16.5)/10) = 0.00115 | yes |
| I-1: with 5 dB loss per side | about 1% | 1.1% | −29.4 + 10 = −19.4 dB | yes |
| I-1, B-04: Fig. 1c line top (read from image) | −56 ± 1 dBm | −56.5 dBm | tick positions on the embedded image, about 2.8 px/dB | yes |
| I-1, B-04: ratio from Fig. 1c alone | about 2% | 1.7-2.0% | 10^(−17.1/10) to 10^(−17.6/10) | yes |
| B-03: same ratio | 1.8% | about 2% | as above | reworded |
| I-1, D-06: oscilloscope ratio | 0.26 | 0.26 | (23/45)² | yes |
| I-1, D-06: range for ±2 mV | 0.21-0.32 | 0.20-0.34 | (21/47)² to (25/43)² | no, corrected |
| B-05: linewidth bound | ≲ 0.9 kHz | 0.92 kHz | 2 kHz × √(1.1² − 1) | yes |
| B-02: idler and kp from the dispersion estimate | 6.88-6.97 GHz; 2-5 rad/µm | 6.88-7.03 GHz; 0.6-4.7 rad/µm | same formula and constants at B = 0.17, 0.175 T and μ0M = 0.175, 0.18, 0.185 T | no, corrected |
| C-03: alias of the pump IF at 10 MS/s | about 0.7 MHz | 0.7 MHz | 169.3 − 17 × 10 = −0.7 MHz | yes |
| E-02: shift from zoomed traces | 2.1-2.2 MHz | 2.1 MHz | 1/0.114 µs − 1/0.150 µs | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 27 exact, 1 as words only (D-07; "up to 25% of the pump power" checked by hand), 5 not found (B-01, B-02, C-02, C-03, F-02). All five were compared by hand and differ only in mathematical symbols and subscripts lost in text extraction. The paper quotations in the synthesis were compared and are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table. `claims.json` was rebuilt from the registry and blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The narrow zoom is the proper level, and Fig. 3c independently gives 0.26, matching the 7 dB of Sec. IV. | yes, in I-1 and the B-04 block | none: the claim is specifically the analyzer measurement, its two panels conflict, and a headline claim holding only in narrower form is Major | — |
| D-07 | Sec. IV and Sec. VI say the 25% is of the pump output. | yes, in I-1 | none: the abstract and Sec. I do not carry that qualification | — |
| D-08 | Same as D-07; the text defines the ratio from mode amplitudes. | yes, in I-1 and the D-08 block | none: it is still called a conversion efficiency | — |
| D-09 | A passing remark; the reported efficiencies do not depend on it. | no | severity lowered, Major to Minor | Sec. VI, "up to 20% of the pump output power measured by SA, and up to 25% …": the conclusion states the efficiency result without any comparison, so it stands when the Sec. IV sentence is dropped |
| F-02 | The narrower detector is the design change against [14], so it explains the higher ratio. | yes, in I-3 and the F-02 block | none: field, frequency, power and definition also differ, and this is the paper's stated advance | — |
| F-05 | The sentence is a hedged outlook ("may provide a solution"). | partly | none: the hedge covers the application, while the factor is given in the conclusion with no basis and has to be removed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-09 severity too high | Major to Minor; moved from I-2 to the minor points | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-09 | no (severity only) |
| 2 | Range for the oscilloscope ratio | 0.20-0.34 | 03_scrutiny/group_D.md, 06_synthesis.md | D-06 | no |
| 3 | Dispersion estimate ranges did not cover the stated parameter box | 6.88-7.03 GHz, 0.6-4.7 rad/µm | 03_scrutiny/group_B.md | B-02 | no |
| 4 | Fig. 1c ratio given as 1.8% | "about 2%" | 03_scrutiny/group_B.md | B-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 was read as its preprint only.
