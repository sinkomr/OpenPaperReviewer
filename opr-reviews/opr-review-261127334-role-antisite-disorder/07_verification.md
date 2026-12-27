# Verification log

Done in a fresh context: no. The tool in this run had no way to spawn sub-agents, so the whole method, including this phase, was run by one agent, which SKILL.md allows. To reduce the effect of remembering the reasoning, the checks below were done mechanically where possible (scripts comparing quotations with the extracted texts, recomputation of numbers, and an automatic comparison of verdicts between scrutiny files, synthesis and claims.json).
Web access: yes

Run notes: this was a fresh run (the output folder did not exist); it was not resumed. Number of sub-agents used: 0.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Darone et al., JSSC 201, 191 (2013) [36] | metadata | could not open | — | Kept as unverified; A-01 rests on C-004 instead, so no verdict depends on it. |
| C-006 | Walter, JPCS 45, 401 (1984) [86] | metadata | could not open | — | Kept as unverified; only named as benchmark for checklist item P-45, which stays as unverified judgement. |

Valid: C-001, C-002, C-003, C-004 (4 sources). Each was reopened from the downloaded text and the quotation in citations.json was matched by script against the extracted text (C-001 against a non-layout extraction, since the two-column layout interleaved lines). The statements the review attaches to each were rechecked:
- C-001: NdAlSi parameters (meV) and 76.2% |±9/2⟩; two INS peaks; "two excited levels ... merge"; PrAlSi I41/amd with D2d — all found.
- C-002 (arXiv v1): Ising d-u-u local structure; in-plane moment 0.14(5) µB; Al/Si neutron contrast; SHG; plateaus 1.0(1) and 2.9(1) µB at 0.1 and 5.8 T — all found. Caveat recorded: preprint, not the published version.
- C-003 (arXiv v1): alloy J(q) favouring FM (ΔE = −0.17 meV); DMI "minimal effect", does not alter the finite-q peak; PrAlSi J(q) maximal at q = 0 "even without the inclusion of single-ion anisotropy" — all found. The phrase "order of magnitude" occurs only for the anisotropy constant, not DMI, as stated in F-08.
- C-004: I41/amd with complete site mixing; TC = 11 K; 2.9 µB; "metamagnetic transition" at 7.9 T; AHC ≈ 1730 at 2 K; 4f–4p hybridization/RKKY sentence — all found.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-10, 05 | mc = 2.46 µB | 2.460 | gJ⟨Jz⟩ = (8/11)(3.382) from diagonalising Table IV | yes |
| E-10 | ma = mb = 0.13 µB | 0.129 | doublet eigenvalue of Jx = 0.1776, × 8/11 | yes |
| E-04, 05 | max moment of ≥97% \|±7/2⟩ doublet ≈ 2.55 µB | 2.545 | (8/11)(3.5) | yes |
| E-04 | measured exceeds GS by 18–23% | 17.9%, 23.2% | 2.9/2.46, 3.031/2.46 | yes |
| 05 Topic 2 | exceeds maximum by 14–19% | 13.9%, 19.1% | 2.9/2.545, 3.031/2.545 | yes |
| E-04, 05 | Mc(2 K) = 2.45 (1 T), 2.50 (9 T) µB | 2.446, 2.497 | self-consistent mean field B + λc·M, λc = 1.539 mol/emu, 1 µB/Nd = 5585 emu/mol | yes |
| E-02, 05 | (χ−χ0)⁻¹ at 300 K: c 1.73, a 1.87 (×10²) | 1.734, 1.868 | Eq. 2–3 with Table IV and λ | yes |
| E-02 | plotted 1.33 and 2.03 at 300 K | read from Fig. 4b at 250 dpi | visual reading ±0.05 | yes (reading) |
| E-02 | |B20| ≈ 4 K needed | 4.0 K | Δ(1/χ) ≈ 70 mol/emu × C (1.637) ≈ 115 K = θc−θa; /(0.3 × 96) | yes (order of magnitude) |
| E-03 | 8% agreement | 7.6% | (0.775−0.72)/0.72 | yes |
| E-03 | implied θa−θc ≈ −20.7 K | −20.7 | 0.3 × (−0.72) × 8 × 12 | yes |
| E-06 | S(80 K) ≈ 18.6 J/mol K | 18.58 | R[ln(2Z) + ⟨E⟩/T], levels 0, 16, 33, 63, 84 K | yes |
| D-04 | spread 0.22 Å | 0.220 | 3.305 − 3.085 | yes |
| D-05 | spread 0.045 Å; ≈ 5σ | 0.045; 5.2σ | 3.208 − 3.163; 0.045/√(0.005²+0.007²) | yes |
| D-04 | N_idp ≈ 13 | 12.7 | 2 × 8 × 2.5/π | yes (R window estimated from Fig. 3d) |
| F-02 | B20 = −0.454 K from −0.03909 meV | −0.4536 | × 11.605 K/meV | yes |
| F-03 | 2.2, −15.2, −7.8 K; 46.6 K | 2.18, −15.23, −7.81; 46.6 | Table VI matrix elements ⟨5/2\|·\|9/2⟩; diagonal 17.4 − (−29.2) | yes |
| F-03 | 13.0 K / 78.3 K | 13.0, 78.3 | B44 × ½⟨−1/2\|J−⁴\|7/2⟩ = 0.058 × 224.5; diagonal 41.3 − (−37.0) | yes |
| E-12 | ρ pole/equator 0.41/0.22, 0.14/0.26 | same | Eq. 10, m = 0 terms, Nd3+ Stevens factors | yes |
| C-08 | ≈ 4% | 4.5% | 3.031/2.9 | yes (wording "≈ 4%" kept; within rounding) |

## 3. Quotations

All 56 claim texts in 02_claims_registry.md were compared by script with the paper text (pdftotext, normalised to alphanumerics, each "..."-separated segment matched). 53 matched directly; the D-02 and D-03 quotations failed only because figure labels are interleaved with the text in the extraction, and were confirmed verbatim against the rendered page 6. Locations were checked against the rendered pages. No quotation was found to be non-verbatim or mislocated.

## 4. Consistency

A script compared verdict, severity, confidence and tier for every claim between the 03_scrutiny blocks, Appendix A of 06_synthesis.md and claims.json: no mismatch. Totals: 27 Supported, 17 Partially Supported, 6 Unsupported, 3 Contradicted, 3 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-04 (Critical) | The 2.9–3.03 µB values carry systematic errors (mass, extinction) and conduction-electron polarisation; the CEF claim is about anisotropy, not moment size. | yes, in E-04 (Alternatives) and Topic 2: both independent probes agree at ≈ 3 µB, SCND measures the Nd 4f form-factor moment, and both would need ≈ 15–20% error in the same direction; the paper itself calls the GS moment discrepant. | none (Confidence kept at Medium) |
| E-02 (Critical) | Fig. 4b shows χ after axis-specific χ0 subtraction, so the comparison is not direct. | yes, in E-02: χ0 enters data and model identically in Eq. 3, so the model curve (χCEF⁻¹ − λ) does not depend on χ0; any CEF with levels < 90 K gives parallel high-T lines. | none |
| F-09 (Critical) | The abstract says "We argue"; the paper explicitly says the exchange question is unresolved. | yes, in F-09: the abstract and Sec. V present the mechanism as the explanation ("The decisive mechanism is ...") and G-01 states disorder "can ... select" ground states; the hedge is why the verdict is Unsupported rather than Contradicted. | none |
| G-01 (Critical) | Same as F-09; plus PrAlSi (disordered, FM) supports the pattern. | yes, in G-01 (Literature cites the PrAlSi case from C-001 as consistent but not causal). | none |
| A-06 (Major) | Average symmetry is standard in CEF analyses of site-disordered intermetallics. | partly: A-06 accepts the average statement and judges only the single-ion use; with E-02/E-04 the fit does not show that the average works here. | none |
| A-08 (Major) | The text later says "main structural difference", and Al/Ga are isoelectronic. | yes, quoted in A-08. | none |
| E-08 (Major) | "Point-charge model" was meant loosely as "the single-ion CEF model". | yes, implicitly: the single-ion model includes exchange via λ and still cannot reach the moment (E-04). | none |
| E-11 (Major) | "Confirms" meant "is consistent with". | partly; consistency is also not shown, because the D2d parameter set does not reproduce χ (E-02). | none |
| F-05 (Major) | The published [20] reports a chiral transverse (helical) component, which needs transverse mixing. | yes, F-05 Literature notes the published abstract and keeps Partially Supported. | none |
| F-06 (Major) | At finite temperature an amplitude-modulated phase needs moment-length variation, which a rigid doublet resists. | yes in part: F-06 notes NdAlSi's ground state is the constant-moment d-u-u state, which needs no length variation; the finite-T point does not address k ≠ 0 collinear order. | none |
| G-02 (Major) | As E-04. | yes. | none |
| E-01 (Major, Cannot Evaluate) | The SI contains the uniqueness analysis. | yes, which is why it is Cannot Evaluate. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 and G-02 stated that a single-ion mean-field calculation gave no step for B ∥ a; that calculation ignored the spontaneous c-axis moment and so could not test a first-order rotation | Statements removed; replaced by "not modelled in the paper" | 03_scrutiny/group_B.md, group_G.md | B-04, G-02 | no |
| 2 | E-04 listed E-02 under Blocked by although E-04 fails on its own evidence | Blocked-by removed | 03_scrutiny/group_E.md | E-04 | no |
| 3 | 05_methods Topic 7 carried a stray note about C-006 | Removed | 05_methods.md | none | no |
| 4 | D-05 (headline, Partially Supported) had severity Minor; E-02 (headline, Contradicted) had severity Major. The rubric rule "a headline claim that does not stand is itself Critical; if a narrower form of it stands, it is Major" had been misapplied. Both claims are headline on their merits (abstract sentence 3 says XAS establishes the disordered structure; abstract sentence 4 says the CEF fits the susceptibilities along both axes). | D-05 severity → Major; E-02 severity → Critical. Verdicts unchanged. Synthesis §3.1(a) now names E-02; §3.2 lists D-05. | 03_scrutiny/group_D.md, group_E.md, 06_synthesis.md, claims.json | D-05, E-02 | no (severity only) |

No tier or verdict was changed. The two severity changes in row 4 were flagged by the validator; they were made because the rubric's headline rule requires them for claims that are headline on their merits, not to pass the check.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([36], cited alongside [46] for A-01; A-01 rests on C-004); C-006 ([86], benchmark for checklist item P-45, which stays as unverified judgement). No Contradicted verdict or Critical severity rests on an unverified source.
