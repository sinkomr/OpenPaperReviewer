# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Iwaya et al., Author Correction (ref. 10 of the paper) | metadata | could not open | - | missing from the table before; added as unverified, sentence marked as record only |

Valid: C-001 to C-007 (7 sources). Records: `verify_citations.py` returned 7 matches for C-001 to C-007; C-008 was added afterwards and checked against the Crossref and OpenAlex records. Recorded quotations of C-001 and C-003 to C-007 were found in the copies read; C-002 is an abstract and its quotation was taken from the Phase 4 record. The passages of C-001 (phase cannot be decomposed) and C-003 (intermediate state broadens toward lower temperature) behind Major findings were re-read. C-001 also says the offset is restricted to 0 or π for some time-reversal-constrained orbits; the reference note already records that this was not determined for the α orbit.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 Rutgers jump | 5.2 | 5.2 | (2×51/0.91)² × 52.2 / 4π erg mol⁻¹K⁻² | yes |
| B-06 jump ratio | 1.21 | 1.21 | (12.9 - 7.1)/4.8 | yes |
| B-08 slope and θD | 1.80 mJ mol⁻¹K⁻⁴ | 1.80 | 12π⁴ × 3R/(5 × 148³) | yes |
| B-09 λ | 0.501 | 0.501 | Eq. (3) | yes |
| B-10 line Tc at 5, 10 Oe | 0.864, 0.816 K | 0.864, 0.816 K | 0.91 √(1 - H/51) | yes |
| D-06 λ | 0.58, 0.73 (0.9, 1.1) | 0.58, 0.73 (0.87, 1.06) | γ/(2.359 N) - 1 | yes |
| D-08, D-10 frequency offsets | -24, -39, +67, +36% | -23.9, -39.4, +66.6, +35.9% | calc/expt - 1 (Table I) | yes |
| C-02 damping ratio | 0.36 | 0.36 | LK factor, 20 K against 2 K, 7.5 T | yes |
| D-03 ARPES momentum range | ±0.45 Å⁻¹ | about ±0.49 Å⁻¹ | axis pixels of Fig. 4(b) | no, corrected |

Figure readings re-checked on 400-600 dpi renders: Fig. 1(d) against 1(e) (normal state 7.2-7.3 against 6.35 at 0.95 K), Fig. 1(d) midpoints and Fig. 1(f), Fig. 3(c) peaks, Fig. 4(b-e). All hold.

## 3. Quotations

All 42 claim texts were matched against the paper's text: 41 exact. B-09 failed only on symbols and a line-break hyphen and was checked by hand. D-08 was verbatim but stopped before "and effective masses", the part of the sentence that holds; extended.

## 4. Consistency

`claims.json` was built from the registry and the blocks by `build_claims.py`; the synthesis table was updated for B-08, D-02 and D-08. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 | The fit of Fig. 1(e) gives exactly γ = 4.8 and θD = 148 K; superconductivity and McMillan λ do not depend on which panel is right | in part | verdict lowered (Unsupported to Partially Supported); severity kept Major, as γ and the values built on it need reconciling | II.B, Fig. 1(e): data and fit establish the values for that data set; Fig. 1(d) still disagrees |
| B-10 | The points of Fig. 1(f) come from M(H); instruments may differ in temperature or field calibration | yes | answered with evidence (Fig. 1(a) at 5 Oe; the shift within Fig. 1(d)) | - |
| C-10 | II.C states δ = 0 and II.F calls the phases "further indicators"; δ = ±1/8 also gives non-zero values | yes (C-001: the offset is not a Berry phase) | none | - |
| C-11 | II.F presents both numbers only as indicators; both are nearer π than zero | yes | none; the abstract says "closely matches" | - |
| D-02 | 0.1-0.2 eV is small for DFT+U 4f levels, and the paper reports a slight Fermi-energy shift | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | II.D p. 6, the "very slight p-type Fermi-energy shift"; II.D pp. 5-6, U only places the 4f bands and the other bands agree between codes, so no conclusion rests on the exact 4f energies |
| D-03 | Z̄ labels in Fig. 4(b) and the region marked in Fig. 3(d) indicate coverage to Z | no | answered with evidence: the axis ends near 0.5 Å⁻¹, π/c is 0.71 | - |
| D-04 | The projection holds V-like features, and a surface resonance may add weight (II.D p. 6) | yes | none: the nearest V is about 0.25 eV away, against a "very slight" shift | - |
| D-08 | The masses agree; 9 T on a small pocket is a small Fermi-level error | in part | verdict lowered (Contradicted to Partially Supported), confidence Medium; severity kept Major, as no such shift is shown and the link to the measured orbit rests on it | Table I: mass 0.06 against 0.07 and a light cylindrical sheet, so the sentence holds in a narrower form |
| D-10 | The claim says only "consistent", and the paper says higher frequencies differ (II.E) | yes | none: it goes on to "confirming the nontrivial character" | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 verdict did not allow for the narrower form the block itself states | Partially Supported | group_B, 06 | B-08 | yes |
| 2 | D-02 rated a 0.1-0.2 eV offset as a Major contradiction | Partially Supported, Minor | group_D, 05, 06 | D-02, D-03 (blocked-by now D-04 only) | yes |
| 3 | D-08 quotation cut before "and effective masses"; verdict Contradicted | quotation completed; Partially Supported, Medium | registry, group_D, 06 | D-08 | yes |
| 4 | ARPES range given as ±0.45 Å⁻¹; Z̄ labels not mentioned | about ±0.5 Å⁻¹, labels noted | group_D, 06 | D-03 | no |
| 5 | Supporting evidence for B-10 omitted | added the 5 Oe susceptibility comparison | group_B, 06 | B-10 | no |
| 6 | Correction notice to ref. 10 cited without a table entry | C-008 added, unverified | citations.json, 06 | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (that ref. 10 has a published correction; record only). Also C-002 was read as an abstract only, so the values the paper takes from ref. 23 (γ = 28, frequencies, masses, RRR) are unchecked (B-11, C-06, A-03).
