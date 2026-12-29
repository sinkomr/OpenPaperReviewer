# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

No source was found misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Latyshev and Volkov 1991 (ref. [2]) | none | could not open | — | stays unverified; B-05 and B-06 rest on C-004 |
| C-015 | Malozemoff et al. 1989 (ref. [22]) | metadata | could not open | — | entry added (was missing); no verdict rests on its content |
| C-018 | Batlogg et al. 1989 (ref. [23]) | metadata | could not open | — | entry added (was missing); no verdict rests on its content |

Valid: C-001 to C-013, C-016, C-017 (15 sources). The record lookup matched all 18 entries. C-016 and C-017 were missing from the table and were added from publisher abstracts. Quotations were matched against the downloaded copies of C-001, C-003, C-007, C-008, C-009 and C-012; C-002's quotation did not match its extracted text (superscripts lost) and was replaced by the sentence that carries the values the review uses. Abstracts of C-004, C-005, C-006, C-010, C-011 and C-013 were re-read. Ref. [28] (C-003) was re-read around its Hall data, including its Fig. 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-2 | currents 77, 34, 28 times below jc | 77, 34, 28 | 57.8/0.75, 25.8/0.75, 20.7/0.75 | yes |
| B-03 | factor 1.4 at 6 T | 1.44 | 25.5/17.7 | yes |
| B-04 | rms 0.08 (power law), 0.10 (exponential), 1.7 K | 0.080, 0.102; n = 11.3 | least squares in ln jc, 3 points | yes |
| B-04 (added) | 4.2 K fit | exponential 0.0006, power law 0.041; B0 = 0.72 T | least squares, 4 points | new |
| B-02 | fit gives 189 µA at 5 T | 186 µA | 6.095e6 × exp(−5/0.481) | no, corrected |
| C-06 | U/kT 2.4 at 6.5 T; 1 at 7.9 and 12.7 T; 2.3 at 9 T | 2.37; 7.88, 12.68 T; 2.28 | A/(kT B^p) | yes |
| C-05 | 4.9, 16.9, 33.0 Ω; RH 3.1 Ω | same | Eq. (7) | yes |
| C-07 (added) | field where the fit reaches 19.3 µA | 6.09 T, 4.98 T | B0 ln(A/19.3) | new |
| A-06 (added) | E_y/E_x at 1° tilt | 6.2 | 399 sin θ cos θ / (cos²θ + 400 sin²θ) | new |
| C-12, I-7 | 0.017 Ω; 1.6 mΩ·cm; about 80 times | 0.0173 Ω; 1.64; 82 | 9/(n e d); 31.5 × 5.2e-5 | yes |
| I-8 | 1.6 mV; 1.3e6 junctions | 1.62 mV; 1.33e6 | B s c0; 0.8 mm/0.6 nm | yes |
| I-9 | 690 nm, 11 nm | 690 nm, 10.8 nm | Φ0/(B d); γd | yes |
| D-03 | 50.8 T | 50.8 T | Φ0/(2πγd²) | yes |
| A-05 | 55-90 % | 56, 62, 70, 80, 90 % | R/(R+\|RH\|) | yes |

Figure values behind Critical and Major findings (Figs. 2a, 3a, 3b, 4, 5, 6) were looked at again and agree within the stated reading accuracy.

## 3. Quotations

All 34 claim texts were compared with the paper. The script matched 11 exactly; the rest were matched after removing symbols and the doubling of math letters by text extraction. A-06, D-03 and D-04 still did not match because of math symbols and were checked by eye: verbatim. C-04 is quoted with an ellipsis.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the corrections; synthesis Appendix A was updated to match. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | jc is where flux flow sets in, creep below it; the −9 T curve of Fig. 3a does bend | partly | answered with evidence | — |
| B-04 | the four 4.2 K points lie exactly on an exponential | no | answered with evidence; verdict kept | — |
| C-02 | a mixed-state Hall voltage accompanies depinning (Sec. 4; ref. [28] reads it so); the even part can be Ux mixed in by misalignment | partly; "does not respond" was too strong | wording narrowed; confidence High → Medium; verdict and severity kept (no alternative excluded, headline claim) | — |
| C-08 | R(B) shape and fit match creep then flux flow | yes | wording narrowed | — |
| D-02 | the response near onset is not ohmic | no; "nearly current-independent" overstated near onset | answered with evidence; wording corrected | — |
| D-05 | the onset in this geometry is what intrinsic pinning predicts | yes (no angle test) | wording narrowed | — |
| A-02 | B is in the planes by construction (Sec. 3) | yes | none | — |
| A-06 | anisotropy 400 amplifies any small misalignment | no | verdict lowered, Unsupported → Partially Supported; severity kept | Sec. 4, p. 9 (ρc/ρab ≈ 400): tensor rotation then gives a large even term, so the narrower statement holds |
| B-05 | only the functional form is compared; B0 ~ 2 T is quoted on p. 7 | partly | noted in the block; kept | — |
| B-09 | the maxima only "indicate" resonances | yes | none | — |
| C-05 | the R fit is good up to Bf | yes | none | — |
| C-06 | the paper says U of the order of kT, and 2.4 is of order one | no | verdict lowered, Contradicted → Partially Supported; severity kept (no knee for the 9 T value) | Sec. 4, p. 11, "of the order of kT": the fit does not contradict 6.5 T |
| C-07 | "to zero" means down to where the fit meets the floor of the data, near Bf | no | verdict lowered, Contradicted → Unsupported; severity Major → Minor | Sec. 4, p. 11: a side remark ("Let us note"); Bf is taken from Figs. 4-6, so no conclusion depends on it |
| C-10 | three points agree with B/Bc2 | yes | none | — |
| C-12 | the claim is only that the sign is that of electrons | partly | answered with evidence (ref. [28] treats the mixed-state sign as partly a vortex effect) | — |
| D-04 | the onset is observed at 0.1 Bcr | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Uy said not to respond to c-directed motion | indirect response through Hall angle or mixing; ref. [28]'s reading stated | group_C, group_D, 05, 06 | C-02, C-08, D-05 | no (C-02 confidence) |
| 2 | A-06 did not consider anisotropy amplifying misalignment | estimate added; unsupported recall about ref. [20] replaced by its abstract | group_A, 06, citations | A-06 | yes |
| 3 | U/kT ≈ 1 applied strictly | "of the order of kT" | group_C, 05, 06 | C-06 | yes |
| 4 | C-07 rated Contradicted, Major | Unsupported, Minor; moved to minor points | group_C, 06 | C-07 | yes |
| 5 | resistance called nearly current-independent and ohmic | limited to fields above 6 T; near onset it varies by 2 to 5 | group_B, group_D, 06 | B-03, D-02 | no |
| 6 | 4.2 K exponential not acknowledged | added | group_B, 06 | B-04 | no |
| 7 | 189 µA | 186 µA | group_B | B-02 | no |
| 8 | refs. [6], [20], [22], [23] cited without table entries | C-015 to C-018 added | citations, 06, ref_22 | — | no |
| 9 | C-002 quotation not matching; location of ref. [14] use | replaced; Sec. 2 | citations, ref_14 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. [2] (C-014), the paper's statement that it shows an exponential Ic(B) (B-06 is judged on ref. [3]); ref. [22] (C-015), the origin of Eqs. (4) and (5); ref. [23] (C-018), part of the background claim C-04. No Critical or Contradicted verdict rests on any of them.
