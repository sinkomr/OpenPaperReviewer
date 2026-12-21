# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning that produced them)
Web access: yes (arxiv.org, export.arxiv.org and api.crossref.org reachable; publisher hosts blocked by the network policy)

## 1. Sources

All twelve outside sources cited in phases 1–6 (C-001 … C-012) have an entry in `citations.json`; a search of every phase file found no other outside source (arXiv:2202.04983, downloaded during the review, is not cited anywhere and is not listed). `verify_citations.py`: 12 of 12 records match on first author and year; titles compared by hand where the registry record is in MathML (all agree; C-001 and C-006 were read as arXiv preprints whose titles differ from the published ones, and the arXiv journal reference or the Crossref record confirms they are the same works).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ford & Mydosh, PRB 14, 2057 (1976) | metadata | could not open | — | keep as unverified; used only as a hypothesis in B-08, no verdict rests on it |
| C-010 | Xu et al., PRB 111, L161113 (2025) (ref. 19) | metadata | could not open | — | keep as unverified; an arXiv title search in this phase found no preprint; the review only states that the pristine data are not in this paper |
| C-011 | Kondo et al., PRL 78, 3729 (1997) (ref. 46) | metadata | could not open | — | keep as unverified; the value it is cited for is confirmed through C-004 |
| C-012 | Uemura et al., PRL 62, 2317 (1989) (ref. 49) | metadata | could not open | — | keep as unverified; mentioned in C-08 only as the origin of the plot |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). Each was reopened in this phase (local arXiv text from the review's downloads, identity confirmed by the arXiv API), and every quotation the review attaches to it was found verbatim: C-001 (27 and 46 states/eV-f.u., λ ≈ 0.7, γ = 108.41, β = 0.657, a = 9.9093 Å, compensation, "few ppm levels", 1.84Tc(1+λ)^½, sharp-DOS Pauli susceptibility), C-002 (280 mJ K⁻² mol⁻¹; C/T and ZFC peaks together), C-003 (270 mJ/mol K²; "only others with γ >200"; CeCu6 1600; half-filling at x = 0.25), C-004 (γ(1 K) ≈ 0.42 J/mol K², per formula unit), C-005 (Miller indices of Gν; Eqs. 2–3), C-006 (covellite, parkerite, lead and tin in ores, Tc = 5.4 K, line nodes), C-007 (δTf ranges 0.001 / 0.01 / 0.1), C-009 (117.1 mJ mol⁻¹ K⁻²). No source was found to be in error.

One nuance, not an error: the review's δTf ≈ 0.027 (D-07) lies between Gupta et al.'s cluster-glass (∼0.01) and superparamagnetic (∼0.1) values; "points to a cluster glass" (D-08, I-6) is the review's reading. It does not change D-08, whose finding rests on the missing exchange evidence.

## 2. Numbers

All recomputed with a = 9.909 Å, Z = 2, NA, kB, ħ, m0 at CODATA values. Values behind Critical, Major and Contradicted findings first; the last five rows are the random sample.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, I-1 | WHH ≈ 7.5 T (6.9–8.1) | 7.45 T (6.83–8.07) | 0.69 × 4.5 K × 2.4 (2.2–2.6) T/K | yes |
| E-07, I-1 | 1.84Tc = 8.3 T | 8.28 T | 1.84 × 4.5 | yes |
| E-07, I-1 | strong-coupling Pauli limit ≈ 10.1–10.4 T | 10.0–10.5 T | 8.28 × (1 + λ)^½ for λ = 0.466–0.6 (Fig. 2i range 0.47–0.57 gives 10.0–10.4) | yes, within rounding; all values exceed 9.9 T |
| E-07 | measured Hc2 ≤ 6 T at 2 K, slope 2.4 T/K | ≈ 6 T at 2.0 K, below the Pauli line | Fig. 4g inset re-read from `c_fig4g_inset_800.png`; 6.0 T / 2.5 K | yes |
| E-01 | no Tc points between ≈ 1 and 75 GPa; ambient ≈ 1.9–2.0 K | confirmed | Fig. 4c re-read from `c_fig4c.png`: one point at P ≈ 0, next at ≈ 80 GPa | yes |
| C-04, I-2 | Smag = 3.86 / 6.1 / 9.0 J mol⁻¹ K⁻¹ (S = ½, 1, 2) | 3.861 / 6.120 / 8.965 | 0.67 × 8.314 × ln(2S + 1) | yes |
| C-04, I-2 | γmag ≈ 0.26 J mol⁻¹ K⁻²; excess γ ≈ 0.19 | 0.257; 0.191 | 3.861 / 15 K; 0.312 − 0.121 | yes |
| C-04 | ≈ 0.6 µB per Fe; molar mass 2199 g/mol | 0.59 µB; 2198.8 g/mol | 1.0 emu/g × 2199 / 5585 / 0.67; 16.33 Rh + 0.67 Fe + 15 S | yes |
| C-04 | m* recomputes to ≈ 49 m0 | 48.7 m0 | m* = 3ħ²(γ/Vm)/(kB² kF), kF = (3π²ne)^⅓, ne = 2.5 × 10²⁷ m⁻³, Vm = 2.93 × 10⁻⁴ m³/mol | yes |
| C-03 | m*(0.34) = 33.6, m*(0.48) = 34.5 m0; ratio 1.03 vs plotted 1.25 | 33.6, 34.5; 1.027 vs 37.5/30 = 1.25 | same formula with γ = 0.218, 0.221 and ne = 2.6, 2.5 × 10²⁷ | yes |
| C-05, I-3 | per TM atom 210, 140, 135, ≈ 18 (parent 6.6) | 210, 140, 135, 18.4, 6.6 | 420/2, 280/2, 270/2, 312/17, 113/17 | yes |
| B-04, I-2 | ne = 4.7 × 10²⁶ and 2.7 × 10²⁷ m⁻³; 0.23 and 1.3 e/f.u.; rise ≈ 1.0 e/f.u. from x = 0.10 to 0.27 | 4.72 × 10²⁶, 2.67 × 10²⁷; 0.23, 1.30; 0.26 → 1.30 | ne = 9 T / (e ρyx), ρyx = 11.9, 10.6, 2.1 µΩ cm; × Vcell/2, Vcell = 9.73 × 10⁻²⁸ m³ | yes |
| D-01, D-04, I-5 | ≈ 1.0 × 10⁻⁴ µB/f.u.; ≈ 6 × 10⁻⁶ µB/Rh; 1.1 ppm Fe; 2.7 ppm Fe3O4 | 1.00 × 10⁻⁴; 5.9 × 10⁻⁶; 1.15 ppm; 2.72 ppm | 2.5 × 10⁻⁴ emu/g × 2230 / 5585; /17; /218; /92 | yes |
| B-08, I-4 | 1.6% of TM sites; T* ≈ 2.6 Tf; drop ≈ 0.2% | 1.59%; 2.59; 0.18% | 0.27/17; 7/2.7; 0.4/226.7 | yes |
| A-05, F-01, I-8 | ratio 3.2; 14.9 states/eV; γband ≈ 64; residuals ≈ 2 and ≈ 1.1 | 3.21; 14.93; 63.6; 2.04; 1.13 | 113/35.2; 35.2/2.357; 27 × 2.357; 3.21/1.574; (113/63.6)/1.574 | yes |
| C-09 | Tc/TF ≈ 0.06 for the parent; TF = 82 K | 0.065; 82 K | TF = ħ²(3π²ne)^⅔/(2kB m*), ne = 0.4 × 10²⁷, m* = 28 m0 | yes |
| D-07 (random) | δTf ≈ 0.027 | 0.0268 | 0.3/(7.1 × log₁₀(719/19)) | yes |
| C-07 (random) | λ = 0.574 (x = 0), 0.466 (x = 0.48) | 0.574, 0.466 | McMillan Eq. (3), µ* = 0.13 | yes |
| C-06 (random) | β = 0.59 mJ mol⁻¹ K⁻⁴ | 0.591 | 12π⁴R × 32/(5 × 472³) | yes |
| F-04 (random) | Δd ≈ 0.04 e/atom | 0.039 | 0.67/17 | yes |
| C-08 (random) | TF ≈ 267 K (x = 0.27–0.34), 208 K (x = 0.48) | 267, 267, 208 K | Eq. (4) with plotted m* and ne | yes; note that the plotted stars (≈ 210–360 K, `00_extraction.md`) agree with these only roughly, which C-08 already calls agreement "within reading" |

Every number recomputed. None failed.

## 3. Quotations

All 50 claim texts were matched mechanically against `paper.txt` by `build_claims.py`: 49 exact, 1 not found (E-03). E-03 was checked by hand: the paper breaks "high-pressure" across a line ("high-\npressure", p. 10), which the matcher joins as one word; the quotation is verbatim. E-03 is Minor. Other quotations of the paper used in the Critical and Major findings and the synthesis were also matched and found verbatim: "likely mediated by the intrinsic spin fluctuations and may thus be unconventional" (abstract), "v1 = 0 for the kx = π plane, while v2 = v3 = 1 for the ky = π and kz = π planes" (p. 5), "measured from 2 to 300 K" (Fig. 4b caption), "Fe doping can introduce holes" (p. 13), "stems from contamination by ferromagnetic impurities", "recent susceptibility measurements have revealed a robust weak ferromagnetism", "our recent pressure measurements have uncovered a second superconducting dome", "pronounced degeneracy", "marginally shifted to lower angles". None was found mislocated.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` (0 problems). A mechanical comparison of the 50 rows of the synthesis Appendix A with `claims.json` found no difference in tier, verdict, severity or confidence after the correction below. The eight headline claims follow the headline rule (F-02 Unsupported → Critical; the other seven Partially Supported → Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | The claim is hedged ("likely", "may"), and SC near magnetism, the Uemura position, Hc2 above Pauli and reentrant SC together point to spin-fluctuation pairing; nodal SC in the parent is published (ref. 17). | yes, in F-02 and I-1: none of the four supports tests the mechanism; Tc falls as Fe moments are added; no spin-fluctuation probe; ref. 17 concerns the parent, not mediation in the doped series | none | — |
| A-06 (Major, Contradicted) | The weak indices are a misprint; the strong index ν0 = 1 is what matters. | partly; answered with evidence in this phase | answered with evidence | The paper describes each plane separately (p. 5), so the inconsistency is in the computed plane invariants; ν0 is built from the same invariants (C-005, Eqs. 2–3), so it is not established either. Added to the A-06 block. Severity stays Major: a corrected calculation could still give ν0 = 1. |
| B-04 (Major) | ne is quoted as an effective single-band value; ρyx is nearly linear for x ≥ 0.10 (B-03). | yes, in B-04: the step in ne runs opposite to the electron count; Rh17S15 is compensated [C-001] | none | — |
| B-08 (Major) | The Kondo lattice is formed by the local Rh moments of the parent, not by dilute Fe. | partly; answered with evidence in this phase | answered with evidence | Those moments are not established (D-01: ≈ 10⁻⁴ µB/f.u.; D-10 Cannot Evaluate), and the 7 K maximum appears only in an Fe-bearing sample just above its own Tf and Tc (Fig. 2e, 3a, 2c). Added to the B-08 block. |
| C-03, C-04 (Major, headline) | The fitted γ is standard; the Fe moments are few. | yes, in C-04: the S = ½ entropy of 0.67 Fe alone equals the excess γ, robust to a factor 3 | none | — |
| C-05 (Major, headline) | γ per formula unit is the convention used by every compared work. | yes, in C-05: the review agrees the ranking holds per formula unit and narrows it to that | none | — |
| C-09 (Major) | "Suggesting … may be" is a hedge; the Uemura plot is a standard indicator. | yes, in C-09: the position rests on a single-band TF, and Uemura classification uses the superfluid density | none; it is one of the supports of the headline F-02 | — |
| D-01, D-04 (Major) | Doping removes the loop, which impurities would not do; MOKE corroborates. | yes, in D-04 (separate growths, normalization against a growing paramagnetic background, ≈ 1 ppm Fe equivalent) and D-03 | none | — |
| D-08 (Major, headline) | ZFC/FC, ac χ and hysteresis show the spin glass. | yes: the glass is accepted; the mechanism and link to the parent's FM are what is not shown | none | — |
| E-01 (Major) | No transition above 2 K from 1 to 75 GPa shows suppression. | yes, in E-01: the ambient Tc (≈ 2.0 K) is at the 2 K floor; re-read Fig. 4c confirms | none | — |
| E-05 (Major, headline) | Reentrant SC is shown in two samples with zero resistance. | yes: accepted in narrowed form | none | — |
| E-06 (Major) | Zero resistance, field-suppressible Tc and critical current are the standard evidence of SC in a DAC; the abstract does not claim bulk. | no | severity lowered (Major → Minor) | Abstract: "we observe the reentrant superconductivity"; p. 10: "zero-resistance superconductivity is observed" (Fig. 4f). No conclusion rests on "bulk"; correcting the wording leaves every conclusion as written. |
| E-07 (Major) | The paper says only "marginally higher". | yes: measured Hc2 ≤ 6 T, WHH 7.5 T, strong-coupling limit ≈ 10 T; "signifying unusual superconductivity" does not follow | none | — |
| F-01 (Major, headline) | DFT γ is three times smaller than experiment. | yes, in F-01 and A-05: the flat band is already in the DFT value, λe-p explains part, "topological" rests on A-06 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Major although no conclusion of the paper rests on "bulk" | severity Minor, with the passage (abstract; p. 10, Fig. 4f) | `03_scrutiny/group_E.md`, `06_synthesis.md` (I-7 heading and text, Section 4, Appendix A), `claims.json` | E-06 | no (Unsupported kept; severity Major → Minor) |
| 2 | A-06 did not answer the "misprint" reply | added that the plane invariants themselves are inconsistent and ν0 depends on them | `03_scrutiny/group_A.md` | A-06 | no |
| 3 | B-08 did not answer the "Rh-moment lattice" reply | added the answer | `03_scrutiny/group_B.md` | B-08 | no |

Final sweep: no source was marked as an error, so none can remain in use. A search of every phase file confirmed that the unverified sources C-008, C-010, C-011 and C-012 are not the basis of any Contradicted verdict or Critical severity.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Ford & Mydosh 1976): the alternative reading of the 7 K resistivity maximum in B-08, used as a hypothesis only.
- C-010 (Xu et al. 2025, ref. 19): the pristine high-pressure superconductivity and the earlier weak-FM report (E-05, D-01); the review says only that these data are not in this paper.
- C-011 (Kondo et al. 1997, ref. 46): γ(LiV2O4) = 420 mJ mol⁻¹ K⁻² in C-05, confirmed independently through C-004.
- C-012 (Uemura et al. 1989, ref. 49): the origin of the Uemura plot in C-08.
