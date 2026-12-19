# Verification log

Done in a fresh context: yes
Web access: yes

Scope: `verify_citations.py` on `citations.json` (25 entries after step 1 below; all 25 records match), `build_claims.py --write` (31 claims; 30 claim texts exact in the paper text, 1 as words only (E-03, checked by hand); 0 problems). Sources C-001 to C-009 were fetched afresh from the arXiv URLs in `citations.json` and each recorded quotation was searched for in the fetched text; the passages behind I-1 and I-2 were read in context. Figure values were re-read from a 400 dpi render of pages 4 and 5 of the PDF (`/root/opr-work/S0024/verify/`), by locating the plotted markers by colour and calibrating the axes on the tick marks.

## 1. Sources

Collected: C-001 to C-010 were in the table. Phases 1 to 6 also cite, by reference number or author, papers that had no entry: refs. 19, 20, 21, 22, 28, 40, 46, 47, 48, 49, 50, 51, 54, 55, 57. They are now C-011 to C-025, status unverified, access metadata (record matched, source not opened); the review already marked them unopened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Eaton et al., Nat. Commun. 15, 223 (2024) | full text (arXiv) | error for one statement; the two-sheet Fermi-surface use is valid | unsupported | I-1(iv), D-07 and ref_41 attributed "a model with itinerant f electrons" to the source. The source as opened does not say it; the phrase is the paper's description of its Ref. 41 (p. 15, "fully itinerant f -electrons"). Patched in place; status corrected. |
| C-007 | Butch et al., npj Quantum Mater. 7, 39 (2022) | full text (arXiv) | valid, with a limit | none | The quotation "Superconductivity is limited by a magnetic phase transition at 35 T" is verbatim in the Introduction. The sentence does not name the field direction; I-2 and F-02 already said so, and now also state that the tie to H ∥ b rests on the paper's p. 12. The Major finding I-2 does not depend on this source: its basis is the paper's p. 12 and Sec. 6.5.2. |
| C-010 | Scalapino, Rev. Mod. Phys. 84, 1383 (2012) | metadata | could not open | none | Stays unverified; it is the benchmark for ad hoc items P-27 to P-30 only and no finding or verdict rests on it. |
| C-011 to C-025 | refs. 19, 20, 21, 22, 28, 40, 46, 47, 48, 49, 50, 51, 54, 55, 57 of the paper | metadata | could not open | none | Added as unverified; statements resting on them (A-04 motivation, E-01 criterion basis, E-02 susceptibility values, F-02 Eq. 36–38 inputs, F-04 description of other models) stay marked unverified. |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009 (7 sources), plus C-007 and the corrected C-006 as stated above. For C-003, C-004 and C-005, the passages the Major findings use were re-read: Scott et al. give "Da ρ ≈ 2.2 using the constraint from Sec. IV and the fitted values of Db,c", with D_bρ = −0.85 and D_cρ = 0.19 (Secs. IV–V), which supports the review's D_a/D_c = 11.6 and the paper's ratios {0.088, −0.034, 0.0076} (same ratios, the paper says so on p. 9); Liu et al. "we assume constant backgrounds of B1, B2, B3 for neutron polarizations in the x, y, and z directions", which supports B-01 and A-03; Tei et al. "Ising-like antiferromagnetic fluctuations stabilize spin-triplet pairings in the B1u state". C-009 was read at abstract level only, as recorded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, Fig. 3d–f at l = 0 (400 dpi) | σy = 5.20, 5.25, 5.58; σz = 5.18, 5.00, 5.75 | σy = 5.21, 5.25, 5.57; σz = 5.18, 5.00, 5.75 | marker centres, axis calibrated on ticks at 2 and 7 (81 px per unit) | yes (±0.02) |
| B-03, Fig. 3d–f at l = 3: σx − σy | +0.03, −0.03, −0.03 | +0.05, −0.04, −0.05 | 2.19−2.14; 2.35−2.39; 2.19−2.24 | yes within the ±0.03–0.05 reading uncertainty |
| B-02, Fig. 3g–i at l = 0 | M_y, M_z = 0.90/0.88 ± 0.22, 1.35/1.52 ± 0.38/0.37, 1.18/1.07 ± 0.25 | 1.6 meV: 1.34 / 1.52, bars +0.37 on M_z and −0.36 on M_y; 1.0 and 2.8 meV: values 0.83–0.90 and 1.06–1.2, partly hidden behind the other marker, bars ±0.22–0.25 | colour-segmented markers | yes (±0.05, overlap limits the reading) |
| B-02, B-03, Fig. 3g–i at l = 3 | M_y(3) = 0.05 ± 0.13, 0.00 ± 0.12, −0.02 ± 0.12 | 0.05 ± 0.14, 0.00 ± 0.14, −0.02 ± 0.15 | bar half-lengths | yes |
| B-02, Fig. 3c (M_a, M_c) | M_a ≈ 1–1.5, M_c ≈ M_a | M_a = 0.89, 1.52, 1.05; M_c = 0.88, 1.33, 1.18; M_c/M_a = 0.99, 0.88, 1.10 | 400 dpi, ticks 0.5 apart = 94.5 px | yes |
| B-03, Fig. 3c (M_b) | M_b ≈ −0.05, −0.25, −0.25, bars ≈ ±0.3 | M_b = −0.07, −0.27, −0.28; bars ±0.28, ±0.44, ±0.33 | same | values yes; bar at 1.6 meV was understated, corrected |
| B-02, M_c/M_a per energy | 1.02 ± 0.36, 0.89 ± 0.33, 1.10 ± 0.35 | 1.023 ± 0.358, 0.888 ± 0.331, 1.103 ± 0.348 | r = M_c/M_a, σ_r = r·√((σc/Mc)² + (σa/Ma)²) with 0.90/0.88, 1.35/1.52, 1.18/1.07 | yes |
| B-02, combined ratio | 1.00 ± 0.20 | 1.000 ± 0.199 | inverse-variance mean of the three, w = 1/σ_r² | yes |
| B-02, C-06, exclusion of M_c = 0 | about 5σ | 5.02σ (2.86, 2.69, 3.17 per energy) | 1.000/0.199 | yes |
| B-03, θ at l = 3 | 23.7° | 23.67° | Q_b = 2π·0.577/6.12 = 0.5924 Å⁻¹; Q_c = 2π·3/13.95 = 1.3512 Å⁻¹; θ = arctan(Q_b/Q_c) | yes |
| B-03, projection weights | 0.84 and 0.16 | cos²θ = 0.839, sin²θ = 0.161 | cos²(23.67°), sin²(23.67°) | yes |
| B-03, M_b/M_c per energy | −0.05 ± 0.37, −0.19 ± 0.22, −0.23 ± 0.24 | −0.065 ± 0.333, −0.192 ± 0.156, −0.229 ± 0.221 | x = (M_y(3)/F²(3)/M_c − 0.161)/0.839, with F²(3) = 0.52, 0.68, 0.55 and the errors of M_y(3) (0.13, 0.12, 0.12) and M_c (0.22, 0.38, 0.25) propagated | centre yes; errors were too large, corrected |
| B-03, combined M_b/M_c | −0.19 ± 0.15 | −0.187 ± 0.119 | inverse-variance mean | centre yes; error corrected to ±0.12. Independent route from Fig. 3c: −0.08 ± 0.32, −0.20 ± 0.33, −0.24 ± 0.28, combined −0.18 ± 0.18 |
| B-03, 2σ upper limits | 0.7 (1.0 meV), 0.25 (1.6, 2.8 meV) | 0.60, 0.12, 0.21 | x + 2σ per energy | review's values were conservative upper bounds; corrected to the recomputed ones |
| C-04, ac factor 1 − Q_z²/2Q² at (0, 0.577, l) | 1.00, 0.82, 0.65, 0.58 | 1.000, 0.817, 0.651, 0.581 | Q_b = 0.5924, Q_z = 2πl/13.95 | yes |
| C-04, same factor for Knafo's (0, 1.43, 3) | 0.73 | 0.771 | Q_b = 2π·1.43/6.12 = 1.468; 1 − 1.351²/(2(1.468² + 1.351²)) | no, corrected to 0.77 (the conclusion that the difference is smaller there stands: 0.77 against 0.58) |
| C-05, zero of the dimer form factor | 1.88 | 1.875 | c/(2d1) = 13.95/(2 × 3.72) | yes |
| E-01, D_a/D_c | 11.6 | 11.58 | 0.088/0.0076; also 2.2/0.19 = 11.58 and 2.92 × 0.19 + 1.92 × 0.85 = 2.19 ≈ 2.2 | yes |
| E-01, curvature ratio | about 15, δ_c four times smaller | 14.8 and 3.85 | (0.077/0.02)² and 0.077/0.02 | yes |
| E-02, ratio | 34 and 34.4 | 34.0 and 34.4 | 42.5/1.25; 5.5/0.16 | yes |
| E-03, 2 μB | 5.50 and 0.16 meV | 5.496 and 0.1616 meV | E = λ·N_A·(2μ_B)², λ = 42.5 and 1.25 mol/emu, μ_B = 9.274×10⁻²¹ erg/G, 1 meV = 1.602×10⁻¹⁵ erg | yes |
| E-03, 1 μB | 1.37 and 0.04 meV | 1.374 and 0.0404 meV | same with μ = μ_B (a factor 4) | yes |
| D-02, offset of the exchange peak | 0.10 r.l.u., 17 % | 0.097, 16.8 % | (0.577 − 0.48)/0.577 | yes |
| D-04, D-06, Fig. 2e at h ≥ 0.25 | 20–40 % below the data; at h ≈ 0.05: 0.09 against 0.11 | at h ≈ 0: theory 0.088, data 0.105 (16 %); at h = 0.25–0.3: theory 0.029–0.034, data 0.051–0.064 (≈ 40–47 %) | 400 dpi, y ticks 0.025 apart = 83.25 px, x ticks 0.1 = 126 px | partly; corrected to ≈ 40–45 % at h ≥ 0.25 and 16 % at the peak |
| F-01, δ = 0.0 ± 0.1 | 0.0 ± 0.1 | 0.00 ± 0.10 | δ = (1−r)/(1+r), σ_δ = 2σ_r/(1+r)² with r = 1.00 ± 0.20 | yes |
| F-03, ratio of pairing strengths | ≈ 500 | 550 | 11/0.02 | yes (order of magnitude; text says "at least a 100 times") |

## 3. Quotations

All 31 claim texts in the registry were matched by `build_claims.py` against `paper.txt`: 30 exact, E-03 as words only. E-03 was checked by hand against `paper_raw.txt` (line 656): the words are verbatim, the registry elides the equation after "t =" with "…", and the numbers (42.5, 5.5, 1.25, 0.16, 2μB) are the paper's.

Every double-quoted string in phases 1 to 6 of 12 or more characters was searched, normalised for case, spaces and symbols, in the paper text and the nine source texts. The ones that did not match were ellipsis quotations, extraction-symbol cases (µ ∥ a is "µ k a" in the extracted text) or the reviewer's own phrases, except three that were not verbatim and are corrected: I-1 quoted "fitted independently for each wave vector" (the caption says "The fits are performed independently for each wave vector"); the F-03 block quoted "at least 100" (the paper: "at least a 100 times stronger"); the F-04 block quoted "microscopic picture of superconductivity" (the paper: "the current microscopic picture of UTe2 ’s superconductivity"). The quotations inside I-1 and I-2 were each located: "neglecting the direct Zeeman energy" and "protected from its effects until the fluctuations are altered" (p. 12), "the only way for superconductivity to survive above h*_b is to transition to another state" and "all condensation energy is lost when we reach the Pauli limiting field" (p. 19), "tempting to extrapolate" (Sec. 6.5.3), "motivated by the INS results" (p. 9). B-06's claim text ("As l goes from 0 to 3, My changes with the magnetic form factor, but Mz gradually diminishes to 0", p. 6) was located on page 6.

Mislocation found: none. Quotations not matched mechanically and not hand-checked: none that belongs to a Major finding.

## 4. Consistency

The scrutiny blocks, Appendix A of the synthesis and `claims.json` agree on verdict, severity and confidence for all 31 claims (claims.json is generated from the blocks; Appendix A was compared row by row). Counts line (15 Supported, 13 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate) is right. `claims.json` severities: 15 none, 13 Minor, 2 Major, 1 Cosmetic. One inconsistency found and repaired: Appendix B listed C-006 as confirmed while its status is now corrected; the C-011 to C-025 rows were added. A claim with a verdict of Contradicted (B-06) or a severity of Critical needs a checkable basis: B-06's basis is the paper's Fig. 3g–i and p. 5, which was re-read.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 / D-04 (model "captures" the data), Partially Supported, Major | The Fig. 2 caption and the text tell the reader that Eq. 8 is fitted at each wave vector; the claim is that the framework reproduces the line shape, the weak c-axis coupling, the strong FM dimer and the exchange maxima near Y and T, all of which the calculation gives unfitted; D_a = D_c is declared an input "motivated by the INS results". | yes: the block and I-1 separate what is unfitted from what is fitted, and give what stands. | none; severity kept: the facts are stated by the paper, but the abstract (p. 1), p. 10 ("again showing excellent agreement") and the Conclusion go on to call the fits agreement, so the exception in the rubric's rules does not lower it. The Fig. 2e deficit was re-measured (16 % at the peak, 40–47 % at h ≥ 0.25) and I-1 corrected. | Fig. 2 caption (p. 4) and p. 9 are the passages that state the limitation; they do not lower it because the conclusions use the agreement. |
| I-2 / F-02 (d ∥ b "strongly favoured"), Partially Supported, Major | The paper itself estimates the Pauli limit for d ∥ b (Eq. 38, 14.6 T), says the state above it is different, and proposes it (Sec. 6.5.3); the abstract says the singlet is not excluded, so the d ∥ b statement is made inside the model and for the low-field state. | partly: the draft said the paper reconciles the tension "by two conjectures", one of which (p. 12, "neglecting the direct Zeeman energy") is made in the paper for a singlet state, not for d ∥ b. Corrected; I-2 now says so and names Sec. 6.5.3 as the paper's own answer. | verdict kept; severity re-rated and kept Major. Considered Minor under the rule that a limitation the paper states is at most Minor. The limit and the conjecture sit only in Secs. 6.5.2–6.5.3 (Methods, pp. 19–20); the main text on p. 12 discusses Pauli-exceeding Hc2 along b only for the singlet, and the abstract and the Conclusion (p. 13) state d ∥ b without it, so the conclusions go on to omit it. A narrowing of a headline claim (to the model, the low-field state) is what Major means. `build_claims.py` also rejects Partially Supported with Minor for a headline claim. | Sec. 6.5.2 (p. 19) and Sec. 6.5.3 (p. 20) state the limit and the conjecture; p. 12 and p. 13 do not carry them, which is why the severity stays. |
| B-06 (text swaps M_y and M_z), Contradicted, Cosmetic | The sentence is a slip, or "Mz" means the z-channel σz^SF (which measures M_y), whose decrease to 0 the paper does state on p. 5. | yes: the block says the wording is wrong and affects no conclusion. | none. The claim names M_z, which Fig. 3g–i defines as the cyan markers (e_z ∥ e_a). Re-read at 400 dpi: M_z(l = 3) = 0.49–0.59 at 1.0 meV and 0.57 and 0.47–0.58 at the other two energies, following F²(3) = 0.52–0.68; M_y(3) = 0.05, 0.00, −0.02. The same sentence ends "agrees with our expectation of Ma ≈ Mc ≫ Mb", which needs M_z = M_a not to vanish. Verdict, severity and confidence stand. | Fig. 3g–i and legend (p. 5); text of p. 5 (σz^SF = M_y decreases to 0) and p. 6. |
| E-01 (QCP suggestion), Unsupported, Minor | The wording is "We suggest … could"; Eq. 9 and the criterion show how incommensurability can wash out the in-plane Ising term; the paper says the isotropy could be limited by resolution. | yes: the block gives the strongest reading (a form of the criterion, existence in principle) and lists the inputs that conflict. | none. The criterion is never evaluated, so even "could" is not shown for UTe2's parameters; the paper's own D values (from [C-003]) give D_a/D_c = 11.6, the model's own δ_c is 0.02 not 0.077 (needing about 15 times more curvature). Minor stands because the neutron result and the pairing analysis do not depend on it. | Eq. 9 and the text on pp. 9–11 (the suggestion is hedged there, which is why the severity is Minor and not higher). |
| B-02, B-03, C-06 ("Supported", headline) | (these are the paper's strongest claims; the objection is only the missing supplement and the uncertainty) | yes | none: all three survive my independent reading of the panels. B-02: Fig. 3d–f raw σy ≈ σz (5.21/5.18, 5.25/5.00, 5.57/5.75), Fig. 3c M_c/M_a = 0.99, 0.88, 1.10 and the g–i route 1.00 ± 0.20; "highly isotropic" holds at the ±20 % (1σ) level. B-03: M_b/M_c = −0.19 ± 0.12 (g–i) and −0.18 ± 0.18 (Fig. 3c), consistent with zero, 2σ limit 0.12–0.6; the negative best fits are within 1.6σ. C-06: M_c = 0 is excluded at about 5σ for 1.0–2.8 meV and 70 mK; scope as the review states. | Fig. 3c, d–i and p. 5 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Error of M_b/M_c and its 2σ limits too large (−0.19 ± 0.15; per energy ±0.37, ±0.22, ±0.24; limits 0.7 and 0.25) | −0.19 ± 0.12; per energy ±0.33, ±0.16, ±0.22; limits 0.6, 0.12, 0.21; Fig. 3c cross-check −0.18 ± 0.18 added; Fig. 3c M_b readings and bars refined | group_B.md, 05_methods.md, 06_synthesis.md, claims.json | B-03, B-07 | no |
| 2 | Extra a+c factor for Knafo's (0, 1.43, 3) scan given as 0.73 | 0.77 | group_C.md | C-04 | no |
| 3 | Fig. 2e deficit "20–40 % at h ≥ 0.25", "0.09 against 0.11 at h ≈ 0.05" | ≈ 40–45 % at h ≥ 0.25; 16 % at the peak (0.088 against 0.105 at h ≈ 0) | group_D.md, 00_extraction.md, 05_methods.md, 06_synthesis.md (I-1), claims.json | D-04, D-06 | no |
| 4 | "itinerant f electrons" attributed to C-006 (Eaton et al.), which does not say it | now stated as the paper's description of Ref. 41 (p. 15), source cited only for the quasi-2D Fermi-surface fit; C-006 status corrected, error unsupported | 06_synthesis.md (I-1, Sec. 6, Appendix B), group_D.md, 04_references/ref_41.md, citations.json | D-07, D-04 | no |
| 5 | I-2 and F-02 presented the p. 12 "protection" argument as the paper's reconciliation of d ∥ b with Hc2(b); the paper makes it for a singlet state | corrected; the paper's own answer for d ∥ b is Sec. 6.5.3; I-2 title changed from "conflicts with" to "omits the Pauli limit the paper itself estimates"; added that the abstract and Conclusion omit it; C-007's missing field direction stated | group_F.md, 06_synthesis.md (Sec. 1, I-2), citations.json | F-02 | no (severity re-rated and kept Major, see Sec. 5) |
| 6 | Quotations not verbatim: "fitted independently for each wave vector", "at least 100", "microscopic picture of superconductivity" | replaced by the paper's words | 06_synthesis.md, group_D.md, group_F.md | D-04, F-03, F-04 | no |
| 7 | J1dρ for Fig. 4a, b: the review followed the caption only; p. 8 text says both panels use J1dρ = 1 | both statements now given | 06_synthesis.md (I-1), group_D.md | D-02, D-04 | no |
| 8 | Fifteen sources named by reference number in phases 1 to 6 had no entry in `citations.json` | C-011 to C-025 added, unverified, with record check; C-010 note and the notes on C-001 to C-009 updated | citations.json, 06_synthesis.md (Appendix B) | A-04, E-01, E-02, F-02, F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the "itinerant f electrons" attribution to C-006 appears now only in the corrected form that names it as the paper's wording) and no remaining use of the old values (0.73, ±0.15 for M_b/M_c, "20–40 %", the old 2σ limits).

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-010 (checklist items P-27 to P-30, ad hoc judgement); C-011 and C-012 (refs. 19, 20; motivation in A-04, which also rests on C-007 and the paper's own statement); C-013, C-020, C-021 (refs. 21, 49, 50; the inputs H_c and Δχ of Eqs. 36–38 behind F-02, and the Knight-shift remarks); C-014, C-015, C-016, C-025 (refs. 22, 28, 40, 57; background only); C-017 and C-018 (refs. 46, 47; the basis of the Eq. 9 criterion in E-01); C-019 (ref. 48; the susceptibility values behind E-02 and E-03); C-022 (ref. 51; the pressure-AFM remark in E-01); C-023 and C-024 (refs. 54, 55; the description of other pairing models in F-04, and ref. 55's erratum was not opened). C-009 was read at abstract level only.

Not verifiable in this run: the paper's supplementary material (not supplied), hence B-05 stays Cannot Evaluate.

Changes of verdict: none. Changes of severity: none (F-02 was re-rated and kept Major, see Sec. 5).
