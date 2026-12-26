# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records: 8 of 8 match (`verify_citations.py`). Quotations for C-001 to C-005 and C-008 were matched mechanically in the downloaded arXiv texts; the Crossref abstracts of C-006 and C-007 were fetched again in this phase. C-006 is abstract only; its supporting quotation was replaced by a more specific sentence of the same abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02, I-1 | 19.02–20.68, 21.51–21.92; 18.89–19.71, 19.80–20.55, 21.64–21.89 neV | same | E = hf, h = 4.135667e-15 eV s | yes |
| A-11, I-2 | sinc: 0.76 at 10 kHz, FWHM 30 kHz; with a 35 µs line 0.79 and 33 kHz | 0.757, 30.2; 0.790, 32.9 | sinc(πΔ·40 µs), numerically convolved with a Lorentzian | yes |
| A-11, D-03 | fitted width ≈35 kHz; axis unit must be 1/MHz | 34.4 kHz from the dashed curve's shape, 34.7 from its peak | curve is 10 at ±15.75 kHz, peak 18.37; FWHM = 2/(π × 18.37 µs) | yes |
| B-01 | factor π (angular) or 1/2 (ordinary) | same | unit-area Lorentzian peak T2/π or 2T2, against Bloch Mz Ω T2; Ref. [58] M = π h M0 Ω | yes |
| Methods topic 2, I-2 | λ 13.8 and 11.9 µs at 10 kHz; net 1.9×, 2.3×, within 5 % | same | Lorentzians of 34.6 and 9 kHz; dispersive magnitude T2/sqrt(1+(ΔωT2)²) | yes |
| D-03, I-3 | Ω 1.8 rad/s; V 0.12 µV; SNR 0.32; g_d(5σ) 1.6e-3, 8e-4 | 1.82; 0.121; 0.33; 1.57e-3, 8.2e-4 | a0 = sqrt(2ρ)/m; Ω = g_d a0 E*/ħ; V = αλΩ; SNR = (V²/2)/0.0224 µV² | yes, under the stated assumptions |
| D-03, I-3 | minima 3.8–4.6e-4, about 5e-4 upper; cusps to 7.4e-4 | 3.75–4.6, 5.0–5.5; 7.4 | read from 300 dpi render of Fig. 7 | yes |
| C-05, I-5 | 3.8 times, 14 times in power | 3.75, 14.1 | 1.5e-3/4e-4 | yes |
| C-06, I-4 | 1.22 | 1.221 | sqrt(5/3.355) | yes |
| A-03 | 54 %; 2.41 ± 0.15 (2.8σ); 20 µs point 3.7σ | 54 %; 2.41 ± 0.15 (2.7σ); about 3.5σ | Fig. 3b values and line | corrected |
| A-04 | α 3.58, χ² ≈ 48, outlier 8σ | 3.585, 48.8, 5.7σ with x and y errors | refit of 12 points | outlier corrected |
| B-04 | 0.47 GeV/cm³; 1.25 | 0.469; 1.25 | 1 GeV/cm³ = 7.68e-42 GeV⁴ | yes |
| A-07, C-07 | 10.6 kHz; 34 min | same | 1/(π × 30 µs); 68 × 30 s | yes |

## 3. Quotations

All 30 claim texts were compared with the paper by `build_claims.py`: 27 exact, 3 matching as words only (A-03, A-08, D-06), 0 not found. The three were read by hand against the extracted text and are correct; the differences are symbols, line and page breaks. The quoted phrases "on the order of" (Fig. 7 caption) and "3.335σ value" (p.9) are verbatim.

## 4. Consistency

After the changes below, scrutiny blocks, synthesis table and `claims.json` agree for all 30 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-11 | Fig. 4 is an "excitation spectrum", as in the earlier experiment | yes: Eq. (1) defines λ as the spins' inhomogeneous broadening, and the earlier work used 1.6 ms pulses | answered with evidence | — |
| A-12 | The claimed calibration is α = V/θ, which was measured; the lineshape is a different item | no | verdict Partially Supported to Supported; severity Major to none | Sec. II p.4 defines the calibration as α; Fig. 3c, 3d measure it. The lineshape objection stays under A-11 |
| B-01 | Eq. (1) is schematic and the code may use the right factor | yes: no normalization of an area-unity λ gives factor 1 | none | — |
| C-04 | Synthetic signals were injected "in order to guarantee that an axion signal does not get rejected" | partly | block and I-5 now cite the sentence; no veto result is reported | — |
| C-05 | Recovery agrees, the 9 % loss is stated and corrected, and the pipeline is linear; vetoes are a separate claim | partly | severity Major to Minor | Sec. III p.8-9 and Fig. 6 caption state and correct the attenuation; the range is visible in Fig. 6. The vetoes stay Major under C-04 |
| C-06 | "3.335σ" is loose wording for the 5σ prescription of the cited work | yes: the block and I-4 say it may be wording | none | — |
| D-01, D-02 | Fig. 7 shows the true coverage, and the published abstract gives it | yes | none: the abstract's ranges still have to be narrowed | — |
| D-03 | The caption says "on the order of"; the estimate may mis-normalize the PSD | yes: verdict rests on Fig. 7; estimate labelled with its assumptions | none | — |

Minor finding re-judged: A-03 was Contradicted. The data contradict the proportionality that is offered as evidence, not the linearity claimed, which small tip angles (θ ≤ 0.18 rad) and the flux-locked loop (Sec. II p.4) make likely. Verdict changed to Unsupported; severity stays Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-12 rated for the lineshape problem already held by A-11 | Supported; removed from I-2; dependency on A-11 dropped | group_A, registry, methods, synthesis | A-12 | yes |
| 2 | A-03 verdict stronger than its evidence | Unsupported | group_A, synthesis | A-03 | yes |
| 3 | C-05 severity counted the veto gap twice | Minor | group_C, synthesis | C-05 | no (severity) |
| 4 | A-04 outlier given as 8σ; A-03 significances slightly high | about 6σ; 2.7σ and 3.5σ | group_A | A-03, A-04 | no |
| 5 | "Longer integration" offered as a way out of the signal estimate, though its noise is measured from Fig. 5 | wording replaced | synthesis, methods, group_D | D-03 | no |
| 6 | Synthesis header row for citation verification malformed; "et al. et al." in Appendix B | fixed | synthesis | — | no |
| 7 | Section 2 overstated the frequencies at which detection is shown and filed D-07 under room to improve | reworded | synthesis | A-02, D-07 | no |
| 8 | Conditions missing on the net 1.9× factor and on C-06's 22 % | added | synthesis, group_C | B-01, C-06 | no |
| 9 | Ref. [58]'s 1.6 ms pulses, Ref. [56]'s lack of a threshold prescription and the paper's injection sentence not used | added | group_A, group_C, synthesis, citations | A-11, C-04, C-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 and C-007 were read as abstracts only; the preprint versions of C-001 to C-005 and C-008 were read, not the published ones. The signal estimate in D-03 and I-3 depends on an assumed normalization of the filtered PSD that the paper does not define.
