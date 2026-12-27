# Verification log

Done in a fresh context: yes. Phase 7 ran in a separate fresh-context agent, which had the method files, the paper and the review's output files but not the reasoning that produced phases 0–6.
Web access: yes (api.crossref.org, export.arxiv.org; journals.aps.org and pubs.acs.org not probed, as they refuse automated access from this environment).

## 1. Sources

No source was found to be in error. Seven sources were added to the table in this phase (C-009 to C-015): outside works the review mentions in phases 1–6 that had no entry. Lüdecke et al. is named in Phase 1 and D-05; refs. [39], [49]–[52] are characterised in E-04, E-10, E-13 and F-02; and ref. [2]'s record is the basis of a citation-form point. All records were looked up with `verify_citations.py` (14 matches, 1 without identifier). Where the script reported "title not found", the mismatch comes from MathML markup in the Crossref title, and the titles were compared by hand and agree.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Yao et al., PRB 110, 165136 (2024) | metadata | could not open | — | stays unverified; no arXiv copy found on a second search; A-07, A-08 attribution marked unverified |
| C-005 | Dai et al., PRL 69, 1769 (1992) | metadata | could not open | — | stays unverified; the 41 meV gap used in E-02 is now cited as the paper's own statement (p. 2) |
| C-006 | Fleming et al., PRB 42, 4954 (1990) | metadata | could not open | — | stays unverified; only its title is used (F-02, I-3) |
| C-007 | Liu et al., JPCL 14, 10736 (2023) | metadata | could not open | — | stays unverified; DOI added (10.1021/acs.jpclett.3c02922); E-08 stays Cannot Evaluate |
| C-008 | Loudon, Adv. Phys. 13, 423 (1964) | metadata | could not open | — | stays unverified; record added; I-1 rests on the paper's own tensors (SI p. 5), not on it |
| C-009 | Lüdecke et al., J. Solid State Chem. 153, 152 (2000) | metadata | could not open | — | added; the attribution of the 200 K 2q fluctuations to it is confirmed from C-001's text |
| C-010 | Rawat et al., PRB 110, 075155 (2024) [39] | metadata | could not open | — | added; no open copy; E-04 confidence lowered (see 6) |
| C-011 | Tediosi et al., PRB 80, 035107 (2009) [49] | metadata | could not open | — | added; characterised from title only |
| C-012 | Song et al., PRB 113, 035430 (2026) [50] | metadata | could not open | — | added; characterised from title only |
| C-013 | Zhang et al., Biophys. Rep. 2, 100043 (2022) [51] | metadata | could not open | — | added; characterised from title only |
| C-014 | Inglesfield, Physica B+C 99, 238 (1980) [52] | none | could not open | — | added; no identifier found |
| C-015 | Pandey & Soni, Phys. Rev. Research 2, 033118 (2020) [2] | metadata | could not open | — | added; the record confirms the review's statement (2020, vol. 2) |

Valid: C-001, C-002, C-003 (3 sources). For each the full text (arXiv version, in the work folder `src/`) was opened again and the review's quotations were found verbatim:
- C-001 (arXiv:2210.00447): "identify a total absence of any plausible nesting of states at the primary CDW wavevector q"; "we are led to speculate that the energy gain that drives the CDW might originate primarily from the 2q modulation"; "the observation in Ref. [16] that the fluctuations associated with the 2q order persist up to 200 K" (Ref. [16] = Lüdecke et al.).
- C-002 (arXiv:2109.00504): "Since the bandgap is larger than the energies of the phonons, the electronic transitions at h̄ω0 do not occur …"; anharmonic form g = 1 + 2/(e^(ħω0/2kBT) − 1); coefficients in cm⁻¹, C = 1.07–5.1 cm⁻¹ (its Table S1). All as the review states.
- C-003 (arXiv:0708.1744v2): "driven by the concerted action of electronic and ionic subsystems, i.e., q-dependent electron-phonon coupling plays an indispensable part." Verbatim.

## 2. Numbers

All recomputed independently from Tables S2 and S3 and the paper's text (script in the scratchpad, not the reviewer's `fitcheck.py`), with hc/kB = 1.4388 cm K and kB = 0.08617 meV/K.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-5 (Major) | λ_HO/λ_VO (N3) = 4.21 ± 0.60 | 4.21 ± 0.60 | 10.44/2.48; σ = r·√((0.515/10.44)² + (0.33/2.48)²) | yes |
| E-05, I-5 (Major) | λ ratio (N6) = 2.85 ± 0.69 | 2.85 ± 0.69 | 5.25/1.84; quadrature as above | yes |
| E-09, I-5 (Major) | δ_VO/δ_HO (N3) = 2.96 ± 1.42 | 2.96 ± 1.42 | 0.29/0.098 | yes |
| E-09, E-10 (Major/Critical) | δ ratio N6 = 0.64 ± 0.10; N14, N16, N19 = 1.32, 1.21, 1.31 | 0.644 ± 0.097; 1.318, 1.208, 1.308 | 0.54/0.839; 1.83/1.388; 1.74/1.440; 6.72/5.137 | yes |
| E-06, I-1 (Critical) | ω0 differ by > 3σ (58.48 ± 0.54 vs 60.86 ± 0.27) | 2.38 cm⁻¹ = 3.9σ | 2.38/√(0.541² + 0.274²) | yes |
| E-06, I-1 (Critical) | N3 at 3.5 K: 48.0 (HO), 57.9 (VO) | fitted curves from the tables: 47.9 (HO), 58.1 (VO) | ω0 − δ(1 + 2n) − λ tanh(x/2), x = 1.4388ω0/2T; figure crops of Fig. 7a and Fig. S4d re-read: 48.0 and ≈ 57.9 | yes |
| E-06, I-1 (Critical) | Fano shift ≈ Γ/|q| ≈ 0.4 cm⁻¹ | 0.37 cm⁻¹ | 3.3/8.9 (readings from Fig. 7c, Fig. S5a, taken as given) | yes |
| E-02, I-4 (Major) | N6 HO at 300 K: 80.5 (printed form) vs 75.9 (Klemens), 76.4 measured | 80.48 vs 75.92 | 84.735 − 0.839·n − 5.25·tanh(0.1016), n = 1/(e^0.2032 − 1) = 4.44 | yes |
| E-02 (Major) | e-ph term −2.2 cm⁻¹ at 100 K, −0.7 at 300 K; scale ħω0/4kB ≈ 21 K | −2.16, −0.73; 21.0 K | 10.44·tanh(1.4388·58.48/4T) | yes |
| E-02 (Major) | ħω(N3) ≈ 7 meV vs gap 41 meV | 56 cm⁻¹ = 6.94 meV; 41 meV = 331 cm⁻¹ | × 0.12398 meV/cm⁻¹ | yes |
| E-04 (Major) | HO softening ≈ 0.18 ω0; VO ≈ 0.04 | 0.179; 0.041 | 10.44/58.48; 2.48/60.86 | yes |
| Random: A-01 | V ≈ 849.4 Å³ vs 852.29 quoted | 849.4 Å³ | 13.86 × 3.48 × 18.63 × sin 109.04° | yes |
| Random: A-06 | 2Δ/kBT = 15.6; Δ/kBθD = 2.27 | 15.6; 2.27 | 82/(0.08617 × 61); 41/(0.08617 × 210) | yes |
| Random: E-01 | N3 HO fitted curve peaks at ≈ 216 K | 216.5 K | maximum of the Klemens + tanh curve on 1–500 K | yes |
| Random: E-03 | N3 HO 56.35 (300 K); N3 VO 56.7 (300 K) | 56.35; 56.70 | as above | yes |
| Random: C-01 | 20 atoms in the primitive cell; Γ_optical has 18Bu | 20; 20Ag + 9Au + 10Bg + 18Bu | 10 sites of type 4i × 2 in the primitive cell; each gives 2Ag + Au + Bg + 2Bu; subtract Au + 2Bu acoustic | yes |

Figure images re-read: Fig. 7a,b and Fig. S4d (the values behind I-1), and Fig. S3a (N3 is the strongest HO line at 3.5 K). All agree with the review.

## 3. Quotations

All 51 claim texts were matched mechanically against `paper_raw.txt` by `build_claims.py`: 43 exact, 8 not found (A-05, A-07, B-05, B-06, D-07, E-07, F-05, F-06). Of these, only B-06 belongs to a Major finding; it was checked by hand against p. 6 and is verbatim, with the ellipsis standing for the vector symbol q⃗_CDW, which the extraction splits. The other seven were not checked by hand and are listed here as unmatched; their failures are consistent with math glyphs (q⃗, 2Δ/kBT, 𝒒 symbols) and line breaks.

Paper quotations in the synthesis issue sections were searched in `paper.txt` and found at the stated locations: "nearly five-fold" (p. 10), "governed … by direction-dependent anharmonic lattice interactions" (Conclusion), "establishes lattice-driven electronic instability as primary mechanism" (Abstract), "provide evidence of e-ph coupling to drive the CDW" (p. 9), "identify … dominant channels mediating the anisotropic e–ph interaction" (Abstract), "often" (p. 3), the "1 × 2 × 1 supercell" (SI p. 2), and the printed anharmonic form [exp(ħω0/2kBT) − 1]⁻¹ (p. 9). None was found to be mislocated or not verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks with `build_claims.py --write` (0 problems). Appendix A of the synthesis was compared with `claims.json` by script: all 51 rows agree in tier, verdict, severity and confidence after the changes in section 6. Every Critical or Major claim (B-06, B-08, E-02, E-04, E-05, E-06, E-09, E-10, F-01, F-02, F-03, F-04, F-07) appears in exactly one "#### I-n:" heading in section 3. Counts: 17 Supported, 17 Partially Supported, 13 Unsupported, 3 Contradicted, 1 Cannot Evaluate; 5 Critical, 8 Major, 20 Minor, 1 Cosmetic.

Note: the E-02 block is about 520 words, over the rubric's 350-word limit for a non-headline block; it was already over the limit before this phase.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | In anisotropic crystals, polarized Raman intensities encode anisotropic e-ph matrix elements (the approach of their ref. [28]), so HO/VO differences measure directional coupling. | in part (I-1, intensity vs self-energy); added a bullet in I-1 | answered with evidence | — (λ comes from ω(T), the self-energy, which one phonon has once; and the "same" N3 sits at 48.0 vs 57.9 cm⁻¹ at 3.5 K, Fig. 7a vs Fig. S4d; ω0 differ by 3.9σ, Tables S2/S3) |
| E-10 (Critical) | δ_VO/δ_HO for N3 is ~3, and the c-axis is the distorted interchain direction, as in PdX2 [50]. | yes, E-10 and I-1 (mixed ratios, 0.64–2.96) | none | — |
| F-01 (Critical) | No nesting at q [20, 27], a strong-coupling gap ratio and a DFT lattice instability together point to a lattice-driven CDW, in line with Johannes & Mazin. | yes, F-01 and I-2 (no χ0(q), λ(q); 2q-nesting alternative in C-001) | none | — |
| F-02 (Critical) | Stated as "suggests … contribute to stabilizing", a hypothesis. | yes, F-02 (strongest reading: a hypothesis), but the abstract also says it "indicat[es]" | none; headline rule keeps an Unsupported headline at Critical | — |
| F-03 (Critical) | The Conclusion summarises E-06 and E-10. | yes, rests on them | none | — |
| E-02 (Major) | The tanh form is a standard phenomenological term in Raman studies of CDW metals; Ta2NiSe7 stays metallic with only a partial CDW gap, so excitations at ħω0 remain possible and the source's exclusion does not apply. | no (the partial gap was not considered) | answered in part; verdict and severity kept, confidence lowered | p. 9 ("the opening of a partial CDW gap"); B-01 (metallic bands). The exclusion applies only in part, but the term still has no TICDW or gap and λ is in cm⁻¹, so the "quantify e-ph coupling" reading still needs a CDW-appropriate model |
| E-04 (Major) | [39], cited for the same fit form, reports λ from the same model in cm⁻¹, so the comparison is like with like. | no | confidence lowered; summary and I-4 reworded | [39] could not be opened; even in like units the comparison is between mode-specific shift amplitudes, the paper quotes no values from [39] or [49], and "exceptionally strong" (Abstract) still rests on it |
| E-05 (Major) | Within uncertainty, the N3 ratio reaches 5 (upper extreme 10.96/2.15 = 5.1). | yes, I-5 (4.21 ± 0.60, N6 2.85) | none; a headline claim that stands only in narrower form is Major | — |
| E-09 (Major) | "Threefold" refers to N3, the mode analysed in the text. | yes, I-5 (N6 reversed, same model) | none | — |
| B-06 (Major) | "Close to" is literally true (0.5 vs 0.483), and the paper only "suggests" a connection. | yes, B-06 strongest reading | none; the headline rule makes a narrowed headline Major | — |
| B-08 (Major) | Projected PDOS on the unstable branches plus orbital character at EF is the usual way to identify channels. | yes, B-08 strongest reading | none | — |
| F-04 (Major) | Raman sees both the electronic continuum (Fano) and the lattice anomalies directly. | yes, F-04 (lattice–CDW coupling established; causal "shaping" not) | none | — |
| F-07 (Major) | Together with the gap ratio and the absence of nesting, the anomalies are evidence for e-ph driving. | yes, F-07 and I-2 (consequence vs cause; q-dependent quantities needed, C-003) | none | — |

Re-rating on the rubric's tests alone left every severity unchanged. The five Critical claims and six of the Major ones are headline claims, so the rubric's headline rule fixes their severity once the verdict is set. The two non-headline Major findings (E-02, F-07) each require a substantial conclusion of the paper (the quantification of e-ph coupling; "e-ph coupling drives the CDW") to be narrowed, which is the Major test.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 said the source's exclusion switches the e-ph term off in "the gapped CDW state", ignoring that the paper describes a partial gap and a metallic state (p. 9; B-01) | Qualified: the exclusion applies only in part; the finding now rests on the term having no TICDW or gap and λ being in cm⁻¹. Confidence High → Medium, because experts might weigh the use of this phenomenological form differently. The 41 meV gap is now cited as the paper's own statement (p. 2), not from the unverified [23] | 03_scrutiny/group_E.md; 06_synthesis.md (Summary bullet, I-4, section 6, Appendix A); 05_methods.md; 04_references/ref_48.md; claims.json | E-02 | no (Unsupported, Major kept; confidence High → Medium) |
| 2 | E-04 asserted that the comparison "mixes units" with dimensionless constants, but [39], cited by the paper for the same fit form, was not opened and may report λ in cm⁻¹ | Reworded: no values from [39] or [49] are given, and a shift amplitude does not measure dimensionless coupling; [39] and [49] marked unverified. Confidence High → Medium | 03_scrutiny/group_E.md; 06_synthesis.md (I-4, Appendix A, Appendix C); claims.json | E-04 | no (Unsupported, Major kept; confidence High → Medium) |
| 3 | I-1 did not state the authors' strongest reply (intensity-based anisotropic e-ph, as in ref. [28]) | Added one bullet answering it | 06_synthesis.md | E-06, E-10, F-03 | no |
| 4 | Seven outside works mentioned in phases 1–6 had no entry in the citations table; C-007 lacked an identifier; C-008 had access none although its record can be found | Added C-009 to C-015; added DOIs and records | citations.json; 06_synthesis.md (Appendix B, header sentence, Appendix C) | D-05, E-04, E-10, E-13, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error). Every statement resting on C-004 to C-015 is marked unverified, or rests on the paper's own text.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 Yao et al. [27]: the paper's attribution in A-07 and A-08 (both rest also on C-001 or on the paper's own data).
- C-005 Dai et al. [23]: whether 41 meV is Δ or 2Δ (A-06, A-07); the value itself is used as the paper states it.
- C-006 Fleming et al. [19]: q_CDW and the 200 K statement as attributed by the paper (A-05, B-06, D-05); q_CDW is confirmed independently by C-001.
- C-007 Liu et al. [13]: E-08 (Cannot Evaluate).
- C-008 Loudon: textbook background for selection rules (checklist, methods); not a basis of any verdict.
- C-009 Lüdecke et al.: the D-05 attribution, confirmed through C-001.
- C-010 [39], C-011 [49]: the comparison in E-04 (Medium confidence).
- C-012 [50], C-013 [51], C-014 [52]: characterisations from titles in E-10, E-13, F-02; none of these verdicts rests on them.
- C-015 [2]: citation-form point only; the record confirms it.
No Critical finding and no Contradicted verdict rests on an unverified source.
