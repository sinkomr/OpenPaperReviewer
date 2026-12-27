# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder and the paper, but not the reasoning behind the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Liu and Zhu, Nat. Commun. 16, 8660 (2025), read as arXiv:2501.10260v2 | full_text | error | unsupported (in part) | patched in place: the review had said the source shows an anomalous-Nernst signal from a vertical gradient in Ni. The source names it as an artefact to test for and excludes it in its devices with a Si3N4 heat sink; what it shows is a self-induced symmetric ST-FMR signal in Ni single layers, a different measurement from a dc thermal voltage. Statements changed in C-02, C-05, D-06, F-01, `05_methods.md` Topic 3, the P-25 card, the registry reading list, the synthesis section 6 and `ref_49.md`. No verdict depended on it. Status `corrected`. |
| C-007 | Alasli et al., Sci. Technol. Adv. Mater. Methods 1, 162 (2021) | metadata | could not open | n/a | stays unverified. Record matches; Crossref shows a correction (doi:10.1080/27660400.2022.2088171); the publisher site is blocked from this session. E-04 does not depend on S(Ti). |
| C-008 | H. Lee and H.-W. Lee, Curr. Appl. Phys. 67, 60 (2024) | none | could not open | n/a | stays unverified; two Crossref searches by title found no record. D-05 stays Cannot Evaluate. |
| C-009 | JCGM 100:2008 | metadata | could not open | n/a | added in this phase (named in `05_methods.md`); record matches in Crossref, text not opened; no finding rests on it. Stays unverified. |

Valid: C-001 (Salemi and Oppeneer, arXiv v1 full text; Fig. 2b re-read at 200 dpi: σ_OH(Ti) ≈ 4.5 × 10³ at E_F, σ_OH(Cr) ≈ 7 × 10³ (ħ/e)(Ω cm)⁻¹; the quotation is in the abstract), C-002 (Gao et al.; the quotation and the comparable-spin-signal statement are in the text), C-004 (Choi et al.; the quotation is in the main text), C-005 (Bose et al.; the abstract quotation is in the Crossref abstract and in the arXiv v1 PDF; Eq. (1) of the paper is not in v1; the review does not use it), C-006 (Lee et al.; the quotation is on the Nature page): 5 sources, with a note on C-004 below.

Record lookups: `verify_citations.py` on `citations.json` matched C-001 to C-007 and C-009; C-008 has no identifier (and no Crossref hit).

Two points about what the valid sources say that the review had not stated, neither changing a verdict:
- Choi et al.'s 3800 (ħ/e)(Ω cm)⁻¹ is a calculated, conventional orbital Hall conductivity of fcc Ti, not a measurement. The same source gives 200 after crystal-field relaxation, 36 ± 7 from its Kerr fit and an effective 2000 from the field-like torque. The review's check of E-05 now says this and gives the gap for each (about 290 and 52 with α^T unchanged; 5.5 × 10³ if α^T scales with σ_OHE).
- Salemi and Oppeneer's σ_OH(Ti) at E_F sits in a dip of the curve (maxima of about 6 and 6.8 × 10³ at −1 and +1 eV); the read value 4.5 ± 0.5 × 10³ stands.

## 2. Numbers

Constants: k_B = 1.380649 × 10⁻²³ J/K, e = 1.602177 × 10⁻¹⁹ C, T = 300 K.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, Topic 4, I-1: E | 1.9 × 10³ V/m | 1.9 × 10³ | I R / l = 1 × 10⁻³ × 19 / 10 × 10⁻⁶ | yes (an inference, flagged as such) |
| E-04: thermoelectric step | 0.49 nV (paper 0.4) | 4.86 × 10⁻¹⁰ V | 2 S ⟨dT/dx⟩ ΔV_OHE^{+I} / E = 2 × 7.6 × 10⁻⁶ × 1.9 × 10⁵ × 3.2 × 10⁻⁷ / 1.9 × 10³; with 200 nV: 0.30 nV | yes |
| E-05: thermal/Hall ratio | 1.9 × 10⁻⁴ | 1.92 × 10⁻⁴ | α^T ⟨dT/dx⟩ / (σ_OHE E) = 0.730 × 1.9 × 10⁵ / (3.8 × 10⁵ × 1.9 × 10³) | yes |
| E-05: predicted thermal step | 0.12 nV | 0.123 nV | 1.92 × 10⁻⁴ × 640 nV | yes |
| E-05: observed / predicted | 5.5 × 10³ (1.1 × 10⁴ for 320 nV) | 5.53 × 10³ (1.11 × 10⁴) | 680 / 0.123; 680 / 0.0615 | yes |
| E-05: with σ_OHE = 4.5 × 10⁵ | (not stated as a number) | 6.5 × 10³ | ratio 1.62 × 10⁻⁴, step 0.104 nV | consistent with "5 × 10³ to 10⁴" |
| E-05, Topic 4: needed α_eff | about 4 × 10³ | 4.04 × 10³ | 0.730 × 5.53 × 10³ | yes |
| Topic 4: sensitivity table | 5.5e3, 1.7e3, 5.5e2, 1.7e2, 55 | 5531, 1659, 553, 166, 55 | gap × (σ/3.8 × 10⁵) | yes |
| Topic 4: Mott factor | 0.96 eV × ∂lnσ/∂E; 0.25; 1.8 × 10³ eV⁻¹; 0.6 meV; about 4 eV | 0.964 eV; 0.253; 1.76 × 10³ eV⁻¹; 0.57 meV; 3.8 eV | π² k_B² T / (3 e) = 1.174 × 10⁻²⁴ (A/K/m)/(S/m/J), 7.33 × 10⁻⁶ per eV; ÷ S = 0.964; α^T / (Sσ) = 0.730 / 2.888; 1700 / 0.964; σ/σ′ = 3.8 × 10⁵ / 9.96 × 10⁴ | yes |
| Topic 4: Sσ_OHE (Ti) | 2.9 | 2.89 | 7.6 × 10⁻⁶ × 3.8 × 10⁵ | yes |
| E-06: Cr/Ti calculated α^T | 0.054, suppression 19 | 0.0536; 18.7 | 0.0391 / 0.730 | yes |
| E-06: Cr/Ti total including Sσ | about 4 to 7 | 3.7 to 7.0 | Sσ: Cr 21.8 × 10⁻⁶ × 7 × 10⁵ = 15.3; Ti 2.9 to 3.4; same-sign total 4.2 or 3.7, opposite-sign total 7.0 or 5.7 | yes (lower end 3.7) |
| E-03: AHE in-plane voltage | 0.49 mV, 2.6% of 19 mV | 0.489 mV; 2.6% | 180 nV × 19 Ω × 10 µm / 7 × 10⁻⁸ Ω m | yes |
| A-05: SNE/ONE | 0.023, factor 40 | 0.0226; 44 | 0.0165 / 0.730 | yes |
| D-07: spin Nernst Cr/Ti | −3.7 | −3.67 | 0.0605 / 0.0165 | yes |
| A-02: gradient ratio | 1.7 against 1.69 | 1.74 (read 0.33 / 0.19) against 1.69 | (13/10)² = 1.69 | yes within reading |
| B-03: pure I² law | 0.24, 0.68, 0.98, 1.15 µV | 0.245, 0.68, 0.98, 1.15 | 0.68 × (I/10)² | yes |
| Topic 4: Bose scale | about 300 times | 320 | 7.65 × 10⁸ / 0.19 = 4.0 × 10⁹; 10⁸ / 8 = 1.25 × 10⁷ per K/µm | yes |

Values read off plots, re-read in this phase from crops at 500 to 600 dpi with marker positions found by pixel analysis:

| Figure | Review's reading | Phase 7 reading | Agrees? |
|---|---|---|---|
| Fig. 4c, Ti/Ni at 10 mA | 0.69 ± 0.03 µV | 0.675 µV | yes |
| Fig. 4c, Ti/Ni line slope | 3.7 ± 0.2 µV per K/µm | 3.6 (10 mA point) to 4.0 (line at 0.33 K/µm) | yes (upper end slightly above) |
| Fig. 4c, Cr/Ni line slope | 1.05 ± 0.15 | 1.04 | yes |
| Fig. 4c, Cr/Ni at the 20 mA point | 0.19 ± 0.03 µV at 0.157 K/µm | 0.15 µV at 0.150 K/µm | no, a little high (corrected in group C to 0.15 ± 0.03 µV) |
| Fig. 4c, Cr/Ti slope ratio | 0.28 ± 0.04 | 0.26 to 0.28 | yes; 3.6 against 3.8 for the suppression, no change |
| Fig. 4b inset, Cr/Ni gradient at 10 mA | 0.05 ± 0.01 K/µm | 0.045 | yes (so the 1/13 at equal current is 1/13 to 1/15) |
| Fig. 5d, Ti/Ni | 0.69 (10 mA), 1.09 (12 mA) | 0.68, 1.09 (also 0.245 at 6 mA, 1.31 at 13 mA) | yes |
| Fig. 5d, Ti/Ni81Fe19 | 0.26 ± 0.03 (10 mA), 0.37 ± 0.03 (12 mA) | 0.24, 0.36 | yes (ratios 0.35 and 0.33 against 0.38 and 0.34, inside ± 0.05) |
| Fig. 6a marked levels | +0.18, −0.17 µV (0.35 ± 0.05) | +0.19, −0.175 (0.37) | yes |
| Fig. 6b marked levels | +0.18, −0.21 µV (0.39 ± 0.05) | +0.19, −0.22 (0.41) | yes |
| Fig. 3b | 0.25, 0.68, 1.10, 1.35 µV | Fig. 5d red points (same data): 0.245, 0.68, 1.09, 1.31 | yes except 13 mA (1.31 against 1.35, inside ± 0.05) |

The Fig. 6 levels are read at the ends of sloping tails (±60 mT), so the OHE step depends on where it is read, as E-02 says. The gap in E-05 moves by less than a factor 3 over the readable range.

## 3. Quotations

`build_claims.py` matched 31 of 38 claim texts exactly and 4 as words only (C-01, D-01, D-02, F-02: differences only in symbols such as Ni81 Fe19 against Ni81Fe19, which pdftotext splits). Three were not matched (A-02, A-03, E-03) and were checked by hand in the plain text: A-03 differs only by the line-break hyphen of "in-plane"; A-02 and E-03 contain the registry's "..." in place of the symbols I_DC² and ΔV^AHE (the figure-caption layout interleaves them) and the remaining words are verbatim at p. 3 and p. 7. The Major-finding claim texts (D-06, D-09, E-05, F-01 to F-04) matched exactly and are on the pages the registry gives (D-09 runs from p. 3 to p. 4). Source quotations: C-001, C-002, C-003, C-004, C-005 (Crossref abstract) and C-006 were each found in the source text; none was mislocated. The recorded quotation for C-003 is correct but did not support the statement about anomalous Nernst artefacts (section 1).

## 4. Consistency

All 38 claims have the same verdict, severity, confidence and tier in their scrutiny blocks, in the synthesis Appendix A and in `claims.json` (checked mechanically; `build_claims.py` reports no problem). Headline claims F-01 to F-04 are Partially Supported with Major, as the rubric rule requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | The paper claims only that the NiFe suppression is opposite to the spin-Nernst expectation of Eq. (1) and "consistent with the detector-material dependence expected for an orbital response" (p. 5), and it states that its conclusion rests on trends (p. 6) and that extrinsic contributions "cannot be fully assessed" (p. 7). | Yes: the review's strongest reading grants the spin-versus-orbital contrast and says the dependence does not single out orbital origin; the precedent (C-002) is compared. | none; Major kept: "key experimental evidence" and the use of it to conclude a dominant orbital origin (p. 5, p. 7) must be weakened to "consistent with", and one alloy and no Ni-only control are shown | — |
| D-09 | At the plateaus the two wires are saturated, so they are parallel, which is the configuration the picture needs; the single step in Fig. 3a shows they switch together; Cr/Ni (Fig. 4c) shows the signal is not a generic Ni response. | In part. The review wrote that the relative magnetization "is not controlled in the data shown"; that was imprecise, because ΔV is read between saturated plateaus (Methods p. 8). | corrected the reasoning (only the parallel state is measured; no antiparallel state, no one-junction heating, no sign comparison); severity kept Major | The reply does not reach the main point: a differential voltage with parallel magnetizations is what an effect odd in the in-plane gradient gives, and also what any M_y-odd effect gives when the two junctions differ (heating, contact, out-of-plane gradient), and the paper tests no case that separates them (p. 8: single-junction measurement not usable). |
| E-05 | ξ need not be the same for the Hall and Nernst geometries ("quantifying ξ is challenging", p. 6); σ_OHE of a 10 nm film is reduced by crystal-field relaxation (C-004 gives 200 and 36 against 3800); the 19 Ω, E and the 20% mismatch with 0.4 nV show the inputs are uncertain. | Yes in substance (alternatives (i) and (ii); sensitivity table). Added: the Choi values, the E sensitivity and the fact that thermal equals thermoelectric at σ_OHE = 960. | none to the verdict; the Choi nuance and the E sensitivity were added | The reply fails on size: with σ_OHE at 200 and α^T unchanged the gap is 290, at 36 it is 52, a ten times smaller E leaves 550, and if α^T scales with σ_OHE it is unchanged at 5.5 × 10³. If ξ differs between the two signals the paper's own 0.4 nV and its inference that "the thermal contribution dominates" (p. 7) lose their basis too. The claim is judged within the paper's stated assumption (p. 6), on the paper's p. 6 to 7 numbers and two sources that were opened, so Contradicted keeps a basis anyone can check; confidence stays Medium because σ_OHE(Ti) is not the paper's own. |
| F-01 | A first observation of a predicted effect needs the signal, its symmetry and the exclusion of the usual artefacts, which Figs. 3 to 6 give; the paper's conclusion says "consistent with" (p. 7), and the size cannot be compared without ξ. | Yes (Strongest reading, Topic 4, Topic 7). | none; Major kept (a narrower form, an M-odd thermal voltage with the symmetry of the ONE signal, stands, so not Critical) | — |
| F-02 | "Rather than the anomalous Nernst or spin Nernst effect" names two alternatives, and the review itself concedes both are disfavoured by Fig. 5b and Fig. 5d / Fig. 4c; the paper states the extrinsic limit (p. 7). | Yes (Strongest reading of F-02). | none; Major kept: "strong evidence that the signal originates from the orbital Nernst effect" depends on D-06, on the in-plane ANE number in an unsupplied supplement (C-04) and on equal detection efficiency in the Cr stack; the abstract states none of these limits | — |
| F-03 | The conclusion section calls the signals "consistent with" ONE, so "establish" is wording. | Yes. | none; Major kept: the abstract is a headline and "establish" is not a caveat | — |
| F-04 | Same as F-02; the conclusions list the evidence. | Yes. | none; Major kept | — |

Nothing the paper shows was found that is missed in a way that changes a verdict. Items looked for and not found as errors in the review: whether the calibration used the right convention for ΔV_OHE (2 × 320 nV, as the paper's own factor 2, p. 7), whether the thermal step could instead be compared with the Nernst conductivity at a different ⟨dT/dx⟩ (it is the same 0.19 K/µm in the paper's TE term), and whether Fig. 4c's Cr/Ni points belong to equal currents (they do not; this is why the review gives both ratios).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Liu and Zhu [C-003] described as showing an anomalous-Nernst signal from a vertical gradient in Ni | stated as the source states it (self-induced ST-FMR signal in Ni single layers; anomalous Nernst named as an artefact and excluded in its devices) | `01_checklist_and_references.md`, `02_claims_registry.md`, `03_scrutiny/group_C.md`, `group_D.md`, `group_F.md`, `05_methods.md`, `06_synthesis.md`, `04_references/ref_49.md`, `citations.json` | C-02, C-05, D-06, F-01 (wording only) | no |
| 2 | D-09 and I-2 said the relative magnetization of the two wires "is not controlled in the data shown"; the step is read between saturated plateaus, where the wires are parallel | reworded: only the parallel state is measured, no antiparallel state; "would settle it" now asks for antiparallel as well as parallel | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-09, F-01 | no |
| 3 | σ_OHE(Ti) = 3800 of Choi et al. presented without saying it is calculated, with no mention of the 200 and 36 values | stated, with the gap for each; E sensitivity; the σ_OHE at which thermal equals thermoelectric (960) | `03_scrutiny/group_E.md`, `05_methods.md`, `04_references/ref_35.md`, `06_synthesis.md` | E-05, F-04 | no |
| 4 | Cr/Ni point read as 0.19 ± 0.03 µV at 0.157 K/µm | 0.15 ± 0.03 µV at 0.150 K/µm; the slope ratio 0.28 ± 0.04 stands (0.26 on re-reading) | `03_scrutiny/group_C.md` | C-01 | no |
| 5 | I-1 said the paper "never compares" the observed size with the thermal prediction, without saying that the supplement with its own σ_OHE was not supplied | "in the main text", with the supplement noted | `06_synthesis.md` | E-05 | no |
| 6 | C-005 (Bose et al.) listed with access "abstract" although the arXiv v1 full text was read; C-009 (JCGM 100) was cited in `05_methods.md` and had no entry | access and note corrected; C-009 added as unverified; Appendix B and C updated | `citations.json`, `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the old wording on Liu and Zhu, "anomalous Nernst artefacts from vertical gradients" and "can give an anomalous Nernst artefact", no longer appears).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Alasli et al.; S(Ti) = 7.6 µV/K in E-04, which does not affect the verdict), C-008 (Lee and Lee; D-05, Cannot Evaluate, and the NiFe argument in D-06), C-009 (JCGM 100; the standard-practice statements in `05_methods.md`, no finding). The arXiv versions, not the published ones, were read for C-001, C-002, C-003, C-004 and C-005. The paper's own references 50 to 53, 55, 59, 60 and 62 are cited only by the paper and were not relied on by the review.
