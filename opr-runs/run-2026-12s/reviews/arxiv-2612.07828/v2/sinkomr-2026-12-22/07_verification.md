# Verification log

Done in a fresh context: yes
Web access: yes

Run on claude-sonnet-5-6. The context showed the reasoning effort as 1.5; the session record shows the same session at "medium", which is what run.json records for all phases.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Ray et al., Phys. Rev. B 113, 184444 (2026) | metadata | could not open | none | stays unverified; A-04 does not rest on it |
| C-012 | Szmaja, J. Magn. Magn. Mater. 219, 281 (2000) | metadata | could not open | none | stays unverified; nothing rests on it (C-06) |

Valid: C-001 to C-008, C-010, C-011, C-013 (11 sources). Records of all 13 were looked up with `verify_citations.py` (C-005 failed once with HTTP 429 and matched on retry). C-001 to C-004 and C-010: the recorded quotation was matched mechanically against the downloaded full text. C-005 to C-008 and C-011: record matched; the recorded abstract quotation was accepted as recorded (no Critical, Major or Contradicted finding rests on them). C-002 was re-read for the P21/m axis (two-fold along [001]) and for M staying pinned under an in-plane rotating 2000 Oe field at 10 K. C-013 was added in this phase and read in full text.

Old resistivity values for hcp Co were seen only in a search summary; the journal page was blocked. They are not cited and no statement rests on them.

## 2. Numbers

Own code; Fig. 4 and Fig. 2 values re-read independently from page renders (colour pixels), not from the earlier vector extraction.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, C-06 | odd intercept 0.016, slope −0.011 above 3 T | 0.0156, −0.0107 | line fit to odd part of Fig. 4f H ∥ x /10; windows 1.5-8.8 T give 0.0156-0.0176 | yes |
| C-05 | H ∥ z intercept 0.266 | 0.262 | same, green trace | yes |
| C-05 | model intercept 0.016 (N_z = 1), 0.020, 0.024 | 0.0163, 0.0196, 0.0243 | minimise E(δ) with K1 0.41, K2 0.14 MJ/m³, M_s 1.42 MA/m; fit 0.266 sin δ, 3-8.8 T | yes |
| C-05 | halved constants 0.008-0.013 | 0.0086-0.0131 | same | changed to 0.009-0.013 |
| C-05 | tilts 0.012, 0.016, 0.021 | 0.0118, 0.0163, 0.0208 | field rotated ±2° in x-z; inset of Fig. S4a: +2° raises the +x end, so +2° gives the smaller value, as observed | yes; "sign may be opposite" removed |
| C-05 | tilt M by about 5° at 3 T (C-11) | 3.0° at 3 T (4.8° at 1 T) | same model | no; corrected to 3° |
| C-05 | canting share calibrated on Fig. S4a (new) | about 0.6-0.7; one-sided 0.32-1.07 | (model intercept / model half-difference for ±2°, 3.65-4.22) × (0.0155 or 0.008, 0.023) / 0.091 | new |
| C-05 | ∇T_z/∇T_x that equals the signal (new) | 0.06 | 0.016/0.266 | new |
| C-05 | M_x change for a 3° tilt (new) | 0.13% | 1 − cos 3° | new |
| C-04 | S1 intercepts −0.017, −0.010 | −0.0172, −0.0110 | odd part of Fig. 4c, fit above 3 T | yes |
| B-08 | 1.4 nV/K third harmonic; rms 1.0 to 0.33 | 1.42; 1.07 to 0.36 | least squares on 13 points of Fig. 2d | yes; rms changed to 0.36 in the synthesis |
| C-09 | 0.050 µV/K | 0.0503 | 17857 × 0.68×10⁻¹¹ × sin 62° cos 62° | yes |
| C-03 | ratio about 17 | 16.6 | 0.262/0.0158 | yes |
| C-11 | −25%, +9% | −25%, +9% | 0.068/0.091, 0.099/0.091 | yes |

Geometry: y ∥ a-axis puts c in the x-z plane; the 62° and the (01-12) reflection are consistent with it. Fig. 4d draws [0001] leaning toward +x.

## 3. Quotations

All 37 claim texts were matched by `build_claims.py --paper`: 29 exact, 1 as words only (B-01), 7 not found (A-03, A-05, B-08, B-10, B-13, C-03, C-12). B-08 (the only one of these that had a Major rating) was checked on the page image: verbatim, p. 3; the text extraction is broken by a vector arrow. The others are Minor or Supported and were not checked by hand. B-01 was not rechecked.

## 4. Consistency

`claims.json` was rebuilt from the blocks. The synthesis table was updated for B-08. No other mismatch found by the scripts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Critical) | M ∥ x is saturated (inset of Fig. 4f); ±2° tilts change the intercept little (Fig. S4a); data are linear above 3 T; the sign change and −0.045 µV/K at 110 K (Fig. S6b) are not what canting with a positive out-of-plane ANE gives | no | answered; wording narrowed from "can give the whole signal" to "a comparable term, about two thirds to all"; added to C-05 and I-1. Verdict and severity kept: no narrower IPANE statement is established, since neither the canting share nor a second (∇T_z) term is fixed. Confidence stays Medium | — |
| C-04 (Major) | S1 shows no cusp and its odd part differs in sign from S2 | partly | answered in I-2; severity kept: the null holds only to about 0.02 µV/K, the size of the claim | — |
| C-06 (Major) | the intercept is reproducible and about matches the anisotropy estimate (SI V) | yes (C-06, C-09) | none | — |
| C-11 (Major) | the signal keeps its polarity at ±2°, so out-of-plane M is not dominant | partly | answered: the test varies a perturbation on top of the crystalline tilt | — |
| B-08 (Major) | a first harmonic dominates 5:1 and the text claims only a good description; the period carries the argument | partly | severity lowered to Minor: the period and the observation stand, and the mechanism question is B-11. Lagging of M would give the flat top with a response still linear in M | Fig. 2d and its caption, p. 2; SI Sec. II with Fig. S2 (360° component dominant in the IPANE channel) |
| B-11 (Major) | the caption says only "consistent with"; p. 5 says the experiments concern the symmetric part | partly | answered; kept: p. 5 states this without a test, and p. 3 presents the observation as guided by the symmetric-dipole rules | — |
| D-01 (Major) | breadth refers to symmetry permission; p. 3-4 says amplitude is not guaranteed; SrRuO3 reports it too [C-001] | yes (D-01, I-4) | none: the abstract's wording goes beyond the one secure platform of this paper | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the sense of c is not stated and Fig. 4d does not show it | Fig. 4d shows [0001] toward +x; the canting term then has the measured sign. The "true signal twice as large" branch was removed | group_C, synthesis | C-05 | no |
| 2 | Canting presented as able to account for the whole signal without the tilt-data and low-temperature replies | Replies and calibrated share added; conclusion worded as "in-plane part not determined" | group_C, synthesis, methods | C-05, C-11 | no |
| 3 | ∇T_z from anisotropic thermal conductivity in the tilted crystal was missing; it passes the flip control | Added, size and sign marked as not established | group_C, synthesis, methods | C-05, C-12 | no |
| 4 | Anisotropy constants were recalled | Cited to C-013 (K2 0.14, was 0.15); M_s to C-003 | group_C, synthesis, citations | C-05 | no |
| 5 | Canting angle "5° at 3 T" | 3° | group_C | C-11 | no |
| 6 | B-08 rated Major | Minor; moved from I-3 to the minor list | group_B, synthesis, claims.json | B-08, B-11 | severity only |
| 7 | rms after third harmonic 0.33 in synthesis | 0.36 | synthesis | B-08 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (listed for A-04 only; A-04's verdict does not depend on it) and C-012 (Co domain reference [47], noted in C-06; nothing rests on it).
