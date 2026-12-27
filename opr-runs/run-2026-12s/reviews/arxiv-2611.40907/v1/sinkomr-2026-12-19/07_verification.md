# Verification log

Done in a fresh context: yes (a separate checker that had the phase files and the paper but not the reasoning behind the review)
Web access: yes

The paper text and the arXiv versions of the outside sources were fetched again in this phase (arXiv:2611.40907v1, 2402.03031v2, 2306.05883v2, 2411.11170v2, 1708.03234v2, cond-mat/0407315v1, 2302.12330v4, 0810.1336v2, 2005.12667) and read with `pdftotext`; the checks below use these copies, not the review's files. The simulation and calculation scripts of the review were rerun (single-threaded) and the arithmetic redone independently.

## 1. Sources

All 17 entries of `citations.json` went through `verify_citations.py` (16 records match, one has no identifier). Entries C-001 to C-008 were opened in full text and the recorded quotation was found verbatim in the source text; the statement the review attaches to each was checked against the passage (C-001: App. H sentence on quasiparticle onset above ≈ 1.1 K and the Fig. 5 caption on bath-temperature loss; C-002: the ζ = −g⁴/Δ³ sentence after Eq. 3.11; C-003: Eq. (1) is a quasiparticle density, the text around it gives parity-switching rates with activation energies δΔ and δΔ − h f_q; C-006: Eqs. B18a-c; C-007: ξ_Al(0) ≈ 1.6 µm, 147 nm, ξ_Nb(0) ~ 38 nm, "the dirty limit does not apply", γ_BN = 2.7; C-008: Al T_c 1.21 K, 182 µeV, 88 GHz, σ_N = 180 with a footnote). No source is marked as an error. Sources that could not be opened are not errors but are unverified:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kushnir et al., J. Appl. Phys. 106, 113917 (2009) [32] | metadata | could not open | none | stays unverified; the Nb ξ input of Table 1 is marked unverified in the synthesis; B-01 does not rest on it (Cooper-limit check) |
| C-010 | Wikus and Niinikoski, J. Low Temp. Phys. 158, 901 (2010), the record behind Ref. [13] | metadata | could not open | none (the printed Ref. [13] is misattributed, a cosmetic finding already in the review) | stays unverified; A-03 rests on a standard result |
| C-011 | Wheatley et al. (1968) [12] | metadata | could not open | none | unverified; as C-010 |
| C-012 | Zhao et al., J. Low Temp. Phys. 93, 641 (1993) [24] | metadata | could not open | none | unverified; B-03 rests on the calculation and C-004 |
| C-013 | Zhao, Withington, Thomas, Supercond. Sci. Technol. 36, 105010 (2023) [31] | metadata | could not open | none | unverified; Nb T_c and conductivity of Table 1, marked unverified in the synthesis |
| C-014, C-015, C-016 | Lindblad (1976) [47]; Vaaranta et al. (2025) [49]; Cattaneo et al. (2019) [50] | metadata | could not open | none | unverified; F-02 is supported by the review's own solution of the equation |
| C-017 | Breuer and Petruccione (2002) [48] | none | could not open | none | unverified; no identifier |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Entries C-011 to C-017 were added in this phase: the review states something about these sources (A-03, B-03, F-02, Table 1) but had no entry for them. The other references of the paper were only record-checked in Phase 1 and nothing in the review is attached to them. The journal DOI of Ref. [25] (10.1088/1361-6668/aa94b7) was found here and agrees with the arXiv copy that was read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, T1 fit with thermal-bath factor | T1,0 = 1.93 µs, χ² = 1.7 for 8 dof | same | T1 values read again from a 300 dpi crop of Fig. 4a (1.94, 1.91, 1.73, 1.72, 1.66, 1.29, 1.36, 1.21, 1.04 µs; s.d. 0.12-0.27) and fitted with T1,0·2/(1 + coth(hf_q/2kT)), h f_q = 8.755 GHz | yes |
| D-03, Arrhenius term | ≈ 65 µeV, χ² = 1.1, "18 times below the Usadel gap" | 65 µeV, χ² = 1.1; 1188/65 = 18.3 | `chk.py` rerun | yes; the inference drawn from it was wrong, see section 6 |
| D-03, x_qp at 450 mK, Δ = 1188 µeV | ≈ 2 × 10⁻¹⁴ | 2.25 × 10⁻¹⁴ | √(2πkT/Δ) exp(−Δ/kT), kT = 38.8 µeV | yes |
| F-01, ζ | −1.09 kHz | −1.09 kHz | 73.3⁴/2980³ MHz = 1.09 × 10⁻³ MHz | yes |
| F-01, term at 1.3 K | ≈ 9 kHz | 9.1 kHz | n_B(5.7735 GHz, 1.3 K) = 4.21; 2ζn = 2 × 1.09 × 4.21 kHz | yes |
| F-01, measured at 1.2 K | −79 ± 2 kHz | −79 kHz | Fig. 6b (300 dpi): Δf/f0 = −1.37 × 10⁻⁵ × 5.7717 GHz | yes |
| F-01, transmon-specific shift | 0.08 MHz (0.16 MHz between levels 0 and 1) | 0.082 MHz | g²E_C/(Δ(Δ − E_C)) = 5373 × 130/(2985 × 2855) MHz | yes |
| F-01, simulation | full −102 kHz; transmon occupation fixed −0.3 kHz; resonator occupation fixed −96 kHz (6 × 10 levels) | −102.3, −0.3, −96.4 kHz | `sim2.py 6 10 full / fixq / fixres` rerun; Δ(1/Q_L) −6.7, −2.2, −3.9 × 10⁻⁵ | yes |
| B-01, Cooper-limit gap | 85.5% (10 nm), 92.4% (5 nm), Δ 1195 µeV, T_c,eff 7.86 K | 85.5%, 92.2%; 1196 µeV; 7.87 K | ln T_c,eff = (120 ln 9.2 + 10 ln 1.2)/130 → 7.866 K; 1.764 k_B T_c = 1196 µeV; 5 nm: 8.480 K, 1289 µeV, 92.2% | no, small slips: corrected in 03_scrutiny/group_B.md, 05_methods.md, 06_synthesis.md |
| B-02, 5 nm under 50 nm Nb | ≈ 1160 µeV, ≈ 83% | 1162 µeV, 83.1% | same formula | yes |
| A-02 | 182 µeV, 88 GHz | 182.4 µeV, 88.2 GHz | 1.764 × 8.617 × 10⁻⁵ eV/K × 1.2 K; 2Δ/h | yes |
| C-01 | 1.8 MHz | 1.80 MHz | 73.3²/2981.5 MHz | yes |
| C-02 | α = −130 MHz | −130 MHz | f02/2 = 8.690 GHz → f02 = 17.380; f12 = 8.625; α = 8.625 − 8.755 | yes |
| D-01 | T_φ = 4.7 µs at 50 mK | 4.72 µs | (1/2.13 − 1/(2 × 1.94))⁻¹ | yes |
| D-04 | 3.3σ at 200 mK | 3.3σ | (1.17 − 0.81)/0.11, read from the Fig. 4b crop | yes |
| D-04, readout-photon dephasing | T_φ 13 and 9.5 µs at 150 mK, 3.2 and 1.8 µs at 400 mK | 13.3, 9.5, 3.2, 1.8 µs | Ref. [5] formula with κ = 2π × 90.2 kHz, χ = 82 and 900 kHz, `chk.py` | yes |
| F-06 | 4-8 photons at ≈ −141 dBm | n = 8.8 × 10¹⁷ P → P = 4.5-9 × 10⁻¹⁸ W = −143.5 to −140.4 dBm | n = 2Q_L²P/(Q_c ħω²), Q_L = 6.4 × 10⁴, Q_c = 6.70 × 10⁴ | yes |
| H-04 | n = 6.7, P1 ≈ 0.45 at 2 K | 6.73; 0.448 (two-level) | 1/(exp(hf/kT) − 1); 1/(exp(0.210) + 1) | yes; but the paper does not state 45%, wording corrected |
| E-06/E-07 | R² 0.994 (5.77 GHz) against 0.992 (9.3 GHz) | 0.9942, 0.9924 | `chk.py` on the digitised series | yes |

## 3. Quotations

All 39 claim texts were matched against the paper's text by `build_claims.py` (37 exact, 2 matched as words only: C-03, where the abstract's "2.0-3.0" loses its hyphen in the plain extraction and is exact in the layout extraction, and H-02, the title, whose "2 K" is set as "2K"); none was missing. All other quoted strings of 20 characters or more in phases 0 to 6 were matched mechanically against the paper and the sources: those not found were line-break, page-break or symbol effects, elisions, or four partial quotations that were not verbatim: "still produce changes" (paper: "still produces changes"), "fixed at constant values" (paper: "at constant values"), the title given in lower case in H-02's summary, and "scalable architectures" in H-03's heading (paper: "scalable quantum architectures"). These were corrected. The quotation behind F-01 ("replacing the Hamiltonian with its second-order dispersive expansion without the third-order terms") runs across the page break of pp. 16-17 and is exact. The registry text of F-01 is the first half of a sentence (p. 4); the note in section 5 records this. The sentence "All thicknesses in this section are nominal deposition values..." runs from p. 4 to p. 5; the review cites p. 5.

## 4. Consistency

The verdict, severity, confidence and tier of every claim agree between the scrutiny block, the Appendix A table of the synthesis and `claims.json` (39 rows compared by a script; no difference after the D-03 change of section 6). `claims.json` was written by `build_claims.py --write` from the registry and the blocks; `build_claims.py` reports 0 problems. Counts: 24 Supported, 10 Partially Supported, 4 Unsupported, 1 Contradicted; severities 24 none, 14 Minor, 1 Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (was Major) | The sentence is hedged ("appears to be dominated"); in Ref. [38] the activation energy is the gap difference δΔ of the two electrodes (δΔ − h f_q for the excited qubit), and the paper's two electrodes (5 and 10 nm Al, Sec. 3) are different, so a fitted ≈ 65 µeV is natural; no conclusion uses the attribution | partly: the review answered with the thermal-bath fit, Ref. [5] and Ref. [38] being no T1 model, but its Arrhenius argument ("contradicts the Usadel gap") ignored the δΔ point | answered with evidence for the verdict (it stays Unsupported: the thermal-bath factor fits with one parameter, χ² = 1.7, three parameters give χ² = 1.1; Ref. [5] reports quasiparticle effects above ≈ 1.1 K; Eqs. (1)-(2) of [38] are a density and a parity-switching rate; no parameter is shown); severity lowered Major → Minor | Abstract (p. 1) and Sec. 7 (p. 18) state only that the coherence times are tracked or fall between 50 and 400-450 mK and use no mechanism; Sec. 4 (p. 11) hedges the attribution ("appears to be dominated"). With the caveat that the attribution is unshown, every conclusion stands as written, which the rubric calls Minor |
| F-01 (Major, Contradicted) | The full sentence (p. 4) and Sec. 5 (p. 15-16) name two ingredients, the third-order term and the Lindblad occupation factors, and warn against assigning the Hamiltonian to the shift alone; the full QuTiP model reproduces the data | yes in substance (F-02 judges the Lindblad half Supported); the F-01 block did not say that the registered text is the first half of the sentence | answered with evidence (note added to the F-01 block); verdict and severity kept | Contradiction stands for the third-order half: 2ζ⟨n⟩ ≈ 9 kHz at 1.3 K against 79 kHz measured (p. 15, Eq. 9, Fig. 6b), the paper's own variant (2) without the term "still produces changes" (pp. 16-17), and my rerun of the paper's model gives −0.3 kHz with the transmon occupation held fixed against −102 kHz with it free. Sec. 5 states its aim as to "confirm the physical origin of the observed temperature dependences" (p. 16), so the origin of the central effect is a substantial conclusion, which survives in changed form: Major stands. The headline claim F-03 is unaffected |

No Critical finding exists. No verdict rests on an unverified source: the one Contradicted verdict (F-01) rests on the paper's own text and numbers, a rerunnable calculation and C-002, C-006 (both opened).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Arrhenius argument in D-03 said a quasiparticle fit with ≈ 65 µeV "implies a gap that contradicts" the Usadel result; in Ref. [38] the activation energy is the gap difference between the electrodes, not the gap | argument corrected, defence pass added; severity of D-03 lowered from Major to Minor, verdict Unsupported unchanged | 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md (summary, Sec. 3, Sec. 4, Sec. 8, Appendix A), 04_references/ref_5.md, ref_38.md, 03_scrutiny/group_H.md (H-05 wording) | D-03, H-05 (wording only) | severity only (Major → Minor) |
| 2 | Cooper-limit numbers: 92.4% (5 nm), 7.86 K, 1195 µeV | 92.2%, 7.87 K, 1196 µeV | 03_scrutiny/group_B.md, 05_methods.md, 06_synthesis.md | B-01 (check only) | no |
| 3 | Synthesis said the paper states the qubit is ≈ 45% excited at 2 K; the paper says "substantial" | reworded as a two-level estimate | 06_synthesis.md | H-04 (wording) | no |
| 4 | Four partial quotations were not verbatim | made verbatim | 03_scrutiny/group_F.md, group_H.md | F-05, H-02, H-03 | no |
| 5 | The F-01 block did not say that its registered text is the first half of a sentence that continues with the Lindblad factors | note added (defence pass) | 03_scrutiny/group_F.md | F-01 | no |
| 6 | The synthesis did not mark the statements that rest on unverified sources (Nb ξ, Nb T_c and σ), listed "records match" for sources with no identifier, and Appendix B and `citations.json` lacked the sources of A-03, B-03, F-02 and Table 1 | marked as unverified in Sec. 2; Sec. 6 and Appendix B completed (C-011 to C-017) | 06_synthesis.md, citations.json | A-03, B-01, B-03, F-02 (marking only) | no |
| 7 | Ref. [25] was recorded as "not checked (no identifier)" | journal DOI found and agrees | 04_references/ref_25.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is marked), and the old D-03 "Major" rating and its "contradicts B-01" argument remain nowhere except in the correction note inside the D-03 block itself.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Nb coherence length 6.7 nm in Table 1; B-01 does not depend on it by the Cooper-limit check); C-013 (Nb T_c and conductivity in Table 1); C-010 and C-011 (T² cooling-power scaling, A-03); C-012 (B-03, which rests on the calculation and C-004); C-014 to C-017 (Lindblad form, F-02, which the review's own solution supports). The sources behind the Major finding F-01 (C-002, C-006) and behind D-03 (C-001, C-003) were opened in full text. Ref. [28] and [25] were read in their arXiv versions only.
